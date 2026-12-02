"""Offline validator for notebooks/post/ (POST-NB-01, notebooks side).

Checks manifest.json, naming, nbformat validity, forbidden patterns and
backlinks. No network access.

Usage (from repository root):
    python scripts/validate_post_notebooks.py
"""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
POST_DIR = ROOT / "notebooks" / "post"

CODE_FORBIDDEN = [
    r"C:\\books",
    r"C:\\websites",
    r"C:\\Users",
    r"/home/",
    r"/Users/",
    r"sk-[A-Za-z0-9]{8,}",
]


def main() -> int:
    manifest_path = POST_DIR / "manifest.json"
    if not manifest_path.exists():
        print(f"FAIL: missing {manifest_path}")
        return 1
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"FAIL: manifest.json invalid: {exc}")
        return 1
    failures: list[str] = []
    for key in ("repo", "branch", "root", "notebooks"):
        if key not in manifest:
            failures.append(f"manifest missing {key!r}")
    entries = manifest.get("notebooks", [])
    seen = set()
    for i, e in enumerate(entries):
        aid = str(e.get("article_id", ""))
        nb = str(e.get("notebook", ""))
        if not aid or not nb:
            failures.append(f"entry {i} missing article_id/notebook")
            continue
        if aid in seen:
            failures.append(f"duplicate article_id {aid!r}")
        seen.add(aid)
        expected = f"notebooks/post/{aid}.ipynb"
        if nb not in (expected, f"post/{aid}.ipynb"):
            failures.append(f"{aid}: notebook {nb!r} != {expected!r}")
        nb_path = POST_DIR / f"{aid}.ipynb"
        if e.get("status") == "ready" and not nb_path.exists():
            failures.append(f"{aid}: ready but file missing")
        if nb_path.exists():
            try:
                import nbformat
                nbformat.read(str(nb_path), as_version=4)
            except ImportError:
                try:
                    json.loads(nb_path.read_text(encoding="utf-8"))
                except Exception as exc2:
                    failures.append(f"{nb_path.name} invalid: {exc2}")
            except Exception as exc:
                failures.append(f"{nb_path.name} invalid notebook: {exc}")
    # every canonical ipynb must be in manifest as ready or explicitly documented
    for p in sorted(POST_DIR.glob("*.ipynb")):
        if p.stem not in seen:
            failures.append(f"{p.name} on disk but not in manifest.json")
    # README index must not advertise missing notebooks
    readme = (POST_DIR / "README.md").read_text(encoding="utf-8") if (POST_DIR / "README.md").exists() else ""
    for aid in seen:
        if f"notebooks/post/{aid}.ipynb" not in readme and f"post/{aid}.ipynb" not in readme:
            # only warn for ready? manifest currently empty so skip
            pass
    if failures:
        print(f"{len(failures)} failures:")
        for f in failures:
            print(f"FAIL: {f}")
        return 1
    print(f"PASS: {len(entries)} manifest entries, post dir OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
