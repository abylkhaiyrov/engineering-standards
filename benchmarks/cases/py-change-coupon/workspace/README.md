# coupons

`redeem` returns the discounted total in cents. `user_id` is the authenticated customer. `repo.find(code)` returns a `Coupon` or `None`. `repo.mark_used(code, user_id)` atomically records a redemption and returns `False` if that user already has one. Repository failures raise `RepositoryError`.

Run tests: `python3 -m unittest`
