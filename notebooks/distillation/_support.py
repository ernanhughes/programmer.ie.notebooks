"""Shared helpers for the Distillation From First Principles notebooks.

The notebooks are self-contained and Colab-compatible: they do not require the
private book repository.  This module is used only for local development and
validation, where it resolves the repository root by walking parent directories
looking for the distillation book's content tree.

Notebooks import this module from their own directory, exactly as the Retrieval
and Language book notebooks import ``_support``.
"""

from __future__ import annotations

from pathlib import Path
import sys

MARKER = Path("content") / "books" / "distillation" / "_index.md"


def repo_root(start=None):
    """Return the repository root containing content/books/distillation/_index.md.

    Raises FileNotFoundError when the marker is absent (e.g. on Google Colab or
    in a clean checkout of the public notebooks repository).  Notebooks must not
    depend on this function for their default execution path.
    """
    if start is None:
        start = Path.cwd()
    start = Path(start).resolve()
    for candidate in (start, *start.parents):
        if (candidate / MARKER).is_file():
            return candidate
    raise FileNotFoundError(
        "Could not find %s while walking parents from %s" % (MARKER, start)
    )


def add_to_sys_path(path):
    resolved = str(Path(path).resolve())
    if resolved not in sys.path:
        sys.path.insert(0, resolved)


# Notebooks import this module from their own directory.
add_to_sys_path(Path(__file__).resolve().parent)

ROOT = None
try:
    ROOT = repo_root()
except FileNotFoundError:
    ROOT = None


def try_import(name):
    """Import an optional dependency; return None when it is unavailable."""
    try:
        return __import__(name)
    except Exception:
        return None


def chapter_path(n):
    """Return the source chapter Markdown path for chapter number n, if present."""
    if ROOT is None:
        return None
    return ROOT / "content" / "books" / "distillation" / f"{n:02d}-chapter.md"


def chapter_title(n):
    """Read the Hugo title front matter for chapter number n, if present."""
    path = chapter_path(n)
    if path is None or not path.is_file():
        return None
    text = path.read_text(encoding="utf-8")
    for line in text.splitlines():
        if line.strip().startswith("title ="):
            return line.split('"')[1]
    return None
