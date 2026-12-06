"""Base strict Pydantic model, semantics mode literal, and key-uniqueness helpers."""

from __future__ import annotations

from collections.abc import Hashable, Iterable
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict

from fable_harness.ir.errors import CFSIRError

SemanticsMode = Literal["strengthened_v1", "strict_baseline"]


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


__all__ = [
    "StrictModel",
    "SemanticsMode",
    "ensure_unique_keys",
]
