from order_processing.config import DEFAULT_CURRENCY, TAX_RATE


def test_default_currency():
    assert DEFAULT_CURRENCY == "USD"


def test_tax_rate():
    assert TAX_RATE == 0.1


def test_config_values_are_correct_types():
    assert isinstance(DEFAULT_CURRENCY, str)
    assert isinstance(TAX_RATE, (int, float))
