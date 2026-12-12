from typing import Any, Dict


def build_escalation_payload(
    *,
    planning_request: Dict[str, Any],
    session_snapshot: Dict[str, Any],
    pipeline_result: Dict[str, Any],
) -> Dict[str, Any]:
    """
    Build the structured escalation payload for second-pass adjudication.

    This does not call ChatGPT.
    It creates the exact bundle that a future ChatGPT adapter will consume.
    """

    validation_result = pipeline_result["validation_result"]

    return {
        "artifact_type": "planning_escalation_payload",
        "planning_request": planning_request,
        "session_snapshot": session_snapshot,
        "raw_draft": pipeline_result["raw_draft"],
        "validation_status": pipeline_result["status"],
        "validation_errors": validation_result["errors"],
        "normalized_output": validation_result["normalized_output"],
        "escalation_reason": "draft_invalid_after_local_generation",
    }
