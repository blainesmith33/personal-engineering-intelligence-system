from typing import Any, Callable, Dict

from peis.planning.adjudicate import adjudicate_escalation
from peis.planning.escalation import build_escalation_payload
from peis.planning.pipeline import run_draft_pipeline
from peis.planning.validate import (
    STATUS_INVALID,
    STATUS_REPAIRED_VALID,
    STATUS_VALID,
    validate_and_repair,
)


def run_recovery_pipeline(
    *,
    planning_request: Dict[str, Any],
    session_snapshot: Dict[str, Any],
    model_invoke_fn: Callable[[str], str],
    adjudicator_invoke_fn: Callable[[Dict[str, Any]], str],
) -> Dict[str, Any]:
    """
    Run the minimal single-pass planning recovery flow:

    1. local draft generation
    2. local validation against the bound session snapshot
    3. if invalid, build escalation payload
    4. adjudicate once
    5. validate adjudicated result against the same session snapshot
    6. return final structured outcome
    """

    pipeline_result = run_draft_pipeline(
        planning_request=planning_request,
        session_snapshot=session_snapshot,
        model_invoke_fn=model_invoke_fn,
    )

    if pipeline_result["status"] in {STATUS_VALID, STATUS_REPAIRED_VALID}:
        return {
            "status": pipeline_result["status"],
            "source": "local_draft_pipeline",
            "validated_plan": pipeline_result["validated_plan"],
            "raw_draft": pipeline_result["raw_draft"],
            "validation_result": pipeline_result["validation_result"],
            "escalation_payload": None,
            "adjudicated_raw_output": None,
            "adjudicated_validation_result": None,
            "hard_fail": False,
        }

    escalation_payload = build_escalation_payload(
        planning_request=planning_request,
        session_snapshot=session_snapshot,
        pipeline_result=pipeline_result,
    )

    adjudicated_raw_output = adjudicate_escalation(
        escalation_payload=escalation_payload,
        adjudicator_invoke_fn=adjudicator_invoke_fn,
    )

    adjudicated_validation_result = validate_and_repair(
        adjudicated_raw_output,
        session_snapshot=session_snapshot,
    )

    if adjudicated_validation_result["status"] in {STATUS_VALID, STATUS_REPAIRED_VALID}:
        return {
            "status": adjudicated_validation_result["status"],
            "source": "adjudicated_recovery",
            "validated_plan": adjudicated_validation_result["plan"],
            "raw_draft": pipeline_result["raw_draft"],
            "validation_result": pipeline_result["validation_result"],
            "escalation_payload": escalation_payload,
            "adjudicated_raw_output": adjudicated_raw_output,
            "adjudicated_validation_result": adjudicated_validation_result,
            "hard_fail": False,
        }

    return {
        "status": STATUS_INVALID,
        "source": "adjudicated_recovery",
        "validated_plan": None,
        "raw_draft": pipeline_result["raw_draft"],
        "validation_result": pipeline_result["validation_result"],
        "escalation_payload": escalation_payload,
        "adjudicated_raw_output": adjudicated_raw_output,
        "adjudicated_validation_result": adjudicated_validation_result,
        "hard_fail": True,
    }
