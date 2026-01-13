import pytest
from order_processing.logger import log


def test_log(capsys):
    log("Test message")
    captured = capsys.readouterr()
    assert "[LOG] Test message" in captured.out