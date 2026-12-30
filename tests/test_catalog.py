"""Offline checks shared by the source checkout and the portable package."""
from ast import literal_eval
from datetime import datetime, timezone
from functools import cache
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys
import tempfile
from textwrap import dedent
import unittest

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "skills/agent-company"
GUIDES = PACKAGE / "references"
VERIFY = ROOT / ".agents/skills/verify/SKILL.md"
NAMES = {"capture", "create", "discover", "express", "task-writer", "teach-me", "terminology", "think", "wrap-up"}
LAB = {"expand-my-horizons"}
PROMPT_ONLY = {"clarify", "step-back", "start-project", "take-over", "handoff", "unslop"}


def outside_fences(page):
    """A closing fence must use the same character and be at least as long."""
    fence = None
    for line in page.splitlines():
        match = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            if match and match[1].startswith(fence) and not match[2].strip(" \t"):
                fence = None
        elif match and (match[1][0] == "~" or "`" not in match[2]):
            fence = match[1]
        else:
            yield line


def heading_sections(page, level=None):
    """Resolve simple headings in document order, skipping the catalog's fenced examples."""
    page = "\n".join(outside_fences(page))
    used = set()
    current, start = None, 0
    for match in re.finditer(r"^(#{1,6}) (.+)$", page, re.M):
        stem = re.sub(r"[^\w -]", "", match[2].strip().lower()).replace(" ", "-")
        anchor = stem
        suffix = 0
        # GitHub numbers collisions across all heading levels, including subheadings.
        while anchor in used:
            suffix += 1
            anchor = f"{stem}-{suffix}"
        used.add(anchor)
        if level is None or len(match[1]) == level:
            if current is not None:
                yield current, page[start:match.start()]
            current, start = anchor, match.end()
    if current is not None:
        yield current, page[start:]


def text_blocks(page):
    blocks = re.findall(r"^```text\n(.*?)\n```$", page, re.M | re.S)
    return [" ".join(block.split()) for block in blocks]


