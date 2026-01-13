from order_processing.repository import OrderRepository

def test_repository_initially_empty():
    repo = OrderRepository()
    assert repo.count() == 0

def test_repository_save_order():
    repo = OrderRepository()
    repo.save({"id": 1})
    assert repo.count() == 1

def test_repository_multiple_orders():
    repo = OrderRepository()
    repo.save({"id": 1})
    repo.save({"id": 2})
    assert repo.count() == 2
