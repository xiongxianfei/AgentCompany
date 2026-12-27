"""Check AgentCompany's open PRs against one main snapshot in temporary storage."""

import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from itertools import combinations

MAX_PAIRS = 15

REPO = "xiongxianfei/AgentCompany"
REMOTE = f"https://github.com/{REPO}.git"
FIELDS = "number,title,headRefOid,baseRefName,isDraft,reviewDecision,mergeStateStatus,statusCheckRollup"


def run(folder, *args, allowed=(0,), timeout=90):
    result = subprocess.run(args, cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            timeout=timeout, text=True, errors="replace")
    if result.returncode not in allowed:
        raise RuntimeError(f"{args[0]} failed: {result.stdout[-400:]}")
    return result


def line(value):
    return "".join(c if c.isprintable() else " " for c in value)[:240]


def pulls():
    result = run(None, "gh", "pr", "list", "-R", REPO, "--limit", "101", "--json", FIELDS)
    rows = json.loads(result.stdout)
    if len(rows) > 100:
        raise RuntimeError("More than 100 open requests. Queue incomplete.")
    return {row["number"]: row for row in rows}


def git(folder, *args):
    return run(folder, "git", *args).stdout.rstrip("\n")


def changed(repo, base, tip):
    paths = git(repo, "diff", "--name-only", "--no-renames", "-z", base, tip)
    return set(paths.rstrip("\0").split("\0")) if paths else set()


def catalog(repo, base, tree):
    # Even a combined trial must never execute a PR's changes to the runner.
    if any(not path.endswith(".md") for path in changed(repo, base, tree)):
        return "non-Markdown changes need separate testing"
    # Check modes before writing each file. Materialize blobs without checkout
    # filters, hooks, archive substitutions or links outside the temporary tree.
    files = git(repo, "ls-tree", "-rz", tree).rstrip("\0").split("\0")
    with tempfile.TemporaryDirectory() as tmp:
        for entry in files:
            meta, path = entry.split("\t", 1)
            mode, kind, oid = meta.split()
            if mode not in ("100644", "100755") or kind != "blob":
                return "inspect non-regular file " + path
            if ".." in Path(path).parts or Path(path).is_absolute():
                return "invalid tree path"
            target = Path(tmp, path)
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as output:
                subprocess.run(["git", "cat-file", "blob", oid], cwd=repo,
                               stdout=output, check=True, timeout=10)
        try:
            result = run(tmp, sys.executable, "-IB", "-m", "unittest", "discover",
                         "-s", "tests", "-p", "test_catalog.py", allowed=(0, 1), timeout=30)
        except subprocess.TimeoutExpired:
            return "catalog timed out"
        if result.returncode:
            lines = result.stdout.splitlines() or ["catalog failed"]
            return next((s for s in lines if "Error:" in s), lines[-1])
        if not re.search(r"Ran [1-9]\d* tests? in ", result.stdout):
            return "no catalog results"


def github(row):
    checks = row["statusCheckRollup"] or []
    states = {c.get("conclusion") or c.get("state") or c.get("status") for c in checks}
    if row["reviewDecision"] == "CHANGES_REQUESTED":
        return "Fix", "address requested changes"
    if states & {"FAILURE", "ERROR", "CANCELLED", "TIMED_OUT", "ACTION_REQUIRED", "STARTUP_FAILURE"}:
        return "Fix", "inspect failed or interrupted checks"
    if not states:
        return "Check", "no checks reported"
    if states != {"SUCCESS"}:
        if states <= {"SUCCESS", "PENDING", "IN_PROGRESS", "QUEUED", "WAITING", "REQUESTED"}:
            return "Wait", "checks pending"
        return "Check", "inspect inconclusive checks"
    if row["mergeStateStatus"] != "CLEAN":
        return "Check", "GitHub merge state " + row["mergeStateStatus"]
    return "Review", "inspect outcome evidence"


def trial(repo, left, right):
    result = run(repo, "git", "merge-tree", "--write-tree", left, right, allowed=(0, 1))
    lines = result.stdout.splitlines()
    if result.returncode:
        return None, next((s for s in lines if s.startswith("CONFLICT")), "merge conflict")
    if not re.fullmatch("[a-f0-9]{40}", lines[0]):
        raise RuntimeError("Unexpected merge-tree output")
    return lines[0], None


