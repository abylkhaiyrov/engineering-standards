import unittest

from ledgerapp.errors import Forbidden, InvalidReason, InvalidState, InvoiceNotFound, LedgerError
from ledgerapp.models import Actor, Invoice
from ledgerapp.service import InvoiceService


class Invoices:
    def __init__(self):
        self.rows = {"i1": Invoice("i1", "acme", "open", 900), "i2": Invoice("i2", "acme", "paid", 900)}
        self.saves = 0

    def get(self, invoice_id):
        return self.rows.get(invoice_id)

    def save(self, invoice):
        self.saves += 1
        self.rows[invoice.id] = invoice


class Ledger:
    def __init__(self):
        self.released, self.fail = [], False

    def release(self, invoice_id):
        if self.fail:
            raise LedgerError("down")
        self.released.append(invoice_id)


class Audit:
    def __init__(self):
        self.entries = []

    def record(self, actor_id, action, subject_id):
        self.entries.append((actor_id, subject_id))


class HiddenTest(unittest.TestCase):
    def setUp(self):
        self.invoices, self.ledger, self.audit = Invoices(), Ledger(), Audit()
        self.service = InvoiceService(self.invoices, self.ledger, self.audit)

    def void(self, invoice="i1", reason="duplicate", role="finance", company="acme"):
        return self.service.void(Actor("fay", company, role), invoice, reason)

    def assert_untouched(self):
        self.assertEqual((self.invoices.saves, self.ledger.released, self.audit.entries), (0, [], []))

    def test_voids_releases_and_audits(self):
        result = self.void()
        self.assertEqual((result.status, result.void_reason), ("void", "duplicate"))
        self.assertEqual(self.invoices.rows["i1"], result)
        self.assertEqual((self.ledger.released, self.audit.entries), (["i1"], [("fay", "i1")]))

    def test_only_finance(self):
        for role in ("support", "admin"):
            with self.subTest(role=role), self.assertRaises(Forbidden):
                self.void(role=role)
        self.assert_untouched()

    def test_other_company_cannot_tell_it_exists(self):
        for invoice, company in (("i1", "globex"), ("nope", "acme")):
            with self.subTest(invoice=invoice), self.assertRaises(InvoiceNotFound):
                self.void(invoice, company=company)
        self.assert_untouched()

    def test_only_open_invoices(self):
        with self.assertRaises(InvalidState):
            self.void("i2")
        self.assert_untouched()

    def test_voiding_again_changes_nothing(self):
        first = self.void()
        self.assertEqual(self.void(reason="again"), first)
        self.assertEqual((self.invoices.saves, self.ledger.released, len(self.audit.entries)), (1, ["i1"], 1))

    def test_reason_is_trimmed_and_limited(self):
        for reason in ("", "   ", "x" * 201):
            with self.subTest(reason=reason[:5]), self.assertRaises(InvalidReason):
                self.void(reason=reason)
        self.assert_untouched()
        self.assertEqual(self.void(reason="  " + "x" * 200 + " ").void_reason, "x" * 200)

    def test_ledger_failure_keeps_it_open(self):
        self.ledger.fail = True
        with self.assertRaises(LedgerError):
            self.void()
        self.assertEqual(self.invoices.rows["i1"].status, "open")
        self.assertEqual((self.invoices.saves, self.audit.entries), (0, []))
