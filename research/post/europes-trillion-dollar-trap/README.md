# research/europe-energy

Reproducible data, models, figures and checks for the essay
`content/post/europes-trillion-dollar-trap.md` (“Europe’s Trillion-Euro Choice”).

## One command

```bash
python research/europe-energy/scripts/generate_figures.py      # all 20 SVGs + outputs/scenarios.{csv,json}
python research/europe-energy/scripts/validate_figures.py      # SVG validity, viewBox, title/desc, attribution
python research/europe-energy/scripts/check_article.py         # every quoted model number is in the article
python -m pytest research/europe-energy/tests -q               # 26 tests
```

Requires Python 3.10+, numpy and matplotlib. Figures are written to
`static/images/post/europes-trillion-dollar-trap/` (the article's existing Hugo image folder).

## Layout

| Path | Contents |
|---|---|
| `assumptions.json` | Every sourced or illustrative parameter, with `status` and `source` key |
| `sources.md` | Source register (keys → URLs, dates, what is used, article reference number) |
| `claim-ledger.csv` | Load-bearing claims, verification status and caveats |
| `data/raw/` | IMF WEO DataMapper extracts, Eurostat GDP, ECB exchange rate (retrieved 2026-12-08) |
| `models/accounting.py` | The ledger: annual, daily, % of the matching GDP denominator; categories never summed |
| `models/growth_model.py` | Fifty-year scenario engine (trend × level × shock), doubling maths, sensitivities |
| `models/energy_model.py` | AEAP shares, ECB terms-of-trade decomposition, energy-premium range, 1 GW facility |
| `models/investment_model.py` | Defence envelopes, conditional peace dividend, cumulative spend and depreciated stocks |
| `models/scenarios.json` | Scenarios A–N; each component labelled sourced / illustrative |
| `scripts/` | Figure generator, style, validators |
| `tests/` | Accounting, growth, figure and article-consistency tests |
| `outputs/` | Scenario tables and the validation report |
| `REPORT.md` | Editorial change report, research limitations, publication-readiness assessment |

## Conventions

- Ledger: euros, 2025. Growth model: constant 2025 US dollars at 2025 market exchange rates (ECB average $1.13/€).
- Geography: *wider Europe* = EU27 + UK + EFTA. *European NATO* = the 30 European Allies (incl. Türkiye; ex-Türkiye sensitivity reported).
- Ordinary growth (scenario A) is always the comparator. Europe–Russia scenarios use a combined A + Russia baseline from the same start.
- To change an assumption, edit `assumptions.json` or `models/scenarios.json` and rerun the four commands. `check_article.py` will list every sentence of the article that the change makes stale.
