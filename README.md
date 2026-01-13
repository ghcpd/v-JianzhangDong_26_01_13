# Test Generation and Automation

This project now includes comprehensive test coverage for all modules. The following files have been generated or updated as part of the test engineering process:

## Generated Files

- `report.json`: A JSON file listing all previously untested modules and their corresponding newly created test files. It follows the structure:
  ```json
  {
    "problems": [
      {
        "id": "1",
        "module_name": "config",
        "file": "config.py",
        "test_file": "test_config.py"
      },
      ...
    ]
  }
  ```

- `auto_test.py`: A Python script that automates the testing process. It:
  - Discovers and runs all test files in the `tests/` directory using pytest.
  - Calculates test coverage for the `order_processing/` directory using `coverage.py`, explicitly excluding the `tests/` directory.
  - Writes the results, including pytest output and coverage report, to `logs/test_run.log`.
  - Creates the `logs/` directory if it does not exist.

- Test files for previously untested modules:
  - `tests/test_config.py`: Tests for configuration constants.
  - `tests/test_constants.py`: Tests for order status constants.
  - `tests/test_exceptions.py`: Tests for custom exception classes.
  - `tests/test_logger.py`: Tests for the logging function.
  - `tests/test_notifier.py`: Tests for the notification function.

## How to Run Tests

To run all tests and generate coverage reports, execute the `auto_test.py` script:

```bash
python auto_test.py
```

This will run pytest on all test files in `tests/`, measure coverage on the `order_processing/` source code, and log the results.

## Checking Coverage Logs

After running `auto_test.py`, check the `logs/test_run.log` file for:
- Pytest output, including the number of tests collected and executed.
- Coverage report showing percentage coverage for each module in `order_processing/`.

The log file provides a complete record of the test run and coverage analysis.