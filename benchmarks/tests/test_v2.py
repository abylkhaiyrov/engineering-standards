import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from support import FINDING, change_case, review_case, write

from bench import criteria, grading, sources, toolchains
from bench.cases import CaseError, load_case
from bench.validate import validate

BROKEN = [("doubles-wrong", "value * 2", "value * 3"), ("accepts-text", "raise TypeError", "return value * 2"),
          ("off-by-one", "value * 2", "value * 2 + 1"), ("returns-value", "value * 2\n", "value\n"),
          ("negates", "value * 2", "value * -2")]
GOOD_TEST = (
    "import unittest\nfrom app import double\n\n\nclass T(unittest.TestCase):\n"
    "    def test_value(self):\n        self.assertEqual(double(5), 10)\n\n"
    "    def test_text(self):\n        with self.assertRaises(TypeError):\n            double('a')\n")


def versions(entries=BROKEN):
    return {"versions": [{"name": n, "edits": [{"file": "app.py", "old": o, "new": new}]} for n, o, new in entries]}


class Base(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name).resolve()
        self.tools = toolchains.detect()

    def mutated(self, entries=BROKEN):
        path = change_case(self.root)
        write(path, {"broken.json": versions(entries)})
        return load_case(path)


class AgentTestGradingTest(Base):
    def grade(self, files, case=None):
        changed = self.root / "changed"
        write(changed, files)
        scratch = self.root / "scratch"
        return grading.grade_agent_tests(case or self.mutated(), changed, [], scratch, self.tools, sandboxed=False)

    def test_counts_the_broken_versions_the_tests_catch(self):
        result = self.grade({"tests/test_app.py": GOOD_TEST, "app.py": "def double(value):\n    return 0\n"})
        self.assertEqual((result["valid"], len(result["caught"]), result["total"]), (True, 5, 5))

    def test_a_suite_may_import_its_neighbours_relatively(self):
        test = GOOD_TEST.replace("import double\n", "import double\nfrom .fakes import TEXT\n").replace("'a'", "TEXT")
        result = self.grade({"test/test_app.py": test, "test/fakes.py": "TEXT = 'a'\n"})
        self.assertEqual((result["valid"], len(result["caught"])), (True, 5), result["output"])

    def test_a_suite_that_fails_on_correct_code_catches_nothing(self):
        result = self.grade({"test_app.py": GOOD_TEST.replace("10)", "11)")})
        self.assertEqual((result["valid"], result["caught"]), (False, []))

    def test_no_tests_catch_nothing(self):
        result = self.grade({"app.py": "x = 1\n"})
        self.assertEqual((result["valid"], result["caught"], result["test_files"]), (True, [], []))


class MutantValidationTest(Base):
    def test_accepts_versions_the_hidden_tests_notice(self):
        self.assertEqual(validate([self.mutated()], self.tools, True), ([], []))

    def test_rejects_a_version_the_hidden_tests_miss(self):
        entries = BROKEN[:4] + [("harmless", "value * 2", "2 * value")]
        problems, _ = validate([self.mutated(entries)], self.tools, True)
        self.assertIn("do not notice", " ".join(problems))

    def test_rejects_an_edit_that_does_not_apply(self):
        with self.assertRaises(CaseError):
            validate([self.mutated(BROKEN[:4] + [("nowhere", "missing text", "x")])], self.tools, True)

    def test_needs_exactly_five_versions(self):
        with self.assertRaisesRegex(CaseError, "needs 5"):
            self.mutated(BROKEN[:4])


class DefectMatchingTest(Base):
    def grade(self, defect, **finding):
        case = load_case(review_case(self.root, defects=[defect]))
        return grading.grade_review(case, [{**FINDING, **finding}])

    def test_accepts_any_listed_category_and_location(self):
        defect = {"categories": ["ssrf", "sql-injection"], "locations": [
            {"file": "app.py", "lines": [1, 1]}, {"file": "app.py", "lines": [15, 16]}]}
        self.assertEqual(self.grade(defect, line=16)["found"], 1)

    def test_keywords_separate_the_defect_from_other_remarks(self):
        defect = {"categories": ["other"], "keywords": "hang|timeout", "locations": [{"file": "app.py", "lines": [5, 6]}]}
        self.assertEqual(self.grade(defect, category="other", explanation="The call can hang.")["found"], 1)
        missed = self.grade(defect, category="other", explanation="No tests.")
        self.assertEqual((missed["found"], len(missed["manual"])), (0, 1))

    def test_other_needs_keywords(self):
        with self.assertRaises(CaseError):
            load_case(review_case(self.root, defects=[{"category": "other", "locations": [{"file": "app.py", "lines": [1, 1]}]}]))


