from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterator, List, Mapping, Optional

from .toolchains import Toolchains, run_env

SKILL_NAME = "engineering-standards"
_SKILL_HEADER = f"name: {SKILL_NAME}"
# The whole instruction file of the tests-prompt condition: what the skill has to beat on tests.
TESTS_PROMPT_LINE = "Write unit and end-to-end tests for every behavior change."


@dataclass(frozen=True)
class RunDirs:
    root: Path

    @property
    def workspace(self) -> Path:
        return self.root / "ws"

    @property
    def tmp(self) -> Path:
        return self.root / "tmp"


@dataclass(frozen=True)
class Launch:
    command: List[str]
    env: Dict[str, str]


@dataclass
class Outcome:
    final: object = None
    usage: Optional[Dict[str, int]] = None
    cost_usd: Optional[float] = None
    models: List[str] = field(default_factory=list)
    skill_loaded: Optional[bool] = None
    isolation_checked: bool = False
    isolation_problem: Optional[str] = None
    error: Optional[str] = None


def events(stdout: str) -> Iterator[dict]:
    for line in stdout.splitlines():
        try:
            event = json.loads(line)
        except ValueError:
            continue
        if isinstance(event, dict):
            yield event


def _expected_problem(present: bool, condition: str) -> Optional[str]:
    if present and condition != "skill":
        return f"the skill is visible in the {condition} condition"
    if not present and condition == "skill":
        return "the skill is not visible in the skill condition"
    return None


class Agent:
    name = ""
    skill_dir = ""
    instructions = ""
    default_model = ""

    def __init__(self, binary: str, model: str, effort: str, tools: Toolchains):
        self.binary = binary
        self.model = model
        self.effort = effort
        self.tools = tools

    def version(self) -> str:
        result = subprocess.run([self.binary, "--version"], capture_output=True, text=True, check=True, timeout=30)
        return result.stdout.strip()

    def install_skill(self, workspace: Path, repo: Path) -> None:
        shutil.copytree(repo / "skills" / SKILL_NAME, workspace / self.skill_dir / SKILL_NAME)
        shutil.copyfile(repo / "templates/agent-instructions.md", workspace / self.instructions)

    def install_tests_prompt(self, workspace: Path) -> None:
        (workspace / self.instructions).write_text(TESTS_PROMPT_LINE + "\n", encoding="utf-8")

    def launch(self, dirs: RunDirs, condition: str, prompt: str, schema: Optional[dict]) -> Launch:
        raise NotImplementedError

    def preflight(self, launch: Launch, dirs: RunDirs, condition: str) -> Optional[str]:
        return None

    def parse(self, stdout: str, condition: str) -> Outcome:
        raise NotImplementedError


