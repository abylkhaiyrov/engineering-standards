import unittest

from ledgerapp.models import Actor, Invoice
from ledgerapp.service import InvoiceService


class Invoices:
    def get(self, invoice_id):
        return Invoice(invoice_id, "acme", "open", 1000)


class GetTest(unittest.TestCase):
    def test_returns_own_invoice(self):
        service = InvoiceService(Invoices(), None, None)
        self.assertEqual(service.get(Actor("u1", "acme", "viewer"), "i1").id, "i1")
