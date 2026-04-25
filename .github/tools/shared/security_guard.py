"""
tools/shared/security_guard.py
Centralised protection checks used by all tools.

Import and call `assert_path_allowed(path)` before any file read, write,
or display operation inside a tool.
"""

from __future__ import annotations

import fnmatch
import re
from pathlib import Path

# ---------------------------------------------------------------------------
# Protected file patterns — NEVER read, write, display, or log these files.
# ---------------------------------------------------------------------------

PROTECTED_FILE_PATTERNS: tuple[str, ...] = (
    ".env",
    ".env.*",
    "*.pem",
    "*.key",
    "*.p12",
    "*.pfx",
    "*.crt",
    "*.cert",
    "id_rsa",
    "id_ed25519",
    "id_ecdsa",
    "*.ppk",
    "*.secret",
    "*credentials*",
    "*password*",
    "*passwd*",
    ".netrc",
)

PROTECTED_DIRECTORIES: tuple[str, ...] = (
    ".ssh",
    ".aws",
    ".gnupg",
    ".kube",
)

# Regex to detect suspicious secret-like content in strings (for logging guard)
_SECRET_PATTERN = re.compile(
    r"(password|passwd|secret|token|api[_-]?key|private[_-]?key"
    r"|aws[_-]?secret|bearer)\s*[=:]\s*\S+",
    re.IGNORECASE,
)


def is_protected_path(path: Path) -> bool:
    """
    Return True if *path* resolves to a protected file or directory.

    Args:
        path: Absolute or relative Path to check.

    Returns:
        True if the path is forbidden; False otherwise.
    """
    name = path.name

    for pattern in PROTECTED_FILE_PATTERNS:
        if fnmatch.fnmatch(name, pattern):
            return True

    for part in path.parts:
        if part in PROTECTED_DIRECTORIES:
            return True

    return False


def assert_path_allowed(path: Path | str, operation: str = "access") -> None:
    """
    Raise PermissionError if the path is protected.

    Args:
        path: File path to check.
        operation: Human-readable operation name (e.g., 'read', 'write').

    Raises:
        PermissionError: If the path matches a protected pattern.
    """
    resolved = Path(path).resolve()
    if is_protected_path(resolved):
        raise PermissionError(
            f"Security block: cannot {operation} {resolved.name!r}. "
            "This file matches a protected pattern (secrets / credentials / keys). "
            "Access environment variables via os.environ.get() instead."
        )


def mask_secrets(text: str) -> str:
    """
    Replace potential secret values in a string with '***'.
    Use before logging any user-supplied or file-derived content.

    Args:
        text: String that may contain secret key=value pairs.

    Returns:
        String with secret values replaced by '***'.
    """
    return _SECRET_PATTERN.sub(lambda m: m.group(0).split("=")[0] + "=***", text)
