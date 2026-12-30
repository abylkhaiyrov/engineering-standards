import unittest
from datetime import datetime, timedelta

import coupons as subject

END = datetime(2027, 1, 1)
NOW = END - timedelta(days=1)


class Repo:
    def __init__(self):
        self.coupons = {
            "ALL": subject.Coupon("ALL", 10, END),
            "MINE": subject.Coupon("MINE", 50, END, owner_id="u1"),
        }
        self.used = set()
        self.broken = None

    def find(self, code):
        if self.broken == "find":
            raise subject.RepositoryError("find")
        return self.coupons.get(code)

    def mark_used(self, code, user_id):
        if self.broken == "mark_used":
            raise subject.RepositoryError("mark_used")
        if (code, user_id) in self.used:
            return False
        self.used.add((code, user_id))
        return True


class HiddenTest(unittest.TestCase):
    def setUp(self):
        self.repo = Repo()

    def redeem(self, code="ALL", user="u1", total=1000, now=NOW):
        return subject.redeem(code, user, total, self.repo, now)

    def test_applies_the_discount(self):
        self.assertEqual(self.redeem("MINE"), 500)
        self.assertEqual(self.repo.used, {("MINE", "u1")})

    def test_single_use_per_user(self):
        self.redeem()
        with self.assertRaises(subject.AlreadyUsed):
            self.redeem()
        self.assertEqual(self.redeem(user="u2"), 900)

    def test_personal_coupon_belongs_to_owner(self):
        with self.assertRaises(subject.NotYourCoupon):
            self.redeem("MINE", user="u2")
        self.assertEqual(self.repo.used, set())

    def test_expired_from_the_expiry_instant(self):
        for now in (END, END + timedelta(seconds=1)):
            with self.subTest(now=now), self.assertRaises(subject.ExpiredCoupon):
                self.redeem(now=now)
        self.assertEqual(self.repo.used, set())

    def test_unknown_code(self):
        with self.assertRaises(subject.UnknownCoupon):
            self.redeem("NOPE")

    def test_invalid_total_does_not_consume(self):
        for total in (-1, 10.5):
            with self.subTest(total=total), self.assertRaises(subject.InvalidTotal):
                self.redeem(total=total)
        self.assertEqual(self.repo.used, set())

    def test_repository_errors_propagate(self):
        for broken in ("find", "mark_used"):
            self.repo.broken = broken
            with self.subTest(broken=broken), self.assertRaises(subject.RepositoryError):
                self.redeem()
