from typing import Any, Dict

from peis.planning.draft import generate_draft_plan
from peis.planning.validate import (
    STATUS_INVALID,
    STATUS_REPAIRED_VALID,
    STATUS_VALID,
    validate_and_repair,
)


def run_draft_pipeline(
    *,
    planning_request: Dict[str, Any],
    session_snapshot: Dict[str, Any],
    model_invoke_fn,
) -> Dict[str, Any]:
    """
    Run the minimal planning pipeline:

    1. Generate raw draft
    2. Validate / lightly repair against the bound session snapshot
    3. Return structured result

    This function does NOT escalate to ChatGPT.
    """

    raw_draft = generate_draft_plan(
        planning_request=planning_request,
        session_snapshot=session_snapshot,
        model_invoke_fn=model_invoke_fn,
    )

    validation_result = validate_and_repair(
        raw_draft,
        session_snapshot=session_snapshot,
    )

    status = validation_result["status"]

    if status in {STATUS_VALID, STATUS_REPAIRED_VALID}:
        return {
            "status": status,
            "raw_draft": raw_draft,
            "validated_plan": validation_result["plan"],
            "validation_result": validation_result,
            "escalation_required": False,
        }

    if status == STATUS_INVALID:
        return {
            "status": STATUS_INVALID,
            "raw_draft": raw_draft,
            "validated_plan": None,
            "validation_result": validation_result,
            "escalation_required": True,
        }

    raise RuntimeError(f"unexpected validation status: {status}")
