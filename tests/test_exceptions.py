import pytest

from order_processing import exceptions


def test_validation_error_is_exception():
    with pytest.raises(exceptions.ValidationError):
        raise exceptions.ValidationError("bad input")


def test_pricing_error_is_exception_and_message():
    msg = "pricing failed"
    with pytest.raises(exceptions.PricingError) as excinfo:
        raise exceptions.PricingError(msg)
    assert msg in str(excinfo.value)


def test_exceptions_subclass_exception():
    assert issubclass(exceptions.ValidationError, Exception)
    assert issubclass(exceptions.PricingError, Exception)
