from typing import Any, Dict, Set

from peis.execution.registry import build_default_registry


def get_allowed_action_types(session_snapshot: Dict[str, Any]) -> Set[str]:
    """
    Resolve allowed action types from the authoritative CapabilityRegistry.

    This binds planning legality directly to PEIS execution authority.

    Session snapshot is currently unused for selection logic,
    but remains in the signature for future snapshot-bound filtering.
    """

    registry = build_default_registry()

    # Canonical source of truth
    return set(registry.list_action_types())
