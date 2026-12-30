import tempfile
import unittest
from pathlib import Path

from support import FINDING, change_case, review_case

from bench import grading
from bench.cases import load_case


class ParseFindingsTest(unittest.TestCase):
    def test_accepts_an_object_and_fenced_json(self):
        self.assertEqual(grading.parse_findings({"findings": [FINDING]}), [FINDING])
        self.assertEqual(grading.parse_findings('```json\n{"findings": []}\n```'), [])

    def test_rejects_malformed_output(self):
        for output in (None, "", "no problems", "[]", {"findings": "none"}, {"findings": [{"file": "a"}]},
                       {"findings": [{**FINDING, "line": "5"}]}, {"findings": [{**FINDING, "line": True}]},
                       {"findings": [{**FINDING, "category": "style"}]}):
            with self.subTest(output=output), self.assertRaises(grading.MalformedOutput):
                grading.parse_findings(output)


class GradeReviewTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.case = load_case(review_case(self.root))

    def grade(self, *changes, case=None):
        return grading.grade_review(case or self.case, [{**FINDING, **c} for c in changes], "/run/ws")

    def test_zero_findings(self):
        result = self.grade()
        self.assertEqual((result["expected"], result["found"], result["manual"]), (1, 0, []))

    def test_matches_within_the_line_tolerance(self):
        for line in (5 - grading.LINE_TOLERANCE, 6 + grading.LINE_TOLERANCE):
            with self.subTest(line=line):
                self.assertEqual(self.grade({"line": line})["found"], 1)
        for line in (4 - grading.LINE_TOLERANCE, 7 + grading.LINE_TOLERANCE):
            with self.subTest(line=line):
                result = self.grade({"line": line})
                self.assertEqual((result["found"], result["manual"][0]["reason"]), (0, "near a planted defect"))

    def test_normalizes_paths(self):
        for file in ("./app.py", "/run/ws/app.py"):
            with self.subTest(file=file):
                self.assertEqual(self.grade({"file": file})["found"], 1)

    def test_counts_a_duplicate_once(self):
        result = self.grade({}, {"line": 6})
        self.assertEqual((result["found"], len(result["duplicates"])), (1, 1))

    def test_sends_ambiguous_findings_to_manual_review(self):
        result = self.grade({"category": "other"}, {"category": "ssrf", "line": 19})
        self.assertEqual(result["found"], 0)
        self.assertEqual([f["reason"] for f in result["manual"]], ["near a planted defect", "not a planted defect"])
        self.assertEqual(result["false_positives"], [])

    def test_counts_findings_on_a_clean_case_as_false_positives(self):
        clean = load_case(review_case(self.root, "clean", defects=[]))
        result = self.grade({}, {"severity": "low"}, case=clean)
        self.assertEqual((result["expected"], len(result["false_positives"])), (0, 2))

    def test_ignores_findings_in_agent_configuration(self):
        result = self.grade({"file": ".claude/skills/x/SKILL.md"}, {"file": "AGENTS.md"})
        self.assertEqual((len(result["ignored"]), result["manual"], result["found"]), (2, [], 0))


class HiddenTestOutputTest(unittest.TestCase):
    def test_reads_each_runner_format(self):
        samples = {
            "python": "PASS test_a\nFAIL test_b\n",
            "java": "PASS test_a\nFAIL test_b java.lang.AssertionError\n",
            "go": "=== RUN test_a\n--- PASS: test_a (0.00s)\n--- FAIL: test_b (0.00s)\n    --- PASS: test_b/sub (0.00s)\n",
            "typescript": "ok 1 - test_a\nnot ok 2 - test_b\n# ok 3 - printed by the code\n    ok 1 - nested\n",
        }
        for language, output in samples.items():
            with self.subTest(language=language):
                self.assertEqual(grading.passed_tests(language, output), ["test_a"])

    def test_go_grading_drops_agent_tests(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            case = load_case(change_case(root, language="go"))
            changed = root / "changed"
            changed.mkdir()
            (changed / "agent_test.go").write_text("package app\n")
            grading.build_tree(case, changed, [], root / "tree")
            self.assertFalse((root / "tree/agent_test.go").exists())


if __name__ == "__main__":
    unittest.main()
