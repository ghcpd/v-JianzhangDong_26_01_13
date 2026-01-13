from order_processing.constants import (
    ORDER_STATUS_NEW,
    ORDER_STATUS_PAID,
    ORDER_STATUS_CANCELLED,
)


def test_order_status_new():
    assert ORDER_STATUS_NEW == "NEW"


def test_order_status_paid():
    assert ORDER_STATUS_PAID == "PAID"


def test_order_status_cancelled():
    assert ORDER_STATUS_CANCELLED == "CANCELLED"


def test_all_statuses_are_strings():
    assert isinstance(ORDER_STATUS_NEW, str)
    assert isinstance(ORDER_STATUS_PAID, str)
    assert isinstance(ORDER_STATUS_CANCELLED, str)


def test_all_statuses_are_unique():
    statuses = [ORDER_STATUS_NEW, ORDER_STATUS_PAID, ORDER_STATUS_CANCELLED]
    assert len(statuses) == len(set(statuses))
