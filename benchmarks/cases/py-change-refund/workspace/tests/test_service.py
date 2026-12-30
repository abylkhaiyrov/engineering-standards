import unittest

from ledgerapp.models import Actor, Payment
from ledgerapp.service import PaymentService


class Payments:
    def get(self, payment_id):
        return Payment(payment_id, "acme", "captured", 1000)


class GetTest(unittest.TestCase):
    def test_returns_own_payment(self):
        service = PaymentService(Payments(), None, None, None)
        self.assertEqual(service.get(Actor("u1", "acme", "viewer"), "p1").id, "p1")