class Catalog(unittest.TestCase):
    def check_prompt(self, name, page):
        blocks = text_blocks(page)
        if name in LAB:
            self.assertTrue(any(b.startswith(f"${name} ") for b in blocks),
                            f"Missing copyable example for {name}")
        prompts = [b for b in blocks if not b.startswith("$")]
        self.assertEqual(len(prompts), 1, f"Expected one standalone prompt for {name}")
        self.assertTrue(prompts[0], name)
        return prompts[0]

    def test_one_entry_point(self):
        self.assertEqual(list((ROOT / "skills").rglob("SKILL.md")), [PACKAGE / "SKILL.md"])
        entry = (PACKAGE / "SKILL.md").read_text(encoding="utf8")
        self.assertEqual(set(re.findall(r"\(references/([a-z-]+)/guide\.md\)", entry)), NAMES)
        for name in NAMES:
            self.assertTrue((GUIDES / name / "guide.md").read_text(encoding="utf8").strip())

    def test_catalog(self):
        self.assertEqual({p.parent.name for p in GUIDES.glob("*/guide.md")}, NAMES)
        readme = (ROOT / "README.md").read_text(encoding="utf8")
        catalog = (ROOT / "PROMPTS.md").read_text(encoding="utf8")
        menu, *sections = re.split(r"^### ", catalog, flags=re.M)
        names, prompts = [], []
        for section in sections:
            heading = section.splitlines()[0]
            entry = re.fullmatch(r"`([a-z-]+)`", heading)
            self.assertIsNotNone(entry, heading)
            name = entry.group(1)
            names.append(name)
            self.assertIn(f"](#{name})", menu)
            link = f"(PROMPTS.md#{name})"
            if name in PROMPT_ONLY:
                self.assertIn(f"[{name}]{link}", readme)
                self.assertIn("Prompt only", section, name)
            else:
                skill = f"(skills/agent-company/references/{name}/guide.md)"
                self.assertIn(skill, section)
                self.assertTrue(any(skill in row and link in row for row in readme.splitlines()),
                                f"README must pair {name} with its own prompt")
            prompts.append(self.check_prompt(name, section))
            for label in ("Example", "Check"):
                self.assertRegex(section, rf"(?m)^\*\*{label}\*\* .+")
        self.assertCountEqual(names, NAMES | PROMPT_ONLY)
        self.assertEqual(len(set(prompts)), len(names))

    def test_experimental_lab(self):
        self.assertEqual({p.parent.name for p in (ROOT / "lab").glob("*/SKILL.md")}, LAB)
        self.assertTrue(LAB.isdisjoint(NAMES | PROMPT_ONLY))
        defaults = (ROOT / "native/AGENTS.md").read_text(encoding="utf8")
        prompts = {}
        for name in LAB:
            page = f"lab/{name}/README.md"
            entry = f"lab/{name}/SKILL.md"
            for source in ("README.md", "PROMPTS.md"):
                links = (ROOT / source).read_text(encoding="utf8")
                self.assertIn(f"({page}#try-it)", links)
                self.assertIn(f"({entry})", links)
            text = (ROOT / page).read_text(encoding="utf8")
            prompt = self.check_prompt(name, text)
            self.assertIn("Experimental", text)
            self.assertNotIn(prompt, " ".join(defaults.split()))
            prompts[name] = prompt
        self.assertEqual(len(set(prompts.values())), len(LAB))
        self.assertTrue(set(prompts.values()).isdisjoint(
            text_blocks((ROOT / "PROMPTS.md").read_text(encoding="utf8"))))

    def metadata_field(self, header, key):
        """Check one simple catalog field. Use the skill loader for full YAML parsing."""
        values = re.findall(rf"^{key}:(.*(?:\n[ \t].*)*)", header, re.M)
        self.assertEqual(len(values), 1, f"Expected one {key}")
        value = values[0].strip()
        if value.startswith((">", "|")):
            return dedent(value.partition("\n")[2]).strip()
        if value.startswith(('"', "'")):
            end = value.rfind(value[0])
            self.assertGreater(end, 0, f"Unclosed quote in {key}")
            return value[1:end].strip()
        value = re.sub(r"(?:^|\s+)#.*", "", value).strip()
        self.assertNotIn(": ", value, f"Quote {key} containing a colon and space")
        return "" if value.lower() in {"null", "~"} else value

    def test_skills(self):
        self.assertIn("Apache License", (ROOT / "LICENSE").read_text(encoding="utf8"))
        for path in [VERIFY, PACKAGE / "SKILL.md", *(ROOT / "lab").glob("*/SKILL.md")]:
            with self.subTest(skill=path.parent.name):
                body = path.read_text(encoding="utf8")
                self.assertTrue(body.startswith("---\n"))
                meta, instructions = body.removeprefix("---\n").split("\n---\n", 1)
                self.assertEqual(self.metadata_field(meta, "name"), path.parent.name)
                self.assertEqual(self.metadata_field(meta, "license"), "Apache-2.0")
                description = self.metadata_field(meta, "description")
                self.assertTrue(description)
                self.assertLessEqual(len(description), 1024)
                self.assertTrue(instructions.strip())

    def test_repeated_headings(self):
        page = ("## Check an edit\nFirst version.\n"
                "```markdown\n## Check an edit\n```\n"
                "## Check an edit\nSecond version.\n"
                "### Check an edit?\nAside.\n"
                "## Check an edit\nThird version.\n")
        exercises = dict(heading_sections(page, level=2))
        self.assertEqual(list(exercises), ["check-an-edit", "check-an-edit-1", "check-an-edit-3"])
        self.assertIn("First version.", exercises["check-an-edit"])
        self.assertNotIn("Second version.", exercises["check-an-edit"])
        self.assertIn("Second version.", exercises["check-an-edit-1"])
        self.assertIn("Third version.", exercises["check-an-edit-3"])

    def test_fenced_examples_do_not_count_as_exercises(self):
        for opening, closing in [("~~~md", "~~~~"), ("  ````markdown", "   ````")]:
            with self.subTest(opening=opening):
                page = (f"## Edit\n{opening}\n```\n~~~wrong\n## Edit\n[demo](example.md)\n"
                        f"{closing}\n## Edit\nActual exercise.\n")
                sections = dict(heading_sections(page, level=2))
                self.assertEqual(list(sections), ["edit", "edit-1"])
                self.assertNotIn("example.md", sections["edit"])
                self.assertIn("Actual exercise.", sections["edit-1"])

    def test_verify_covers_guides(self):
        guide = (ROOT / "benchmarks/EVALUATION.md").read_text(encoding="utf8")
        exercises = dict(heading_sections(guide, level=2))

        # The task handoff mentions express as background. Look for both forms of the guidance.
        links = re.findall(r"\[([^\]]+)\]\([^)]+/EVALUATION\.md#([^)]+)\)", VERIFY.read_text(encoding="utf8"))
        for name in NAMES:
            with self.subTest(skill=name):
                targets = [anchor for label, anchor in links if label == name]
                self.assertTrue(targets, "Missing verification case")
                for anchor in targets:
                    references = re.findall(r"\]\(([^)]+)\)", exercises.get(anchor, ""))
                    files = [ref.partition("#")[0] for ref in references]
                    self.assertIn(f"../skills/agent-company/references/{name}/guide.md", files, anchor)
                    self.assertIn(f"../PROMPTS.md#{name}", references, anchor)

    def test_map_references(self):
        page = (ROOT / "docs/maps.html").read_text(encoding="utf8")
        # Read the inline data without executing JavaScript. Interpolated times
        # appear only in example text, never in the references checked here.
        def data_for(name):
            data = page.split(f"const {name}=", 1)[1].split("\nconst ", 1)[0]
            return literal_eval(re.sub(r"`[^`]*`", '""', data))

        skills = page.split("const skills={", 1)[1].split("\n}", 1)[0]
        keys = set(re.findall(r"^\s*'?([a-z-]+)'?:\s*\{", skills, re.M))
        self.assertEqual(keys, NAMES | LAB)
        entries = keys | PROMPT_ONLY
        for group in data_for("stages").values():
            for name, _, _, tools, *_ in group:
                self.assertFalse(set(tools.split()) - entries, (name, tools))

        entries |= {"每日手册", "每周手册", "每月手册", "判断练习"}
        self.assertIn('href="practice.html"', page)
        actions = set()
        for _, area in data_for("tree"):
            for action, level, tools, *_ in area:
                self.assertNotIn(action, actions)
                actions.add(action)
                self.assertEqual(bool(level), bool(tools), action)
                self.assertFalse(set(tools) - entries, (action, tools))

        routes = data_for("routes")
        titles = {title for title, *_ in routes}
        for title, *cells in routes:
            self.assertEqual(len(cells), 4, title)
            for cell in cells:
                self.assertIn(cell[5], actions, title)
                if len(cell) > 6:
                    self.assertIn(cell[6], titles, title)

    def test_practice_answers(self):
        # Solutions from the learner-visible questions, checked separately with
        # each condition. Reordering the choices should preserve these decisions.
        answers = {
            "cost-1": ("选松果", "选麦田", 280),
            "cost-2": ("北街店", "桥西店", 240),
            "cost-3": ("青禾", "青禾", 90),
            "cost-4": ("花费相同", "办十次卡", 120),
            "cost-5": ("纸船", "纸船", 1),
            "cost-6": ("团体票", "普通票", 20),
            "scope-1": ("可以交印", "还须取得许可", "手册内页"),
            "scope-2": ("可以直接下单", "可以直接下单", 40),
            "scope-3": ("需要改写", "可以原样发", "编辑部是否有义务刊登"),
            "scope-4": ("还需书面批准", "可以开工", "量产 B 版"),
            "scope-5": ("还需批准", "还需批准", "舞台监督批准布景移位"),
            "scope-6": ("够用", "需要新授权", "为甲项目读取资料"),
            "time-1": ("能提前", "不能提前", 60),
            "time-2": ("不能提前", "不能提前", 100),
            "time-3": ("能提前", "能提前", 30),
            "time-4": ("不能提前", "能提前", 30),
            "time-5": ("不能提前", "不能提前", 35),
            "time-6": ("不能提前", "能提前", 5),
            "rate-1": ("晴空版", "春日版", 15),
            "rate-2": ("上升", "持平", 15),
            "rate-3": ("小叶", "小林", 75),
            "rate-4": ("二线", "二线", 90),
            "rate-5": ("周日", "周日", 60),
            "rate-6": ("东线", "西线", 15),
            "bound-1": ("一定在预算内", "还不能确定", 200),
            "bound-2": ("还不能确定", "一定不成团", 11),
            "bound-3": ("还不能确定", "还不能确定", 35),
            "bound-4": ("一定够", "一定够", 2),
            "bound-5": ("还不能确定", "一定胜出", 18),
            "bound-6": ("一定不行", "还不能确定", 5),
        }
        html = (ROOT / "docs/practice.html").read_text(encoding="utf8")
        cards = json.loads(html.split('<script id="deck" type="application/json">')[1].split("</script>")[0])
        self.assertCountEqual([c["id"] for c in cards], list(answers))
        self.assertEqual(len({c["title"] for c in cards}), len(cards))
        for c in cards:
            with self.subTest(card=c["id"]):
                self.assertEqual(len(c["choices"]), len(set(c["choices"])))
                self.assertEqual(len(c["conditions"]), 2)
                self.assertNotEqual(*c["conditions"])
                self.assertEqual(len(c["why"]), 2)
                self.assertTrue(all(type(i) is int and 0 <= i < len(c["choices"]) for i in c["key"]))
                first, second, fact = answers[c["id"]]
                self.assertEqual(tuple(c["choices"][i] for i in c["key"]), (first, second))
                check = c["check"]
                if "unit" in check:
                    self.assertEqual(check["key"], fact)
                else:
                    self.assertIn(check["key"], range(len(check["choices"])))
                    self.assertEqual(check["choices"][check["key"]], fact)
        for area in {name.split("-")[0] for name in answers}:
            changes = {a != b for name, (a, b, _) in answers.items() if name.startswith(area + "-")}
            self.assertEqual(changes, {True, False}, area)

    def test_personal_comparison_answers(self):
        # Two unfamiliar decisions and both conditions of the worked example.
        # Each pair of adjacent topics splits between predicting and reading.
        expected = [
            ["能，四个编号都出现过", "不能，没有南钥匙的记录", "还没到齐", "已到齐"],
            ["先调整，红封面少了 5 本", "合格，场租两笔合计 300，材料 700", "需要调整", "需要调整"],
            ["另买，接下来少付 10 元", "继续修，从现在起可少付 15 元", "换店", "换店"],
            ["老市场，净赚比新市集多 40 元", "乙货，比甲货多赚 30 元", "保留原单", "换成新单"],
            ["查上个月全部发件编号及最终状态", "直接数底表中的撤回行", "需要另一份记录", "可以算出"],
            ["使用者更常按时付款，可能本来就更自律", "人均量升了 15%，软件单独贡献还不清楚", "还不能认定", "还不能认定"],
            ["5 工时，两人的投入相加", "6 台时，逐台相加", "超过", "没超过"],
            ["13 件，卖出 7 件还净多 6 件", "4 单，关闭 9 单只净少 5 单", "超过", "超过"],
        ]
        page = (ROOT / "docs/practice.html").read_text(encoding="utf8")
        data = page.split('<script id="comparison-items" type="application/json">')[1].split("</script>")[0]
        topics = json.loads(data)
        self.assertEqual(len(topics), len(expected))
        questions = set()
        for topic, answers in zip(topics, expected):
            with self.subTest(topic=topic["name"]):
                self.assertEqual(len(topic["forms"]), 2)
                first = []
                for q in topic["forms"]:
                    questions.add(q["question"])
                    self.assertEqual(len(q["choices"]), 3)
                    self.assertEqual(len(set(q["choices"])), 3)
                    self.assertIn(q["key"], range(3))
                    first.append(q["choices"][q["key"]])
                lesson = topic["lesson"]
                self.assertEqual(len(lesson["choices"]), 2)
                self.assertEqual(len(set(lesson["conditions"])), 2)
                self.assertEqual(len(lesson["why"]), 2)
                self.assertTrue(all(i in (0, 1) for i in lesson["key"]))
                self.assertEqual(first + [lesson["choices"][i] for i in lesson["key"]], answers)
        self.assertEqual(len(questions), 16)

    def test_local_references(self):
        @cache
        def entries(folder):
            return set(os.listdir(folder))

        @cache
        def anchors(page):
            return {key for key, _ in heading_sections(page)}

        guides = [ROOT / name for name in (
            "AGENTS.md", "README.md", "CONTRIBUTING.md", "benchmarks/EVALUATION.md")]
        for path in [VERIFY, ROOT / "native/AGENTS.md", *guides, ROOT / "benchmarks/PRACTICE.md",
                     ROOT / "SECURITY.md", ROOT / "docs/PRODUCT.md", ROOT / "docs/DESIGN.md",
                     ROOT / "docs/CAPABILITIES.md", ROOT / "PROMPTS.md", *(ROOT / "handbook").rglob("*.md"),
                     *PACKAGE.rglob("*.md"), *(ROOT / "lab").rglob("*.md")]:
            text = path.read_text(encoding="utf8")
            if path in guides and (ROOT / "dev.py").is_file() and not (ROOT / "discovery").exists():
                text = text.partition("\n## Source checkout\n")[0]
            for invocation in re.findall(r"(?:^|`)\$([a-z][a-z0-9-]*)", text, re.M):
                self.assertIn(invocation, {"agent-company"} | LAB, path)
            # A skill can be copied without the rest of the catalog.
            boundary = ROOT
            for catalog in (ROOT / "skills", ROOT / "lab"):
                if path.is_relative_to(catalog):
                    boundary = catalog / path.relative_to(catalog).parts[0]
                    break
            for link in re.findall(r"\]\(([^)]+)\)", text):
                target, _, fragment = link.partition("#")
                if target.startswith("https://"):
                    continue
                dest = (path.parent / target).resolve() if target else path
                reason = f"{path.relative_to(ROOT)}: {link}"
                self.assertTrue(dest.is_relative_to(boundary) and dest.exists(), reason)
                # Windows can find a wrongly capitalized path that will fail on Linux.
                folder = path.parent
                for part in target.split("/"):
                    if part not in ("", ".", ".."):
                        self.assertTrue(part in entries(folder), reason)
                    folder /= part
                if fragment:
                    page = text if dest == path else dest.read_text(encoding="utf8")
                    self.assertIn(fragment, anchors(page), reason)

    def test_task_record_boundary(self):
        writer = GUIDES / "task-writer"
        for path in (writer / "assets/task-brief.md", writer / "references/feature-example.md"):
            with self.subTest(path=path.name):
                headings = re.findall(r"^## (.+)$", path.read_text(encoding="utf8"), re.M)
                self.assertEqual(headings[-2:], ["Verification", "Results"])
                self.assertEqual(headings.count("Results"), 1)

    def test_saved_lesson_and_feedback_are_separable(self):
        capture = GUIDES / "capture"
        guide = (capture / "README.md").read_text(encoding="utf8")
        example = guide.split("## Saved note\n", 1)[1].split("```markdown\n", 1)[1].split("\n```", 1)[0]
        _, header, body = example.split("---\n", 2)
        note_id = self.metadata_field(header, "id")
        self.assertIn(f"`{note_id}.md`", guide)
        for key in ("title", "created", "source"):
            self.assertTrue(self.metadata_field(header, key))
        judgment, marker, log = body.partition("## Reuse Evidence")
        self.assertTrue(marker and not log.strip())
        for section in ("Summary", "Recognition", "Evidence", "Reasoning", "Application", "Boundaries"):
            self.assertRegex(judgment, rf"(?m)^## {section}\n\s*[^#\s]")
        append = runpy.run_path(str(capture / "scripts/append.py"))["append"]
        with tempfile.TemporaryDirectory() as folder:
            note = Path(folder).resolve() / f"{note_id}.md"
            note.write_bytes(example.encode())
            append(note, "abcdef123456", "Improved", "Matching school days corrected a false decline.")
            original, feedback = note.read_text(encoding="utf8").split(marker)
            self.assertEqual(original, example.removesuffix(marker))
            self.assertIn("Matching school days corrected a false decline.", feedback)

    def test_capture_commands_start_in_installed_skill(self):
        guide = (GUIDES / "capture/README.md").read_text(encoding="utf8")
        commands = re.findall(r"^python3 (?:-\w+ )+(\S+\.py) ", guide, re.M)
        self.assertEqual({Path(cmd).name for cmd in commands}, {"index.py", "append.py"})
        for cmd in commands:
            self.assertTrue((PACKAGE / cmd).is_file(), cmd)

    def test_temporary_lesson_index(self):
        entries = runpy.run_path(str(GUIDES / "capture/scripts/index.py"))["entries"]
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            (root / "period.md").write_text(
                "---\nsource: hidden\n---\n## Summary\nMatch hours.\n"
                "## Recognition\nPartial\nday.\n## Evidence\nhidden\n"
                "## Reuse Evidence\nhidden\n", encoding="utf8")
            (root / "older.md").write_text("# \u65e7\n- Reuse hidden\n", encoding="utf8")
            before = {p: p.read_bytes() for p in root.iterdir()}
            self.assertEqual(list(entries(root)), ["older | # \u65e7", "period | Partial day. | Match hours."])
            self.assertEqual(list(entries(root, ["closed", "HOURS"])), ["period | Partial day. | Match hours."])
            self.assertEqual(list(entries(root, ["hidden"])), [])
            self.assertEqual(before, {p: p.read_bytes() for p in root.iterdir()})
            with self.assertRaises(FileNotFoundError):
                list(entries(root / "missing"))

    def test_preview_continues_after_non_utf8_notes(self):
        script = GUIDES / "capture/scripts/index.py"
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            (root / "archive.md").write_bytes("# Old register".encode("utf-16"))
            (root / "draft.md").write_bytes(b"## Summary\nPartial day.\xff")
            (root / "orders.md").write_text(
                "## Recognition\nPartial day.\n## Summary\nMatch hours.\n", encoding="utf8")
            before = {p: p.read_bytes() for p in root.iterdir()}
            result = subprocess.run(
                [sys.executable, "-IB", script, root, "partial"],
                capture_output=True, encoding="utf8")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout, "orders | Partial day. | Match hours.\n")
            self.assertIn("UTF-8", result.stderr)
            self.assertEqual(len(result.stderr.splitlines()), 1)
            self.assertEqual(before, {p: p.read_bytes() for p in root.iterdir()})

    def run_index(self, root, *args):
        result = subprocess.run([sys.executable, "-IB", GUIDES / "capture/scripts/index.py", root, *args],
                                text=True, encoding="utf-8", capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.splitlines()

    def test_match_outside_the_display_window(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            (root / "seams.md").write_text(
                "---\nsource: private\n---\n## Recognition\n" + "Straße " * 90 +
                "Shared\nedges move. " + "more " * 45 + "\n## Summary\n" +
                "a" * 155 + "共同の境界線を確認。\n## Evidence\nprivate\n"
                "## Reuse Evidence\n## Summary\nprivate\n", encoding="utf8")
            (root / "other.md").write_text(
                "# Earlier title\nprivate\n- Reuse private\n", encoding="utf8")
            before = {p: p.read_bytes() for p in root.iterdir()}
            self.assertEqual(self.run_index(root, "private"), [])
            self.assertEqual(self.run_index(root, "shared.*edges"), [])
            default = self.run_index(root)
            self.assertEqual(self.run_index(root, "SEAMS"), default[1:])
            self.assertNotIn("Shared edges", default[1])
            for phrase, visible in [("SHARED EDGES", "Shared edges"), ("共同の境界線", "共同の境界線")]:
                with self.subTest(phrase=phrase):
                    lines = self.run_index(root, phrase)
                    self.assertEqual(len(lines), 1)
                    name, recognition, summary = lines[0].split(" | ")
                    self.assertEqual(name, "seams")
                    self.assertIn(visible, lines[0])
                    self.assertLessEqual(max(len(recognition), len(summary)), 160)
                    self.assertNotIn("private", lines[0])
            self.assertEqual(before, {p: p.read_bytes() for p in root.iterdir()})

    def test_reach_later_matches(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            expected = [f"note-{i:02} | Open period" for i in range(25)]
            for line in reversed(expected):
                (root / (line.split(" | ")[0] + ".md")).write_text("## Recognition\nOpen period", encoding="utf8")
            (root / "middle.md").write_text("# Closed\n- Reuse open period", encoding="utf8")
            for page in (1, 2, 3):
                args = ["--page", str(page)] if page > 1 else []
                lines = self.run_index(root, "open", *args)
                if page < 3:
                    self.assertIn(f"--page {page + 1}", lines.pop())
                self.assertEqual(lines, expected[12 * (page - 1):12 * page])
            self.assertEqual(self.run_index(root, "open", "--page", "4"), [])
            self.assertEqual(self.run_index(root, "note-0", "note-10", "note-11"), expected[:12])
            (root / "options.md").write_text("# Try --page=2", encoding="utf8")
            self.assertEqual(self.run_index(root, "--page", "1", "--", "--page=2"),
                             ["options | # Try --page=2"])
            for page in ("0", "-1"):
                result = subprocess.run([sys.executable, "-IB", GUIDES / "capture/scripts/index.py",
                                         root, "--page", page], capture_output=True, encoding="utf-8")
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("--page", result.stderr)
                self.assertEqual(result.stdout, "")

    def test_reuse_append(self):
        with tempfile.TemporaryDirectory(prefix="reuse notes ") as folder:
            root = Path(folder).resolve()
            count, timing = root / "count.md", root / "timing.md"
            saved = {}

            def record(note, key, outcome, detail, *, reject=False, retry=False):
                start = datetime.now(timezone.utc).date()
                result = subprocess.run(
                    [sys.executable, "-IB", "scripts/append.py", note, key, outcome, detail],
                    cwd=GUIDES / "capture", capture_output=True)
                end = datetime.now(timezone.utc).date()
                if reject:
                    self.assertNotEqual(result.returncode, 0)
                else:
                    self.assertEqual(result.returncode, 0, result.stderr)
                if not (reject or retry):
                    before, after = saved[note], note.read_bytes()
                    self.assertTrue(after.startswith(before))
                    suffix = after[len(before):].decode()
                    self.assertTrue(before.endswith(b"\n") or suffix.startswith(("\n", "\r\n")))
                    lines = [line for line in suffix.splitlines() if line.strip()]
                    self.assertEqual(len(lines), 1, lines)
                    self.assertTrue(lines[0].startswith("- Reuse "))
                    heading, status, evidence = (part.strip() for part in lines[0].split("|", 2))
                    when = datetime.fromisoformat(heading.removeprefix("- Reuse "))
                    day = when.astimezone(timezone.utc).date() if when.tzinfo else when.date()
                    self.assertIn(day, (start, end))
                    self.assertEqual(status, outcome)
                    marker = f"<!-- reuse:{key} -->"
                    self.assertTrue(evidence.endswith(marker), evidence)
                    self.assertEqual(evidence.removesuffix(marker).rstrip(), detail)
                    saved[note] = after
                self.assertEqual(set(root.iterdir()), set(saved))
                for path, contents in saved.items():
                    self.assertEqual(path.read_bytes(), contents)

            key = "a013ec209d47f9816bc4b7d2e53fdcc8"
            record(count, key, "Improved", "Missing", reject=True)
            saved[count] = ("Earlier lesson \u65e7\r\n"
                            "- Reuse 2026-01-01 | No change | Kept plan. <!-- reuse:111111111111 -->").encode()
            saved[timing] = b"Timing lesson\n\n## Reuse Evidence\n"
            for path, contents in saved.items():
                path.write_bytes(contents)
                os.utime(path, (946684800, 946684800))  # An old note can have new evidence.
            for outcome in ("Applied", "Rejected", "No change", "Pending", "improved"):
                record(count, key, outcome, "Unverified.", reject=True)
            record(count, key[:12] + "z", "Improved", "Invalid key.", reject=True)
            record(count, key, "Improved", "First\nSecond", reject=True)

            # One task can benefit from one lesson and suffer from another.
            benefit = "Comparing rows exposed a duplicate £5 charge.".ljust(500, ".")
            # The limit counts characters. The pound sign takes two UTF-8 bytes.
            record(count, key, "Improved", benefit + ".", reject=True)
            record(count, key, "Improved", benefit)
            record(count, key, "Improved", "Retry", retry=True)
            record(timing, key, "Harmful", "Extra check delayed delivery.")

            # The same finding can recur on a different task. A retry still refers to the first.
            record(count, key[:12], "Improved", benefit)
            record(count, key, "Improved", "Delayed retry", retry=True)
            record(count, key, "Harmful", "Conflicting retry", retry=True)
            record(timing, key[:12], "Improved", "Earlier review caught a late order.")

    def test_execution_rules(self):
        rules = (ROOT / "native/AGENTS.md").read_text(encoding="utf8")
        for phrase in ("decisive evidence", "remains unverified", "independent review",
                       "Read-only forbids", "When authorized,"):
            self.assertIn(phrase, rules)