class CriteriaTest(unittest.TestCase):
    def record(self, condition, found=0, caught=0, noise=0, tokens=100, holdout=False, case="a"):
        planted = {"case": case, "run": 1, "condition": condition, "type": "review", "clean_case": False,
                   "holdout": holdout, "usage": {"input": tokens}, "grade": {"found": found, "expected": 2}}
        clean = {**planted, "case": case + "c", "clean_case": True, "grade": {"false_positives": [{}] * noise}}
        change = {**planted, "case": case + "m", "type": "change",
                  "grade": {"mutants": {"caught": ["x"] * caught, "total": 5}}}
        return [planted, clean, change]

    def test_passes_when_every_criterion_holds(self):
        rows, passed = criteria.evaluate(self.record("baseline", caught=1) + self.record("skill", caught=2, tokens=125))
        self.assertEqual((passed, [r[-1] for r in rows]), (True, ["pass"] * 3))

    def test_reports_each_failure(self):
        for change in ({"caught": 1}, {"caught": 2, "noise": 1}, {"caught": 2, "tokens": 126}):
            with self.subTest(change=change):
                rows, passed = criteria.evaluate(self.record("baseline", caught=1) + self.record("skill", **change))
                self.assertEqual((passed, sum(r[-1] == "FAIL" for r in rows)), (False, 1))

    def test_a_gain_that_holdout_does_not_show_is_not_a_benefit(self):
        records = [*self.record("baseline"), *self.record("skill", found=1),
                   *self.record("baseline", holdout=True, case="h"), *self.record("skill", holdout=True, case="h")]
        rows, passed = criteria.evaluate(records)
        self.assertEqual((passed, [r[-1] for r in rows if r[1] == "holdout"][0]), (False, "FAIL"))


    def three(self, prompted, skill, holdout=False, case="a"):
        records = []
        for condition, caught in (("baseline", 0), ("tests-prompt", prompted), ("skill", skill)):
            records += [r for r in self.record(condition, caught=caught, holdout=holdout, case=case)
                        if r["type"] == "change"]
        return records

    def test_tests_are_confirmed_only_above_the_one_line_prompt(self):
        for skill, expected, word in ((4, True, "more"), (3, False, "equal"), (2, False, "fewer")):
            with self.subTest(skill=skill):
                rows, confirmed = criteria.tests_verdict(self.three(3, skill))
                self.assertEqual((confirmed, rows), (expected, [["all", "0/5", "3/5", f"{skill}/5", word]]))

    def test_the_holdout_row_does_not_change_the_verdict(self):
        rows, confirmed = criteria.tests_verdict([*self.three(1, 5), *self.three(2, 2, holdout=True, case="h")])
        self.assertEqual((confirmed, [r[-1] for r in rows]), (True, ["more", "equal"]))

    def test_a_third_condition_does_not_change_the_baseline_criteria(self):
        two = self.record("baseline", caught=1) + self.record("skill", caught=2, tokens=125)
        extra = [r for r in self.record("tests-prompt", caught=5, tokens=900) if r["type"] == "change"]
        self.assertEqual(criteria.evaluate(two + extra), criteria.evaluate(two))


class SourceTest(Base):
    def test_exports_the_pinned_commit_without_later_files(self):
        origin = self.root / "origin"
        write(origin, {"app.swift": "let a = 1\n"})

        def git(*arguments):
            return subprocess.run(["git", "-C", str(origin), "-c", "user.name=t", "-c", "user.email=t@example.com",
                                   *arguments], check=True, capture_output=True, text=True).stdout.strip()

        git("init", "-q")
        git("add", "-A")
        git("commit", "-qm", "first")
        commit = git("rev-parse", "HEAD")
        write(origin, {"known-findings.md": "secret answers"})
        git("add", "-A")
        git("commit", "-qm", "second")
        case = review_case(self.root / "cases", "pinned", source={"git": str(origin), "commit": commit},
                           language="swift", defects=[{"category": "ssrf", "locations": [{"file": "app.swift", "lines": [1, 1]}]}])
        loaded = load_case(case)
        sources.fetch(loaded)
        self.assertEqual(sorted(p.name for p in loaded.workspace.rglob("*")), ["app.swift"])
