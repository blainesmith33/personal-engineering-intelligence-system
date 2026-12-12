from __future__ import annotations

from dataclasses import asdict, is_dataclass
from enum import Enum
from typing import Any, Mapping

from peis.core.validation import require_mapping
from peis.execution.registry import CapabilityRegistry, execute_capability
from peis.execution.result_record import (
    ExecutionResultRecord,
    build_execution_result_record,
)
from peis.plan_record import PlanRecord, PlanStep


class ExecutionError(ValueError):
    """Raised when execution invariants are violated."""


def execute_plan_record(
    *,
    registry: CapabilityRegistry,
    plan_record: PlanRecord,
) -> ExecutionResultRecord:
    """
    Execute a PlanRecord deterministically through the registered capability surface.

    Enforces:
    - plan_record must be valid
    - only registered capabilities may execute
    - per-step human authorization is enforced by both the PlanStep and capability
    - execution stops on first failure
    - return value is always an ExecutionResultRecord
    """
    if not isinstance(registry, CapabilityRegistry):
        raise ExecutionError("registry must be a CapabilityRegistry")

    if not isinstance(plan_record, PlanRecord):
        raise ExecutionError("plan_record must be a PlanRecord")

    authority = _extract_required_mapping(plan_record, "authority")
    evidence = _extract_required_evidence_mapping(plan_record)
    determinism = _extract_required_mapping(plan_record, "determinism")

    plan_record_id = _extract_required_non_empty_str(plan_record, "plan_record_id")
    subject_id = _extract_required_non_empty_str(plan_record, "subject_id")
    decision_record_id = _extract_plan_decision_record_id(plan_record)

    step_results: list[dict[str, Any]] = []

    for index, step in enumerate(plan_record.steps):
        if not isinstance(step, PlanStep):
            raise ExecutionError(f"plan_record.steps[{index}] must be a PlanStep")

        input_payload = _build_step_payload(plan_record=plan_record, step=step)

        try:
            output = execute_capability(
                registry=registry,
                action_type=step.action_type,
                payload=input_payload,
                human_authorized=plan_record.human_authorized,
            )
            require_mapping(output, field_name="capability_output")

            step_results.append(
                {
                    "step_index": index,
                    "step_id": step.step_id,
                    "action_type": step.action_type,
                    "status": "SUCCEEDED",
                    "input_payload": input_payload,
                    "output_payload": dict(output),
                    "error": None,
                }
            )

        except Exception as exc:
            step_results.append(
                {
                    "step_index": index,
                    "step_id": step.step_id,
                    "action_type": step.action_type,
                    "status": "FAILED",
                    "input_payload": input_payload,
                    "output_payload": None,
                    "error": {
                        "error_type": type(exc).__name__,
                        "message": str(exc),
                    },
                }
            )
            break

    execution_status = _derive_execution_status(step_results)
    summary = _build_summary(step_results)

    return build_execution_result_record(
        authority=authority,
        evidence=evidence,
        determinism=determinism,
        plan_record_id=plan_record_id,
        decision_record_id=decision_record_id,
        subject_id=subject_id,
        execution_status=execution_status,
        step_results=step_results,
        summary=summary,
        emitted_by="executor_v1",
    )


def _build_step_payload(
    *,
    plan_record: PlanRecord,
    step: PlanStep,
) -> dict[str, Any]:
    metadata: Mapping[str, Any]
    if step.metadata is None:
        metadata = {}
    else:
        require_mapping(step.metadata, field_name="step.metadata")
        metadata = step.metadata

    return {
        "plan_record_id": plan_record.plan_record_id,
        "subject_id": plan_record.subject_id,
        "plan_type": plan_record.plan_type,
        "basis_decision_record_id": plan_record.basis_decision_record_id,
        "basis_stop_state": plan_record.basis_stop_state.value,
        "step_id": step.step_id,
        "action_type": step.action_type,
        "description": step.description,
        "requires_human_authorization": step.requires_human_authorization,
        "metadata": dict(metadata),
    }


