import pytest
from order_processing.notifier import send_notification


def test_send_notification():
    result = send_notification("user123", "Hello")
    assert result is True