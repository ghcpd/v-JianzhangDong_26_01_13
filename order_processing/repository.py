class OrderRepository:
    def __init__(self):
        self._orders = []

    def save(self, order: dict) -> None:
        self._orders.append(order)

    def count(self) -> int:
        return len(self._orders)
