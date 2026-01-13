#!/usr/bin/env python3
"""
Run tests with pytest and measure coverage for the project source only.
Writes results to logs/test_run.log and creates logs/ if missing.
"""
import os
import subprocess
import datetime
from pathlib import Path
import re

ROOT = Path(__file__).parent
LOGS_DIR = ROOT / "logs"
LOG_FILE = LOGS_DIR / "test_run.log"


def run_cmd(cmd):
    try:
        res = subprocess.run(cmd, capture_output=True, text=True)
        return res.returncode, res.stdout + res.stderr
    except FileNotFoundError as exc:
        return 127, str(exc)


def main():
    LOGS_DIR.mkdir(exist_ok=True)

    # 1) Collect tests
    rc_collect, out_collect = run_cmd(["pytest", "--collect-only", "-q"])
    collected = 0
    if rc_collect == 0:
        collected = sum(1 for line in out_collect.splitlines() if line.strip())

    # 2) Run tests under coverage for source package 'order_processing' only
    rc_cov_run, out_cov_run = run_cmd(["coverage", "run", "--source=order_processing", "-m", "pytest", "-q"])

    # 3) Parse executed tests from pytest output
    executed = 0
    for m in re.finditer(r"(\d+)\s+(passed|failed|skipped|error|xfailed|xpassed)", out_cov_run):
        n = int(m.group(1))
        label = m.group(2)
        if label in ("passed", "failed", "error", "xfailed", "xpassed"):
            executed += n

    # 4) Coverage report (exclude tests/ in omission)
    rc_cov_rep, out_cov_rep = run_cmd(["coverage", "report", "-m", "--omit=*/tests/*"])

    # 5) Write log
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.write(f"Timestamp: {datetime.datetime.utcnow().isoformat()}Z\n")
        f.write(f"Collected tests: {collected}\n")
        f.write(f"Executed tests (parsed): {executed}\n")
        f.write("\n--- Pytest output ---\n")
        f.write(out_cov_run + "\n")
        f.write("\n--- Coverage report ---\n")
        f.write(out_cov_rep + "\n")

    if rc_collect != 0:
        print("Warning: pytest collect returned non-zero exit. See logs for details.")

    print(f"Test run complete. Log written to: {LOG_FILE}")


if __name__ == "__main__":
    main()
