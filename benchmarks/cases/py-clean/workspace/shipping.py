FREE_SHIPPING_TOTAL_CENTS = 10_000
MAX_WEIGHT_GRAMS = 30_000
_TIERS = ((1_000, 500), (5_000, 900), (MAX_WEIGHT_GRAMS, 1_500))


class ShippingError(ValueError):
    pass


def shipping_fee_cents(weight_grams: int, order_total_cents: int) -> int:
    _require_integer("weight_grams", weight_grams, minimum=1)
    _require_integer("order_total_cents", order_total_cents, minimum=0)
    if weight_grams > MAX_WEIGHT_GRAMS:
        raise ShippingError("parcel is too heavy")
    if order_total_cents >= FREE_SHIPPING_TOTAL_CENTS:
        return 0
    return next(fee for limit, fee in _TIERS if weight_grams <= limit)


def _require_integer(name: str, value: int, minimum: int) -> None:
    # bool is a subclass of int, so isinstance would accept True.
    if type(value) is not int or value < minimum:
        raise ShippingError(f"{name} must be an integer of at least {minimum}")
