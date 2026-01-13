from order_processing.service import process_order

def test_process_order_success():
    order = {
        "items": [
            {"price": 10, "quantity": 2},
            {"price": 5, "quantity": 1}
        ]
    }

    invoice = process_order(order, discount_rate=0.1)

    assert invoice["subtotal"] > 0
    assert invoice["tax"] > 0
    assert invoice["total"] > invoice["subtotal"]
