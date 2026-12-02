"""Shared helpers: result persistence with provenance metadata."""
from __future__ import annotations

import hashlib
import json
import math
import platform
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
RESULTS = ROOT / "results"


def _clean(o):
    if isinstance(o, dict):
        return {str(k): _clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_clean(v) for v in o]
    if isinstance(o, np.ndarray):
        return _clean(o.tolist())
    if isinstance(o, (np.floating,)):
        o = float(o)
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    if isinstance(o, float):
        if math.isnan(o):
            return "NaN"
        if math.isinf(o):
            return "Infinity" if o > 0 else "-Infinity"
    return o


def save(exp_id: str, name: str, payload: dict, config: dict, evidence: str) -> Path:
    """evidence: one of analytical_identity | mathematical_proposition | numerical_demonstration |
    simulation_outcome | empirical_estimate | illustrative."""
    out_dir = RESULTS / exp_id
    out_dir.mkdir(parents=True, exist_ok=True)
    doc = {
        "experiment": exp_id,
        "artifact": name,
        "evidence_type": evidence,
        "config": _clean(config),
        "environment": {"python": sys.version.split()[0], "numpy": np.__version__, "platform": platform.platform()},
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "results": _clean(payload),
    }
    path = out_dir / f"{name}.json"
    path.write_text(json.dumps(doc, indent=2, sort_keys=False))
    return path


def digest(path: Path) -> str:
    """Hash of the results block only (excludes timestamp/environment) for regression comparison."""
    doc = json.loads(Path(path).read_text())
    blob = json.dumps(doc["results"], sort_keys=True).encode()
    return hashlib.sha256(blob).hexdigest()
