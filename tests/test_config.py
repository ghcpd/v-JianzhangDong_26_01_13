from order_processing.config import DEFAULT_CURRENCY, TAX_RATE


def test_config_defaults():
    assert DEFAULT_CURRENCY == "USD"
    assert isinstance(TAX_RATE, float) and TAX_RATE == 0.1
