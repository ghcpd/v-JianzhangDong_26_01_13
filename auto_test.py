import os
import re
import subprocess
from pathlib import Path


ROOT = Path(__file__).parent
LOGS_DIR = ROOT / "logs"
LOG_FILE = LOGS_DIR / "test_run.log"
SOURCE = "order_processing"


def ensure_logs_dir():
    LOGS_DIR.mkdir(parents=True, exist_ok=True)


def run_coverage_pytest():
    """Run tests under coverage and return (returncode, output_text)."""
    cmd = ["coverage", "run", f"--source={SOURCE}", "-m", "pytest", "-q"]
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return proc.returncode, proc.stdout


def collect_only_pytest():
    cmd = ["pytest", "--collect-only", "-q"]
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return proc.returncode, proc.stdout


def coverage_report():
    cmd = ["coverage", "report", "-m"]
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return proc.returncode, proc.stdout


def parse_collected(output: str) -> int:
    m = re.search(r"collected (\d+) items", output)
    if m:
        return int(m.group(1))
    return 0


def parse_executed(output: str) -> int:
    # Look for the pytest summary line like '=== 1 failed, 5 passed in 0.12s ==='
    m = re.search(r"={2,}.*in .*={2,}", output)
    if m:
        summary = m.group(0)
        nums = re.findall(r"(\d+)", summary)
        return sum(int(n) for n in nums)
    # Fallback: look for 'X passed' or similar in the output
    nums = re.findall(r"(\d+) (?:passed|failed|skipped|xfailed|xpassed)", output)
    if nums:
        return sum(int(n) for n in nums)
    return 0


def main():
    ensure_logs_dir()

    rc, out = run_coverage_pytest()

    collected = parse_collected(out)
    executed = parse_executed(out)

    if collected == 0:
        # Try a separate collect-only run to get the collected count
        _, collect_out = collect_only_pytest()
        collected = parse_collected(collect_out) or collected

    cov_rc, cov_out = coverage_report()

    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.write("Pytest + Coverage run\n")
        f.write(f"Collected test items: {collected}\n")
        f.write(f"Executed test items: {executed}\n")
        f.write("\n--- Pytest output ---\n")
        f.write(out)
        f.write("\n--- Coverage report ---\n")
        f.write(cov_out)

    print(f"Wrote test results and coverage to: {LOG_FILE}")
    if rc != 0:
        raise SystemExit(rc)


if __name__ == "__main__":
    main()
