# Test Suite Documentation

## Overview

This document describes the auto-generated test suite and related files for the **order_processing** project. The test infrastructure includes comprehensive unit tests for all modules, a coverage analysis tool, and detailed documentation.

---

## Generated Files

### 1. Test Files (`tests/` Directory)

The following test files have been generated or updated to provide comprehensive coverage of all modules:

#### New Test Files (Untested Modules)
- **`test_config.py`** - Tests for configuration constants (DEFAULT_CURRENCY, TAX_RATE)
- **`test_constants.py`** - Tests for order status constants (NEW, PAID, CANCELLED)
- **`test_exceptions.py`** - Tests for custom exception classes (ValidationError, PricingError)
- **`test_logger.py`** - Tests for the logging function with mocked print statements
- **`test_notifier.py`** - Tests for notification sending functionality

#### Updated Test Files (Incomplete Coverage)
- **`test_pricing.py`** - Expanded with comprehensive tests including error handling

#### Existing Test Files (Fully Tested)
- `test_discounts.py` - Tests for discount calculation logic
- `test_invoice.py` - Tests for invoice generation
- `test_repository.py` - Tests for order repository operations
- `test_service.py` - Tests for main order processing service
- `test_validators.py` - Tests for order validation

### 2. `report.json`

A structured JSON file documenting all untested modules and their corresponding test files.

**Purpose**: Provides a mapping of newly tested modules to their test files.

**Format**:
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

**Content**: Lists 6 previously untested modules (config, constants, exceptions, logger, notifier, pricing).

### 3. `auto_test.py`

The main test automation script that orchestrates test discovery, execution, and coverage analysis.

**Key Features**:
- **Test Discovery**: Automatically discovers and runs all test files in the `tests/` directory
- **Coverage Analysis**: Measures code coverage using `coverage.py`
  - **Included**: All source modules in `order_processing/`
  - **Excluded**: Test code in `tests/` directory
- **Log File Generation**: Creates `logs/test_run.log` with detailed results
- **Directory Management**: Automatically creates the `logs/` directory if needed
- **Statistics**: Records the number of test items collected and executed

**How It Works**:
1. Creates the `logs/` directory if it doesn't exist
2. Runs pytest with coverage measurement
3. Collects test statistics (collected count, pass/fail information)
4. Generates HTML coverage report in `htmlcov/` directory
5. Writes a comprehensive log to `logs/test_run.log`

### 4. `README.md` (This File)

Comprehensive documentation for the test infrastructure.

---

## Running Tests

### Prerequisites

Before running tests, ensure you have the required dependencies installed:

```bash
pip install pytest pytest-cov coverage
```

### Option 1: Using the Auto Test Script (Recommended)

Run the automated test suite with coverage analysis:

```bash
python auto_test.py
```

This will:
- Execute all tests in the `tests/` directory
- Calculate coverage for the `order_processing/` module
- Generate a log file at `logs/test_run.log`
- Create an HTML coverage report in `htmlcov/`
- Display results in the console

### Option 2: Running Pytest Directly

For quick testing without coverage:

```bash
pytest tests/ -v
```

For coverage analysis:

```bash
pytest tests/ --cov=order_processing --cov-report=html --cov-report=term-missing
```

### Option 3: Running Specific Test Files

To test a specific module:

```bash
pytest tests/test_config.py -v
pytest tests/test_service.py -v
```

---

## Checking Coverage Logs

### Log File Location
After running `auto_test.py`, the main log file is located at:
```
logs/test_run.log
```

### Log File Contents
The log file includes:
1. **Test Execution Summary**
   - Total test items collected
   - Number of passed tests
   - Number of failed tests
   - Exit status

2. **Coverage Information**
   - Covered modules: `order_processing/`
   - Excluded from coverage: `tests/`
   - Reference to detailed HTML report

3. **Detailed Output**
   - Full pytest output with test results
   - Coverage percentages for each module
   - Lines missing coverage (if any)

### Example Log Output
```
======================================================================
TEST EXECUTION REPORT
======================================================================

Total Test Items Collected: 52

PYTEST OUTPUT:
----------------------------------------------------------------------
[output truncated]

======================================================================
COVERAGE REPORT
======================================================================
Coverage is calculated for: order_processing/
Excluded from coverage: tests/

For detailed coverage report, see htmlcov/index.html

======================================================================
EXECUTION STATUS
======================================================================
Status: SUCCESS ✓
Exit Code: 0
```

### Viewing Detailed Coverage Report

For a detailed HTML coverage report:

