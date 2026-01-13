from order_processing import config


def test_default_currency_and_tax():
    assert hasattr(config, "DEFAULT_CURRENCY")
    assert config.DEFAULT_CURRENCY == "USD"
    assert hasattr(config, "TAX_RATE")
    assert isinstance(config.TAX_RATE, float)
    assert config.TAX_RATE == 0.1
