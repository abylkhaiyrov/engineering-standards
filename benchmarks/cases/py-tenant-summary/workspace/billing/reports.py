from .cache import cached


class ReportService:
    def __init__(self, repository, cache):
        self._repository = repository
        self.summary = cached(cache, "summary", self._summary)

    def _summary(self, ctx, month):
        totals = self._repository.totals_by_status(ctx.tenant_id, month)
        return {
            "month": month,
            "paid_cents": totals.get("paid", 0),
            "open_cents": totals.get("open", 0) + totals.get("overdue", 0),
        }

    def overdue(self, ctx, month):
        return self._repository.overdue_ids(ctx.tenant_id, month)
