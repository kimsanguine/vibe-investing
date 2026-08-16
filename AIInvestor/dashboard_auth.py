"""Authentication helpers for the operator-only dashboard APIs."""

from __future__ import annotations

import hmac


def is_dashboard_key_valid(provided: str, expected: str) -> bool:
    """Accept a configured dashboard key only when it arrives in a header."""
    expected = expected.strip()
    provided = provided.strip()
    return len(expected) >= 16 and bool(provided) and hmac.compare_digest(provided, expected)
