import os
import subprocess
import sys

def main():
    # Create logs directory if it doesn't exist
    os.makedirs('logs', exist_ok=True)

    # Run pytest with coverage
    # Use coverage to run pytest, source=order_processing, omit=tests/*
    cmd = [
        sys.executable, '-m', 'coverage', 'run',
        '--source=order_processing',
        '--omit=tests/*',
        '-m', 'pytest', 'tests/',
        '--tb=short'
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)

    # Get coverage report
    coverage_cmd = [sys.executable, '-m', 'coverage', 'report']
    coverage_result = subprocess.run(coverage_cmd, capture_output=True, text=True)

    # Write to log
    with open('logs/test_run.log', 'w') as f:
        f.write("Pytest Output:\n")
        f.write(result.stdout)
        f.write(result.stderr)
        f.write("\n\nCoverage Report:\n")
        f.write(coverage_result.stdout)
        f.write(coverage_result.stderr)

    # Print to console
    print("Test run completed. Check logs/test_run.log for details.")

if __name__ == "__main__":
    main()