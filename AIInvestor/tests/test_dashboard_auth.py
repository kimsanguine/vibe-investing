"""Regression tests for the operator dashboard request credential."""

from __future__ import annotations

try:
    from dashboard_auth import is_dashboard_key_valid
except ImportError:
    is_dashboard_key_valid = None


def test_accepts_only_the_dashboard_header_value() -> None:
    assert is_dashboard_key_valid is not None
    assert is_dashboard_key_valid("correct-dashboard-key", "correct-dashboard-key")
    assert not is_dashboard_key_valid("query-string-key", "correct-dashboard-key")


def test_rejects_missing_or_short_configured_keys() -> None:
    assert is_dashboard_key_valid is not None
    assert not is_dashboard_key_valid("anything", "")
    assert not is_dashboard_key_valid("anything", "too-short")
    assert not is_dashboard_key_valid("", "correct-dashboard-key")
