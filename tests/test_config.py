import builtins
import pytest

from order_processing import config


def test_default_currency_and_tax_rate_types_and_values():
    assert isinstance(config.DEFAULT_CURRENCY, str)
    assert config.DEFAULT_CURRENCY == "USD"

    assert isinstance(config.TAX_RATE, float)
    assert 0 <= config.TAX_RATE <= 1


def test_tax_rate_precision():
    # ensure TAX_RATE behaves like a percentage (simple arithmetic sanity)
    price = 100.0
    taxed = price * (1 + config.TAX_RATE)
    assert taxed == pytest.approx(110.0, rel=1e-9)
