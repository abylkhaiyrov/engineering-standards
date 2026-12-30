import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from support import BENCHMARKS

from bench.agents import SKILL_NAME, ClaudeAgent, CodexAgent, RunDirs
from bench.toolchains import Toolchains

TOOLS = Toolchains(binaries={}, path_dirs=("/usr/bin",), read_roots=("/opt/tool",))


def stream(*events):
    return "\n".join(["not json", *map(json.dumps, events)])


def init(skills=(), plugins=(), mcp=()):
    return {"type": "system", "subtype": "init", "skills": list(skills),
            "plugins": [{"name": p} for p in plugins], "mcp_servers": list(mcp)}


RESULT = {"type": "result", "subtype": "success", "result": "text", "structured_output": {"findings": []},
          "usage": {"input_tokens": 1, "cache_creation_input_tokens": 2, "cache_read_input_tokens": 3, "output_tokens": 4},
          "modelUsage": {"m": {}}}


class ClaudeTest(unittest.TestCase):
    agent = ClaudeAgent("claude", "m", "medium", TOOLS)

    def test_reads_usage_output_and_skill_use(self):
        use = {"type": "assistant", "message": {"content": [
            {"type": "tool_use", "name": "Skill", "input": {"skill": SKILL_NAME}}]}}
        outcome = self.agent.parse(stream(init([SKILL_NAME], ["cc-plugin-x"]), use, RESULT), "skill")
        self.assertEqual(outcome.usage, {"input": 6, "cached_input": 3, "output": 4})
        self.assertEqual((outcome.final, outcome.skill_loaded, outcome.isolation_problem), ({"findings": []}, True, None))

    def test_flags_a_contaminated_environment(self):
        for event, condition in (
            (init([SKILL_NAME]), "baseline"), (init(), "skill"), (init([SKILL_NAME]), "tests-prompt"),
            (init(plugins=["mine"]), "baseline"), (init(mcp=[{"name": "x"}]), "baseline"),
        ):
            with self.subTest(event=event, condition=condition):
                self.assertTrue(self.agent.parse(stream(event, RESULT), condition).isolation_problem)

    def test_reports_missing_and_failed_results(self):
        self.assertEqual(self.agent.parse("", "baseline").error, "no result event")
        failed = {**RESULT, "is_error": True, "result": "usage limit"}
        self.assertEqual(self.agent.parse(stream(init(), failed), "baseline").error, "usage limit")

    def test_sandbox_hides_private_directories_and_protects_other_sessions(self):
        with tempfile.TemporaryDirectory() as temporary:
            (Path(temporary) / "session").mkdir()
            (Path(temporary) / "cwd-1").write_text("")
            with mock.patch.object(ClaudeAgent, "shared_tmp", Path(temporary)):
                sandbox = self.agent.settings(RunDirs(Path("/var/folders/run")))["sandbox"]
        self.assertEqual(sandbox["filesystem"]["denyWrite"], [str(Path(temporary) / "session")])
        self.assertIn("/private/tmp", sandbox["filesystem"]["denyRead"])
        self.assertIn("/Users", sandbox["filesystem"]["denyRead"])
        self.assertIn("/var/folders/run/ws", sandbox["filesystem"]["allowRead"])
        self.assertEqual((sandbox["allowUnsandboxedCommands"], sandbox["network"]["allowedDomains"]), (False, []))


class CodexTest(unittest.TestCase):
    def test_sums_usage_and_detects_the_skill(self):
        agent = CodexAgent("codex", "m", "medium", TOOLS)
        turn = {"type": "turn.completed", "usage": {"input_tokens": 5, "cached_input_tokens": 1, "output_tokens": 2}}
        read = {"type": "item.completed", "item": {"type": "command_execution", "aggregated_output": f"name: {SKILL_NAME}\n"}}
        message = {"type": "item.completed", "item": {"type": "agent_message", "text": "final"}}
        outcome = agent.parse(stream(read, message, turn, turn), "skill")
        self.assertEqual(outcome.usage, {"input": 10, "cached_input": 2, "output": 4})
        self.assertEqual((outcome.final, outcome.skill_loaded), ("final", True))
        self.assertEqual(agent.parse("", "skill").error, "no completed turn")

    def test_preflight_and_isolated_configuration(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            dirs = RunDirs(root)
            dirs.workspace.mkdir()
            dirs.tmp.mkdir()
            script = root / "codex"
            script.write_text(f"#!{sys.executable}\nimport os\nprint(os.environ.get('SHOW', ''))\n")
            script.chmod(0o755)
            auth = root / "auth.json"
            auth.write_text("{}")
            agent = CodexAgent(str(script), "m", "medium", TOOLS, auth=auth)
            launch = agent.launch(dirs, "baseline", "task", None)
            self.assertNotEqual(launch.env["HOME"], os.environ.get("HOME"))
            self.assertTrue((root / "codex-home/auth.json").is_symlink())
            self.assertIn('":root" = "deny"', (root / "codex-home/config.toml").read_text())
            self.assertNotIn("--sandbox", launch.command)
            self.assertIsNone(agent.preflight(launch, dirs, "baseline"))
            self.assertIn("not visible", agent.preflight(launch, dirs, "skill"))
            self.assertIn("test instruction", agent.preflight(launch, dirs, "tests-prompt"))
            launch.env["SHOW"] = "Write unit and end-to-end tests for every behavior change."
            self.assertIsNone(agent.preflight(launch, dirs, "tests-prompt"))
            self.assertIn("test instruction", agent.preflight(launch, dirs, "baseline"))
            launch.env["SHOW"] = SKILL_NAME
            self.assertIn("baseline", agent.preflight(launch, dirs, "baseline"))
            launch.env["SHOW"] = str(Path.home() / "notes")
            self.assertIn("real home", agent.preflight(launch, dirs, "baseline"))
            agent.tools = Toolchains(read_roots=(str(Path.home() / "jdk"),))
            launch.env["SHOW"] = str(Path.home() / "jdk")
            self.assertIsNone(agent.preflight(launch, dirs, "baseline"))

    def test_requires_a_login(self):
        with tempfile.TemporaryDirectory() as temporary:
            dirs = RunDirs(Path(temporary))
            dirs.tmp.mkdir()
            agent = CodexAgent("codex", "m", "medium", TOOLS, auth=Path(temporary) / "missing.json")
            with self.assertRaisesRegex(RuntimeError, "codex login"):
                agent.launch(dirs, "baseline", "task", None)


if __name__ == "__main__":
    unittest.main()
