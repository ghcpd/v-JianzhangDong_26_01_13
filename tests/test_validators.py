import pytest
from order_processing.validators import validate_order
from order_processing.exceptions import ValidationError

def test_validate_order_success():
    validate_order({"items": [{"price": 10}], "total": 10})

def test_validate_order_missing_items():
    with pytest.raises(ValidationError):
        validate_order({})
