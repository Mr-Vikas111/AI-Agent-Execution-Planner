"""
tools/code/modify_file.py
Applies a targeted find-and-replace patch to an existing file.
"""

import argparse
from pathlib import Path

from tools.shared.security_guard import assert_path_allowed


def modify_file(file_path: str, old_string: str, new_string: str) -> Path:
    """
    Replace the first occurrence of old_string with new_string in a file.

    Args:
        file_path: Path to the file to modify.
        old_string: Exact text to find (must appear exactly once).
        new_string: Replacement text.

    Returns:
        Resolved Path of the modified file.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If old_string is not found or appears more than once.
    """
    path = Path(file_path).resolve()

    assert_path_allowed(path, operation="modify")

    if not path.exists():
        raise FileNotFoundError(f"{path} does not exist.")

    content = path.read_text(encoding="utf-8")
    occurrences = content.count(old_string)

    if occurrences == 0:
        raise ValueError(f"old_string not found in {path}")
    if occurrences > 1:
        raise ValueError(
            f"old_string appears {occurrences} times in {path}. "
            "Provide more context to uniquely identify the target."
        )

    new_content = content.replace(old_string, new_string, 1)
    path.write_text(new_content, encoding="utf-8")
    return path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Apply a patch to an existing file")
    parser.add_argument("--path", required=True, help="Target file path")
    parser.add_argument("--old", required=True, help="Text to replace")
    parser.add_argument("--new", required=True, help="Replacement text")
    args = parser.parse_args()

    result = modify_file(args.path, args.old, args.new)
    print(f"Modified: {result}")
