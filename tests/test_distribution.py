"""Small offline checks for the single-source skill distribution."""
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def manifest(relative):
    return json.loads((ROOT / relative).read_text(encoding="utf-8"))


class DistributionTests(unittest.TestCase):
    def test_skill_names_and_license(self):
        skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
        self.assertTrue(skills)
        for skill in skills:
            with self.subTest(skill=skill.parent.name):
                text = skill.read_text(encoding="utf-8")
                self.assertTrue(text.startswith("---\n"))
                header = text.split("---", 2)[1]
                self.assertRegex(header, rf"(?m)^name: {re.escape(skill.parent.name)}$")
                self.assertRegex(header, r"(?m)^description: .+$")
                self.assertRegex(header, r"(?m)^license: MIT$")
                self.assertNotIn("metadata.github-", header)

    def test_shared_plugin_identity(self):
        portable = manifest("plugin.json")
        claude = manifest(".claude-plugin/plugin.json")
        self.assertEqual(portable["$schema"],
                         "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json")
        for field in ("name", "version", "description", "license", "repository"):
            self.assertEqual(portable[field], claude[field], field)
        self.assertRegex(portable["version"], r"^\d+\.\d+\.\d+$")
        self.assertEqual(portable["license"], "MIT")

    def test_marketplaces_point_to_single_source_root(self):
        plugin = manifest("plugin.json")
        codex = manifest(".agents/plugins/marketplace.json")
        claude = manifest(".claude-plugin/marketplace.json")
        self.assertEqual(codex["name"], claude["name"])
        for market in (codex, claude):
            self.assertEqual(len(market["plugins"]), 1)
            self.assertEqual(market["plugins"][0]["name"], plugin["name"])
        entry = codex["plugins"][0]
        self.assertEqual(entry["source"], {"source": "local", "path": "./"})
        self.assertEqual(entry["policy"]["installation"], "AVAILABLE")
        self.assertIn("authentication", entry["policy"])
        self.assertIn("category", entry)
        self.assertEqual(claude["plugins"][0]["source"], "./")
        self.assertEqual(claude["plugins"][0]["version"], plugin["version"])
        self.assertEqual(claude["metadata"]["version"], plugin["version"])
        self.assertEqual(claude["metadata"]["description"], plugin["description"])
        self.assertEqual(claude["plugins"][0]["description"], plugin["description"])

    def test_no_automatic_hooks_or_mcp_configuration(self):
        for path in ("plugin.json", ".claude-plugin/plugin.json"):
            spec = manifest(path)
            for key in ("hooks", "mcp", "mcpServers", "apps", "extensions"):
                self.assertNotIn(key, spec)
        for path in ("hooks", ".mcp.json", "mcp.json", ".app.json"):
            self.assertFalse((ROOT / path).exists(), path)

    def test_readme_lists_every_skill(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        actual = {skill.parent.name for skill in (ROOT / "skills").glob("*/SKILL.md")}
        listed = set(re.findall(r"\]\(skills/([^/]+)/SKILL\.md\)", readme))
        self.assertEqual(listed, actual)

    def test_skill_count_matches_packaging_and_readme(self):
        # A public release should not retain an obsolete package skill count.
        words = ["Zero", "One", "Two", "Three", "Four", "Five", "Six", "Seven",
                 "Eight", "Nine", "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen",
                 "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen", "Twenty"]
        actual = len(list((ROOT / "skills").glob("*/SKILL.md")))
        description = manifest("plugin.json")["description"]
        self.assertTrue(description.startswith(words[actual] + " practical agent skills"))
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("**" + description + "**", readme)
        self.assertIn(f"Each method uses the same {actual} skill folders.", readme)

    def test_references_and_scripts_are_reachable(self):
        for skill in (ROOT / "skills").glob("*/SKILL.md"):
            docs = {path: path.read_text(encoding="utf-8")
                    for path in skill.parent.rglob("*.md")}
            # Supporting resources must be discoverable from the entrypoint
            # or a reference it leads to, not orphaned duplicated material.
            reached = {skill}
            while True:
                new = {path for path in docs if any(
                    path != source and (path.name in docs[source] or
                    path.relative_to(skill.parent).as_posix() in docs[source])
                    for source in reached)}
                if new <= reached:
                    break
                reached |= new
            self.assertEqual(reached, set(docs), skill.parent.name)
            helpers = [path for path in skill.parent.rglob("scripts/*")
                       if path.is_file() and path.suffix != ".pyc"]
            for helper in helpers:
                self.assertTrue(any(helper.name in docs[source] for source in reached), helper)

    def test_readme_assets_exist_and_are_used(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        images = set(re.findall(r'src="(assets/readme/[^"\s]+)"', readme))
        actual = {path.relative_to(ROOT).as_posix()
                  for path in (ROOT / "assets/readme").iterdir()
                  if path.suffix in {".png", ".webp"}}
        self.assertEqual(images, actual)


if __name__ == "__main__":
    unittest.main()
