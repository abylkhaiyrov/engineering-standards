class PaymentServiceError(Exception):
    pass


class Forbidden(PaymentServiceError):
    pass


class PaymentNotFound(PaymentServiceError):
    pass


class InvalidState(PaymentServiceError):
    pass


class InvalidAmount(PaymentServiceError):
    pass


class GatewayError(PaymentServiceError):
    pass
