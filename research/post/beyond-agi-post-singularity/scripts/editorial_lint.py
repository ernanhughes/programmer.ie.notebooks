"""Editorial lint for the published article (POST-SINGULARITY-05).

A diagnostic, not a substitute for reading. Flags phrases that usually indicate
instructions to a writer, project-management debris, article-history commentary,
known terminology errors, and mathematics written as inline code.
Each hit is printed with its line so a person can decide whether it is legitimate.
Exit status is 1 if any hit is found outside the References section.
"""
import re
import sys
from pathlib import Path

PATTERNS = [
    (r"^\s*(Preserve|Present|Investigate|Introduce|Distinguish|Explain|Describe|Retain|Use|Connect|Avoid|Ensure|Begin|Address|Ask|Challenge|Apply|Treat|Consider)\b", "imperative sentence opening a paragraph"),
    (r"(?<![\"'“])\b(Do not|Don't) (claim|introduce|begin|present|assume|reduce|treat|describe|accept)\b", "editorial prohibition"),
    (r"\bthe author('s)?\b", "third-person author reference"),
    (r"\b(Codex|commission|acceptance gate|reviewer instruction|implementing agent)\b", "production reference"),
    (r"POST-SINGULARITY-0[2-9]|POST-NB-\d+", "internal commission identifier"),
    (r"\b(TODO|TBD|FIXME|XXX)\b", "unresolved marker"),
    (r"\b(original|previous|earlier|revised) (article|version|manuscript|draft)\b", "article-history commentary"),
    (r"\bthis (revised|revision|rewrite)\b", "article-history commentary"),
    (r"fifteenth experiment|No new large experiments", "project-management commentary"),
    (r"Mixture-of-Experiments", "terminology error"),
    (r"`[^`]*[=^][^`]*`", "mathematics written as inline code"),
    (r"\bpublicly available\b|\bruns in Google Colab\b", "unverified availability claim"),
    (r"\b(E|G)\(t\)", "retired notation"),
]


def lint(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    body = text.split("\n## References", 1)[0]
    hits = 0
    for n, line in enumerate(body.splitlines(), 1):
        for pat, why in PATTERNS:
            for m in re.finditer(pat, line, flags=re.IGNORECASE if "author" in pat else 0):
                hits += 1
                s = max(0, m.start() - 40)
                print(f"{path.name}:{n}: [{why}] …{line[s:m.end() + 40]}…")
    print(f"{hits} lint hit(s)")
    return hits


if __name__ == "__main__":
    sys.exit(1 if lint(Path(sys.argv[1])) else 0)
