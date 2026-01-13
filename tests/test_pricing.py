import pytest
from order_processing.pricing import calculate_total
from order_processing.exceptions import PricingError


def test_calculate_total_single_item():
    items = [{"price": 10}]
    assert calculate_total(items) == 10


def test_calculate_total_multiple_items():
    items = [{"price": 10}, {"price": 20}, {"price": 30}]
    assert calculate_total(items) == 60


def test_calculate_total_with_quantity():
    items = [{"price": 10, "quantity": 5}]
    assert calculate_total(items) == 50


def test_calculate_total_mixed_items():
    items = [
        {"price": 10, "quantity": 2},
        {"price": 5, "quantity": 1},
        {"price": 20}
    ]
    assert calculate_total(items) == 45  # (10*2) + (5*1) + 20


def test_calculate_total_default_quantity():
    items = [{"price": 15}]
    assert calculate_total(items) == 15


def test_calculate_total_zero_price():
    items = [{"price": 0, "quantity": 10}]
    assert calculate_total(items) == 0


def test_calculate_total_decimal_prices():
    items = [{"price": 10.50, "quantity": 2}]
    assert calculate_total(items) == 21.0


def test_calculate_total_negative_price_raises_error():
    items = [{"price": -10}]
    with pytest.raises(PricingError, match="Item price cannot be negative"):
        calculate_total(items)


def test_calculate_total_negative_price_in_list_raises_error():
    items = [
        {"price": 10, "quantity": 2},
        {"price": -5, "quantity": 1}
    ]
    with pytest.raises(PricingError, match="Item price cannot be negative"):
        calculate_total(items)


def test_calculate_total_empty_list():
    items = []
    assert calculate_total(items) == 0.0
