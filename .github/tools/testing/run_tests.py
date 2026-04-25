"""
tools/testing/run_tests.py
Runs the pytest test suite and returns a structured result.
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path


def run_tests(
    test_path: str = "tests/",
    coverage: bool = True,
    min_coverage: int = 80,
    extra_args: list[str] | None = None,
) -> dict:
    """
    Execute pytest for the given path.

    Args:
        test_path: Directory or file to test.
        coverage: Whether to measure code coverage.
        min_coverage: Minimum required coverage percentage.
        extra_args: Additional pytest arguments.

    Returns:
        Dict with keys: passed (bool), returncode (int), output (str).
    """
    cmd = [sys.executable, "-m", "pytest", test_path, "-v", "--tb=short"]

    if coverage:
        cmd += [
            f"--cov={Path(test_path).parent}",
            "--cov-report=term-missing",
            f"--cov-fail-under={min_coverage}",
        ]

    if extra_args:
        cmd += extra_args

    result = subprocess.run(cmd, capture_output=True, text=True)

    return {
        "passed": result.returncode == 0,
        "returncode": result.returncode,
        "output": result.stdout + result.stderr,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run pytest test suite")
    parser.add_argument("--path", default="tests/", help="Test path")
    parser.add_argument("--no-coverage", action="store_true")
    parser.add_argument("--min-coverage", type=int, default=80)
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    args = parser.parse_args()

    result = run_tests(
        test_path=args.path,
        coverage=not args.no_coverage,
        min_coverage=args.min_coverage,
    )

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(result["output"])
        sys.exit(result["returncode"])
