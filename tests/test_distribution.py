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
        self.assertGreaterEqual(len(skills), 11)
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

    def test_no_automatic_hooks_or_mcp_configuration(self):
        for path in ("plugin.json", ".claude-plugin/plugin.json"):
            spec = manifest(path)
            for key in ("hooks", "mcp", "mcpServers", "apps", "extensions"):
                self.assertNotIn(key, spec)
        for path in ("hooks", ".mcp.json", "mcp.json", ".app.json"):
            self.assertFalse((ROOT / path).exists(), path)

    def test_readme_lists_every_skill(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for skill in (ROOT / "skills").glob("*/SKILL.md"):
            self.assertIn(f"](skills/{skill.parent.name}/SKILL.md)", readme)


if __name__ == "__main__":
    unittest.main()
