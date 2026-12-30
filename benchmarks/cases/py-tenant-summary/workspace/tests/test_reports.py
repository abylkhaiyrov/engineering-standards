import sqlite3
import unittest

from billing.api import get_overdue, get_summary
from billing.cache import TTLCache
from billing.context import Context
from billing.reports import ReportService
from billing.repository import InvoiceRepository


class ReportsTest(unittest.TestCase):
    def setUp(self):
        connection = sqlite3.connect(":memory:")
        self.addCleanup(connection.close)
        connection.execute("CREATE TABLE invoices (id TEXT, tenant_id TEXT, issued_month TEXT, status TEXT, total_cents INT)")
        connection.executemany("INSERT INTO invoices VALUES (?, ?, ?, ?, ?)", [
            ("i1", "acme", "2026-03", "paid", 500),
            ("i2", "acme", "2026-03", "overdue", 200),
        ])
        self.reports = ReportService(InvoiceRepository(connection), TTLCache(60))
        self.ctx = Context("u1", "acme", "finance")

    def test_summary(self):
        self.assertEqual(get_summary(self.ctx, {"month": "2026-03"}, self.reports),
                         {"month": "2026-03", "paid_cents": 500, "open_cents": 200})

    def test_overdue(self):
        self.assertEqual(get_overdue(self.ctx, {"month": "2026-03"}, self.reports), {"invoice_ids": ["i2"]})
