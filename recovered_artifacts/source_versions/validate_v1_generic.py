import json
import re
from typing import Any, Dict, List, Optional


STATUS_VALID = "VALID"
STATUS_REPAIRED_VALID = "REPAIRED_VALID"
STATUS_INVALID = "INVALID"


def _strip_code_fences(text: str) -> str:
    stripped = text.strip()

    fenced_match = re.fullmatch(
        r"