def assess(repo, base, rows):
    report = []
    candidates = {}
    passed = set()
    baseline = None
    checked = False
    for number, row in sorted(rows.items()):
        head = row["headRefOid"]
        label = f"#{number} {head[:8]} {line(row['title'])}"
        if row["isDraft"] or row["baseRefName"] != "main":
            report.append(("Skip", label, "draft or targets another branch"))
            continue
        if git(repo, "rev-parse", f"refs/pull/{number}/head") != head:
            report.append(("Check", label, "head changed during fetch, rerun"))
            continue
        if row["reviewDecision"] == "REVIEW_REQUIRED":
            report.append(("Required", label, "review outstanding"))
        tree, error = trial(repo, base, head)
        if error:
            report.append(("Fix", label, error))
            continue
        files = changed(repo, base, tree)
        if not files:
            report.append(("Check", label, "no net change on main, check for duplicate work"))
            continue
        group, reason = github(row)
        other = sorted(p for p in files if not p.endswith(".md"))
        if other:
            if group == "Review":
                group = "Check"
            reason += f". Separate testing needed for {other[0]}"
        else:
            if not checked:
                baseline = catalog(repo, base, base)
                checked = True
            error = catalog(repo, base, tree)
            if error:
                group, reason = "Check", f"{reason}. Local catalog: {error}"
                if baseline:
                    reason = "Main also fails. " + reason
            else:
                reason += ". Local catalog passed"
                passed.add(number)
        candidates[number] = (head, files, tree)
        fork = git(repo, "merge-base", base, head)
        shared = files & changed(repo, fork, base)
        if shared:
            reason += ". Also edited on main: " + ", ".join(sorted(shared))
        report.append((group, label, reason))

    # A link added in one PR can point to a heading removed by another,
    # even when the changed paths are disjoint.
    if baseline:
        report.append(("Check", "main", baseline))
    pairs = len(candidates) * (len(candidates) - 1) // 2
    if pairs > MAX_PAIRS:
        report.append(("Check", "Pair checks skipped", f"{pairs} pairs exceed limit of {MAX_PAIRS}"))
        return report

    catalog_runs = 0
    for a, b in combinations(candidates, 2):
        left, paths, tree = candidates[a]
        right, others, second = candidates[b]
        label = f"#{a} + #{b}"
        # Incorporate main before trying the second head.
        first = git(repo, "-c", "user.name=Trial", "-c", "user.email=trial@example.invalid",
                    "commit-tree", tree, "-p", base, "-p", left, "-m", "temporary trial")
        together, error = trial(repo, first, right)
        tested = a in passed and b in passed
        if tested and not error and together not in (tree, second):
            catalog_runs += 1
            error = catalog(repo, base, together)
        if error:
            report.append(("Coordinate", label, error))
        elif together == second == tree:
            report.append(("Coordinate", label, "identical trees on main, compare intended outcomes"))
        elif together == second:
            report.append(("Coordinate", label, f"#{a} has no additional effect in the pair beyond #{b}"))
        elif together == tree:
            report.append(("Coordinate", label, f"#{b} has no additional effect in the pair beyond #{a}"))
        elif paths & others:
            result = "combined catalog passed" if tested else "Git only, combined catalog untested"
            report.append(("Overlap", label, result + ", compare intent in " +
                           ", ".join(sorted(paths & others))))
        elif not tested:
            report.append(("Check", label, "Git only, combined catalog untested"))
    if pairs:
        report.append(("Coverage", "Pair checks", f"Git comparisons: {pairs}. Combined catalog runs: {catalog_runs}."))
    return report


def main():
    rows = pulls()
    if not rows:
        print(f"{REPO}: no open pull requests")
        return
    with tempfile.TemporaryDirectory() as repo:
        git(repo, "init", "--bare", "-q")
        refs = [f"refs/pull/{n}/head:refs/pull/{n}/head" for n, row in rows.items()
                if not row["isDraft"] and row["baseRefName"] == "main"]
        git(repo, "fetch", "--quiet", "--no-tags", REMOTE, "refs/heads/main:refs/heads/main", *refs)
        base = git(repo, "rev-parse", "refs/heads/main")
        report = assess(repo, base, rows)
        if not git(repo, "ls-remote", REMOTE, "refs/heads/main").startswith(base) or pulls() != rows:
            raise RuntimeError("Queue changed during checks. Refresh before relying on these results.")
        print(f"https://github.com/{REPO}/pulls | main {base[:8]} | {len(rows)} open")
        for group in ("Coordinate", "Fix", "Required", "Check", "Review", "Overlap", "Wait", "Skip", "Coverage"):
            for category, label, reason in report:
                if group == category:
                    print(f"{group}  {label}\n  {line(reason)}")
        print("Snapshot only. Local catalog checks cover Markdown only. Respect all reviews and holds.")


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, OSError, subprocess.SubprocessError, ValueError) as exc:
        sys.exit(line(str(exc)))
