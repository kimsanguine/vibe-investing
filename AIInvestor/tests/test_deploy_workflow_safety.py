"""Guard against accidental production deployment behavior."""

from __future__ import annotations

from pathlib import Path

import yaml


WORKFLOW = Path(__file__).resolve().parents[2] / ".github/workflows/deploy-aiinvestor.yml"


def _workflow() -> dict:
    return yaml.load(WORKFLOW.read_text(), Loader=yaml.BaseLoader)


def test_pushes_deploy_only_the_dev_environment() -> None:
    workflow = _workflow()

    assert workflow["on"]["push"]["branches"] == ["dev"]


def test_production_requires_explicit_manual_confirmation_and_environment() -> None:
    workflow = _workflow()
    dispatch_inputs = workflow["on"]["workflow_dispatch"]["inputs"]
    deploy_job = workflow["jobs"]["deploy"]

    assert dispatch_inputs["env"]["default"] == "dev"
    assert dispatch_inputs["confirm_production"]["default"] == "false"
    assert "confirm_production" in deploy_job["if"]
    assert deploy_job["environment"] == "${{ github.event.inputs.env || 'dev' }}"


def test_webhook_deploy_never_discards_pending_updates() -> None:
    assert "drop_pending_updates=true" not in WORKFLOW.read_text()
