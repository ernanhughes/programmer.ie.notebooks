"""Validate the published figure set: existence, XML validity, viewBox, accessible title/desc, source attribution.

    python research/europe-energy/scripts/validate_figures.py
"""
from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from pathlib import Path

PKG = Path(__file__).resolve().parents[1]
FIG_DIR = PKG.parents[1] / "static" / "images" / "post" / "europes-trillion-dollar-trap"
REQUIRED = [
    "europe-economic-commitments.svg", "europe-daily-economic-ledger.svg", "europe-competing-investment-priorities.svg",
    "europe-energy-shock-income-loss.svg", "europe-affordable-energy-dividend.svg", "lisbon-to-vladivostok-economic-integration.svg",
    "europe-alternative-energy-frontier.svg", "manufacturing-where-the-energy-is.svg", "autonomous-economy-cost-structure.svg",
    "ai-robotics-investment-gap.svg", "europe-ai-adoption-opportunity.svg", "europe-ordinary-versus-additional-growth.svg",
    "europe-fifty-year-growth-opportunity.svg", "europe-additional-gdp-above-baseline.svg", "europe-russia-cooperation-dividend.svg",
    "doubling-europe-economy.svg", "europe-stagnation-and-recession.svg", "europe-peace-dividend.svg",
    "europe-cumulative-investment-scenarios.svg", "europe-two-economic-futures.svg", "europe-russia-peace-partnership.svg",
]
NS = "{http://www.w3.org/2000/svg}"


def validate(fig_dir: Path = FIG_DIR) -> list[str]:
    problems = []
    for name in REQUIRED:
        p = fig_dir / name
        if not p.exists():
            problems.append(f"{name}: missing")
            continue
        try:
            root = ET.parse(p).getroot()
        except ET.ParseError as e:
            problems.append(f"{name}: invalid XML ({e})")
            continue
        if root.tag != NS + "svg":
            problems.append(f"{name}: root is not <svg>")
        if not root.get("viewBox"):
            problems.append(f"{name}: no viewBox")
        if root.find(NS + "title") is None or not (root.find(NS + "title").text or "").strip():
            problems.append(f"{name}: no <title>")
        if root.find(NS + "desc") is None:
            problems.append(f"{name}: no <desc>")
        text = p.read_text(encoding="utf-8")
        if "Source:" not in text and "Diagram: author" not in text:
            problems.append(f"{name}: no source attribution")
        if p.stat().st_size > 400_000:
            problems.append(f"{name}: larger than 400 KB")
    return problems


if __name__ == "__main__":
    pr = validate()
    print("\n".join(pr) if pr else f"OK: {len(REQUIRED)} figures valid")
    sys.exit(1 if pr else 0)
