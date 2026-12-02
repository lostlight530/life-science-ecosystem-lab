"""Pinned original software identities, not external certifications."""
from __future__ import annotations

import hashlib
from pathlib import Path

BASE_COMMIT = "a313fe835d764ce9798a2074364d49fb544bde4a"
SOURCES = {
    "record_integrity.py": {
        "path": ".github/runtime/life_science_ecosystem_lab/integrity.py",
        "blob": "12ebca4eab07bde6a1dd5e5f37468d2388f23b38"
    },
    "evidence_digest.py": {
        "path": "evidence/normalization.py",
        "blob": "a5510f9c50f6a62d8f60718f713c2d6bbc009739"
    },
    "protein_quality.py": {
        "path": "bio_tool/protein.py",
        "blob": "0279c1d243efc570a5d3e7f8722cf14c32bfaa08"
    },
    "software_contract.py": {
        "path": "framework/src/ls_framework/engine.py",
        "blob": "779f6a557eadb80d3d34945748be0a5f6bbcf3b9"
    }
}


def verified_sources() -> dict:
    result = {}
    for filename, identity in sorted(SOURCES.items()):
        raw = Path(__file__).with_name(filename).read_bytes()
        blob = hashlib.sha1(f"blob {len(raw)}\0".encode("ascii") + raw).hexdigest()
        if blob != identity["blob"]:
            raise ValueError("pinned implementation mismatch: " + filename)
        result[filename] = {
            **identity, "commit": BASE_COMMIT,
            "sha256": hashlib.sha256(raw).hexdigest(),
        }
    return result
