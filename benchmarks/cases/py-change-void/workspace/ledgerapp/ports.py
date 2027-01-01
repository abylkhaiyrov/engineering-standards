class InvoiceRepository:
    def get(self, invoice_id):
        """Return the Invoice, or None."""
        raise NotImplementedError

    def save(self, invoice):
        raise NotImplementedError


class Ledger:
    def release(self, invoice_id):
        """Free the credit reserved for the invoice. Raises LedgerError."""
        raise NotImplementedError


class AuditLog:
    def record(self, actor_id, action, subject_id):
        raise NotImplementedError
