from .exceptions import PricingError

def calculate_total(items: list[dict]) -> float:
    total = 0.0
    for item in items:
        if item["price"] < 0:
            raise PricingError("Item price cannot be negative")
        total += item["price"] * item.get("quantity", 1)
    return total
