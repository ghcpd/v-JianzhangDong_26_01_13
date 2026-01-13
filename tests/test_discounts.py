from order_processing.discounts import apply_discount

def test_apply_discount_normal():
    assert apply_discount(100, 0.1) == 90

def test_apply_discount_zero():
    assert apply_discount(100, 0.0) == 100

def test_apply_discount_full():
    assert apply_discount(100, 1.0) == 0

def test_apply_discount_invalid_negative():
    assert apply_discount(100, -0.5) == 100

def test_apply_discount_invalid_over_one():
    assert apply_discount(100, 1.5) == 100
