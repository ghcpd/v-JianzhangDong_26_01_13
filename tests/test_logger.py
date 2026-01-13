from order_processing import logger


def test_log_prints_prefix(capsys):
    logger.log("hello world")
    captured = capsys.readouterr()
    assert "[LOG] hello world" in captured.out.strip()
