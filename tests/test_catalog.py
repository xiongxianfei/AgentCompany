"""Offline checks shared by the source checkout and the portable package."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAMES = {"challenge-me", "terminology", "think-with-me", "task-writer",
         "teach-me", "wrap-up", "editor"}
PROMPT_ONLY = {"step-back", "handoff", "unslop"}


class Catalog(unittest.TestCase):
    def test_catalog(self):
        self.assertEqual({p.parent.name for p in SKILLS.glob("*/SKILL.md")}, NAMES)
        catalog = (ROOT / "PROMPTS.md").read_text(encoding="utf8")
        sections = re.split(r"^### ", catalog, flags=re.M)[1:]
        names, prompts = [], []
        for section in sections:
            heading = section.splitlines()[0]
            entry = re.search(r"`([a-z-]+)`", heading)
            self.assertIsNotNone(entry, heading)
            name = entry.group(1)
            names.append(name)
            if name in PROMPT_ONLY:
                self.assertTrue(heading.endswith(f"`{name}` (prompt only)"), heading)
            else:
                self.assertTrue(heading.endswith(f"[`{name}`](skills/{name}/SKILL.md)"), heading)
            prompt, = re.findall(r"^> (.+)$", section, re.M)
            self.assertTrue(prompt.strip())
            prompts.append(prompt)
            for label in ("Example", "Check"):
                self.assertRegex(section, rf"(?m)^\*\*{label}\*\* .+")
        self.assertCountEqual(names, NAMES | PROMPT_ONLY)
        self.assertEqual(len(set(prompts)), len(names))

    def test_experimental_lab(self):
        page = "lab/search-and-innovation/README.md"
        entry = "lab/search-and-innovation/SKILL.md"
        for source in ("README.md", "PROMPTS.md"):
            links = (ROOT / source).read_text(encoding="utf8")
            self.assertIn(f"({page}", links)
            self.assertIn(f"({entry})", links)
        text = (ROOT / page).read_text(encoding="utf8")
        prompt, = re.findall(r"^> (.+)$", text, re.M)
        self.assertIn("Experimental", text)
        self.assertNotIn(prompt, (ROOT / "native/AGENTS.md").read_text(encoding="utf8"))
        self.assertTrue((ROOT / entry).is_file())
        self.assertTrue(NAMES.isdisjoint(p.parent.name for p in (ROOT / "lab").glob("*/SKILL.md")))
        self.assertIn("(search-and-innovation/README.md)",
                      (ROOT / "lab/search-and-innovation.md").read_text(encoding="utf8"))
        if (ROOT / "dev.py").exists():
            baseline = ROOT / "benchmarks/studies/102/candidate.md"
            self.assertEqual(prompt, baseline.read_text(encoding="utf8").strip())

    def test_skills(self):
        for path in [*SKILLS.glob("*/SKILL.md"), *(ROOT / "lab").glob("*/SKILL.md")]:
            name = path.parent.name
            body = path.read_text(encoding="utf8")
            meta, instructions = body.removeprefix("---\n").split("\n---\n", 1)
            self.assertTrue(body.startswith("---\n"))
            self.assertIn(f"name: {name}", meta.splitlines())
            self.assertRegex(meta, r"(?m)^description: (?:>\n +)?[A-Za-z]")
            self.assertTrue(instructions.strip())

    def test_local_references(self):
        for path in [ROOT / "README.md", ROOT / "PROMPTS.md", *SKILLS.rglob("*.md"),
                     *(ROOT / "lab").rglob("*.md")]:
            text = path.read_text(encoding="utf8")
            if path == ROOT / "README.md" and not (ROOT / "discovery").exists():
                text = text.partition("\n## Source checkout\n")[0]
            for link in re.findall(r"\]\(([^)]+)\)", text):
                target = link.split("#")[0]
                if target and not target.startswith("https://"):
                    dest = (path.parent / target).resolve()
                    self.assertTrue(dest.is_relative_to(ROOT) and dest.exists(), link)

    def test_portable_notices(self):
        if (ROOT / "dev.py").exists():
            self.skipTest("Standalone notices are emitted by the portable export")
        notice = (SKILLS / "LICENSE").read_bytes()
        self.assertIn(b"Permission is hereby granted", notice)
        reused = NAMES - {"think-with-me", "terminology"}
        self.assertEqual({p.parent.name for p in SKILLS.glob("*/LICENSE")}, reused)
        for name in reused:
            self.assertEqual((SKILLS / name / "LICENSE").read_bytes(), notice)

    def test_execution_rules(self):
        rules = (ROOT / "native/AGENTS.md").read_text(encoding="utf8")
        for phrase in ("decisive evidence", "remains unverified", "independent review",
                       "Read-only forbids", "When authorized,"):
            self.assertIn(phrase, rules)
