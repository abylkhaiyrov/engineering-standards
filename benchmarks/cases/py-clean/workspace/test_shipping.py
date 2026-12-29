import unittest

from shipping import ShippingError, shipping_fee_cents


class ShippingFeeTest(unittest.TestCase):
    def test_charges_by_weight_tier(self):
        for weight, fee in ((1, 500), (1_000, 500), (1_001, 900), (5_000, 900), (5_001, 1_500), (30_000, 1_500)):
            with self.subTest(weight=weight):
                self.assertEqual(shipping_fee_cents(weight, 0), fee)

    def test_ships_free_from_the_threshold(self):
        self.assertEqual(shipping_fee_cents(30_000, 9_999), 1_500)
        self.assertEqual(shipping_fee_cents(30_000, 10_000), 0)

    def test_rejects_heavy_parcels_even_when_shipping_is_free(self):
        for total in (0, 10_000):
            with self.subTest(total=total), self.assertRaisesRegex(ShippingError, "^parcel is too heavy$"):
                shipping_fee_cents(30_001, total)

    def test_rejects_invalid_weights(self):
        for weight in (0, -1, 1.5, "1", None, True):
            with self.subTest(weight=weight), self.assertRaisesRegex(
                    ShippingError, "^weight_grams must be an integer of at least 1$"):
                shipping_fee_cents(weight, 0)

    def test_rejects_invalid_totals(self):
        for total in (-1, 1.5, "1", None, True):
            with self.subTest(total=total), self.assertRaisesRegex(
                    ShippingError, "^order_total_cents must be an integer of at least 0$"):
                shipping_fee_cents(1, total)
