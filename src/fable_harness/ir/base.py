"""Base strict Pydantic model, semantics mode literal, and key-uniqueness helpers."""

from __future__ import annotations

from collections.abc import Hashable, Iterable
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict

from fable_harness.ir.errors import CFSIRError

SemanticsMode = Literal["strengthened_v1", "strict_baseline", "strengthened_v2"]


class StrictModel(BaseModel):
    """Closed-object Pydantic v2 base model forbidding extra properties."""

    model_config = ConfigDict(extra="forbid")


def ensure_unique_keys(keys: Iterable[Hashable], label: str = "key") -> list[Any]:
    """Validate that all keys in an iterable are unique, returning them in order."""
    seen: set[Any] = set()
    ordered: list[Any] = []
    for key in keys:
        if key in seen:
            raise CFSIRError(
                f"Duplicate {label}: {key!r}. Provide unique {label} entries.",
                details={"label": label, "duplicate": key},
            )
        seen.add(key)
        ordered.append(key)
    return ordered


def ensure_clean_identifier(value: str, label: str = "identifier") -> str:
    """Reject NUL and ASCII control characters that truncate or corrupt solver symbols."""
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in value):
        raise CFSIRError(
            f"Invalid control character in {label} {value!r}.",
            details={"label": label, "value": repr(value)},
        )
    return value


__all__ = [
    "StrictModel",
    "SemanticsMode",
    "ensure_unique_keys",
    "ensure_clean_identifier",
]
