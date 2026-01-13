import pytest
from order_processing.logger import log


def test_log_prints_message(capsys):
    log("hello")
    captured = capsys.readouterr()
    assert "[LOG] hello" in captured.out
