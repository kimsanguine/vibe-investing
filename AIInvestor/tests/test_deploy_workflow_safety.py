"""Guard against accidental production deployment behavior."""

from __future__ import annotations

from pathlib import Path


WORKFLOW = Path(__file__).resolve().parents[2] / ".github/workflows/deploy-aiinvestor.yml"


def _workflow_text() -> str:
    return WORKFLOW.read_text()


def test_pushes_deploy_only_the_dev_environment() -> None:
    assert "branches: [dev]" in _workflow_text()


def test_production_requires_explicit_manual_confirmation_and_environment() -> None:
    workflow = _workflow_text()

    assert "default: 'dev'" in workflow
    assert "confirm_production:" in workflow
    assert "default: false" in workflow
    assert "github.event.inputs.confirm_production == 'true'" in workflow
    assert "environment: ${{ github.event.inputs.env || 'dev' }}" in workflow


def test_webhook_deploy_never_discards_pending_updates() -> None:
    assert "drop_pending_updates=true" not in _workflow_text()


def test_deploy_validates_required_secrets_before_azure_login() -> None:
    workflow = _workflow_text()

    assert "name: Validate deployment secrets" in workflow
    assert "Missing required GitHub secrets" in workflow
    for secret_name in (
        "AZURE_CREDENTIALS",
        "AZURE_DEPLOYER_CLIENT_ID",
        "TELEGRAM_BOT_TOKEN",
        "DEEPSEEK_API_KEY",
        "TELEGRAM_WEBHOOK_SECRET",
        "USER_ID_SALT",
        "DASHBOARD_ACCESS_KEY",
    ):
        assert secret_name in workflow
