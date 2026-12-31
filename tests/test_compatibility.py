import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def text(path):
    return (ROOT / path).read_text(encoding="utf-8")


class CompatibilityTests(unittest.TestCase):
    def test_each_client_loads_its_own_context(self):
        plugin = load("plugin.json")
        gemini = load("gemini-extension.json")
        server = next(iter(load("mcp_config.json")["mcpServers"]))
        namespaced = plugin["name"] + "_" + server
        self.assertEqual(gemini["contextFileName"], "GEMINI.md")
        antigravity_context = text("rules/AGENTS.md")
        gemini_context = text(gemini["contextFileName"])
        self.assertIn(namespaced, antigravity_context)
        self.assertIn("call_mcp_tool", antigravity_context)
        self.assertNotIn(namespaced, gemini_context)
        self.assertNotIn("call_mcp_tool", gemini_context)
        self.assertIn("mcp_exa_web_search_exa", gemini_context)
        self.assertIn(namespaced, text("README.md"))

    def test_skills_check_direct_and_lazy_tools_before_stopping(self):
        for skill, tool in [
            ("exa-web-search", "web_search_exa"),
            ("exa-fetch", "web_fetch_exa"),
        ]:
            with self.subTest(skill=skill):
                content = text("skills/" + skill + "/SKILL.md")
                self.assertTrue(content.startswith("---\nname: " + skill + "\n"))
                discovery = content.split("## Tool discovery", 1)[1].split("\n## ", 1)[0]
                missing = content.split("## If the tool is missing", 1)[1]
                for expected in [tool, "mcp_exa_" + tool, "mcp_exa-web_exa_" + tool, "call_mcp_tool"]:
                    self.assertIn(expected, discovery)
                self.assertIn("lazy or deferred", missing)
                self.assertIn("do not answer from memory", missing)

    def test_antigravity_cli_key_setup_is_optional_and_documented(self):
        readme = text("README.md")
        section = readme.split("### Antigravity CLI\n", 1)[1].split("\n### ", 1)[0]
        self.assertIn("agy mcp add --header", section)
        self.assertIn("~/.gemini/config/mcp_config.json", section)
        self.assertIn("agy plugin disable exa-web", section)
        self.assertIn("does not override the bundled one", section)
        blocks = re.findall(r"```json\n(.*?)\n```", section, re.S)
        self.assertEqual(len(blocks), 1)
        config = json.loads(blocks[0])["mcpServers"]["exa-personal"]
        self.assertEqual(config["serverUrl"], "https://mcp.exa.ai/mcp")
        self.assertEqual(config["headers"]["x-api-key"], "YOUR_EXA_API_KEY")
        self.assertNotIn("httpUrl", config)

    def test_bundled_connections_remain_keyless(self):
        for config in [
            load("mcp_config.json")["mcpServers"]["exa"],
            load("gemini-extension.json")["mcpServers"]["exa"],
        ]:
            self.assertNotIn("x-api-key", config["headers"])
            self.assertNotIn("variables", config)

    def test_gemini_override_documentation_is_preserved(self):
        section = text("README.md").split("\n### Gemini CLI\n", 1)[1].split("\n## ", 1)[0]
        blocks = re.findall(r"```json\n(.*?)\n```", section, re.S)
        config = json.loads(blocks[0])["mcpServers"]["exa"]
        self.assertEqual(config["httpUrl"], "https://mcp.exa.ai/mcp")


if __name__ == "__main__":
    unittest.main()
