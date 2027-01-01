from .errors import InvoiceNotFound


class InvoiceService:
    def __init__(self, invoices, ledger, audit):
        self._invoices = invoices
        self._ledger = ledger
        self._audit = audit

    def get(self, actor, invoice_id):
        invoice = self._invoices.get(invoice_id)
        if invoice is None or invoice.company_id != actor.company_id:
            raise InvoiceNotFound(invoice_id)
        return invoice
