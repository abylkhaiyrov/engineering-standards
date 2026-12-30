from .errors import PaymentNotFound


class PaymentService:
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
