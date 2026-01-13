from unittest.mock import patch
from order_processing.logger import log


def test_log_output():
    with patch("builtins.print") as mock_print:
        log("Test message")
        mock_print.assert_called_once_with("[LOG] Test message")


def test_log_with_empty_message():
    with patch("builtins.print") as mock_print:
        log("")
        mock_print.assert_called_once_with("[LOG] ")


def test_log_with_special_characters():
    with patch("builtins.print") as mock_print:
        message = "Test with special chars: !@#$%^&*()"
        log(message)
        mock_print.assert_called_once_with(f"[LOG] {message}")


def test_log_with_numbers():
    with patch("builtins.print") as mock_print:
        log("Order 123 processed")
        mock_print.assert_called_once_with("[LOG] Order 123 processed")


def test_log_preserves_message_format():
    with patch("builtins.print") as mock_print:
        log("Multiple   spaces  between   words")
        mock_print.assert_called_once_with("[LOG] Multiple   spaces  between   words")
