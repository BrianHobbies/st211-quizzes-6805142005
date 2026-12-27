"""Test classes and markers."""
import pytest

from shopping import ShoppingCart


class TestShoppingCart:
    @pytest.mark.smoke
    def test_new_cart_is_empty(self):
        assert ShoppingCart().count() == 0

    def test_add_item_increases_count(self):
        cart = ShoppingCart()
        cart.add("Book", 20)
        assert cart.count() == 1

    @pytest.mark.regression
    def test_total_sums_all_prices(self):
        cart = ShoppingCart()
        cart.add("Book", 20)
        cart.add("Pen", 5)
        assert cart.total() == 25

    @pytest.mark.slow
    def test_thousand_items(self):
        cart = ShoppingCart()
        for i in range(1000):
            cart.add(f"Item {i}", 1)
        assert cart.total() == 1000
