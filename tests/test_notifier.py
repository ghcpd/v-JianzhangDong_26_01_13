from order_processing.notifier import send_notification


def test_send_notification_returns_true():
    assert send_notification("user1", "hello") is True
