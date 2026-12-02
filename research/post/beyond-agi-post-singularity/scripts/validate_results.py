"""Regression check: re-run all experiments into a scratch copy and compare result digests with results/manifest.json.

Deterministic experiments must reproduce bit-identical result blocks (same platform and library
versions). Exits non-zero on any mismatch.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check_static():
    """Checks that need no re-run: data checksum, notebook embeds, figure input hashes."""
    import hashlib
    problems = []
    src = json.loads((ROOT / "data" / "sources.json").read_text())
    for name, meta in src.items():
        h = hashlib.sha256((ROOT / "data" / "raw" / name).read_bytes()).hexdigest()
        if h != meta.get("sha256"):
            problems.append(f"data checksum mismatch: {name}")
    sys.path.insert(0, str(ROOT / "scripts"))
    from build_notebooks import embed_files
    current = embed_files()
    for nb in sorted((ROOT / "notebooks").glob("*.ipynb")):
        text = nb.read_text()
        cell = next(c for c in json.loads(text)["cells"] if c["cell_type"] == "code" and "FILES = json.loads(" in "".join(c["source"]))
        src_code = "".join(cell["source"])
        blob = src_code.split("FILES = json.loads(", 1)[1].split(")\nWORK", 1)[0]
        embedded = json.loads(json.loads(blob))
        if embedded != current:
            problems.append(f"stale notebook embed: {nb.name}")
    man = json.loads((ROOT / "publication" / "figure-manifest.json").read_text())
    gen = (ROOT / "scripts" / "generate_figures.py").read_bytes()
    for f in man:
        h = hashlib.sha256(b"".join((ROOT / s_).read_bytes() for s_ in f["sources"] if (ROOT / s_).exists()) + gen).hexdigest()
        if h != f.get("inputs_sha256"):
            problems.append(f"stale figure: {f['id']}")
    return problems


def main():
    static_problems = check_static()
    print(f"static checks: {len(static_problems)} problem(s)")
    for p_ in static_problems:
        print("  ", p_)
    stored = json.loads((ROOT / "results" / "manifest.json").read_text())["artifacts"]
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp) / "repo"
        shutil.copytree(ROOT, tmp, ignore=shutil.ignore_patterns("results", "figures", "notebooks", "__pycache__", ".pytest_cache"))
        subprocess.run([sys.executable, str(tmp / "scripts" / "run_all.py")], check=True, capture_output=True)
        fresh = json.loads((tmp / "results" / "manifest.json").read_text())["artifacts"]
    bad = [k for k in stored if stored[k]["sha256_results"] != fresh.get(k, {}).get("sha256_results")]
    missing = [k for k in fresh if k not in stored]
    print(f"compared {len(stored)} artifacts; mismatches: {len(bad)}; new: {len(missing)}")
    for k in bad:
        print("  MISMATCH", k)
    sys.exit(1 if bad or missing or static_problems else 0)


if __name__ == "__main__":
    main()
