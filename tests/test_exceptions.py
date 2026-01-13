import pytest
from order_processing.exceptions import ValidationError, PricingError


def test_validation_error():
    with pytest.raises(ValidationError):
        raise ValidationError("Test validation error")
    assert issubclass(ValidationError, Exception)


def test_pricing_error():
    with pytest.raises(PricingError):
        raise PricingError("Test pricing error")
    assert issubclass(PricingError, Exception)