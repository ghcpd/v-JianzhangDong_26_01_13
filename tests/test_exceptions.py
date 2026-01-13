import pytest
from order_processing.exceptions import ValidationError, PricingError


def test_exceptions_are_exceptions():
    with pytest.raises(ValidationError):
        raise ValidationError("bad")

    with pytest.raises(PricingError):
        raise PricingError("bad")
