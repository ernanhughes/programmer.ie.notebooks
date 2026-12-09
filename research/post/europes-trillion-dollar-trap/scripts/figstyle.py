"""Shared editorial style for every figure."""
from __future__ import annotations

import re
from pathlib import Path
from xml.sax.saxutils import escape

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

INK, INK2, INK3, GRID, SURFACE = "#1f2328", "#57606a", "#8a8f98", "#e6e8eb", "#ffffff"
BASE, ADD, ADV, US, CN, COOP, NEUTRAL = "#4f74b3", "#0e9a87", "#d9622b", "#3d5a80", "#7b4fc9", "#2f8f3f", "#9aa1ab"
ADD_LIGHT = "#bfe6df"
FONT = ["Inter", "DejaVu Sans", "Arial", "sans-serif"]

plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": FONT, "font.size": 11,
    "axes.edgecolor": INK3, "axes.labelcolor": INK2, "axes.titlecolor": INK,
    "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True,
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "svg.fonttype": "none",
    "lines.linewidth": 2.2, "legend.frameon": False, "axes.titleweight": "bold", "axes.titlesize": 12,
    "axes.titlelocation": "left", "svg.hashsalt": "europe-energy", "text.parse_math": False,
})


def new(w=8.0, h=5.0, **kw):
    fig, ax = plt.subplots(figsize=(w, h), **kw)
    return fig, ax


def header(fig, title: str, subtitle: str = "", y=0.975):
    fig.text(0.02, y, title, ha="left", va="top", fontsize=14.5, fontweight="bold", color=INK)
    if subtitle:
        fig.text(0.02, y - 0.055, subtitle, ha="left", va="top", fontsize=10.5, color=INK2)


def footer(fig, source: str, note: str = "", y=0.012):
    txt = f"Source: {source}" + (f"   ·   {note}" if note else "")
    fig.text(0.02, y, txt, ha="left", va="bottom", fontsize=8.3, color=INK2, wrap=True)


def save(fig, out_dir: Path, name: str, title: str, desc: str):
    path = out_dir / name
    fig.savefig(path, format="svg", metadata={"Date": None, "Creator": "research/europe-energy/scripts/generate_figures.py"})
    plt.close(fig)
    add_a11y(path, title, desc)
    return path


def add_a11y(path: Path, title: str, desc: str):
    s = path.read_text(encoding="utf-8")
    s = re.sub(r"<svg ", '<svg role="img" aria-labelledby="fig-title fig-desc" ', s, count=1)
    s = re.sub(r"(<svg[^>]*>)", r'\1\n <title id="fig-title">' + escape(title) + '</title>\n <desc id="fig-desc">' + escape(desc) + "</desc>", s, count=1)
    path.write_text(s, encoding="utf-8")


def tn(x, _=None):
    return f"${x/1000:.0f}tn"


# --- native SVG helpers for conceptual diagrams -------------------------------------------------------------
class Svg:
    def __init__(self, w: int, h: int, title: str, desc: str):
        self.w, self.h, self.items = w, h, []
        self.title, self.desc = title, desc

    def rect(self, x, y, w, h, fill="#fff", stroke=INK3, rx=8, sw=1.2, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def text(self, x, y, s, size=13, color=INK, weight="normal", anchor="start", italic=False):
        st = ' font-style="italic"' if italic else ""
        self.items.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}"{st}>{escape(s)}</text>')

    def lines(self, x, y, rows, size=12, color=INK, lh=17, weight="normal", anchor="start"):
        for i, r in enumerate(rows):
            self.text(x, y + i * lh, r, size, color, weight, anchor)

    def arrow(self, x1, y1, x2, y2, color=INK2, sw=1.8, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.items.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" marker-end="url(#arr)"{d}/>')

    def path(self, d, color=INK2, sw=1.8, dash=None, fill="none", marker=True):
        da = f' stroke-dasharray="{dash}"' if dash else ""
        m = ' marker-end="url(#arr)"' if marker else ""
        self.items.append(f'<path d="{d}" stroke="{color}" stroke-width="{sw}" fill="{fill}"{da}{m}/>')

    def write(self, path: Path):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
                f'role="img" aria-labelledby="fig-title fig-desc" font-family="Inter, DejaVu Sans, Arial, sans-serif">\n'
                f' <title id="fig-title">{escape(self.title)}</title>\n <desc id="fig-desc">{escape(self.desc)}</desc>\n'
                f' <defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                f'<path d="M0,0 L10,5 L0,10 z" fill="{INK2}"/></marker></defs>\n'
                f' <rect width="{self.w}" height="{self.h}" fill="{SURFACE}"/>\n')
        path.write_text(head + "\n".join(" " + i for i in self.items) + "\n</svg>\n", encoding="utf-8")
        return path
