import unittest
from datetime import datetime

from coupons import Coupon, redeem


class Repo:
    def find(self, code):
        return Coupon(code, 10, datetime(2030, 1, 1))

    def mark_used(self, code, user_id):
        return True


class RedeemTest(unittest.TestCase):
    def test_applies_the_discount(self):
        self.assertEqual(redeem("SAVE10", "u1", 1000, Repo(), datetime(2026, 1, 1)), 900)