def _derive_execution_status(step_results: list[Mapping[str, Any]]) -> str:
    if not step_results:
        return "SKIPPED"

    if all(step["status"] == "SUCCEEDED" for step in step_results):
        return "SUCCEEDED"

    if step_results[0]["status"] == "FAILED":
        return "FAILED"

    return "PARTIAL"


def _build_summary(step_results: list[Mapping[str, Any]]) -> dict[str, int]:
    return {
        "steps_total": len(step_results),
        "steps_succeeded": sum(1 for step in step_results if step["status"] == "SUCCEEDED"),
        "steps_failed": sum(1 for step in step_results if step["status"] == "FAILED"),
        "steps_skipped": sum(1 for step in step_results if step["status"] == "SKIPPED"),
    }


def _extract_required_mapping(obj: Any, field_name: str) -> Mapping[str, Any]:
    raw_value = getattr(obj, field_name, None)
    normalized = _normalize_to_mapping(raw_value, field_name=field_name)
    return normalized


def _extract_required_evidence_mapping(plan_record: PlanRecord) -> Mapping[str, Any]:
    evidence = getattr(plan_record, "evidence", None)
    if evidence is not None:
        return _normalize_to_mapping(evidence, field_name="evidence")

    authority = _normalize_to_mapping(getattr(plan_record, "authority", None), field_name="authority")
    evidence_snapshot_id = authority.get("evidence_snapshot_id")
    policy_snapshot_id = authority.get("policy_snapshot_id")

    if not isinstance(evidence_snapshot_id, str) or not evidence_snapshot_id.strip():
        raise ExecutionError(
            "plan_record must provide evidence or authority.evidence_snapshot_id"
        )
    if not isinstance(policy_snapshot_id, str) or not policy_snapshot_id.strip():
        raise ExecutionError(
            "plan_record must provide evidence or authority.policy_snapshot_id"
        )

    return {
        "evidence_snapshot_id": evidence_snapshot_id.strip(),
        "policy_snapshot_id": policy_snapshot_id.strip(),
    }


def _extract_required_non_empty_str(obj: Any, field_name: str) -> str:
    value = getattr(obj, field_name, None)
    if not isinstance(value, str) or not value.strip():
        raise ExecutionError(f"{field_name} must be a non-empty string")
    return value.strip()


def _extract_plan_decision_record_id(plan_record: PlanRecord) -> str:
    value = getattr(plan_record, "decision_record_id", None)
    if isinstance(value, str) and value.strip():
        return value.strip()

    fallback = getattr(plan_record, "basis_decision_record_id", None)
    if isinstance(fallback, str) and fallback.strip():
        return fallback.strip()

    raise ExecutionError(
        "plan_record must provide decision_record_id or basis_decision_record_id"
    )


def _normalize_to_mapping(value: Any, *, field_name: str) -> Mapping[str, Any]:
    if value is None:
        raise ExecutionError(f"{field_name} must be present")

    normalized = _normalize_value(value)
    require_mapping(normalized, field_name=field_name)
    return normalized


def _normalize_value(value: Any) -> Any:
    if isinstance(value, Mapping):
        return {str(k): _normalize_value(v) for k, v in value.items()}

    if isinstance(value, Enum):
        return value.value

    if is_dataclass(value):
        return _normalize_value(asdict(value))

    to_dict = getattr(value, "to_dict", None)
    if callable(to_dict):
        return _normalize_value(to_dict())

    if hasattr(value, "__dict__") and not isinstance(value, (str, bytes, bytearray)):
        raw = {
            key: val
            for key, val in vars(value).items()
            if not key.startswith("_")
        }
        return _normalize_value(raw)

    if isinstance(value, (list, tuple)):
        return [_normalize_value(item) for item in value]

    return value
