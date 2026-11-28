"""Offline validator for notebooks/distillation/ chapter notebooks.

Checks every NN-chapter.ipynb:
  1. Valid Jupyter notebook format, correct kernel metadata.
  2. Chapter header: H1 title, programmer.ie link, Colab badge/link, sections A-I.
  3. No private dependencies: no absolute local paths, no private-repo imports,
     no secrets in code cells.
  4. Fresh-kernel execution: every code cell runs, no errors.

Usage (from repository root):
    python scripts/validate_distillation_notebooks.py [--timeout 600] [NN ...]

Only the standard environment plus nbformat/nbclient is required.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NB_DIR = ROOT / "notebooks" / "distillation"

import nbformat
from nbclient import NotebookClient

KERNEL = {"display_name": "Python 3", "language": "python", "name": "python3"}

REQUIRED_SECTIONS = [
    "## What you will learn",
    "## Setup",
    "## The problem",
    "## The implementation",
    "## Source and provenance",
]

CODE_FORBIDDEN = [
    r"C:\\books",
    r"C:\\websites",
    r"C:\\Users",
    r"/home/",
    r"/Users/",
    r"import\s+examples\.",
    r"from\s+examples",
    r"content/books/distillation/_index",
    r"repo_root\(",
    r"sk-[A-Za-z0-9]{8,}",
]


def check_structure(nb, num: int) -> list[str]:
    problems: list[str] = []
    ks = nb.metadata.get("kernelspec", {})
    for key, want in KERNEL.items():
        if ks.get(key) != want:
            problems.append(f"kernelspec {key}={ks.get(key)!r}, want {want!r}")
    li = nb.metadata.get("language_info", {})
    if li.get("name") != "python":
        problems.append(f"language_info.name={li.get('name')!r}")
    md = "\n".join(
        "".join(c["source"]) if isinstance(c["source"], list) else c["source"]
        for c in nb.cells
        if c.cell_type == "markdown"
    )
    if not md.startswith(f"# Chapter {num:02d}:"):
        problems.append("missing H1 chapter header")
    if f"programmer.ie/book/distillation/{num:02d}/" not in md:
        problems.append("missing programmer.ie chapter link")
    if "colab.research.google.com" not in md:
        problems.append("missing Colab link/badge")
    for section in REQUIRED_SECTIONS:
        if section not in md:
            problems.append(f"missing section {section!r}")
    gh = f"github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/distillation/{num:02d}-chapter.ipynb"
    if gh not in md:
        problems.append("missing GitHub URL")
    code = "\n".join(
        "".join(c["source"]) if isinstance(c["source"], list) else c["source"]
        for c in nb.cells
        if c.cell_type == "code"
    )
    for pat in CODE_FORBIDDEN:
        if re.search(pat, code):
            problems.append(f"forbidden code pattern {pat!r}")
    if not any(c.cell_type == "code" for c in nb.cells):
        problems.append("no code cells")
    return problems


def execute(nb_path: Path, timeout: int) -> tuple[bool, str]:
    nb = nbformat.read(nb_path, as_version=4)
    for cell in nb.cells:
        if cell.cell_type == "code":
            cell["outputs"] = []
            cell["execution_count"] = None
    client = NotebookClient(nb, timeout=timeout, kernel_name="python3")
    try:
        client.execute()
    except Exception as exc:  # noqa: BLE001 - report any execution failure
        return False, f"{type(exc).__name__}: {str(exc)[:300]}"
    for cell in nb.cells:
        if cell.cell_type == "code":
            for out in cell.get("outputs", []):
                if out.get("output_type") == "error":
                    return False, f"{out.get('ename')}: {out.get('evalue', '')[:200]}"
    return True, "executed, no errors"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("chapters", nargs="*", help="chapter numbers, e.g. 7 8 (default: all)")
    args = parser.parse_args()

    if args.chapters:
        files = [NB_DIR / f"{int(n):02d}-chapter.ipynb" for n in args.chapters]
    else:
        files = sorted(NB_DIR.glob("[0-9][0-9]-chapter.ipynb"))

    failed = 0
    for path in files:
        num = int(path.stem.split("-")[0])
        try:
            nb = nbformat.read(path, as_version=4)
            nbformat.validate(nb)
        except Exception as exc:  # noqa: BLE001
            print(f"{path.name}: STRUCTURE FAIL ({exc})")
            failed += 1
            continue
        problems = check_structure(nb, num)
        if problems:
            print(f"{path.name}: STRUCTURE FAIL ({'; '.join(problems)})")
            failed += 1
            continue
        ok, msg = execute(path, args.timeout)
        print(f"{path.name}: {'PASS' if ok else 'EXEC FAIL (' + msg + ')'}")
        if not ok:
            failed += 1
    print(f"{len(files) - failed}/{len(files)} notebooks PASSED")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
