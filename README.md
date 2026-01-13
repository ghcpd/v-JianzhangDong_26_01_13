# Test additions & automation (generated)

## What I added ✅

- `tests/test_config.py` — unit tests for `order_processing.config`
- `tests/test_constants.py` — unit tests for `order_processing.constants`
- `tests/test_exceptions.py` — tests for custom exception types
- `tests/test_logger.py` — verifies `logger.log()` output
- `tests/test_notifier.py` — verifies `notifier.send_notification()` behaviour
- `report.json` — machine-readable list of previously untested modules and their test files
- `auto_test.py` — convenience script to discover/run tests and produce coverage logs
- `logs/test_run.log` *(created when you run `auto_test.py`)* — human-readable test + coverage output
- `logs/test_run_summary.json` *(created when you run `auto_test.py`)* — machine-readable summary


## Purpose / rationale 💡
- Cover simple, previously untested modules (configs, constants, small helpers).
- Provide a one-step script to run tests and capture coverage for the **source package** only (`order_processing`).
- Produce a persistent log file that records how many tests were collected and executed.


## How to run the test runner (Windows PowerShell) ⚙️

1. Install test dependencies (if not already installed):

   python -m pip install -U pytest coverage

2. Run the automated test+coverage runner:

   python .\auto_test.py

3. Exit code: the script exits with the test run exit code (0 = success).


## Where to find results / coverage 📄

- Human-readable log: `logs/test_run.log` — includes timestamp, collected/executed counts, pytest output, and the coverage report.
- Machine summary: `logs/test_run_summary.json` — quick JSON with counts and exit codes.
- The coverage measurement is restricted to the `order_processing` package (the `tests/` directory is excluded).


## If something fails (quick troubleshooting) ⚠️
- Missing dependencies: run `python -m pip install pytest coverage`.
- If `logs/test_run.log` is missing, ensure `auto_test.py` ran and check its stdout for errors.


---

If you want, I can run the tests for you now and paste the `logs/test_run.log` content here. 