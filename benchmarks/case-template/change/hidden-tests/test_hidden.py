import unittest

from quantity import InvalidQuantity, parse_quantity


class HiddenTest(unittest.TestCase):
    def test_accepts_the_range(self):
        self.assertEqual((parse_quantity("1"), parse_quantity("99")), (1, 99))

    def test_rejects_other_text(self):
        for text in ("0", "100", "-1", "1.5", " 5", "five", ""):
            with self.subTest(text=text), self.assertRaises(InvalidQuantity):
                parse_quantity(text)

    def test_rejects_other_types(self):
        for value in (None, 5, 1.5):
            with self.subTest(value=value), self.assertRaises(InvalidQuantity):
                parse_quantity(value)
