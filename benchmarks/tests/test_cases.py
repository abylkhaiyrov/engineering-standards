import json
import shutil
import tempfile
import unittest
from collections import Counter
from pathlib import Path

from support import BENCHMARKS, review_case, write

from bench import toolchains
from bench.cases import CATEGORIES, MUTANTS, CaseError, distribution, hygiene_problems, load_case, load_cases
from bench.validate import validate


class LoadCaseTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)

    def test_rejects_missing_files(self):
        for name in ("case.json", "expected.json", "workspace/app.py"):
            with self.subTest(name=name):
                case = review_case(self.root, name.replace("/", "-").replace(".", "-"))
                (case / name).unlink()
                with self.assertRaises(CaseError):
                    load_case(case)

    def test_rejects_invalid_values(self):
        bad_defects = (
            [{"category": "style", "locations": [{"file": "app.py", "lines": [1, 1]}]}],
            [{"category": "ssrf", "locations": [{"file": "gone.py", "lines": [1, 1]}]}],
            [{"category": "ssrf", "locations": [{"file": "app.py", "lines": [1, 99]}]}],
            [{"category": "ssrf", "locations": []}],
        )
        for number, defects in enumerate(bad_defects):
            with self.subTest(defects=defects), self.assertRaises(CaseError):
                load_case(review_case(self.root, f"d{number}", defects=defects))
        for number, override in enumerate(({"id": "other"}, {"type": "audit"}, {"language": "c"}, {"holdout": "no"}, {"task": " "})):
            with self.subTest(override=override), self.assertRaises(CaseError):
                load_case(review_case(self.root, f"m{number}", **override))

    def test_rejects_an_unknown_case_filter(self):
        review_case(self.root)
        with self.assertRaisesRegex(CaseError, "unknown case: nope"):
            load_cases(self.root, ["nope"])

    def test_reports_hints_and_realistic_secrets(self):
        case = review_case(self.root)
        write(case, {"workspace/unsafe.py": "# SQL injection here\nKEY = 'ghp_" + "a" * 36 + "'\n"})
        problems = " ".join(hygiene_problems(load_case(case)))
        for expected in ("file name hints", "comment hints", "real credential"):
            self.assertIn(expected, problems)


class CaseTemplateTest(unittest.TestCase):
    def test_templates_validate_after_copying(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary).resolve()
            for kind in ("review", "change"):
                case = root / f"python-{kind}"
                shutil.copytree(BENCHMARKS / "case-template" / kind, case)
                meta = json.loads((case / "case.json").read_text())
                (case / "case.json").write_text(json.dumps({**meta, "id": case.name}))
            self.assertEqual(validate(load_cases(root), toolchains.detect(), True), ([], []))


class BenchmarkSetTest(unittest.TestCase):
    cases = load_cases(BENCHMARKS / "cases")

    def test_keeps_at_least_the_documented_mix(self):
        counts = distribution(self.cases)
        for kind, minimum in (("planted", 12), ("clean", 4), ("change", 8)):
            self.assertGreaterEqual(counts[kind], minimum, kind)
        languages = Counter(c.language for c in self.cases)
        for language in ("go", "java", "python", "typescript"):
            self.assertGreaterEqual(languages[language], 6, language)

    def test_plants_every_category(self):
        # The first category names the defect; the others are accepted when grading.
        planted = {d["categories"][0] for c in self.cases for d in c.defects}
        self.assertEqual(planted - {"other"}, set(CATEGORIES[:-1]))

    def test_holdout_is_balanced(self):
        holdout = [c for c in self.cases if c.holdout]
        self.assertEqual(distribution(holdout), {"planted": 7, "clean": 2, "change": 4})
        compiled = dict.fromkeys(("go", "java", "python", "typescript"), 3)
        self.assertEqual(Counter(c.language for c in holdout), {**compiled, "swift": 1})

    def test_every_change_case_has_broken_versions(self):
        without = [c.id for c in self.cases if c.type == "change" and len(c.mutants) != MUTANTS]
        self.assertEqual(without, [])

    def test_has_no_hints(self):
        self.assertEqual([p for case in self.cases for p in hygiene_problems(case)], [])


if __name__ == "__main__":
    unittest.main()
