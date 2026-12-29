from dataclasses import dataclass
from datetime import datetime
from typing import Optional


class CouponError(Exception):
    pass


class UnknownCoupon(CouponError):
    pass


class ExpiredCoupon(CouponError):
    pass


class NotYourCoupon(CouponError):
    pass


class AlreadyUsed(CouponError):
    pass


class InvalidTotal(CouponError):
    pass


class RepositoryError(Exception):
    pass


@dataclass(frozen=True)
class Coupon:
    code: str
    percent: int
    expires_at: datetime
    owner_id: Optional[str] = None


def redeem(code: str, user_id: str, total_cents: int, repo, now: datetime) -> int:
    coupon = repo.find(code)
    if coupon is None:
        raise UnknownCoupon(code)
    if now > coupon.expires_at:
        raise ExpiredCoupon(code)
    repo.mark_used(code, user_id)
    return total_cents - total_cents * coupon.percent // 100
