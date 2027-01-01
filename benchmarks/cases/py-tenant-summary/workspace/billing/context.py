from dataclasses import dataclass


@dataclass(frozen=True)
class Context:
    user_id: str
    tenant_id: str
    role: str
