import re

from .errors import BadRequest, Forbidden

_MONTH = re.compile(r"\d{4}-(0[1-9]|1[0-2])")
_READERS = frozenset({"admin", "finance"})


def _month(params):
    month = params.get("month", "")
    if not _MONTH.fullmatch(month):
        raise BadRequest("month must be YYYY-MM")
    return month


def _require_reader(ctx):
    if ctx.role not in _READERS:
        raise Forbidden("reports need the finance or admin role")


def get_summary(ctx, params, reports):
    _require_reader(ctx)
    return reports.summary(ctx, _month(params))


def get_overdue(ctx, params, reports):
    _require_reader(ctx)
    return {"invoice_ids": reports.overdue(ctx, _month(params))}