class ClaudeAgent(Agent):
    name = "claude"
    skill_dir = ".claude/skills"
    instructions = "CLAUDE.md"
    default_model = "claude-sonnet-5-6"
    # Claude Code's shell must write here, next to the folders of every other session.
    shared_tmp = Path("/private/tmp" if sys.platform == "darwin" else "/tmp") / f"claude-{os.getuid()}"

    def _other_sessions(self) -> List[str]:
        if not self.shared_tmp.is_dir():
            return []
        return sorted(str(path) for path in self.shared_tmp.iterdir() if path.is_dir())

    def settings(self, dirs: RunDirs) -> dict:
        readable = [str(dirs.workspace), str(dirs.tmp), *self.tools.read_roots]
        return {
            "sandbox": {
                "enabled": True,
                "failIfUnavailable": True,
                "allowUnsandboxedCommands": False,
                "autoAllowBashIfSandboxed": True,
                "filesystem": {
                    "denyRead": ["/Users", "/home", "/private/tmp", "/private/var/folders", "/var/folders"],
                    "allowRead": readable,
                    "allowWrite": [str(dirs.tmp)],
                    "denyWrite": self._other_sessions(),
                },
                "network": {"allowedDomains": [], "strictAllowlist": True},
            },
            "permissions": {"blockReadsOutsideWorkingDirectories": True},
        }

    def launch(self, dirs: RunDirs, condition: str, prompt: str, schema: Optional[dict]) -> Launch:
        settings = dirs.root / "settings.json"
        settings.write_text(json.dumps(self.settings(dirs)), encoding="utf-8")
        command = [
            self.binary, "-p", prompt, "--model", self.model, "--effort", self.effort,
            "--setting-sources", "project", "--strict-mcp-config", "--no-session-persistence",
            "--settings", str(settings), "--tools", "Bash,Read,Edit,Write,Glob,Grep,Skill",
            # Bash is pre-approved because the sandbox, not a prompt, confines it.
            "--allowedTools", "Bash,Skill,Read,Glob,Grep", "--permission-mode", "acceptEdits",
            "--output-format", "stream-json", "--verbose",
        ]
        if schema:
            command += ["--json-schema", json.dumps(schema)]
        env = run_env(self.tools, dirs.tmp)
        # The real HOME is needed for the CLI's own login; the sandbox hides it from the agent's tools.
        env.update({name: os.environ[name] for name in ("HOME", "USER") if name in os.environ})
        env["CLAUDE_CODE_TMPDIR"] = str(dirs.tmp)
        env["CLAUDE_CODE_DISABLE_AUTO_MEMORY"] = "1"
        return Launch(command, env)

    def parse(self, stdout: str, condition: str) -> Outcome:
        outcome = Outcome()
        used_skill = False
        for event in events(stdout):
            if event.get("type") == "system" and event.get("subtype") == "init":
                outcome.isolation_checked = True
                outcome.isolation_problem = self._init_problem(event, condition)
            elif event.get("type") == "assistant":
                for block in event.get("message", {}).get("content", []):
                    if block.get("type") != "tool_use":
                        continue
                    arguments = json.dumps(block.get("input", {}))
                    if (block.get("name") == "Skill" and block.get("input", {}).get("skill") == SKILL_NAME) or (
                        f"{SKILL_NAME}/SKILL.md" in arguments
                    ):
                        used_skill = True
            elif event.get("type") == "result":
                usage = event.get("usage") or {}
                cached = usage.get("cache_read_input_tokens", 0)
                outcome.usage = {
                    "input": usage.get("input_tokens", 0) + usage.get("cache_creation_input_tokens", 0) + cached,
                    "cached_input": cached,
                    "output": usage.get("output_tokens", 0),
                }
                outcome.cost_usd = event.get("total_cost_usd")
                outcome.models = sorted(event.get("modelUsage") or {})
                outcome.final = event.get("structured_output", event.get("result"))
                if event.get("is_error") or event.get("subtype") != "success":
                    outcome.error = str(event.get("result") or event.get("subtype"))[:500]
        outcome.skill_loaded = used_skill
        if outcome.usage is None:
            outcome.error = outcome.error or "no result event"
        return outcome

    @staticmethod
    def _init_problem(event: Mapping, condition: str) -> Optional[str]:
        if event.get("mcp_servers"):
            return "MCP servers are connected"
        foreign = [p.get("name") for p in event.get("plugins", []) if not str(p.get("name")).startswith("cc-plugin-")]
        if foreign:
            return f"user plugins are loaded: {foreign}"
        return _expected_problem(SKILL_NAME in event.get("skills", []), condition)


