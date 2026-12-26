"""Show what to check when taking over one public AgentCompany PR."""

import argparse
import base64
from functools import cache
from http.client import HTTPException
import json
import re
import sys
from urllib.parse import urlencode
from urllib.request import Request, urlopen


REPO = "xiongxianfei/AgentCompany"
WEB = f"https://github.com/{REPO}"
API = f"https://api.github.com/repos/{REPO}"
READ_ERRORS = (OSError, HTTPException, KeyError, TypeError, ValueError, IndexError)


def read(url):
    request = Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "AgentCompany"})
    with urlopen(request, timeout=15) as response:
        return json.load(response)


def get(path):
    return read(f"{API}/{path}")


def related_checks(number, head, main):
    """An integration check can be recorded on a different PR."""
    query = f'repo:{REPO} is:pr in:body "{head[:7]}" "{main[:7]}"'
    params = urlencode({"q": query, "per_page": 10})
    try:
        results = read(f"https://api.github.com/search/issues?{params}")
        items = results["items"]
        others = {int(i["number"]) for i in items if i["repository_url"] == API and "pull_request" in i}
        others.discard(number)
        partial = results["incomplete_results"] or results["total_count"] > len(items)
    except READ_ERRORS:
        return "Related PR search unavailable. Check for earlier runs separately."
    links = ", ".join(f"{WEB}/pull/{n}" for n in sorted(others)) or "no matches"
    note = " (partial search)" if partial else ""
    return f"Other PR descriptions mentioning {head[:7]} and {main[:7]}{note}  {links}"


def prompt_texts(page):
    """Compare the blocks people copy, separately from surrounding examples."""
    result = {}
    for section in re.split(r"^### ", page.replace("\r\n", "\n"), flags=re.M)[1:]:
        title = re.fullmatch(r"`([a-z-]+)`", section.split("\n", 1)[0])
        blocks = re.findall(r"^```text\n(.*?)\n```$", section, re.M | re.S)
        if not title or title[1] in result or len(blocks) != 1 or not blocks[0].strip():
            raise ValueError("Check PROMPTS.md manually. Unexpected catalog format.")
        result[title[1]] = blocks[0]
    if not result:
        raise ValueError("No standalone prompts found. Inspect the catalog directly.")
    return result


def compare(start, end):
    data = get(f"compare/{start}...{end}")
    # GitHub limits the file list to 300 and the unpaginated history to 250.
    commits = data["commits"]
    if len(data["files"]) >= 300 or len(commits) != data["total_commits"]:
        raise ValueError("Comparison may be incomplete. Inspect the full history locally.")
    tip = commits[-1]["sha"] if commits else data["merge_base_commit"]["sha"]
    if tip != end:
        raise ValueError("The comparison does not end at the requested head.")
    return data


def paths(comparison):
    files = comparison["files"]
    return {f["filename"] for f in files} | {f["previous_filename"] for f in files if "previous_filename" in f}


def names(items):
    # File names are untrusted. Keep control characters off the terminal.
    return ", ".join(ascii(item)[1:-1] for item in sorted(items)) or "none"


def snapshot(number):
    pr = get(f"pulls/{number}")
    counts = pr["commits"], pr["changed_files"]
    return pr["state"], pr["merged"], pr["draft"], pr["base"]["ref"], pr["head"]["sha"], counts


def main_tip():
    return get("git/ref/heads/main")["object"]["sha"]


def checkpoint(history, since):
    if since is None:
        if len(history) > 1:
            return history[-1]["parents"][0]["sha"], "Last commit only"
        return None, None
    matches = [c["sha"] for c in history if c["sha"].startswith(since.lower())]
    if not re.fullmatch("[a-fA-F0-9]{7,40}", since) or len(matches) != 1:
        raise ValueError("Use a unique commit from this PR. The old head may have been replaced.")
    return matches[0], "Since your checkpoint"


def report(number, since=None):
    if number <= 0:
        raise ValueError("Expected a positive PR number.")
    current = snapshot(number)
    state, merged, draft, branch, head, counts = current
    url = f"{WEB}/pull/{number}"
    if state != "open":
        return f"{url} is {'merged' if merged else 'closed'}. Check the current task before resuming."
    if branch != "main":
        raise ValueError("This PR targets another branch. Check its actual base.")

    main = main_tip()
    whole = compare(main, head)
    if counts != (len(whole["commits"]), len(whole["files"])):
        raise ValueError("PR and comparison counts disagree. Recheck the current diff.")
    fork = whole["merge_base_commit"]["sha"]
    earlier, label = checkpoint(whole["commits"], since)
    lines = [f"{url}  {'draft' if draft else 'open'}  |  head {head[:8]}  |  main {main[:8]}"]

    @cache
    def prompts(revision):
        data = get(f"contents/PROMPTS.md?ref={revision}")
        if data["encoding"] != "base64" or data["type"] != "file":
            raise ValueError("Read the catalog directly. Its content is unavailable.")
        raw = base64.b64decode(data["content"].replace("\n", ""), validate=True)
        if len(raw) != data["size"]:
            raise ValueError("Incomplete PROMPTS.md. Inspect the catalog directly.")
        return prompt_texts(raw.decode("utf-8-sig"))

    def changes(label, start, end, files):
        lines.append(f"\n{label}  {start[:8]} → {end[:8]}")
        lines.append(f"  Paths  {names(files)}")
        if "PROMPTS.md" not in files:
            return set()
        old, new = prompts(start), prompts(end)
        changed = {name for name in old.keys() | new.keys() if old.get(name) != new.get(name)}
        lines.append(f"  Changed standalone prompts  {names(changed)}")
        return changed

    proposed = paths(whole)
    proposed_prompts = changes("Whole PR", fork, head, proposed)
    lines.append(f"  {WEB}/compare/{fork}...{head}")
    if earlier == head:
        lines.append("\nNo changes since your checkpoint on the PR branch.")
    elif earlier and earlier != fork:
        update = compare(earlier, head)
        if update["merge_base_commit"]["sha"] != earlier:
            raise ValueError("Cannot establish a continuous comparison with this revision.")
        updated = paths(update)
        recent = changes(label, earlier, head, updated)
        skills = {p for p in proposed - updated if p.endswith("/SKILL.md")}
        if skills:
            lines.append(f"  Earlier skill edits still in the PR  {names(skills)}")
        if proposed_prompts - recent:
            lines.append(f"  Earlier prompt edits still in the PR  {names(proposed_prompts - recent)}")
        lines.append(f"  {WEB}/compare/{earlier}...{head}")
    if main != fork:
        shared = proposed & paths(compare(fork, main))
        upstream = changes("Also edited on main (shared paths only)", fork, main, shared)
        if "PROMPTS.md" in shared:
            lines.append(f"  Standalone prompts changed on both sides  {names(proposed_prompts & upstream)}")
        lines.append("\n" + related_checks(number, head, main))
        lines.append("Verify the exact revisions, combination and checks before requesting another run.")

    if snapshot(number) != current or main_tip() != main:
        raise ValueError("The PR or main changed. Rerun for the new revisions.")
    lines.append("\nScope only. Check the brief, reviews and outcome evidence before acting.")
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("number", type=int, help="AgentCompany PR number")
    parser.add_argument("--since", help="Earlier commit in the PR, at least seven hex digits")
    args = parser.parse_args()
    try:
        print(report(args.number, args.since))
    except READ_ERRORS as exc:
        sys.exit(f"Scope unavailable. {exc}")
