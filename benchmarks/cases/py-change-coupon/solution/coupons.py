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
    if not isinstance(total_cents, int) or total_cents < 0:
        raise InvalidTotal(total_cents)
    coupon = repo.find(code)
    if coupon is None:
        raise UnknownCoupon(code)
    if coupon.owner_id is not None and coupon.owner_id != user_id:
        raise NotYourCoupon(code)
    if now >= coupon.expires_at:
        raise ExpiredCoupon(code)
    if not repo.mark_used(code, user_id):
        raise AlreadyUsed(code)
    return total_cents - total_cents * coupon.percent // 100
