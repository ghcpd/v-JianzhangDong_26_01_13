import pytest
from order_processing.exceptions import ValidationError, PricingError


def test_validation_error_is_exception():
    assert issubclass(ValidationError, Exception)


def test_pricing_error_is_exception():
    assert issubclass(PricingError, Exception)


def test_validation_error_can_be_raised():
    with pytest.raises(ValidationError):
        raise ValidationError("Test error")


def test_pricing_error_can_be_raised():
    with pytest.raises(PricingError):
        raise PricingError("Test error")


def test_validation_error_message():
    message = "Invalid order"
    with pytest.raises(ValidationError) as exc_info:
        raise ValidationError(message)
    assert str(exc_info.value) == message


def test_pricing_error_message():
    message = "Invalid price"
    with pytest.raises(PricingError) as exc_info:
        raise PricingError(message)
    assert str(exc_info.value) == message
