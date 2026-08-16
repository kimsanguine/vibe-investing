"""Regression checks for dashboard key transport."""

from __future__ import annotations

from pathlib import Path
import re


PROJECT_ROOT = Path(__file__).resolve().parent.parent


def test_dashboard_never_puts_the_operator_key_in_a_url() -> None:
    dashboard = (PROJECT_ROOT / "static_web" / "dashboard.html").read_text()

    assert "?key=" not in dashboard
    assert "X-Dashboard-Key" in dashboard
    assert "sessionStorage" in dashboard


def test_function_cors_allows_only_the_dashboard_key_header() -> None:
    function_app = (PROJECT_ROOT / "function_app.py").read_text()

    assert '"Content-Type, X-Telegram-Init-Data, X-Dashboard-Key"' in function_app
    assert 'req.headers.get("X-Dashboard-Key", "")' in function_app


def test_csv_routes_handle_header_preflight() -> None:
    function_app = (PROJECT_ROOT / "function_app.py").read_text()

    for route in ("dashboard_pm_holders_csv", "dashboard_export_daily", "dashboard_export"):
        match = re.search(
            rf'@app\.route\(route="{route}".*?\nasync def .*?(?=\n@app\.route|\Z)',
            function_app,
            re.DOTALL,
        )
        assert match is not None
        assert 'methods=["GET", "OPTIONS"]' in match.group(0)
        assert 'if req.method == "OPTIONS":' in match.group(0)
        assert "headers = dict(_CORS_HEADERS)" in match.group(0)
