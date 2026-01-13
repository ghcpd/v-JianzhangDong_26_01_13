import pytest
from order_processing.constants import ORDER_STATUS_NEW, ORDER_STATUS_PAID, ORDER_STATUS_CANCELLED


def test_order_status_new():
    assert ORDER_STATUS_NEW == "NEW"


def test_order_status_paid():
    assert ORDER_STATUS_PAID == "PAID"


def test_order_status_cancelled():
    assert ORDER_STATUS_CANCELLED == "CANCELLED"