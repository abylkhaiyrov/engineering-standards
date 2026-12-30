#!/usr/bin/env python3
"""Measure whether the engineering-standards skill changes agent results."""
from __future__ import annotations

import argparse
import random
import shutil
import sys
from pathlib import Path
from typing import List, Optional

BENCHMARKS = Path(__file__).resolve().parent
sys.path.insert(0, str(BENCHMARKS))

from bench import grading, records, report, runner, sandbox, toolchains  # noqa: E402
from bench.agents import AGENTS, FakeAgent  # noqa: E402
from bench.cases import CaseError, load_cases  # noqa: E402
from bench.validate import validate  # noqa: E402

REPO = BENCHMARKS.parent


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cases-dir", type=Path, default=BENCHMARKS / "cases")
    parser.add_argument("--results-dir", type=Path, default=BENCHMARKS / "results")
    commands = parser.add_subparsers(dest="command", required=True)

    check = commands.add_parser("validate", help="check cases without any model")
    check.add_argument("--case", action="append", default=[])
    check.add_argument("--require-tools", action="store_true", help="fail when a toolchain is missing")

    run = commands.add_parser("run", help="run cases with an agent")
    run.add_argument("--agent", choices=sorted(AGENTS), required=True)
    run.add_argument("--out", required=True, help="results name")
    run.add_argument("--bin", help="agent executable, or the script for the fake agent")
    run.add_argument("--model")
    run.add_argument("--effort", default="medium")
    run.add_argument("--case", action="append", default=[])
    run.add_argument("--set", choices=("all", "dev", "holdout"), default="all")
    run.add_argument("--runs", type=int, default=1)
    run.add_argument("--once", action="append", default=[], help="case that takes part in the first round only")
    run.add_argument("--timeout", type=float, default=600)
    run.add_argument("--seed", type=int)
    run.add_argument("--resume", action="store_true")
    run.add_argument("--rerun", action="store_true", help="supersede earlier runs of the --case selection")
    run.add_argument("--retry-failed", action="store_true", help="run pairs with a failed run again")
    run.add_argument("--dry-run", action="store_true")

    for name, text in (("grade", "regrade saved runs"), ("report", "rebuild runs.jsonl and report.md from saved runs")):
        command = commands.add_parser(name, help=text)
        command.add_argument("--out", required=True)
        if name == "grade":
            command.add_argument("--loopback", action="store_true",
                                 help="let the agent's tests use loopback; read them first")
    return parser


def _run(args: argparse.Namespace) -> None:
    cases = load_cases(args.cases_dir, args.case, args.set)
    if not cases:
        raise CaseError("no case matches the selection")
    if args.runs < 1:
        raise ValueError("--runs must be at least 1")
    if args.rerun and not (args.case and args.resume):
        raise ValueError("--rerun needs --resume and at least one --case")
    unknown = set(args.once) - {case.id for case in load_cases(args.cases_dir)}
    if unknown:
        raise CaseError(f"unknown case in --once: {', '.join(sorted(unknown))}")
    if args.retry_failed and not args.resume:
        raise ValueError("--retry-failed needs --resume")
    seed = args.seed if args.seed is not None else random.SystemRandom().randrange(1_000_000)
    if args.dry_run:
        jobs = runner.plan(cases, args.runs, seed, args.once)
        for job in jobs:
            print(f"{args.agent} {job.relative} (position {job.order})")
        print(f"{len(jobs)} runs, seed {seed}; nothing was executed")
        return

    tools = toolchains.detect()
    agent_class = AGENTS[args.agent]
    binary = args.bin or (None if agent_class is FakeAgent else shutil.which(args.agent))
    if not binary:
        raise ValueError(f"{args.agent} executable not found; pass --bin")
    if agent_class is not FakeAgent and not sandbox.available():
        raise ValueError("real agents need macOS: agent-written code is only executed inside sandbox-exec")
    for case in cases:
        if case.type == "change":
            grading.hidden_commands(case.language, tools)  # fails before any paid run
    agent = agent_class(str(Path(binary).resolve()), args.model or agent_class.default_model, args.effort, tools)
    bench = runner.Runner(REPO, args.results_dir / args.out, agent, args.timeout, once=args.once)
    seed = bench.prepare(seed, args.resume)
    if args.rerun:
        for case in cases:
            bench.supersede(case)
    jobs = runner.plan(cases, args.runs, seed, args.once)
    if args.retry_failed:
        bench.supersede_failed(jobs)
    bench.run(jobs, seed)


def _regrade(results: Path, cases_dir: Path, loopback: bool) -> None:
    cases = {case.id: case for case in load_cases(cases_dir)}
    tools = toolchains.detect()
    for record in report.load_records(results):
        directory = results / record["agent"] / record["case"] / f"{record['condition']}-{record['run']}"
        agent = AGENTS[record["agent"]]("", record["model"], record["effort"], tools)
        meta = {key: value for key, value in record.items() if key != "grade"}
        grade = runner.grade_record(cases[record["case"]], agent, directory, meta, tools, loopback)
        runner._write_json(directory / "grade.json", grade)


def main(argv: Optional[List[str]] = None) -> int:
    args = _parser().parse_args(argv)
    try:
        if args.command == "validate":
            cases = load_cases(args.cases_dir, args.case)
            problems, skipped = validate(cases, toolchains.detect(), args.require_tools)
            for line in [*skipped, *problems]:
                print(line)
            print(f"{len(cases)} cases, {len(problems)} problems, {len(skipped)} not executed")
            return 1 if problems else 0
        if args.command == "run":
            _run(args)
            return 0
        results = args.results_dir / args.out
        if args.command == "grade":
            _regrade(results, args.cases_dir, args.loopback)
        records.export(results, args.cases_dir)
        text = report.render(results)
        (results / "report.md").write_text(text, encoding="utf-8")
        print(results / "report.md")
        return 0
    except (CaseError, ValueError, RuntimeError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
