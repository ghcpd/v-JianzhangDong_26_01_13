from order_processing import logger


def test_log_writes_formatted_message(capsys):
    logger.log("hello")
    captured = capsys.readouterr()
    assert "[LOG] hello" in captured.out


def test_log_accepts_empty_message(capsys):
    logger.log("")
    captured = capsys.readouterr()
    assert "[LOG] " in captured.out
