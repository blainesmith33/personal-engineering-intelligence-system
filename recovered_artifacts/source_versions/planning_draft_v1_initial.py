import json
from typing import Dict, Any


def _build_prompt(
    *,
    planning_request: Dict[str, Any],
    session_snapshot: Dict[str, Any],
) -> str:
    """
    Build deterministic prompt for draft generation.

    This is intentionally rigid and minimal.
    """

    return f"""
You are a PEIS draft planning system.

You MUST follow these rules:

- You are NOT an autonomous planner.
- You are a STRUCTURED DRAFT GENERATOR ONLY.
- You MUST only use capabilities that exist in the provided capability inventory snapshot.
- You MUST NOT invent actions, fields, or domains.
- If uncertain, you MUST omit rather than guess.

OUTPUT RULES:

- Output MUST be valid JSON.
- Output MUST contain ONLY the plan draft.
- NO explanations.
- NO commentary.
- NO markdown.

---

SESSION SNAPSHOT (authoritative context):
{json.dumps(session_snapshot, separators=(",", ":"), sort_keys=True)}

---

PLANNING REQUEST:
{json.dumps(planning_request, separators=(",", ":"), sort_keys=True)}

---

Generate a structured draft plan now.
""".strip()


def generate_draft_plan(
    *,
    planning_request: Dict[str, Any],
    session_snapshot: Dict[str, Any],
    model_invoke_fn,
) -> str:
    """
    Generate a draft plan using the local model.

    model_invoke_fn must be a callable:
        fn(prompt: str) -> str

    This keeps the planning layer decoupled from Open WebUI or Ollama specifics.
    """

    prompt = _build_prompt(
        planning_request=planning_request,
        session_snapshot=session_snapshot,
    )

    raw_output = model_invoke_fn(prompt)

    return raw_output
