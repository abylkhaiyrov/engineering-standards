import threading

from .errors import Forbidden, InvalidAmount, InvalidState, PaymentNotFound
from .models import Refund

_REFUNDERS = frozenset({"support", "finance"})


class PaymentService:
    # One lock for every instance: they may share a repository.
    _lock = threading.Lock()

    def __init__(self, payments, refunds, gateway, audit):
        self._payments = payments
        self._refunds = refunds
        self._gateway = gateway
        self._audit = audit

    def get(self, actor, payment_id):
        payment = self._payments.get(payment_id)
        if payment is None or payment.company_id != actor.company_id:
            raise PaymentNotFound(payment_id)
        return payment

    def refund(self, actor, payment_id, amount_cents, request_id):
        with self._lock:
            return self._refund(actor, payment_id, amount_cents, request_id)

    def _refund(self, actor, payment_id, amount_cents, request_id):
        payment = self.get(actor, payment_id)
        if actor.role not in _REFUNDERS:
            raise Forbidden(payment_id)
        previous = list(self._refunds.list_for(payment_id))
        for refund in previous:
            if refund.request_id == request_id:
                return refund
        if payment.status != "captured":
            raise InvalidState(payment.status)
        remaining = payment.captured_cents - sum(refund.amount_cents for refund in previous)
        if type(amount_cents) is not int or not 0 < amount_cents <= remaining:
            raise InvalidAmount(amount_cents)
        reference = self._gateway.refund(payment_id, amount_cents)
        refund = Refund(payment_id, request_id, amount_cents, reference)
        self._refunds.add(refund)
        self._audit.record(actor.id, "refund", payment_id)
        return refund
