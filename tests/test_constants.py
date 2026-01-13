from order_processing import constants


def test_order_status_constants():
    assert constants.ORDER_STATUS_NEW == "NEW"
    assert constants.ORDER_STATUS_PAID == "PAID"
    assert constants.ORDER_STATUS_CANCELLED == "CANCELLED"


def test_constants_are_strings_and_non_empty():
    for name in ("ORDER_STATUS_NEW", "ORDER_STATUS_PAID", "ORDER_STATUS_CANCELLED"):
        val = getattr(constants, name)
        assert isinstance(val, str)
        assert val != ""
