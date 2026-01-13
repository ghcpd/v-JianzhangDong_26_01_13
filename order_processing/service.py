from .validators import validate_order
from .pricing import calculate_total
from .discounts import apply_discount
from .invoice import generate_invoice
from .repository import OrderRepository
from .logger import log

def process_order(order: dict, discount_rate: float = 0.0) -> dict:
    validate_order(order)

    total = calculate_total(order["items"])
    total = apply_discount(total, discount_rate)

    invoice = generate_invoice(total)

    repo = OrderRepository()
    repo.save(order)

    log("Order processed successfully")

    return invoice
