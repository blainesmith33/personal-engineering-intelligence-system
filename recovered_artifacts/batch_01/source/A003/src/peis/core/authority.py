from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Any, Mapping


class AuthorityError(ValueError):
    """Raised when authority rules are violated."""


class AuthorityClass(str, Enum):
    """
    System-wide authority classes.

    These are intentionally narrow and explicit. Anything that participates
    in decisions should be tagged with one of these classes.
    """

    AUTHORITATIVE = "authoritative"
    DERIVED_AUTHORITATIVE = "derived_authoritative"
    ADVISORY = "advisory"
    DESCRIPTIVE = "descriptive"


class EvidenceRole(str, Enum):
    """
    Semantic role for an input or output artifact.

    This is separate