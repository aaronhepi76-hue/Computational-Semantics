"""Pytest fixtures for deterministic cross-test garbage collection before SLA checks."""

from __future__ import annotations

import gc
from collections.abc import Iterator

import pytest


@pytest.fixture(autouse=True)
def _collect_cross_test_z3_garbage() -> Iterator[None]:
    """Flush dead Z3 AstRef finalizers from prior tests while keeping GC enabled in-test."""
    gc.collect()
    yield
