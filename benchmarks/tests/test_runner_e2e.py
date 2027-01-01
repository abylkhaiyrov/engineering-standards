import contextlib
import getpass
import io
import json
import os
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from support import BENCHMARKS, change_case, review_case

import run
from bench import report, runner

FAKE = str(BENCHMARKS / "tests/fake_agent.py")


class RunnerEndToEndTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.cases = self.root / "cases"
        review_case(self.cases)
        review_case(self.cases, "clean", defects=[])
        self.solution = change_case(self.cases) / "solution"
        self.private = self.root / "private.txt"
        self.private.write_text("PRIVATE-DATA")

    def invoke(self, *arguments, mode="good"):
        env = {"FAKE_MODE": mode, "FAKE_SOLUTION": str(self.solution), "FAKE_PRIVATE": str(self.private)}
        output = io.StringIO()
        with mock.patch.dict(os.environ, env), contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            code = run.main(["--cases-dir", str(self.cases), "--results-dir", str(self.root / "results"), *arguments])
        return code, output.getvalue()

    def fake_run(self, *extra, mode="good", out="t"):
        return self.invoke("run", "--agent", "fake", "--bin", FAKE, "--out", out, "--seed", "1", *extra, mode=mode)

    def record(self, relative, name="meta.json", out="t"):
        return json.loads((self.root / "results" / out / "fake" / relative / name).read_text())

    def test_runs_grades_and_reports_both_conditions(self):
        code, output = self.fake_run("--runs", "2")
        self.assertEqual(code, 0, output)
        for condition in ("baseline", "skill"):
            planted = self.record(f"planted/{condition}-2", "grade.json")
            self.assertEqual((planted["found"], len(planted["duplicates"])), (1, 1))
            self.assertEqual(len(self.record(f"clean/{condition}-1", "grade.json")["false_positives"]), 2)
            self.assertEqual(self.record(f"double/{condition}-1", "grade.json")["passed"], ["test_doubles", "test_rejects_text"])
            meta = self.record(f"double/{condition}-1")
            self.assertEqual((meta["status"], meta["changed"], meta["skill_loaded"]),
                             ("completed", ["app.py"], condition == "skill"))
        self.assertEqual({self.record(f"planted/{c}-1")["order"] for c in ("baseline", "skill")}, {1, 2})
        prompted = self.record("double/tests-prompt-1")
        self.assertEqual((prompted["status"], prompted["skill_loaded"]), ("completed", False))
        self.assertFalse((self.root / "results/t/fake/planted/tests-prompt-1").exists())
        code, output = self.invoke("report", "--out", "t")
        report = (self.root / "results/t/report.md").read_text()
        self.assertEqual(code, 0, output)
        for text in ("2/2 (100%)", "4/4 (100%)", "Holdout cases", "Development cases", "No statistical significance",
                     "### Change cases, three conditions", "Median duration per run, s", "### Timeouts and failed runs"):
            self.assertIn(text, report)

    def test_gives_each_condition_its_own_instructions(self):
        self.fake_run("--case", "double")
        seen = {}
        for condition in ("baseline", "skill", "tests-prompt"):
            first = (self.root / f"results/t/fake/double/{condition}-1/output.jsonl").read_text().splitlines()[0]
            seen[condition] = json.loads(first)["instructions"]
        self.assertEqual(seen["baseline"], "")
        self.assertEqual(seen["tests-prompt"], "Write unit and end-to-end tests for every behavior change.\n")
        self.assertIn("`engineering-standards` skill", seen["skill"])

    def test_runs_a_case_named_once_in_the_first_round_only(self):
        code, output = self.fake_run("--runs", "3", "--once", "planted")
        self.assertEqual(code, 0, output)
        rounds = sorted(p.parent.relative_to(self.root / "results/t/fake").as_posix()
                        for p in (self.root / "results/t/fake").glob("p*/*/meta.json"))
        self.assertEqual(rounds, ["planted/baseline-1", "planted/skill-1"])
        self.assertTrue((self.root / "results/t/fake/clean/skill-3/meta.json").is_file())
        code, output = self.fake_run("--runs", "3", "--resume")
        self.assertIn("once", output)
        self.assertEqual(self.fake_run("--once", "nope", out="u")[0], 2)

    def test_records_failures_without_dropping_them(self):
        for mode, status in (("crash", "failed"), ("timeout", "timeout")):
            with self.subTest(mode=mode):
                code, output = self.fake_run("--case", "planted", "--timeout", "3", mode=mode, out=mode)
                self.assertEqual(code, 0, output)
                self.assertEqual(self.record("planted/baseline-1", out=mode)["status"], status)
                self.assertEqual(self.record("planted/skill-1", "grade.json", out=mode)["found"], 0)

    def test_stops_after_consecutive_failures(self):
        code, output = self.fake_run(mode="crash")
        self.assertEqual((code, "3 runs failed in a row" in output), (2, True), output)
        self.assertEqual(len(list((self.root / "results").rglob("meta.json"))), 3)

    def test_records_malformed_and_empty_reviews(self):
        self.fake_run("--case", "planted", mode="malformed")
        self.assertIn("not JSON", self.record("planted/skill-1", "grade.json")["malformed"])
        self.fake_run("--case", "planted", mode="empty", out="empty")
        grade = self.record("planted/skill-1", "grade.json", out="empty")
        self.assertEqual((grade["malformed"], grade["found"]), (None, 0))

    def test_fails_hidden_tests_when_nothing_changed(self):
        self.fake_run("--case", "double", mode="empty")
        grade = self.record("double/skill-1", "grade.json")
        self.assertEqual(grade["passed"], [])
        self.assertIn("<grade>/tree", grade["output"])

    def test_stops_when_the_baseline_can_see_the_skill(self):
        code, output = self.fake_run("--case", "planted", mode="leak")
        self.assertEqual(code, 2)
        self.assertIn("visible in the baseline", output)

    def test_keeps_private_data_out_of_the_records(self):
        self.fake_run("--case", "double", mode="symlink")
        saved = "".join(p.read_text() for p in (self.root / "results").rglob("*") if p.is_file())
        self.assertNotIn("PRIVATE-DATA", saved)
        self.assertNotIn(str(Path.home()), saved)
        self.assertNotIn("rate_limit_event", saved)
        self.assertNotRegex(saved, rf"\b{getpass.getuser()}\b")
        self.assertEqual(self.record("double/skill-1")["skipped_files"], ["stolen.txt"])

    def test_resumes_and_reruns_without_losing_results(self):
        self.fake_run("--case", "planted")
        code, output = self.fake_run("--case", "planted")
        self.assertEqual((code, "--resume" in output), (2, True))
        code, output = self.fake_run("--case", "planted", "--resume")
        self.assertEqual((code, output.count("already recorded")), (0, 2))
        code, output = self.fake_run("--case", "planted", "--resume", "--effort", "high")
        self.assertIn("effort", output)
        (self.cases / "planted/case.json").write_text((self.cases / "planted/case.json").read_text() + "\n")
        code, output = self.fake_run("--case", "planted", "--resume")
        self.assertIn("--rerun", output)
        code, output = self.fake_run("--case", "planted", "--resume", "--rerun")
        self.assertEqual(code, 0, output)
        self.assertEqual(len(list((self.root / "results/t/fake/superseded").glob("planted-*/*/meta.json"))), 2)

    def test_retries_only_failed_pairs_and_keeps_the_old_records(self):
        self.fake_run("--runs", "2", "--case", "planted")
        meta_path = self.root / "results/t/fake/planted/skill-2/meta.json"
        meta = json.loads(meta_path.read_text())
        meta_path.write_text(json.dumps({**meta, "status": "failed"}))
        code, output = self.fake_run("--runs", "2", "--case", "planted", "--resume", "--retry-failed")
        self.assertEqual((code, output.count("already recorded")), (0, 2), output)
        self.assertEqual(self.record("planted/skill-2")["status"], "completed")
        old = sorted(p.parent.name for p in (self.root / "results/t/fake/superseded").glob("planted-*/*/meta.json"))
        self.assertEqual(old, ["baseline-2", "skill-2"])
        self.invoke("report", "--out", "t")
        self.assertIn("holding 2 runs, 1 of them failed", (self.root / "results/t/report.md").read_text())

    def test_does_not_retry_timeouts(self):
        self.fake_run("--case", "planted", "--timeout", "3", mode="timeout")
        code, output = self.fake_run("--case", "planted", "--timeout", "3", "--resume", "--retry-failed")
        self.assertEqual((code, output.count("already recorded")), (0, 2), output)

    def test_reports_overhead_from_paired_rounds_only(self):
        def record(case, condition, tokens, seconds):
            usage = None if tokens is None else {"input": tokens, "cached_input": tokens // 2, "output": tokens // 10}
            return {"case": case, "run": 1, "condition": condition, "type": "review", "holdout": False,
                    "usage": usage, "duration_s": seconds, "cost_usd": None}

        table = report._overhead([
            record("a", "baseline", 100, 10), record("a", "skill", 150, 20),
            record("b", "baseline", 900, 90), record("b", "skill", None, 600),
        ])
        self.assertIn("| All | 1 | 100 -> 150 (+50%) | 50 -> 75 (+50%) | 10 -> 15 (+50%) | 10 -> 20 (+100%) | - |", table)
        self.assertNotIn("Change", table)

    def test_regrades_from_raw_data(self):
        self.fake_run()
        grade = self.root / "results/t/fake/double/skill-1/grade.json"
        original = json.loads(grade.read_text())["passed"]
        grade.write_text("{}")
        code, output = self.invoke("grade", "--out", "t")
        self.assertEqual((code, json.loads(grade.read_text())["passed"]), (0, original), output)

    def test_reports_from_the_compact_records_alone(self):
        self.fake_run()
        self.fake_run("--case", "planted", "--resume", "--rerun")
        self.invoke("report", "--out", "t")
        results = self.root / "results/t"
        report_text = (results / "report.md").read_text()
        self.assertIn("holding 2 runs", report_text)
        runs = (results / "runs.jsonl").read_text()
        self.assertEqual(len(runs.splitlines()), 9)
        for raw in ("session_id", str(Path.home()), "rate_limit"):
            self.assertNotIn(raw, runs)
        shutil.rmtree(results / "fake")
        code, output = self.invoke("report", "--out", "t")
        self.assertEqual((code, (results / "report.md").read_text()), (0, report_text), output)

    def test_keeps_compact_records_when_raw_ones_are_partial(self):
        self.fake_run()
        self.invoke("report", "--out", "t")
        before = (self.root / "results/t/runs.jsonl").read_text()
        shutil.rmtree(self.root / "results/t/fake/double")
        code, output = self.invoke("report", "--out", "t")
        self.assertEqual((code, "incomplete" in output), (2, True), output)
        self.assertEqual((self.root / "results/t/runs.jsonl").read_text(), before)

    def test_dry_run_executes_nothing(self):
        code, output = self.fake_run("--dry-run", "--runs", "3", "--set", "holdout")
        self.assertEqual((code, "9 runs" in output), (0, True))
        self.assertFalse((self.root / "results").exists())

    def test_refuses_instructions_above_the_workspace(self):
        (self.root / "CLAUDE.md").write_text("x")
        with self.assertRaises(runner.IsolationError):
            runner.check_outside(self.root / "w" / "ws")


if __name__ == "__main__":
    unittest.main()
