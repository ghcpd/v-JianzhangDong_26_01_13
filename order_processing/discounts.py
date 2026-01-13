def apply_discount(total: float, discount_rate: float) -> float:
    if not 0 <= discount_rate <= 1:
        return total
    return total * (1 - discount_rate)
