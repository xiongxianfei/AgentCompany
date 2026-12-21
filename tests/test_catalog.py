"""Offline checks shared by the source checkout and the portable package."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
NAMES = {"terminology", "think", "task-writer", "teach-me", "wrap-up", "express"}
LAB = {"capture", "expand-my-horizons"}
PROMPT_ONLY = {"clarify", "step-back", "handoff", "unslop"}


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
            prompt, = re.findall(r"^> (.+)$", text, re.M)
            self.assertIn("Experimental", text)
            self.assertTrue(prompt.strip())
            self.assertNotIn(prompt, defaults)
            prompts[name] = prompt
        self.assertEqual(len(set(prompts.values())), len(LAB))
        self.assertTrue(set(prompts.values()).isdisjoint(
            re.findall(r"^> (.+)$", (ROOT / "PROMPTS.md").read_text(encoding="utf8"), re.M)))

    def test_skills(self):
        self.assertIn("Apache License", (ROOT / "LICENSE").read_text(encoding="utf8"))
        for path in [*SKILLS.glob("*/SKILL.md"), *(ROOT / "lab").glob("*/SKILL.md")]:
            name = path.parent.name
            body = path.read_text(encoding="utf8")
            meta, instructions = body.removeprefix("---\n").split("\n---\n", 1)
            self.assertTrue(body.startswith("---\n"))
            self.assertIn(f"name: {name}", meta.splitlines())
            self.assertIn("license: Apache-2.0", meta.splitlines())
            self.assertRegex(meta, r"(?m)^description: (?:>\n +)?[A-Za-z]")
            self.assertTrue(instructions.strip())

    def test_local_references(self):
        guides = [ROOT / "README.md", ROOT / "CONTRIBUTING.md", ROOT / "benchmarks/EVALUATION.md"]
        for path in [*guides, ROOT / "PROMPTS.md", *SKILLS.rglob("*.md"),
                     *(ROOT / "lab").rglob("*.md")]:
            text = path.read_text(encoding="utf8")
            if path in guides and (ROOT / "dev.py").is_file() and not (ROOT / "discovery").exists():
                text = text.partition("\n## Source checkout\n")[0]
            for invocation in re.findall(r"(?:^|`)\$([a-z][a-z0-9-]*)", text, re.M):
                self.assertIn(invocation, NAMES | LAB, path)
            for link in re.findall(r"\]\(([^)]+)\)", text):
                target, _, fragment = link.partition("#")
                if not target.startswith("https://"):
                    dest = (path.parent / target).resolve() if target else path
                    # A skill can be copied without the rest of the catalog.
                    boundary = ROOT
                    if path.is_relative_to(SKILLS):
                        boundary = SKILLS / path.relative_to(SKILLS).parts[0]
                    elif path.name == "SKILL.md":
                        boundary = path.parent
                    self.assertTrue(dest.is_relative_to(boundary) and dest.exists(), link)
                    if fragment:
                        page = text if dest == path else dest.read_text(encoding="utf8")
                        headings = re.findall(r"^#+ (.+)$", page, re.M)
                        anchors = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                                   for h in headings}
                        self.assertIn(fragment, anchors, f"{path.name}: {link}")

    def test_task_record_boundary(self):
        writer = SKILLS / "task-writer"
        for path in (writer / "assets/task-brief.md", writer / "references/feature-example.md"):
            with self.subTest(path=path.name):
                headings = re.findall(r"^## (.+)$", path.read_text(encoding="utf8"), re.M)
                self.assertEqual(headings[-2:], ["Verification", "Results"])
                self.assertEqual(headings.count("Results"), 1)

    def test_execution_rules(self):
        rules = (ROOT / "native/AGENTS.md").read_text(encoding="utf8")
        for phrase in ("decisive evidence", "remains unverified", "independent review",
                       "Read-only forbids", "When authorized,"):
            self.assertIn(phrase, rules)
