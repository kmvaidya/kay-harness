# /// script
# requires-python = ">=3.13"
# dependencies = ["PyYAML>=6"]
# ///
"""Check the local distribution without installing it or reading a sibling repo."""

import json
import re
import unittest
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins" / "kay-harness"
SKILLS = PLUGIN / "skills"
SETUP = SKILLS / "setup-kay-harness"
REFERENCES = SETUP / "references"
BEHAVIOURS = ROOT / "behaviours"


def read(path):
    return path.read_text(encoding="utf-8")


class PluginTests(unittest.TestCase):
    def test_marketplace_and_both_manifests_agree(self):
        marketplace = json.loads(read(ROOT / ".claude-plugin/marketplace.json"))
        entry, = [p for p in marketplace["plugins"] if p["name"] == PLUGIN.name]
        self.assertEqual((ROOT / entry["source"]).resolve(), PLUGIN)
        claude = json.loads(read(PLUGIN / ".claude-plugin/plugin.json"))
        portable = json.loads(read(PLUGIN / "plugin.json"))
        self.assertEqual(portable["name"], PLUGIN.name)
        for key in ("name", "version", "author", "description"):
            self.assertEqual(portable[key], claude[key])
        self.assertEqual(
            portable["$schema"], "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
        )
        settings = portable["extensions"]["com.openai"]
        self.assertLessEqual(len(settings["interface"]["shortDescription"]), 30)
        entrypoint = PLUGIN / settings["onboardingSkill"]
        self.assertEqual(entrypoint, SETUP / "SKILL.md")
        self.assertTrue(entrypoint.is_file())
        policy = yaml.safe_load(read(SETUP / "agents/openai.yaml"))["policy"]
        self.assertIs(policy["allow_implicit_invocation"], False)

    def test_skills_are_discoverable(self):
        names = set()
        for path in SKILLS.glob("*/SKILL.md"):
            with self.subTest(skill=path.parent.name):
                start, header, body = read(path).split("---\n", 2)
                self.assertEqual(start, "")
                meta = yaml.safe_load(header)
                self.assertEqual(meta["name"], path.parent.name)
                self.assertRegex(meta["name"], r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
                self.assertNotIn(meta["name"], names)
                names.add(meta["name"])
                self.assertTrue(meta["description"].strip())
                self.assertTrue(body.strip())
        self.assertIn("setup-kay-harness", names)
        self.assertEqual(names, {path.name for path in SKILLS.iterdir() if path.is_dir()})

    def test_setup_carries_the_approved_set(self):
        approved = {path.name for path in BEHAVIOURS.glob("B*.md")}
        self.assertCountEqual(
            [name.split("-")[0] for name in approved],
            [f"B{i:02}" for i in range(1, 35)],
        )
        self.assertCountEqual(
            re.findall(r"\]\((B[^)]+\.md)\)", read(BEHAVIOURS / "README.md")), approved
        )
        bundled = REFERENCES / "behaviours"
        self.assertEqual({path.name for path in bundled.iterdir()}, approved)
        for name in approved:
            with self.subTest(behaviour=name):
                self.assertEqual((bundled / name).read_bytes(), (BEHAVIOURS / name).read_bytes())

    def test_map_covers_each_definition_and_all_named_procedures(self):
        approved = [path.name for path in BEHAVIOURS.glob("B*.md")]
        rows = re.findall(
            r"^\| \[(B\d+) [^\]]+\]\(behaviours/([^)]+)\) \| ([^|]+) \| ([^|]+) \|$",
            read(REFERENCES / "coverage.md"), re.MULTILINE,
        )
        self.assertCountEqual([name for _, name, _, _ in rows], approved)
        available = {path.parent.name for path in SKILLS.glob("*/SKILL.md")} - {SETUP.name}
        mapped = set()
        for identifier, name, guidance, check in rows:
            with self.subTest(behaviour=identifier):
                self.assertEqual(identifier, name.split("-")[0])
                self.assertTrue(check.strip())
                # Allow instruction-only rows. Check every named procedure in shared rows.
                for skill in guidance.split(", "):
                    if skill == "Instructions only":
                        continue
                    self.assertRegex(skill, r"^`[a-z0-9-]+`$")
                    self.assertIn(skill[1:-1], available)
                    mapped.add(skill[1:-1])
        self.assertEqual(mapped, available)

    def test_each_behaviour_has_two_distinct_replay_requests(self):
        cases = {}
        for line in read(ROOT / "tests/behaviour-pairs.md").splitlines():
            if line.startswith("| B"):
                identifier, request, a, b, criteria = line.strip("|").split("|")
                self.assertNotIn(identifier.strip(), cases)
                self.assertTrue(all(part.strip() for part in (request, a, b, criteria)))
                self.assertNotEqual(a.strip(), b.strip())
                cases[identifier.strip()] = criteria
        self.assertCountEqual(cases, [p.name.split("-")[0] for p in BEHAVIOURS.glob("B*.md")])

    def test_references_work_in_the_standalone_package(self):
        docs = set(PLUGIN.rglob("*.md"))
        links = {}
        for doc in docs:
            base = SETUP if doc.is_relative_to(SETUP) else PLUGIN
            links[doc] = set()
            for link in re.findall(r"\]\(([^)]+)\)", read(doc)):
                if link.startswith(("https://", "http://")):
                    continue
                target, _, anchor = link.partition("#")
                with self.subTest(document=doc.name, link=link):
                    path = (doc.parent / target).resolve() if target else doc
                    self.assertTrue(path.is_relative_to(base))
                    self.assertTrue(path.is_file())
                    if not doc.is_relative_to(SETUP):
                        self.assertFalse(path.is_relative_to(SETUP))
                    links[doc].add(path)
                    if anchor:
                        headings = re.findall(r"^#{1,6} (.+)$", read(path), re.MULTILINE)
                        slugs = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-")
                                 for h in headings}
                        self.assertIn(anchor, slugs)

        # An orphaned reference exists in the ZIP but no skill can reach it.
        pending = list(SKILLS.glob("*/SKILL.md"))
        seen = set()
        while pending:
            path = pending.pop()
            if path not in seen:
                seen.add(path)
                pending.extend(links.get(path, ()))
        self.assertFalse(docs - seen, docs - seen)


if __name__ == "__main__":
    unittest.main()
