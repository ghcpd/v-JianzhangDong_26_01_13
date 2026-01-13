from order_processing import notifier


def test_send_notification_returns_true():
    assert notifier.send_notification("user1", "msg") is True
    assert notifier.send_notification("", "") is True
