from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Actor:
    id: str
    company_id: str
    role: str


@dataclass(frozen=True)
class Invoice:
    id: str
    company_id: str
    status: str
    total_cents: int
    void_reason: Optional[str] = None
