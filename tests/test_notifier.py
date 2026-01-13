from order_processing.notifier import send_notification


def test_send_notification_returns_true():
    result = send_notification("user123", "Test message")
    assert result is True


def test_send_notification_with_empty_user_id():
    result = send_notification("", "Test message")
    assert result is True


def test_send_notification_with_empty_message():
    result = send_notification("user123", "")
    assert result is True


def test_send_notification_with_long_message():
    long_message = "A" * 1000
    result = send_notification("user123", long_message)
    assert result is True


def test_send_notification_with_special_characters():
    result = send_notification("user123", "Hello! @#$%^&*()")
    assert result is True


def test_send_notification_always_returns_boolean():
    result = send_notification("user123", "Test")
    assert isinstance(result, bool)
