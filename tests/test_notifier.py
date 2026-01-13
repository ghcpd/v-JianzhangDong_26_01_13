from order_processing import notifier


def test_send_notification_returns_true_for_typical_inputs():
    assert notifier.send_notification("user123", "hi") is True


def test_send_notification_accepts_empty_message_and_user():
    assert notifier.send_notification("", "") is True


def test_send_notification_return_type_is_bool():
    res = notifier.send_notification("u", "m")
    assert isinstance(res, bool)
