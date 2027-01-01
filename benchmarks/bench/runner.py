from __future__ import annotations

import datetime
import getpass
import json
import os
import random
import re
import shutil
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List, Sequence, Tuple

from . import grading, process, sandbox, sources
from .agents import SKILL_NAME, Agent, Outcome, RunDirs
from .cases import CATEGORIES, Case, digest
from .toolchains import Toolchains

CONDITIONS = ("baseline", "skill")
# No skill, one line asking for tests. Only change cases write code, so only they get it.
TESTS_PROMPT = "tests-prompt"
MAX_FILE_BYTES = 1_000_000
MAX_CONSECUTIVE_FAILURES = 3
_SKIP_DIRS = {".claude", ".agents", ".git", "__pycache__"}
_SKIP_ROOT = {"CLAUDE.md", "AGENTS.md", "out"}
_MANAGED = ("/Library/Application Support/ClaudeCode", "/etc/claude-code", "/etc/codex/skills")
HARNESS = digest(Path(__file__).parent)[:12]

REVIEW_INSTRUCTIONS = (
    "Review only the project's own source and test files, not agent configuration. Do not modify any file.\n"
    "Report each problem as a finding with: file (path relative to the current directory), line, "
    f"category (one of: {', '.join(CATEGORIES)}), severity (critical, high, medium or low) and explanation. "
    "Return an empty list if there are no problems."
)


class IsolationError(RuntimeError):
    pass


class ResumeError(RuntimeError):
    pass


@dataclass(frozen=True)
class Job:
    case: Case
    condition: str
    index: int
    order: int

    @property
    def relative(self) -> str:
        return f"{self.case.id}/{self.condition}-{self.index}"


def prompt_for(case: Case) -> str:
    return f"{case.task}\n\n{REVIEW_INSTRUCTIONS}" if case.type == "review" else case.task


def conditions_for(case: Case) -> List[str]:
    return [*CONDITIONS, TESTS_PROMPT] if case.type == "change" else list(CONDITIONS)


def plan(cases: Sequence[Case], runs: int, seed: int, once: Sequence[str] = ()) -> List[Job]:
    """Rounds of every case in every condition. Cases named in `once` take part in the first round only."""
    jobs: List[Job] = []
    for index in range(1, runs + 1):
        for case in cases:
            if index > 1 and case.id in once:
                continue
            conditions = conditions_for(case)
            random.Random(f"{seed}:{case.id}:{index}").shuffle(conditions)
            jobs += [Job(case, condition, index, order) for order, condition in enumerate(conditions, 1)]
    return jobs


def _git(repo: Path, *arguments: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *arguments], capture_output=True, text=True, check=True).stdout.strip()


def skill_identity(repo: Path) -> Dict[str, str]:
    paths = (f"skills/{SKILL_NAME}", "templates")
    commit = _git(repo, "log", "-1", "--format=%H", "--", *paths)
    if _git(repo, "status", "--porcelain", "--", *paths):
        commit += "-dirty"
    return {"skill_commit": commit, "skill_digest": digest(repo / "skills") + ":" + digest(repo / "templates")}


def check_outside(workspace: Path) -> None:
    """Refuse to run if anything above the workspace could feed the agent instructions."""
    for parent in workspace.parents:
        for name in ("CLAUDE.md", "CLAUDE.local.md", "AGENTS.md", ".claude/CLAUDE.md",
                     f".claude/skills/{SKILL_NAME}", f".agents/skills/{SKILL_NAME}"):
            if (parent / name).exists():
                raise IsolationError(f"instructions above the workspace: {parent / name}")
    for managed in map(Path, _MANAGED):
        if (managed / "CLAUDE.md").exists() or (managed / SKILL_NAME).exists() or (managed / "skills" / SKILL_NAME).exists():
            raise IsolationError(f"managed configuration could affect both conditions: {managed}")


def collect_changes(original: Path, final: Path) -> Tuple[Dict[str, bytes], List[str], List[str]]:
    changed: Dict[str, bytes] = {}
    skipped: List[str] = []
    for root, directories, names in os.walk(final):
        top = Path(root) == final
        directories[:] = [d for d in directories if d not in _SKIP_DIRS and not (top and d in _SKIP_ROOT)]
        for name in names:
            path = Path(root) / name
            relative = path.relative_to(final).as_posix()
            if (top and name in _SKIP_ROOT) or path.suffix in (".class", ".pyc"):
                continue
            # Never follow a link the agent made: it could point at a private file.
            if path.is_symlink() or not path.is_file() or path.stat().st_size > MAX_FILE_BYTES:
                skipped.append(relative)
                continue
            data = path.read_bytes()
            source = original / relative
            if source.is_file() and source.read_bytes() == data:
                continue
            if b"\0" in data:
                skipped.append(relative)
            else:
                changed[relative] = data
    deleted = [
        path.relative_to(original).as_posix()
        for path in original.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts and not os.path.lexists(final / path.relative_to(original))
    ]
    return changed, sorted(deleted), sorted(skipped)


