from order_processing.pricing import calculate_total
from order_processing.exceptions import PricingError
import pytest


def test_calculate_total_normal():
    items = [{"price": 10, "quantity": 2}, {"price":5}]
    assert calculate_total(items) == 25


def test_calculate_total_negative_price():
    with pytest.raises(PricingError):
        calculate_total([{"price": -1}])


def test_calculate_total_default_quantity():
    assert calculate_total([{"price": 7}]) == 7
