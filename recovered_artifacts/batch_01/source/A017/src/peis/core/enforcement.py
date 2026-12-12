from __future__ import annotations

from typing import Iterable

from peis.core.authority import (
    AuthorityBinding,
    assert_decision_authority,
)
from peis.core.evidence import (
    EvidenceBinding,
    assert_no_mixed_bindings,
)
from peis.core.determinism import (
    DeterminismEnvelope,
    assert_no_mixed_envelopes,
)
from peis.core.stop_states import (
    StopDecision,
    StopState,
    assert_no_custom_stop_state,
)
from peis.core.validation import require


class EnforcementError(ValueError):
    """Raised when cross-module invariants are violated."""


# -------------------------------------------------------
# Core Cross-Module Contracts
# -------------------------------------------------------


def enforce_decision_contract(
    *,
    authority: AuthorityBinding,
    evidence: EvidenceBinding,
    determinism: DeterminismEnvelope,
    decision: StopDecision,
) -> None:
    """
    Enforce full decision validity across ALL core systems.

    This is the single most important enforcement point in PEIS.

    Guarantees:
    - Only authoritative inputs drive decisions
    - Evidence + policy snapshots are consistent
    - Determinism envelope matches evidence binding
    - Stop-state is valid and governed
    """

    # 1. Authority enforcement
    assert_decision_authority(authority)

    # 2. Stop-state validity
    assert_no_custom_stop_state(decision.stop_state)

    # 3. Evidence consistency
    require(
        decision.evidence_snapshot_id == evidence.evidence_snapshot_id,
        "decision evidence_snapshot_id mismatch",
    )
    require(
        decision.policy_snapshot_id == evidence.policy_snapshot_id,
        "decision policy_snapshot_id mismatch",
    )

    # 4. Determinism ↔ Evidence binding enforcement
    require(
        determinism.evidence_snapshot_id == evidence.evidence_snapshot_id,
        "determinism/evidence mismatch (evidence_snapshot_id)",
    )
    require(
        determinism.policy_snapshot_id == evidence.policy_snapshot_id,
        "determinism/evidence mismatch (policy_snapshot_id)",
    )


# -------------------------------------------------------
# Multi-Input Enforcement
# -------------------------------------------------------


def enforce_input_set(
    *,
    authorities: Iterable[AuthorityBinding],
    evidence_bindings: Iterable[EvidenceBinding],
    determinism_envelopes: Iterable[Determinism