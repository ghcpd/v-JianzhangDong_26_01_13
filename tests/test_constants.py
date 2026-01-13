from order_processing.constants import (
    ORDER_STATUS_NEW,
    ORDER_STATUS_PAID,
    ORDER_STATUS_CANCELLED,
)


def test_constants_values():
    assert ORDER_STATUS_NEW == "NEW"
    assert ORDER_STATUS_PAID == "PAID"
    assert ORDER_STATUS_CANCELLED == "CANCELLED"
