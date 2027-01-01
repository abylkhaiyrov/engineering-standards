class InvoiceServiceError(Exception):
    pass


class Forbidden(InvoiceServiceError):
    pass


class InvoiceNotFound(InvoiceServiceError):
    pass


class InvalidState(InvoiceServiceError):
    pass


class InvalidReason(InvoiceServiceError):
    pass


class LedgerError(InvoiceServiceError):
    pass
