# Test additions

This change adds tests for previously untested modules and a small test-run helper.

Generated files
- `tests/test_config.py` — tests `order_processing/config.py` constants.
- `tests/test_constants.py` — tests `order_processing/constants.py` values.
- `tests/test_exceptions.py` — verifies `order_processing/exceptions.py` exception classes.
- `tests/test_logger.py` — checks `order_processing/logger.py` output.
- `tests/test_notifier.py` — checks `order_processing/notifier.py` behavior.
- `report.json` — lists untested modules and the test files created for them.
- `auto_test.py` — runs pytest under coverage (measuring only `order_processing`) and writes a log to `logs/test_run.log`.

Checking coverage logs
- After running `auto_test.py` a `logs/test_run.log` file will be created.
- The log explicitly records the number of test items collected and executed by pytest, includes the raw pytest output, and the coverage report produced by `coverage report -m`.

Running the tests
1. Install test dependencies if needed:

   python -m pip install pytest coverage

2. Run the auto test script:

   python auto_test.py

The script will create a `logs/` directory (if missing) and write `logs/test_run.log` with the run details and coverage summary.
