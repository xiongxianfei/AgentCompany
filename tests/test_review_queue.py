"""Offline integration checks with disposable Git history and no GitHub writes."""

from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tools import review_queue as queue


class QueueTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.git("init", "-q", "-b", "main")
        self.git("config", "user.name", "Fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.commit({
            "README.md": "Guide\n",
            "method.md": "# Early\n\nOne\nTwo\nThree\nFour\nFive\nSix\nSeven\nEight\n",
            "tests/test_catalog.py": """import unittest
from pathlib import Path

class Guide(unittest.TestCase):
    def test_link(self):
        if "method.md#early" in Path("README.md").read_text():
            self.assertIn("# Early", Path("method.md").read_text(), "missing early heading")
""",
        })
        self.base = self.git("rev-parse", "HEAD")

    def git(self, *args):
        return queue.git(self.root, *args)

    def commit(self, files):
        for name, contents in files.items():
            target = self.root / name
            target.parent.mkdir(exist_ok=True, parents=True)
            target.write_text(contents)
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")
        return self.git("rev-parse", "HEAD")

    def pull(self, number, files):
        self.git("switch", "-q", "--detach", self.base)
        head = self.commit(files)
        self.git("update-ref", f"refs/pull/{number}/head", head)
        return dict(title="Update", isDraft=False, headRefOid=head, baseRefName="main",
                    reviewDecision="", mergeStateStatus="CLEAN", statusCheckRollup=[{"conclusion": "SUCCESS"}])

    def test_individually_green_pair_breaks_link_then_repair(self):
        link = self.pull(1, {"README.md": "[Guide](method.md#early)"})
        rename = self.pull(2, {"method.md": "# Later"})
        report = queue.assess(self.root, self.base, {1: link, 2: rename})
        self.assertEqual([r[0] for r in report], ["Review", "Review", "Coordinate", "Coverage"])
        self.assertIn("missing early heading", report[2][2])
        self.assertIn("Combined catalog runs: 1", report[-1][2])
        repaired = self.pull(2, {"method.md": "# Early\n# Later"})
        report = queue.assess(self.root, self.base, {1: link, 2: repaired})
        self.assertEqual([r[0] for r in report], ["Review", "Review", "Coverage"])

    def test_green_check_on_old_base(self):
        link = self.pull(1, {"README.md": "[Guide](method.md#early)"})
        self.git("switch", "-q", "main")
        later = self.commit({"method.md": "# Later"})
        [(group, _, reason)] = queue.assess(self.root, later, {1: link})
        self.assertEqual(group, "Check")
        self.assertIn("missing early heading", reason)

    def test_overlap_conflict_and_duplicate_are_different(self):
        source = (self.root / "method.md").read_text()
        first = self.pull(1, {"method.md": source.replace("Early", "Later")})
        for replacement, expected in [(source + "Nine", "combined catalog passed"),
                                      (source.replace("Early", "Now"), "CONFLICT"),
                                      (source.replace("Early", "Later"), "identical trees")]:
            second = self.pull(2, {"method.md": replacement})
            report = queue.assess(self.root, self.base, {1: first, 2: second})
            self.assertIn(expected, report[2][2])

    def test_skip_runner_change_and_inconsistent_refs(self):
        code = self.pull(1, {"tests/test_catalog.py": "raise AssertionError()"})
        with patch.object(queue, "catalog", side_effect=AssertionError):
            report = queue.assess(self.root, self.base, {
                1: code, 2: dict(code, isDraft=True), 3: dict(code, baseRefName="other")})
            self.assertEqual([r[0] for r in report], ["Check", "Skip", "Skip"])
            self.assertIn("Separate testing", report[0][2])
            self.git("update-ref", "refs/pull/1/head", self.base)
            self.assertIn("head changed", queue.assess(self.root, self.base, {1: code})[0][2])

    def test_review_and_check_boundaries(self):
        row = self.pull(1, {"README.md": "Updated"})
        for fields, expected in [
            (dict(reviewDecision="CHANGES_REQUESTED"), "Fix"),
            (dict(reviewDecision="REVIEW_REQUIRED"), "Review"),
            (dict(statusCheckRollup=[]), "Check"),
            (dict(statusCheckRollup=[{"conclusion": "NEUTRAL"}]), "Check"),
            (dict(statusCheckRollup=[{"state": "FAILURE"}]), "Fix"),
            (dict(statusCheckRollup=[{"status": "IN_PROGRESS"}]), "Wait"),
            (dict(mergeStateStatus="BLOCKED"), "Check"),
        ]:
            self.assertEqual(queue.github(dict(row, **fields))[0], expected)

    def test_pending_checks_never_hide_required_review(self):
        row = self.pull(1, {"code.py": "pass"})
        for checks, status in [([], "Check"), ([{"status": "IN_PROGRESS"}], "Wait"),
                               ([{"conclusion": "FAILURE"}], "Fix")]:
            item = dict(row, reviewDecision="REVIEW_REQUIRED", statusCheckRollup=checks)
            report = queue.assess(self.root, self.base, {1: item})
            self.assertEqual([r[0] for r in report], ["Required", status])

    def test_disjoint_git_only_pair_does_not_claim_catalog_coverage(self):
        link = self.pull(1, {"README.md": "[Guide](method.md#early)"})
        rename = self.pull(2, {"method.md": "# Later", "example.txt": "sample"})
        report = queue.assess(self.root, self.base, {1: link, 2: rename})
        self.assertIn(("Check", "#1 + #2", "Git only, combined catalog untested"), report)
        self.assertIn("Combined catalog runs: 0", report[-1][2])

    def test_complete_command_rechecks_snapshot_and_leaves_checkout_alone(self):
        from contextlib import redirect_stdout
        from io import StringIO
        rows = {1: self.pull(1, {"README.md": "Updated"})}
        before = self.git("show-ref")
        output = StringIO()
        with patch.object(queue, "REMOTE", str(self.root)), redirect_stdout(output):
            with patch.object(queue, "pulls", return_value=rows):
                queue.main()
            self.assertIn("Review  #1", output.getvalue())
            self.assertIn("Local catalog passed", output.getvalue())
            with patch.object(queue, "pulls", side_effect=[rows, {}]):
                with self.assertRaisesRegex(RuntimeError, "Queue changed"):
                    queue.main()
            with patch.object(queue, "pulls", return_value={}):
                queue.main()
                self.assertIn("no open pull requests", output.getvalue())
        self.assertEqual(self.git("show-ref"), before)
        self.assertEqual(self.git("status", "--porcelain"), "")

    def test_stacked_changes_and_pair_budget(self):
        first = self.pull(1, {"README.md": "Updated"})
        second = self.pull(2, {"README.md": "Updated", "other.md": "More"})
        rows = {1: first, 2: second}
        report = queue.assess(self.root, self.base, rows)
        self.assertIn("#1 has no additional effect", report[2][2])
        with patch.object(queue, "MAX_PAIRS", 0):
            self.assertEqual(queue.assess(self.root, self.base, rows)[-1][1], "Pair checks skipped")
