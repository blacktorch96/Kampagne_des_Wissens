"""Berechnet stabile Content-Hashes für Regionen/Gebiete/Räume/Fragen/Karten."""

from __future__ import annotations

import hashlib
import json


def compute_hash(payload: dict) -> str:
    """Bildet einen stabilen SHA-256-Hash über ein JSON-serialisierbares Mapping."""
    canonical = json.dumps(payload, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()
