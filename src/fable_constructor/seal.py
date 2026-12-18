"""A sealed world's commitment and its check (14 specification, section 3.3, decision 5).

Case-free: the commitment of a world file is the sha256, in hex, of the salt's bytes followed by the file's bytes.
The salt keeps anyone who reads the record from recovering a small world by trying candidates against the commitment.
"""
from __future__ import annotations

import hashlib

SEAL_VERSION = "seal 1"


def commitment(salt: bytes, world_bytes: bytes) -> str:
    if len(salt) != 32:
        raise ValueError("the salt is 32 bytes")
    return hashlib.sha256(salt + world_bytes).hexdigest()


def matches(salt: bytes, world_bytes: bytes, committed: str) -> bool:
    return commitment(salt, world_bytes) == committed
