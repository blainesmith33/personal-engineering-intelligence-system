import json
import re
from typing import Any, Dict, List, Optional

from peis.planning.contracts import get_allowed_action_types


STATUS_VALID = "VALID"
STATUS_REPAIRED_VALID = "REPAIRED_VALID"
STATUS_INVALID = "INVALID"

_ALLOWED_TOP_LEVEL_KEYS = {"objective", "steps"}
_ALLOWED_STEP_KEYS = {"action_type"}


def _strip_code_fences(text: str) -> str:
    stripped = text.strip()

    fenced_match = re.fullmatch(
        r"
