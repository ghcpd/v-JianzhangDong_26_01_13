from order_processing import exceptions


def test_exceptions_are_exceptions():
    assert issubclass(exceptions.ValidationError, Exception)
    assert issubclass(exceptions.PricingError, Exception)


def test_exceptions_can_be_raised():
    try:
        raise exceptions.ValidationError("bad")
    except Exception as e:
        assert isinstance(e, exceptions.ValidationError)

    try:
        raise exceptions.PricingError("no price")
    except Exception as e:
        assert isinstance(e, exceptions.PricingError)
