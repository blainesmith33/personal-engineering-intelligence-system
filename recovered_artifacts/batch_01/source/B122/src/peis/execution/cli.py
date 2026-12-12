from __future__ import annotations

import argparse
from pathlib import Path

from peis.execution.executor import execute_plan_record
from peis.execution.persist import persist_execution_result
from peis.execution.registry import CapabilityRegistry, Capability
from peis.plan_record import PlanRecord


def main() -> None:
    parser = argparse.ArgumentParser(description="Execute a PlanRecord and persist results.")
    parser.add_argument("--plan", required=True, help="Path to plan_record.json")
    parser.add_argument("--out", required=True, help="Output root directory")

    args = parser.parse_args()

    plan_path = Path(args.plan)
    out_root = Path(args.out)

    if not plan_path.exists():
        raise SystemExit(f"Plan file not found: {plan_path}")

    plan_record = _load_plan(plan_path)

    registry = CapabilityRegistry()
    _register_default_capabilities(registry)

    result = execute_plan_record(
        registry=registry,
        plan_record=plan_record,
    )

    file_path = persist_execution_result(
        root=out_root,
        record=result,
    )

    print(f"ExecutionResultRecord written to: {file_path}")


def _load_plan(path: Path) -> PlanRecord:
    import json

    with path.open("r", encoding="utf-8") as f:
        payload = json.load(f)

    return PlanRecord.from_dict(payload)


def _register_default_capabilities(registry: CapabilityRegistry) -> None:
    def noop_handler(payload):
        return {"status": "ok"}

    registry.register(
        Capability(
            action_type="noop",
            handler=noop_handler,
        )
    )


if __name__ == "__main__":
    main()