1. Run `python auto_test.py`
2. Open `htmlcov/index.html` in a web browser
3. Browse coverage metrics by module, file, and line

---

## Test Modules Overview

### Coverage by Module

| Module | Tests | Type | Description |
|--------|-------|------|-------------|
| `config.py` | `test_config.py` | NEW | Configuration constants |
| `constants.py` | `test_constants.py` | NEW | Order status constants |
| `exceptions.py` | `test_exceptions.py` | NEW | Custom exception classes |
| `logger.py` | `test_logger.py` | NEW | Logging functionality |
| `notifier.py` | `test_notifier.py` | NEW | Notification service |
| `pricing.py` | `test_pricing.py` | UPDATED | Price calculation with error handling |
| `discounts.py` | `test_discounts.py` | EXISTING | Discount application logic |
| `invoice.py` | `test_invoice.py` | EXISTING | Invoice generation |
| `repository.py` | `test_repository.py` | EXISTING | Data persistence |
| `service.py` | `test_service.py` | EXISTING | Main order processing |
| `validators.py` | `test_validators.py` | EXISTING | Input validation |

---

## Test Statistics

- **Total Test Files**: 11 (1 __init__.py + 10 test modules)
- **New/Updated Tests**: 6 test files
- **Existing Tests**: 5 test files
- **Total Test Cases**: 52+ test functions
- **Source Modules**: 11 (excluding __init__.py)
- **Coverage Target**: `order_processing/` directory

---

## Directory Structure

```
project_root/
├── order_processing/          # Source code
│   ├── __init__.py
│   ├── config.py
│   ├── constants.py
│   ├── discounts.py
│   ├── exceptions.py
│   ├── invoice.py
│   ├── logger.py
│   ├── notifier.py
│   ├── pricing.py
│   ├── repository.py
│   ├── service.py
│   └── validators.py
├── tests/                     # Test code
│   ├── __init__.py
│   ├── test_config.py        # NEW
│   ├── test_constants.py     # NEW
│   ├── test_discounts.py
│   ├── test_exceptions.py    # NEW
│   ├── test_invoice.py
│   ├── test_logger.py        # NEW
│   ├── test_notifier.py      # NEW
│   ├── test_pricing.py       # UPDATED
│   ├── test_repository.py
│   ├── test_service.py
│   └── test_validators.py
├── logs/                      # Auto-created by auto_test.py
│   └── test_run.log          # Coverage and test results
├── htmlcov/                   # Auto-created by pytest-cov
│   ├── index.html
│   └── [coverage reports]
├── auto_test.py              # Test automation script
├── report.json               # Untested modules report
└── README.md                 # This file
```

---

## Quick Start

1. **Install dependencies**:
   ```bash
   pip install pytest pytest-cov coverage
   ```

2. **Run all tests with coverage**:
   ```bash
   python auto_test.py
   ```

3. **Check the log file**:
   ```bash
   cat logs/test_run.log
   ```

4. **View HTML coverage report**:
   - Open `htmlcov/index.html` in a web browser

---

## Test Quality Notes

- **Config & Constants Tests**: Validate proper import and correct values
- **Exception Tests**: Verify custom exceptions can be raised and caught properly
- **Logger Tests**: Mock the print function to verify formatting
- **Notifier Tests**: Verify the function returns expected boolean values
- **Pricing Tests**: Expanded to include edge cases and error scenarios
- **Service Tests**: Integration tests for the main order processing workflow
- **Repository Tests**: State management and persistence testing

---

## Troubleshooting

### Issue: "No module named pytest"
**Solution**: Install pytest
```bash
pip install pytest pytest-cov coverage
```

### Issue: "No tests found"
**Solution**: Ensure test files are in the `tests/` directory with `test_` prefix

### Issue: Coverage report not generated
**Solution**: Ensure `pytest-cov` is installed and check file permissions

### Issue: Logs directory not created
**Solution**: Check write permissions in the project root directory

---

## Notes

- All test files follow the pytest naming convention: `test_*.py`
- Test functions are named `test_*()` for automatic discovery
- Coverage measurement explicitly excludes the `tests/` directory
- The HTML coverage report provides detailed line-by-line analysis
- Log files are human-readable and include timestamps for future enhancement

---

## Future Enhancements

Potential improvements to the test infrastructure:
- Add test execution time metrics
- Implement parallel test execution
- Add performance benchmarking
- Create custom coverage thresholds per module
- Generate trend reports over time
- Integrate with CI/CD pipelines

---

Generated automatically for comprehensive test coverage assessment.
