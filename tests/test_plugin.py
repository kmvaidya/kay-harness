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

    def test_setup_carries_the_approved_set_and_routes_to_existing_skills(self):
        approved = {path.name for path in BEHAVIOURS.glob("B*.md")}
        self.assertEqual({name.split("-")[0] for name in approved},
                         {f"B{i:02}" for i in range(1, 17)})
        self.assertCountEqual(
            re.findall(r"\]\((B[^)]+\.md)\)", read(BEHAVIOURS / "README.md")), approved
        )
        bundled = REFERENCES / "behaviours"
        self.assertEqual({path.name for path in bundled.iterdir()}, approved)
        for name in approved:
            with self.subTest(behaviour=name):
                self.assertEqual(read(bundled / name), read(BEHAVIOURS / name))
        rows = re.findall(
            r"\[(B\d+) [^]]+\]\(behaviours/([^)]+)\) \| `([^`]+)`",
            read(REFERENCES / "coverage.md"),
        )
        self.assertCountEqual([name for _, name, _ in rows], approved)
        for identifier, name, skill in rows:
            self.assertEqual(identifier, name.split("-")[0])
            self.assertTrue((SKILLS / skill / "SKILL.md").is_file(), skill)

    def test_references_work_in_the_standalone_package(self):
        for doc in PLUGIN.rglob("*.md"):
            base = SETUP if doc.is_relative_to(SETUP) else PLUGIN
            for link in re.findall(r"\]\(([^)]+)\)", read(doc)):
                target = link.partition("#")[0]
                if target and not target.startswith(("https://", "http://")):
                    with self.subTest(document=doc.name, link=link):
                        path = (doc.parent / target).resolve()
                        self.assertTrue(path.is_relative_to(base))
                        self.assertTrue(path.is_file())


if __name__ == "__main__":
    unittest.main()
