from order_processing.invoice import generate_invoice

def test_generate_invoice_basic():
    invoice = generate_invoice(100)

    assert invoice["subtotal"] == 100
    assert invoice["tax"] > 0
    assert invoice["total"] == invoice["subtotal"] + invoice["tax"]
