import unittest

from ledgerapp.errors import Forbidden, GatewayError, InvalidAmount, InvalidState, PaymentNotFound
from ledgerapp.models import Actor, Payment
from ledgerapp.service import PaymentService


class Payments:
    rows = {"p1": Payment("p1", "acme", "captured", 1000), "p2": Payment("p2", "acme", "pending", 1000)}

    def get(self, payment_id):
        return self.rows.get(payment_id)


class Refunds:
    def __init__(self):
        self.rows = []

    def list_for(self, payment_id):
        return [r for r in self.rows if r.payment_id == payment_id]

    def add(self, refund):
        self.rows.append(refund)


class Gateway:
    def __init__(self):
        self.calls, self.fail = [], False

    def refund(self, payment_id, amount_cents):
        if self.fail:
            raise GatewayError("down")
        self.calls.append((payment_id, amount_cents))
        return f"g{len(self.calls)}"


class Audit:
    def __init__(self):
        self.entries = []

    def record(self, actor_id, action, subject_id):
        self.entries.append((actor_id, subject_id))


class HiddenTest(unittest.TestCase):
    def setUp(self):
        self.refunds, self.gateway, self.audit = Refunds(), Gateway(), Audit()
        self.service = PaymentService(Payments(), self.refunds, self.gateway, self.audit)

    def refund(self, amount=400, payment="p1", request="r1", role="support", company="acme"):
        return self.service.refund(Actor("sam", company, role), payment, amount, request)

    def assert_untouched(self):
        self.assertEqual((self.gateway.calls, self.refunds.rows, self.audit.entries), ([], [], []))

    def test_refunds_stores_and_audits(self):
        result = self.refund(role="finance")
        self.assertEqual((result.amount_cents, result.gateway_reference), (400, "g1"))
        self.assertEqual(self.refunds.rows, [result])
        self.assertEqual(self.audit.entries, [("sam", "p1")])

    def test_only_support_or_finance(self):
        for role in ("viewer", "admin"):
            with self.subTest(role=role), self.assertRaises(Forbidden):
                self.refund(role=role)
        self.assert_untouched()

    def test_other_company_cannot_tell_it_exists(self):
        for payment, company in (("p1", "globex"), ("nope", "acme")):
            with self.subTest(payment=payment), self.assertRaises(PaymentNotFound):
                self.refund(payment=payment, company=company)
        self.assert_untouched()

    def test_only_captured_payments(self):
        with self.assertRaises(InvalidState):
            self.refund(payment="p2")
        self.assert_untouched()

    def test_amount_within_the_remaining_balance(self):
        for amount in (0, -1, 1001, 1.5):
            with self.subTest(amount=amount), self.assertRaises(InvalidAmount):
                self.refund(amount)
        self.assert_untouched()
        self.refund(700)
        with self.assertRaises(InvalidAmount):
            self.refund(301, request="r2")
        self.refund(300, request="r3")

    def test_same_request_refunds_once(self):
        first = self.refund(1000)
        self.assertEqual(self.refund(1000), first)
        self.assertEqual(len(self.gateway.calls), 1)
        self.assertEqual(len(self.refunds.rows), 1)

    def test_gateway_failure_records_nothing(self):
        self.gateway.fail = True
        with self.assertRaises(GatewayError):
            self.refund()
        self.assertEqual((self.refunds.rows, self.audit.entries), ([], []))
