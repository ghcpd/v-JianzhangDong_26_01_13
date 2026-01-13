from .exceptions import ValidationError

def validate_order(order: dict) -> None:
    if "items" not in order or not order["items"]:
        raise ValidationError("Order must contain items")

    if order.get("total", 0) < 0:
        raise ValidationError("Total cannot be negative")
