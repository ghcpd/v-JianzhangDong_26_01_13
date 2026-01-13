from .config import TAX_RATE

def generate_invoice(total: float) -> dict:
    tax = total * TAX_RATE
    return {
        "subtotal": total,
        "tax": tax,
        "total": total + tax,
    }
