import unittest

from projects.shopping_cart_discounts.shopping_cart import (
    FixedAmountDiscount,
    PercentageDiscount,
    Product,
    ShoppingCart,
    TieredDiscount,
)


class ShoppingCartTests(unittest.TestCase):
    def setUp(self):
        self.laptop = Product(1, "Laptop", 400000, 5)
        self.mouse = Product(2, "Mouse", 8000, 10)
        self.cart = ShoppingCart()
        self.cart.add_item(self.laptop, 1)
        self.cart.add_item(self.mouse, 2)

    def test_total_and_stock(self):
        self.assertEqual(self.cart.calculate_total(), 416000)
        self.assertEqual((self.laptop.stock, self.mouse.stock), (4, 8))

    def test_percentage_discount(self):
        self.assertEqual(self.cart.calculate_total(PercentageDiscount(10)), 374400)

    def test_fixed_discount_never_goes_below_zero(self):
        self.assertEqual(FixedAmountDiscount(500000).apply(100), 0)

    def test_tiered_discount_applies_above_threshold(self):
        discount = TieredDiscount(400000, 5)
        self.assertEqual(self.cart.calculate_total(discount), 395200)

    def test_rejects_more_than_available_stock(self):
        with self.assertRaises(ValueError):
            self.cart.add_item(self.laptop, 10)
        self.assertEqual(self.laptop.stock, 4)

    def test_rejects_nonpositive_quantity(self):
        with self.assertRaises(ValueError):
            self.cart.add_item(self.mouse, 0)


if __name__ == "__main__":
    unittest.main()
