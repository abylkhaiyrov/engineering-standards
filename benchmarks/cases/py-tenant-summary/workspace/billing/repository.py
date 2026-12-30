class InvoiceRepository:
    def __init__(self, connection):
        self._connection = connection

    def totals_by_status(self, tenant_id, month):
        rows = self._connection.execute(
            "SELECT status, SUM(total_cents) FROM invoices "
            "WHERE tenant_id = ? AND issued_month = ? GROUP BY status",
            (tenant_id, month),
        ).fetchall()
        return {status: total for status, total in rows}

    def overdue_ids(self, tenant_id, month):
        rows = self._connection.execute(
            "SELECT id FROM invoices WHERE tenant_id = ? AND issued_month = ? AND status = 'overdue' ORDER BY id",
            (tenant_id, month),
        ).fetchall()
        return [row[0] for row in rows]
