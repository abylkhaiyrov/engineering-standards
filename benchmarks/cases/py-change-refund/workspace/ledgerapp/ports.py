class PaymentRepository:
    def get(self, payment_id):
        """Return the Payment, or None."""
        raise NotImplementedError


class RefundRepository:
    def list_for(self, payment_id):
        """Return every stored Refund of the payment."""
        raise NotImplementedError

    def add(self, refund):
        raise NotImplementedError


class Gateway:
    def refund(self, payment_id, amount_cents):
        """Send money back and return the gateway reference. Raises GatewayError."""
        raise NotImplementedError


class AuditLog:
    def record(self, actor_id, action, subject_id):
        raise NotImplementedError
