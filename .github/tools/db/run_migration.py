"""
tools/db/run_migration.py
Generates or applies Alembic migrations.
"""

import argparse
import subprocess
import sys


def run_migration(action: str, message: str = "") -> dict:
    """
    Run an Alembic migration command.

    Args:
        action: One of 'generate', 'upgrade', 'downgrade', 'history'.
        message: Migration message (required for 'generate').

    Returns:
        Dict with keys: success (bool), returncode (int), output (str).

    Raises:
        ValueError: For invalid action or missing message on generate.
    """
    valid_actions = {"generate", "upgrade", "downgrade", "history"}
    if action not in valid_actions:
        raise ValueError(f"action must be one of {valid_actions}")

    if action == "generate":
        if not message:
            raise ValueError("--message is required for 'generate'")
        cmd = [sys.executable, "-m", "alembic", "revision", "--autogenerate", "-m", message]
    elif action == "upgrade":
        cmd = [sys.executable, "-m", "alembic", "upgrade", "head"]
    elif action == "downgrade":
        cmd = [sys.executable, "-m", "alembic", "downgrade", "-1"]
    else:  # history
        cmd = [sys.executable, "-m", "alembic", "history", "--verbose"]

    result = subprocess.run(cmd, capture_output=True, text=True)
    return {
        "success": result.returncode == 0,
        "returncode": result.returncode,
        "output": result.stdout + result.stderr,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run Alembic migrations")
    parser.add_argument(
        "action",
        choices=["generate", "upgrade", "downgrade", "history"],
        help="Migration action",
    )
    parser.add_argument("--message", "-m", default="", help="Migration message (for generate)")
    args = parser.parse_args()

    result = run_migration(args.action, args.message)
    print(result["output"])
    sys.exit(0 if result["success"] else 1)
