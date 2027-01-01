from dataclasses import dataclass


@dataclass(frozen=True)
class Actor:
    id: str
    company_id: str
    role: str


@dataclass(frozen=True)
class Payment:
    id: str
    company_id: str
    status: str
    captured_cents: int


@dataclass(frozen=True)
class Refund:
    payment_id: str
    request_id: str
    amount_cents: int
    gateway_reference: str
