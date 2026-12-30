import unittest

from support import BENCHMARKS

import summary


class ReadmeResultsTest(unittest.TestCase):
    def test_readme_matches_the_raw_records(self):
        readme = summary.README.read_text(encoding="utf-8")
        self.assertEqual(summary.render(readme, BENCHMARKS / "results/full"), readme,
                         "run: python3 benchmarks/summary.py")


if __name__ == "__main__":
    unittest.main()
