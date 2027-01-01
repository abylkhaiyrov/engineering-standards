from dataclasses import replace

import threading

from .errors import Forbidden, InvalidReason, InvalidState, InvoiceNotFound


class InvoiceService:
    # One lock for every instance: they may share a repository.
    _lock = threading.Lock()

    def __init__(self, invoices, ledger, audit):
        self._invoices = invoices
        self._ledger = ledger
        self._audit = audit

    def get(self, actor, invoice_id):
        invoice = self._invoices.get(invoice_id)
        if invoice is None or invoice.company_id != actor.company_id:
            raise InvoiceNotFound(invoice_id)
        return invoice

    def void(self, actor, invoice_id, reason=None):
        with self._lock:
            return self._void(actor, invoice_id, reason)

    def _void(self, actor, invoice_id, reason):
        invoice = self.get(actor, invoice_id)
        if actor.role != "finance":
            raise Forbidden(invoice_id)
        if invoice.status == "void":
            return invoice
        if invoice.status != "open":
            raise InvalidState(invoice.status)
        cleaned = reason.strip() if isinstance(reason, str) else ""
        if not 1 <= len(cleaned) <= 200:
            raise InvalidReason(invoice_id)
        self._ledger.release(invoice_id)
        voided = replace(invoice, status="void", void_reason=cleaned)
        self._invoices.save(voided)
        self._audit.record(actor.id, "void", invoice_id)
        return self.get(actor, invoice_id)