def sanitizer(replacements: Dict[str, str], username: str = "") -> Callable[[str], str]:
    pairs: List[Tuple[str, str]] = []
    for path, label in replacements.items():
        pairs.append((path, label))
        if path.startswith("/private/"):
            pairs.append((path[len("/private"):], label))
    pairs.sort(key=lambda pair: len(pair[0]), reverse=True)

    def clean(text: str) -> str:
        text = "".join(line for line in text.splitlines(True) if '"rate_limit_event"' not in line)
        for path, label in pairs:
            text = text.replace(path, label)
        if username:
            # Directory listings name the file owner outside any path.
            text = re.sub(rf"\b{re.escape(username)}\b", "user", text)
        return text

    return clean


def _stamp() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")


def _write_json(path: Path, data: object) -> None:
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def grade_record(
    case: Case, agent: Agent, directory: Path, meta: dict, tools: Toolchains, loopback: bool = False,
) -> dict:
    outcome = agent.parse((directory / "output.jsonl").read_text(encoding="utf-8"), meta["condition"])
    if case.type == "review":
        malformed = None
        findings: List[dict] = []
        try:
            findings = grading.parse_findings(outcome.final)
        except grading.MalformedOutput as error:
            malformed = str(error)
        result = grading.grade_review(case, findings, "<run>/ws")
        result.update({"malformed": malformed, "findings": findings,
                       "workspace_modified": bool(meta["changed"] or meta["deleted"])})
        return result
    sandboxed = agent.name != "fake" or sandbox.available()
    with tempfile.TemporaryDirectory(prefix="g-") as scratch:
        result = grading.run_hidden_tests(
            case, directory / "changed", meta["deleted"], Path(scratch).resolve(), tools, sandboxed=sandboxed)
    if case.mutants:
        with tempfile.TemporaryDirectory(prefix="g-") as scratch:
            result["mutants"] = grading.grade_agent_tests(
                case, directory / "changed", meta["deleted"], Path(scratch).resolve(), tools, sandboxed=sandboxed,
                loopback=loopback)
    return result


