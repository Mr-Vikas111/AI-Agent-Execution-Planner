#!/usr/bin/env python3
"""
.github/scripts/run_local.py
Runs the AI orchestrator locally with a given goal.

Usage:
    python .github/scripts/run_local.py --goal "Add a user registration endpoint"
"""

import argparse
import asyncio
import json
import logging
import sys
from pathlib import Path

# Ensure repo root is on sys.path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from orchestration.engine.orchestrator import Orchestrator


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run the AI orchestrator locally")
    parser.add_argument("--goal", required=True, help="High-level goal for the orchestrator")
    parser.add_argument(
        "--context",
        default=None,
        help="Optional JSON string with additional context",
    )
    parser.add_argument(
        "--log-level",
        default="INFO",
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
    )
    return parser.parse_args()


async def main() -> None:
    args = parse_args()

    logging.basicConfig(
        level=getattr(logging, args.log_level),
        format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
    )

    context = json.loads(args.context) if args.context else {}

    orchestrator = Orchestrator()

    print(f"\nGoal: {args.goal}\n{'=' * 60}")
    results = await orchestrator.run(args.goal, context)

    print("\nResults:")
    print(json.dumps(results, indent=2, default=str))


if __name__ == "__main__":
    asyncio.run(main())
