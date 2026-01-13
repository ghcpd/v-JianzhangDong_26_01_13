"""Run pytest and collect coverage for the project source (order_processing).

- Discovers tests under `tests/`.
- Measures coverage for `order_processing` only (excludes `tests/`).
- Writes a human-readable log to `logs/test_run.log` containing:
    - timestamp
    - number of test items collected
    - number of tests executed (passed/failed/skipped)
    - pytest output
    - coverage report

Exit code: returns pytest's exit code when possible (0 on success).
"""
from __future__ import annotations

import datetime
import json
import os
import re
import shutil
import subprocess
import sys
from typing import Tuple

ROOT = os.path.dirname(__file__)
LOGS_DIR = os.path.join(ROOT, "logs")
LOG_FILE = os.path.join(LOGS_DIR, "test_run.log")
TESTS_DIR = os.path.join(ROOT, "tests")
SOURCE_PACKAGE = "order_processing"


def _ensure_logs_dir() -> None:
    os.makedirs(LOGS_DIR, exist_ok=True)


def _run(cmd: list[str]) -> Tuple[int, str, str]:
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, shell=False)
    return proc.returncode, proc.stdout, proc.stderr


def _parse_collected_count(output: str) -> int:
    m = re.search(r"collected\s+(\d+)\s+items", output)
    if m:
        return int(m.group(1))
    # fallback: look for 'collected N' (pytest short)
    m = re.search(r"collected\s+(\d+)\b", output)
    if m:
        return int(m.group(1))
    return 0


def _parse_executed_counts(output: str) -> Tuple[int, int, int]:
    passed = failed = skipped = 0
    m = re.search(r"(\d+)\s+passed", output)
    if m:
        passed = int(m.group(1))
    m = re.search(r"(\d+)\s+failed", output)
    if m:
        failed = int(m.group(1))
    m = re.search(r"(\d+)\s+skipped", output)
    if m:
        skipped = int(m.group(1))
    return passed, failed, skipped


def main() -> int:
    _ensure_logs_dir()

    # 1) discover-only to get collected count
    collect_cmd = [sys.executable, "-m", "pytest", "--maxfail=0", "-q", str(TESTS_DIR), "--collect-only"]
    code, out_collect, err_collect = _run(collect_cmd)
    collected = _parse_collected_count(out_collect + err_collect)

    # 2) run tests under coverage (coverage must measure only SOURCE_PACKAGE)
    cov_cmd = [
        sys.executable,
        "-m",
        "coverage",
        "run",
        "--source",
        SOURCE_PACKAGE,
        "-m",
        "pytest",
        "-q",
        str(TESTS_DIR),
    ]
    cov_code, cov_out, cov_err = _run(cov_cmd)

    # Parse executed counts from pytest output captured inside cov_out
    executed_collected = _parse_collected_count(cov_out + cov_err)
    passed, failed, skipped = _parse_executed_counts(cov_out + cov_err)
    executed = passed + failed + skipped
    if executed == 0 and executed_collected:
        executed = executed_collected

    # 3) coverage report
    cov_report_cmd = [sys.executable, "-m", "coverage", "report", "-m"]
    rep_code, rep_out, rep_err = _run(cov_report_cmd)

    # 4) write log file
    now = datetime.datetime.utcnow().isoformat() + "Z"
    with open(LOG_FILE, "w", encoding="utf-8") as fh:
        fh.write(f"timestamp: {now}\n")
        fh.write(f"collected_items: {collected}\n")
        fh.write(f"executed_tests: {executed}\n")
        fh.write("\n--- PYTEST OUTPUT ---\n")
        fh.write(cov_out or out_collect)
        if cov_err:
            fh.write("\n--- PYTEST STDERR ---\n")
            fh.write(cov_err)
        fh.write("\n\n--- COVERAGE REPORT ---\n")
        if rep_out:
            fh.write(rep_out)
        else:
            fh.write(rep_err or "(coverage report not available)\n")

    # Also write a small machine-readable summary next to the human log
    summary = {
        "timestamp": now,
        "collected_items": collected,
        "executed_tests": executed,
        "passed": passed,
        "failed": failed,
        "skipped": skipped,
        "pytest_exit_code": cov_code,
        "coverage_report_exit_code": rep_code,
    }
    with open(os.path.join(LOGS_DIR, "test_run_summary.json"), "w", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=2)

    # Return pytest/coverage exit code (prefer test run exit code)
    return cov_code


if __name__ == "__main__":
    rc = main()
    if rc != 0:
        print(f"Tests finished with exit code {rc}. See {LOG_FILE} for details.")
    else:
        print(f"All tests passed. See {LOG_FILE} for details.")
    raise SystemExit(rc)
