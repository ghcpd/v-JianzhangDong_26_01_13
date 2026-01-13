#!/usr/bin/env python
"""
Auto Test Runner with Coverage Analysis

This script:
1. Discovers and runs all tests in the tests/ folder using pytest
2. Calculates test coverage for the source code only (excluding tests/)
3. Writes results to logs/test_run.log
"""

import subprocess
import sys
import os
from pathlib import Path


def create_logs_directory():
    """Create logs directory if it doesn't exist."""
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    return logs_dir


def run_tests_with_coverage():
    """
    Run pytest with coverage measurement.
    Returns the result and collected test information.
    """
    # Run pytest with coverage
    result = subprocess.run(
        [
            sys.executable,
            "-m",
            "pytest",
            "tests/",
            "-v",
            "--tb=short",
            "--cov=order_processing",
            "--cov-report=term-missing",
            "--cov-report=html:htmlcov",
            "-q",
        ],
        capture_output=True,
        text=True,
    )
    
    return result


def extract_test_statistics(pytest_output):
    """Extract test statistics from pytest output."""
    lines = pytest_output.split("\n")
    stats = {
        "collected": 0,
        "passed": 0,
        "failed": 0,
        "skipped": 0,
        "errors": 0,
    }
    
    for line in lines:
        if "collected" in line:
            parts = line.split()
            for i, part in enumerate(parts):
                if "collected" in part and i + 1 < len(parts):
                    try:
                        stats["collected"] = int(parts[i + 1])
                    except (ValueError, IndexError):
                        pass
        
        if "passed" in line:
            for part in line.split():
                try:
                    if "passed" in line:
                        count = int(part)
                        stats["passed"] = count
                        break
                except ValueError:
                    continue
    
    return stats


def main():
    """Main test execution function."""
    print("=" * 70)
    print("AUTO TEST RUNNER WITH COVERAGE")
    print("=" * 70)
    print()
    
    # Create logs directory
    logs_dir = create_logs_directory()
    log_file = logs_dir / "test_run.log"
    
    print(f"Creating logs directory: {logs_dir}")
    print(f"Log file destination: {log_file}")
    print()
    
    # Run tests with coverage
    print("Running tests with coverage analysis...")
    print("-" * 70)
    
    result = run_tests_with_coverage()
    
    # Prepare log content
    log_content = []
    log_content.append("=" * 70)
    log_content.append("TEST EXECUTION REPORT")
    log_content.append("=" * 70)
    log_content.append("")
    
    # Combine stdout and stderr for analysis
    output = result.stdout + result.stderr
    
    # Count test items
    # Parse pytest output for test count
    import re
    collected_match = re.search(r"(\d+) collected", output)
    if collected_match:
        test_count = collected_match.group(1)
    else:
        # Fallback: count test items from output
        test_count = "unknown"
    
    # Extract summary
    log_content.append(f"Total Test Items Collected: {test_count}")
    log_content.append("")
    
    # Add pytest output
    log_content.append("PYTEST OUTPUT:")
    log_content.append("-" * 70)
    log_content.append(output)
    log_content.append("")
    
    # Add coverage information
    log_content.append("=" * 70)
    log_content.append("COVERAGE REPORT")
    log_content.append("=" * 70)
    log_content.append("Coverage is calculated for: order_processing/")
    log_content.append("Excluded from coverage: tests/")
    log_content.append("")
    log_content.append("For detailed coverage report, see htmlcov/index.html")
    log_content.append("")
    
    # Add exit status
    log_content.append("=" * 70)
    log_content.append("EXECUTION STATUS")
    log_content.append("=" * 70)
    
    if result.returncode == 0:
        log_content.append("Status: SUCCESS ✓")
    else:
        log_content.append("Status: FAILED ✗")
    
    log_content.append(f"Exit Code: {result.returncode}")
    log_content.append("")
    
    # Write to log file
    log_text = "\n".join(log_content)
    with open(log_file, "w", encoding="utf-8") as f:
        f.write(log_text)
    
    print(log_text)
    print()
    print("=" * 70)
    print(f"Log file saved to: {log_file}")
    print("=" * 70)
    
    # Return exit code
    return result.returncode


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
