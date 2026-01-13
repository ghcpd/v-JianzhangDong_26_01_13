from order_processing import constants


def test_order_status_constants():
    assert constants.ORDER_STATUS_NEW == "NEW"
    assert constants.ORDER_STATUS_PAID == "PAID"
    assert constants.ORDER_STATUS_CANCELLED == "CANCELLED"
