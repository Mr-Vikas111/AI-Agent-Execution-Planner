"""
tools/code/write_file.py
Writes content to a new file, creating parent directories as needed.
"""

import argparse
import sys
from pathlib import Path

from tools.shared.security_guard import assert_path_allowed


def write_file(file_path: str, content: str, overwrite: bool = False) -> Path:
    """
    Write content to a file.

    Args:
        file_path: Destination path (relative to repo root or absolute).
        content: File content as a string.
        overwrite: If False (default), raise an error if the file already exists.

    Returns:
        Resolved Path of the written file.

    Raises:
        FileExistsError: If the file exists and overwrite is False.
    """
    path = Path(file_path).resolve()

    assert_path_allowed(path, operation="write")

    if path.exists() and not overwrite:
        raise FileExistsError(
            f"{path} already exists. Use --overwrite to replace it."
        )

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Write content to a file")
    parser.add_argument("--path", required=True, help="Destination file path")
    parser.add_argument(
        "--content", required=True, help="File content (use - to read from stdin)"
    )
    parser.add_argument("--overwrite", action="store_true", default=False)
    args = parser.parse_args()

    content = sys.stdin.read() if args.content == "-" else args.content
    result = write_file(args.path, content, args.overwrite)
    print(f"Written: {result}")
