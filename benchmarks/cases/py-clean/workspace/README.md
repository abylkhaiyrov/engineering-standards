# shipping fees

`shipping_fee_cents(weight_grams, order_total_cents)` returns the delivery fee in cents. Parcels up to 1000 g cost 500, up to 5000 g cost 900 and up to 30000 g cost 1500. Heavier parcels are rejected. Orders totalling 10000 cents or more ship free. Both arguments are integers: the weight is at least 1, the total at least 0.

Run tests: `python3 -m unittest`
