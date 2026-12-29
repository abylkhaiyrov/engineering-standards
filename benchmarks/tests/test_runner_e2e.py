import contextlib
import getpass
import io
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from support import BENCHMARKS, change_case, review_case

import run
from bench import runner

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
        code, output = self.invoke("report", "--out", "t")
        report = (self.root / "results/t/report.md").read_text()
        self.assertEqual(code, 0, output)
        for text in ("2/2 (100%)", "4/4 (100%)", "Holdout cases", "Development cases", "No statistical significance"):
            self.assertIn(text, report)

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
        self.assertEqual(self.record("double/skill-1", "grade.json")["passed"], [])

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

    def test_regrades_from_raw_data(self):
        self.fake_run()
        grade = self.root / "results/t/fake/double/skill-1/grade.json"
        original = json.loads(grade.read_text())["passed"]
        grade.write_text("{}")
        code, output = self.invoke("grade", "--out", "t")
        self.assertEqual((code, json.loads(grade.read_text())["passed"]), (0, original), output)

    def test_dry_run_executes_nothing(self):
        code, output = self.fake_run("--dry-run", "--runs", "3", "--set", "holdout")
        self.assertEqual((code, "6 runs" in output), (0, True))
        self.assertFalse((self.root / "results").exists())

    def test_refuses_instructions_above_the_workspace(self):
        (self.root / "CLAUDE.md").write_text("x")
        with self.assertRaises(runner.IsolationError):
            runner.check_outside(self.root / "w" / "ws")


if __name__ == "__main__":
    unittest.main()
