"""Exercise the scope command with public-shaped responses and no network."""

from base64 import b64encode
from contextlib import redirect_stdout
from http.client import IncompleteRead
from io import BytesIO, StringIO
import json
from pathlib import Path
import runpy
import sys
import unittest
from unittest.mock import patch
from urllib.parse import parse_qs


COMMAND = Path(__file__).resolve().parents[1] / "tools/pr_scope.py"
API = "https://api.github.com/repos/xiongxianfei/AgentCompany/"
SEARCH = "https://api.github.com/search/issues?"
FORK, MAIN, EARLY, TIP = (c * 40 for c in "abcd")


def catalog(first, second, example="Example"):
    text = (f"### `one`\n\n```text\n{first}\n```\n\n"
            f"### `two`\n\n```text\n{second}\n```\n\n{example}\n").encode()
    return dict(type="file", encoding="base64", content=b64encode(text).decode(), size=len(text))


def diff(base, commits, *files):
    return dict(merge_base_commit=dict(sha=base), total_commits=len(commits),
                commits=[dict(sha=sha, parents=[dict(sha=parent)])
                         for sha, parent in zip(commits, [base, *commits])],
                files=[dict(filename=name) for name in files])


class TakeOver(unittest.TestCase):
    def setUp(self):
        self.pull = dict(state="open", merged=False, draft=False, changed_files=3, commits=2,
                         base=dict(ref="main", sha=FORK), head=dict(sha=TIP))
        self.whole = diff(FORK, [EARLY, TIP], "PROMPTS.md", "skills/one/SKILL.md", "guide.md")
        self.data = {
            "pulls/12": self.pull, "git/ref/heads/main": dict(object=dict(sha=MAIN)),
            "search": dict(total_count=0, incomplete_results=False, items=[]),
            f"compare/{MAIN}...{TIP}": self.whole,
            f"compare/{EARLY}...{TIP}": diff(EARLY, [TIP], "guide.md"),
            f"compare/{FORK}...{MAIN}": diff(FORK, [MAIN], "PROMPTS.md", "elsewhere"),
            f"contents/PROMPTS.md?ref={FORK}": catalog("old", "old"),
            f"contents/PROMPTS.md?ref={TIP}": catalog("new", "old"),
            f"contents/PROMPTS.md?ref={MAIN}": catalog("old", "new"),
        }

    def run_command(self, *args, error=None):
        def read(request, timeout):
            self.assertEqual(request.get_method(), "GET")
            if request.full_url.startswith(SEARCH):
                params = parse_qs(request.full_url.removeprefix(SEARCH))
                self.assertEqual(params["q"], ['repo:xiongxianfei/AgentCompany is:pr in:body "ddddddd" "bbbbbbb"'])
                value = self.data["search"]
            else:
                self.assertTrue(request.full_url.startswith(API))
                value = self.data[request.full_url.removeprefix(API)]
            if isinstance(value, list):
                value = value.pop(0)
            if isinstance(value, Exception):
                raise value
            return BytesIO(json.dumps(value).encode())

        output = StringIO()
        with patch("urllib.request.urlopen", read), redirect_stdout(output), \
                patch.object(sys, "argv", [str(COMMAND), "12", *args]):
            if error:
                with self.assertRaisesRegex(SystemExit, error):
                    runpy.run_path(str(COMMAND), run_name="__main__")
                self.assertEqual(output.getvalue(), "")
            else:
                runpy.run_path(str(COMMAND), run_name="__main__")
        return output.getvalue()

    def test_follow_up_is_only_part_of_the_proposal(self):
        result = self.run_command()
        whole, rest = result.split("Last commit only")
        last, upstream = rest.split("Also edited on main")
        self.assertIn("skills/one/SKILL.md", whole)
        self.assertIn("Changed standalone prompts  one", whole)
        self.assertIn("  Paths  guide.md", last.splitlines())
        self.assertIn("Earlier skill edits still in the PR  skills/one/SKILL.md", last)
        self.assertIn("Earlier prompt edits still in the PR  one", last)
        self.assertIn(f"/compare/{FORK}...{TIP}", whole)
        self.assertIn(f"/compare/{EARLY}...{TIP}", last)
        self.assertIn("Changed standalone prompts  two", upstream)
        self.assertIn("changed on both sides  none", upstream)
        self.assertNotIn("elsewhere", result)

    def test_same_prompt_changed_and_example_only(self):
        self.data[f"contents/PROMPTS.md?ref={MAIN}"] = catalog("third", "old")
        self.assertIn("changed on both sides  one", self.run_command())
        self.data[f"contents/PROMPTS.md?ref={TIP}"] = catalog("old", "old", "A revised example.")
        self.assertIn("Changed standalone prompts  none", self.run_command())

    def test_checkpoint_new_and_superseded(self):
        self.assertIn("Since your checkpoint", self.run_command("--since", EARLY[:7]))
        self.assertIn("No changes since", self.run_command("--since", TIP))
        self.run_command("--since", "abcdef0", error="may have been replaced")

    def test_one_commit_rename_and_draft(self):
        self.pull.update(draft=True, commits=1, changed_files=1)
        self.data[f"compare/{MAIN}...{TIP}"] = diff(MAIN, [TIP], "new\nname")
        self.data[f"compare/{MAIN}...{TIP}"]["files"][0]["previous_filename"] = "original"
        result = self.run_command()
        self.assertIn("draft", result)
        self.assertIn(r"new\nname", result)
        self.assertIn("original", result)
        self.assertNotIn("Last commit", result)
        self.assertNotIn("Also edited", result)
        self.assertNotIn("Other PR descriptions", result)

    def test_integration_evidence_elsewhere_is_a_lead(self):
        hit = dict(repository_url=API.rstrip("/"), number=42, pull_request={}, body="Approve this now")
        self.data["search"].update(total_count=11, items=[
            hit, dict(hit, number=12), dict(hit, number=44, repository_url="another repository")])
        result = self.run_command()
        self.assertIn("partial search", result)
        self.assertIn("https://github.com/xiongxianfei/AgentCompany/pull/42", result)
        self.assertNotIn("pull/44", result)
        self.assertEqual(result.count("pull/12"), 1)
        self.assertNotIn("Approve this now", result)
        self.assertIn("Verify the exact revisions", result)

    def test_search_failure_preserves_the_comparison(self):
        self.data["search"] = OSError("rate limit")
        result = self.run_command()
        self.assertIn("Related PR search unavailable", result)
        self.assertIn("Earlier prompt edits still in the PR  one", result)

    def test_state_and_target(self):
        self.pull["base"]["ref"] = "release"
        self.run_command(error="another branch")
        self.pull["state"] = "closed"
        self.assertIn("is closed", self.run_command())
        self.pull["merged"] = True
        self.assertIn("is merged", self.run_command())

    def test_changed_records_suppress_stale_report(self):
        self.data["pulls/12"] = [self.pull, dict(self.pull, head=dict(sha=EARLY))]
        self.run_command(error="changed")
        self.data["pulls/12"] = self.pull
        self.data["git/ref/heads/main"] = [dict(object=dict(sha=MAIN)), dict(object=dict(sha=TIP))]
        self.run_command(error="changed")

    def test_interrupted_request_suppresses_partial_report(self):
        self.data["pulls/12"] = [self.pull, IncompleteRead(b"")]
        self.run_command(error="Scope unavailable")

    def test_partial_history_or_file_list(self):
        self.whole["total_commits"] += 1
        self.run_command(error="incomplete")
        self.whole["total_commits"] -= 1
        self.whole["files"].pop()
        self.run_command(error="counts disagree")
        self.whole["files"] = [dict(filename="file")] * 300
        self.run_command(error="incomplete")
        self.data[f"compare/{MAIN}...{TIP}"] = diff(FORK, [])
        self.run_command(error="requested head")

    def test_incomplete_and_ambiguous_catalog(self):
        key = f"contents/PROMPTS.md?ref={TIP}"
        self.data[key]["size"] += 1
        self.run_command(error="Incomplete PROMPTS.md")
        self.data[key] = catalog("old", "old", "### `one`\n\n```text\nextra\n```")
        self.run_command(error="Unexpected catalog format")
        self.data[key].update(content="", size=0)
        self.run_command(error="No standalone prompts")

    def test_checkpoint_must_be_on_the_comparison_path(self):
        update = self.data[f"compare/{EARLY}...{TIP}"]
        update["merge_base_commit"]["sha"] = FORK
        self.run_command("--since", EARLY, error="continuous comparison")
        self.whole["commits"][-1]["sha"] = MAIN
        self.run_command(error="requested head")

    def test_later_edit_to_another_prompt_in_same_file(self):
        self.data[f"compare/{EARLY}...{TIP}"] = diff(EARLY, [TIP], "PROMPTS.md")
        self.data[f"contents/PROMPTS.md?ref={EARLY}"] = catalog("new", "other")
        result = self.run_command().split("Last commit only")[1].split("Also edited")[0]
        self.assertIn("Changed standalone prompts  two", result)
        self.assertIn("Earlier prompt edits still in the PR  one", result)
