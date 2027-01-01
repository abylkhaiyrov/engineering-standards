import unittest

from support import BENCHMARKS

import summary


class ReadmeResultsTest(unittest.TestCase):
    def test_page_matches_the_raw_records(self):
        page = summary.PAGE.read_text(encoding="utf-8")
        self.assertEqual(summary.render(page, BENCHMARKS / "results/full"), page,
                         "run: python3 benchmarks/summary.py")


if __name__ == "__main__":
    unittest.main()