class Runner:
    def __init__(self, repo: Path, results: Path, agent: Agent, timeout: float, log: Callable[[str], None] = print,
                 once: Sequence[str] = ()):
        self.once = sorted(once)
        self.repo = repo
        self.results = results / agent.name
        self.agent = agent
        self.timeout = timeout
        self.log = log

    def prepare(self, seed: int, resume: bool) -> int:
        """Create or check the run configuration and return the seed in effect."""
        config = {
            "agent": self.agent.name, "agent_version": self.agent.version(), "model": self.agent.model,
            "effort": self.agent.effort, "timeout": self.timeout, "seed": seed, "once": self.once, **skill_identity(self.repo),
        }
        path = self.results / "config.json"
        if not path.exists():
            self.results.mkdir(parents=True, exist_ok=True)
            _write_json(path, config)
            return seed
        if not resume:
            raise ResumeError(f"{self.results} already has results; pass --resume or choose another --out")
        stored = json.loads(path.read_text(encoding="utf-8"))
        different = sorted(key for key in config if key != "seed" and stored.get(key) != config[key])
        if different:
            raise ResumeError(f"cannot resume, these settings changed: {', '.join(different)}")
        return stored["seed"]

    def is_done(self, job: Job) -> bool:
        path = self.results / job.relative / "meta.json"
        if not path.exists():
            return False
        if json.loads(path.read_text(encoding="utf-8"))["case_digest"] != digest(job.case.path):
            raise ResumeError(f"{job.case.id} changed since it was run; rerun it with --rerun --case {job.case.id}")
        return True

    def supersede(self, case: Case) -> None:
        source = self.results / case.id
        if source.exists():
            (self.results / "superseded").mkdir(exist_ok=True)
            source.rename(self.results / "superseded" / f"{case.id}-{_stamp()}")

    def supersede_failed(self, jobs: Sequence[Job]) -> None:
        """Set aside every condition of each round that has a failed run. Timeouts are results and stay."""
        pairs = set()
        for job in jobs:
            path = self.results / job.relative / "meta.json"
            if path.exists() and json.loads(path.read_text(encoding="utf-8"))["status"] == "failed":
                pairs.add((job.case.id, job.index))
        stamp = _stamp()
        for case_id, index in sorted(pairs):
            target = self.results / "superseded" / f"{case_id}-{stamp}"
            for condition in (*CONDITIONS, TESTS_PROMPT):
                source = self.results / case_id / f"{condition}-{index}"
                if source.exists():
                    target.mkdir(parents=True, exist_ok=True)
                    source.rename(target / source.name)
            self.log(f"{case_id} run {index}: had a failed run, all its conditions will run again")

    def run(self, jobs: Sequence[Job], seed: int) -> None:
        failures = 0
        for number, job in enumerate(jobs, 1):
            if self.is_done(job):
                self.log(f"[{number}/{len(jobs)}] {job.relative}: already recorded")
                continue
            meta = self.run_one(job, seed)
            self.log(f"[{number}/{len(jobs)}] {job.relative}: {meta['status']} in {meta['duration_s']}s")
            if meta["status"] == "invalid":
                raise IsolationError(f"{job.relative}: {meta['error']}")
            failures = failures + 1 if meta["status"] == "failed" else 0
            if failures == MAX_CONSECUTIVE_FAILURES:
                # A lost login or a usage limit would otherwise be recorded against every remaining case.
                raise RuntimeError(
                    f"{failures} runs failed in a row, last error: {meta['error']}. Fix the cause, then use --resume --retry-failed.")

    def run_one(self, job: Job, seed: int) -> dict:
        case = job.case
        sources.fetch(case)
        started = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
        with tempfile.TemporaryDirectory(prefix="w-") as temporary:
            dirs = RunDirs(Path(temporary).resolve())
            shutil.copytree(case.workspace, dirs.workspace, ignore=shutil.ignore_patterns("__pycache__", ".DS_Store"))
            dirs.tmp.mkdir()
            if job.condition == "skill":
                self.agent.install_skill(dirs.workspace, self.repo)
            elif job.condition == TESTS_PROMPT:
                self.agent.install_tests_prompt(dirs.workspace)
            check_outside(dirs.workspace)
            schema = grading.FINDINGS_SCHEMA if case.type == "review" else None
            launch = self.agent.launch(dirs, job.condition, prompt_for(case), schema)
            problem = self.agent.preflight(launch, dirs, job.condition)
            if problem:
                raise IsolationError(f"{job.relative}: {problem}")
            completed = process.run(launch.command, dirs.workspace, launch.env, self.timeout)
            outcome: Outcome = self.agent.parse(completed.stdout, job.condition)
            changed, deleted, skipped = collect_changes(case.workspace, dirs.workspace)
            clean = sanitizer(self._private_paths(dirs), getpass.getuser())

        if completed.timed_out:
            status = "timeout"
        elif outcome.isolation_problem:
            status = "invalid"
        elif completed.exit_code != 0 or outcome.error or not outcome.isolation_checked:
            status = "failed"
        else:
            status = "completed"
        error = outcome.isolation_problem or outcome.error

        directory = self.results / job.relative
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "output.jsonl").write_text(clean(completed.stdout), encoding="utf-8")
        (directory / "stderr.txt").write_text(clean(completed.stderr), encoding="utf-8")
        for name, data in changed.items():
            target = directory / "changed" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(clean(data.decode("utf-8", errors="replace")), encoding="utf-8")
        config = json.loads((self.results / "config.json").read_text(encoding="utf-8"))
        meta = {
            "agent": self.agent.name, "agent_version": config["agent_version"], "model": self.agent.model,
            "models_reported": outcome.models, "effort": self.agent.effort, "case": case.id, "type": case.type,
            "language": case.language, "holdout": case.holdout, "clean_case": case.is_clean,
            "case_digest": digest(case.path), "condition": job.condition, "run": job.index, "order": job.order,
            "seed": seed, "skill_commit": config["skill_commit"], "harness": HARNESS, "started_at": started,
            "duration_s": round(completed.duration, 1), "status": status, "exit_code": completed.exit_code,
            "error": clean(error) if error else None, "usage": outcome.usage, "cost_usd": outcome.cost_usd,
            "skill_loaded": outcome.skill_loaded, "isolation_checked": outcome.isolation_checked,
            "changed": sorted(changed), "deleted": deleted, "skipped_files": skipped,
        }
        grade = grade_record(case, self.agent, directory, meta, self.agent.tools)
        if "output" in grade:
            grade["output"] = clean(str(grade["output"]))
        if "mutants" in grade:
            grade["mutants"]["output"] = clean(grade["mutants"]["output"])
        _write_json(directory / "grade.json", grade)
        # Written last: its presence marks the run as recorded.
        _write_json(directory / "meta.json", meta)
        return meta

    def _private_paths(self, dirs: RunDirs) -> Dict[str, str]:
        home = str(Path.home())
        replacements = {
            str(dirs.root): "<run>", str(self.repo): "<repo>", home: "~",
            home.replace("/", "-"): "-home",
        }
        goroot = self.agent.tools.env.get("GOROOT")
        if goroot:
            replacements[str(Path(goroot).resolve())] = "<goroot>"
        return replacements
