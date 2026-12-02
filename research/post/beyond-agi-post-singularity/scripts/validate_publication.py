"""Publication validation: source markdown + (optionally) the Hugo-rendered HTML.

Usage: python scripts/validate_publication.py <article.md> [<rendered index.html>] [--static <static dir>]
Checks: front matter (draft), citations resolve and are all listed, references have links,
figures exist, notebook links point at existing notebooks, no production debris, math
delimiters balanced, rendered math passes through un-escaped, MathJax present, numbers quoted
in the article that are tagged in CHECKS match stored results.
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

DEBRIS = ["utm_source", "chatgpt", "ChatGPT", "openai.com", "TODO", "Editorial assessment", "&#x20;", "\\\\(",
          "{{REFERENCES}}", "{{NOTEBOOK_ROWS}}", "favicon", "Worked for", "You said", "+1](", "DOI+1", "arXiv+1",
          "Revision assessment"]

# (exact text that must appear in the article, results file, json path, tolerance, formatter)
CHECKS = [
    ("788", "e02/diffusion_table", ["rows", 0, "F_H_discounted"], 0.5),
    ("1,013", "e02/diffusion_table", ["rows", 1, "F_H_discounted"], 0.5),
    ("4,725", "e02/diffusion_table", ["rows", 2, "F_H_discounted"], 0.5),
    ("241.4", "e02/diffusion_table", ["rows", 2, "v_at", "36"], 0.05),
    ("0.941", "e05/thresholds", ["delta_available"], 0.0005),
    ("median of 5.7 months", "e13/frontier_lag", ["summary", "median_lag"], 0.05),
    ("10.3 months in 2024", "e13/frontier_lag", ["window_sensitivity", "2024-01-01..2024-12-31", "median"], 0.05),
    ("4.9 months in 2025", "e13/frontier_lag", ["window_sensitivity", "2025-01-01..2025-09-29", "median"], 0.05),
    ("7.5 months if only", "e13/frontier_lag", ["median_lag_unrestricted_open_only"], 0.05),
    ("nine rounds", "e06/verification", ["forgiving_incentive", "k_min"], 0),
    ("0.66", "e14/frameworks", ["frameworks", "B1", "abs_rel_gap_final_mean"], 0.005),
    ("17% of a 200-round", "e06/verification", ["mc", "grim", "mean"], 0.005),
    ("79% of the time", "e06/verification", ["mc", "forgiving", "mean"], 0.005),
    ("0.998", "e11/governance", ["mechanisms", "baseline", "delta_star_noisy"], 0.0005),
    ("0.64", "e11/governance", ["mechanisms", "verification+diffusion", "delta_star_noisy"], 0.005),
]


def get(path, keys):
    d = json.loads((ROOT / "results" / f"{path}.json").read_text())["results"]
    for k in keys:
        d = d[k]
    return d


WORDS = {"nine": 9.0}


def first_number(s):
    for w, v in WORDS.items():
        if s.startswith(w):
            return v
    return float(re.findall(r"[0-9][0-9,]*\.?[0-9]*", s)[0].replace(",", ""))


def main(argv):
    md_path = Path(argv[1])
    html_path = Path(argv[2]) if len(argv) > 2 and not argv[2].startswith("--") else None
    static = Path(argv[argv.index("--static") + 1]) if "--static" in argv else None
    text = md_path.read_text()
    report, fails = [], 0

    def check(name, ok, detail=""):
        nonlocal fails
        report.append({"check": name, "ok": bool(ok), "detail": detail})
        fails += 0 if ok else 1

    fm = text.split("+++")[1]
    check("front matter draft = true", re.search(r"draft\s*=\s*true", fm))
    cites = set(map(int, re.findall(r"\]\(#ref-(\d+)\)", text)))
    anchors = set(map(int, re.findall(r'<a id="ref-(\d+)"></a>', text)))
    check("every citation resolves", cites <= anchors, f"missing {sorted(cites - anchors)}")
    check("every reference is cited", anchors <= cites, f"uncited {sorted(anchors - cites)}")
    check("reference numbering contiguous", anchors == set(range(1, len(anchors) + 1)))
    ref_lines = re.findall(r'<a id="ref-\d+"></a>\n(.*)', text)
    check("every reference has a canonical link", all("](http" in r for r in ref_lines))
    check("no empty reference entries", all(len(r) > 40 for r in ref_lines))
    imgs = re.findall(r"!\[[^\]]*\]\((/img/[^)]+)\)", text)
    if static:
        missing = [i for i in imgs if not (static / i.lstrip("/")).exists()]
    else:
        missing = [i for i in imgs if not (ROOT / "figures" / "svg" / Path(i).name).exists()]
    check("all figures exist", not missing, f"{len(imgs)} figures; missing {missing}")
    # POST-SINGULARITY-05: the consolidated notebook is not yet verified or pushed, so the article
    # must not link to it on GitHub/Colab or claim it runs in Colab until verification passes.
    nb_links = re.findall(r"(?:colab\.research\.google\.com|github\.com)[^)\s]*\.ipynb", text)
    check("no notebook links before notebook verification", not nb_links, f"{len(nb_links)} links")
    check("canonical notebook path named", "notebooks/post/beyond-agi-post-singularity.ipynb" in text)
    body = text.split("## References")[0]
    found = [d for d in DEBRIS if d in body]
    check("no production debris", not found, str(found))
    check("display math delimiters balanced", body.count("$$") % 2 == 0)
    check("inline math delimiters balanced", body.count("\\(") == body.count("\\)"))
    for needle, path, keys, tol in CHECKS:
        val = get(path, keys)
        if needle not in text:
            check(f"number '{needle}' present", False, "not found in article")
            continue
        shown = first_number(needle)
        v = float(val)
        if "%" in needle and v <= 1:
            v *= 100
        check(f"number '{needle}' matches {path}", abs(shown - v) <= max(tol, tol * (100 if '%' in needle else 1)), f"stored {val}")
    if html_path:
        raw = html_path.read_text()
        check("rendered: MathJax script present", "mathjax" in raw.lower())
        html = re.sub(r"<script.*?</script>", "", raw, flags=re.S)  # page body only
        check("rendered: no escaped inline math", "\\\\(" not in html and "&lt;em&gt;" not in html)
        check("rendered: display math passed through", html.count("$$") >= 2 * body.count("$$") // 2)
        check("rendered: no <em> inside inline math", not re.search(r"\\\([^)]*<em>", html))
        check("rendered: reference anchors", all(f'id="ref-{i}"' in html for i in anchors))
        check("rendered: figure tags", html.count("/img/post-singularity/") >= len(imgs))
        check("rendered: reproducibility anchor", 'id="reproducibility"' in html)
    out = {"article": str(md_path), "html": str(html_path) if html_path else None, "failures": fails, "checks": report}
    (ROOT / "publication" / "publication-validation.json").write_text(json.dumps(out, indent=2))
    for r in report:
        print(("PASS " if r["ok"] else "FAIL ") + r["check"] + (f"  [{r['detail']}]" if r["detail"] and not r["ok"] else ""))
    print(f"{len(report) - fails}/{len(report)} checks passed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