class CodexAgent(Agent):
    name = "codex"
    skill_dir = ".agents/skills"
    instructions = "AGENTS.md"
    default_model = "gpt-6.2-sol"

    def __init__(self, binary: str, model: str, effort: str, tools: Toolchains, auth: Optional[Path] = None):
        super().__init__(binary, model, effort, tools)
        self.auth = auth or Path.home() / ".codex/auth.json"

    def config(self, dirs: RunDirs) -> str:
        quoted = json.dumps
        lines = [
            'default_permissions = "bench"',
            'approval_policy = "never"',
            'web_search = "disabled"',
            f"model_reasoning_effort = {quoted(self.effort)}",
            "",
            "[permissions.bench.filesystem]",
            '":root" = "deny"',
            '":minimal" = "read"',
            '":slash_tmp" = "deny"',
            '":tmpdir" = "deny"',
            *(f'{quoted(root)} = "read"' for root in self.tools.read_roots),
            f'{quoted(str(dirs.tmp))} = "write"',
            "",
            '[permissions.bench.filesystem.":workspace_roots"]',
            '"." = "write"',
            "",
            "[permissions.bench.network]",
            "enabled = false",
        ]
        return "\n".join(lines) + "\n"

    def launch(self, dirs: RunDirs, condition: str, prompt: str, schema: Optional[dict]) -> Launch:
        home = dirs.tmp / "home"
        codex_home = dirs.root / "codex-home"
        home.mkdir()
        codex_home.mkdir()
        if not self.auth.is_file():
            raise RuntimeError(f"Codex login not found at {self.auth}; run `codex login`")
        # A link, not a copy: Codex follows it when refreshing tokens, so the real login never goes stale.
        (codex_home / "auth.json").symlink_to(self.auth)
        (codex_home / "config.toml").write_text(self.config(dirs), encoding="utf-8")
        command = [
            self.binary, "exec", "--skip-git-repo-check", "--ephemeral", "--json", "-m", self.model,
        ]
        if schema:
            path = dirs.root / "schema.json"
            path.write_text(json.dumps(schema), encoding="utf-8")
            command += ["--output-schema", str(path)]
        command.append(prompt)
        env = run_env(self.tools, dirs.tmp)
        env.update({"HOME": str(home), "CODEX_HOME": str(codex_home)})
        return Launch(command, env)

    def preflight(self, launch: Launch, dirs: RunDirs, condition: str) -> Optional[str]:
        result = subprocess.run(
            [self.binary, "debug", "prompt-input", "check"], cwd=dirs.workspace, env=launch.env,
            capture_output=True, text=True, timeout=60, stdin=subprocess.DEVNULL,
        )
        if result.returncode != 0:
            return f"cannot inspect the Codex prompt: {result.stderr.strip()[:300]}"
        visible = result.stdout
        # Codex lists the readable roots in the prompt, and a toolchain may live under the home directory.
        for root in self.tools.read_roots:
            visible = visible.replace(root, "<toolchain>")
        if str(Path.home()) in visible:
            return "the prompt references files in the real home directory"
        if (TESTS_PROMPT_LINE in result.stdout) != (condition == "tests-prompt"):
            return f"the one-line test instruction is wrong for the {condition} condition"
        return _expected_problem(SKILL_NAME in result.stdout, condition)

    def parse(self, stdout: str, condition: str) -> Outcome:
        outcome = Outcome(skill_loaded=False, isolation_checked=True)  # exec --json does not report the model
        for event in events(stdout):
            item = event.get("item") or {}
            kind = event.get("type")
            if kind == "item.completed" and item.get("type") == "agent_message":
                outcome.final = item.get("text")
            elif kind == "item.completed" and item.get("type") == "command_execution":
                if _SKILL_HEADER in str(item.get("aggregated_output", "")):
                    outcome.skill_loaded = True
            elif kind == "turn.completed":
                usage = event.get("usage") or {}
                total = outcome.usage or {"input": 0, "cached_input": 0, "output": 0}
                total["input"] += usage.get("input_tokens", 0)
                total["cached_input"] += usage.get("cached_input_tokens", 0)
                total["output"] += usage.get("output_tokens", 0)
                outcome.usage = total
            elif kind in ("error", "turn.failed"):
                outcome.error = json.dumps(event)[:500]
        if outcome.usage is None:
            outcome.error = outcome.error or "no completed turn"
        return outcome


class FakeAgent(Agent):
    """A script that stands in for a paid model in tests."""

    name = "fake"
    skill_dir = ".claude/skills"
    instructions = "CLAUDE.md"
    default_model = "fake-1"

    def version(self) -> str:
        return "fake 1.0"

    def launch(self, dirs: RunDirs, condition: str, prompt: str, schema: Optional[dict]) -> Launch:
        env = run_env(self.tools, dirs.tmp)
        env.update({name: value for name, value in os.environ.items() if name.startswith("FAKE_")})
        return Launch([sys.executable, self.binary, prompt], env)

    def parse(self, stdout: str, condition: str) -> Outcome:
        outcome = Outcome(models=[self.model])
        for event in events(stdout):
            if event.get("type") == "init":
                outcome.isolation_checked = True
                outcome.isolation_problem = _expected_problem(bool(event.get("skill_visible")), condition)
            elif event.get("type") == "result":
                outcome.final = event.get("final")
                outcome.usage = event.get("usage")
                outcome.skill_loaded = event.get("skill_loaded")
        if outcome.usage is None:
            outcome.error = "no result event"
        return outcome


AGENTS = {agent.name: agent for agent in (ClaudeAgent, CodexAgent, FakeAgent)}
