# EUROPE-AI-ENERGY-03: editorial change report, research limitations and readiness

Date: 2026-12-08. Article: `content/post/europes-trillion-dollar-trap.md` (draft = true, unchanged).
The pre-revision article is kept at `history/europes-trillion-dollar-trap.pre-EUROPE-AI-ENERGY-03.md` (byte-identical copy; the article was untracked in git).

## 1. Editorial changes

- **Title** changed to “Europe’s Trillion-Euro Choice: Energy, AI and the Economics of Peace”. The slug and URL are unchanged. The old title is one line to restore if preferred.
- **Author’s position** is now stated once, at the top, as an anti-war essay. Each later claim is labelled observed, independently estimated, modelled or hypothesis. Repeated caveats were removed.
- **Ledger** is rebuilt from country-level IMF 2025 GDP. The NATO comparison is now shown at actual scale, not per €1tn: €533bn at 2.3%, €1.16tn at 5%, +€626bn a year (€1.72bn a day). Core and wider categories are separated, an ex-Türkiye sensitivity is added, and EU trade/current-account surpluses are included so no false aggregate deficit is implied.
- **New evidence integrated in the text:** ECB 2025 strategic-spending blog; Draghi; Commission AEAP; ECB 2023 terms-of-trade box; ifo/Bertelsmann Lisbon–Vladivostok; ESM 2026; Stamegna et al. 2024; Kiel Report; EPRS Cost of Non-Europe (2024, 2022); McKinsey MGI 2026; IMF WP/25/67; Ageing Report; DG ECFIN proximity study; NIESR; IMF WP/24/39.
- **Growth model** is rebuilt. Ordinary growth (IMF to 2030, then 1.1–1.2%) is always the comparator. Scenarios A–N are implemented, every component is tagged sourced or illustrative, Europe–Russia is compared like-for-like, and recession and stagnation paths are included. The doubling maths uses the model’s 1.20% baseline (2.61%), with the 1.14% case (2.55%) also shown.
- **Figures:** 20 new SVGs, all generated from the same model as the text, each embedded beside its argument with a caption and linked sources.
- **References** are renumbered to 1–54, grouped by type (primary, institutional, academic, consultancy, reporting, author’s model), and all are cited in the text. There are no malformed “The [n]” constructions, and the checker tests for them.
- **Rendering fix (article-local):** the site loads MathJax 3 on every page with `$…$` inline delimiters, and Goldmark's passthrough extension also treats `$…$` as raw. The previous draft's dollar figures would have been typeset as formulas. All 47 `$` in the body are now written `&#36;`, and the body is wrapped in `<div class="mathjax_ignore">`. Running MathJax 3 with the site's exact configuration over the rendered page gives **0** typeset elements, against **14** for an unprotected control. (The v2-era class `tex2jax_ignore` was tried first and did **not** work: 11 elements.) `check_article.py` now fails on any raw `$` or a missing wrapper. No shared Hugo component was changed. Other posts that use `$` in prose may have the same problem; they were not touched.
- **Material dropped:** the per-$1tn defence table and its debit/credit entries, now replaced by actual-scale figures and the cumulative-allocation model. Ukraine support is kept as context inside the envelope.

## 2. Findings that changed the argument

The changes below are the result of the evidence, not of editorial preference.

1. **Trade normalisation with Russia is worth little to Europe on published evidence.** On ifo’s numbers it adds about 0.2–0.3% to EU income, against about 1.6–3.1% for Russia. The essay now says this plainly. The case for peace rests on energy prices, avoided shocks and released resources.
2. **The large upside comes only from assumed persistent productivity gains**, chiefly AI and robotics. That uplift is labelled a hypothesis throughout.
3. **Energy reform is a one-time level effect**: about +1% of output, or +$0.5tn a year by 2075.
4. **The downside (B, C) is as large as the upside of industrial reform (E).**

## 3. Verification performed

| Check | Result | How |
|---|---|---|
| Unit and model tests | 26 passed | `pytest research/europe-energy/tests`, run on the author’s machine and in the cloud workspace |
| Figure validity | 20/20 valid | `validate_figures.py`: XML parse, `<svg>` root, viewBox, `<title>`, `<desc>`, source line, size |
| Article ↔ model consistency | 61/61 values found | `check_article.py`: ledger, envelopes, scenario tables, doubling, sensitivities, peace dividend, image links, malformed refs |
| Visual inspection | All 20 rendered and examined | rsvg-convert → PNG at 900 px (about mobile width ×2). Collisions found and fixed in 01, 02, 03, 07, 11, 12, 13, 14, 17, 18, 19 and 20 |
| Palette | Contrast passes; adjacent pairs pass CVD | dataviz validator. Muted US slate is below the chroma floor; every series is also told apart by line style and direct labels |
| Reference coverage | All 54 defined references cited; none undefined | script over the article body |
| Hugo build | **Full-site build not confirmed.** It ran more than 20 minutes without finishing before the workspace restarted. Before that it had rendered the article page with the full theme and modules (pre-MathJax-fix version): 54 reference anchors, 0 broken links, 21 figure images all present, 6 tables, 19 h2. The final article was rendered with 54 reference anchors, 0 broken links, 21 figure images all present, 6 tables, 19 h2 | Hugo extended 0.165.0 (the amplify.yml version, checksum verified) and Go 1.23.4 in scratch space on the author's machine. Also a minimal site with the repo's `[markup]` settings |
| MathJax | 0 false formulas | MathJax 3 (Node) with the site's configuration, run over the rendered article |

The figures regenerated on the author’s machine use matplotlib 3.10.9. The cloud renders use 3.11.2, and the layout is identical.

## 4. Research limitations

- **EUR-Lex COM(2025) 79 was not read**: the fetch service was rate-limited twice. The €45/130/260bn figures and their scope come from the Commission’s announcement pages. The detailed assumptions behind them were not verified.
- **Draghi sector breakdown** (energy, digital, transport and so on) was not verified, so only the €750–800bn aggregate is used. Figure 8 does not split it.
- **NATO 2.3%** is the combined ratio for European Allies and Canada, applied uniformly. Country ratios differ, so the €533bn is an approximation. NATO’s own country tables would refine it.
- **ECB €320bn and the essay’s €278bn core increment** differ in baseline year, geography and averaging. The reconciliation is qualitative.
- **AI Index notable-model counts**: one HAI page gives 59 (US) and 35 (China), while chapter 1 gives 50 and 30. 50/30 is used. No European total was verified.
- **US robot installations** (~34,000) are derived as 68% of the Americas’ figure.
- **Secondary-only figures:** Iceland’s additional ~30 TWh potential, Greenland’s >9.5 TWh tenders and Russian generation (via Enerdata). No delivered industrial power price was established for any frontier region. That is a gap, and it is stated as one.
- **The ifo focus paper text** gives a 7–9% German gain that conflicts with its own tables (0.2%). The tables are used.
- **EPRS figures:** the summary pages do not say whether they are annual levels, phased or cumulative. They are used only as upper bounds and are not added.
- **Carried, not re-opened:** SIPRI 64%, ACER 58% LNG share, Cefic indices, EIA/S&P gas prices, Bruegel Hormuz note, Al Jazeera Nord Stream reports and the State Department NS2 page. All were verified in earlier passes.
- **Model limits:** no population projection, so no per-capita paths beyond 2025. No financing costs or interest on defence debt. Scenario parameters marked illustrative are the author’s assumptions. Long-run baselines beyond 2030 for the US, China and Russia are assumptions anchored only to IMF 2030 values.
- **Energy premium €34–45bn** uses assumed volumes that are not reconciled to Eurostat energy balances.

## 5. Remaining unsupported or weakly supported claims

- The AI and robotics growth uplift beyond the IMF’s 1% over five years (scenarios I, J): hypothesis.
- The persistence of the Draghi TFP effect after 2035 (E, I): assumption.
- The energy-price and investment channels in the deep partnership (H): assumption.
- The settlement level (3%), 50% availability and allocation shares in the peace dividend: illustrative.
- “Two European futures” causal pathways: proposed, not established. Labelled so in the figure.

## 6. Publication-readiness assessment

- **Content:** complete and coherent, with every load-bearing number traced to `assumptions.json` or a model output and checked automatically against the text.
- **Before publishing:** (1) the author reviews the new title and the stated position; (2) optionally open COM(2025) 79 and the Draghi Part A investment table to close the two verification gaps; (3) visually check the page in the live theme, light and dark (figures sit on white panels by design); (4) run a full `hugo` build locally (it takes longer than this session's command limit allowed); (5) flip `draft = false`. This step was deliberately not done.
- **Self-assessment:** no score is claimed. An independent review should judge it against the 950/1,000 target.

## 7. Addendum (2026-12-08, late): enhanced Russia scenario

The author's review found the Russia result implausibly small. The diagnosis: the earlier "Russia" scenarios modelled ifo trade effects and left out Russian convergence. They also counted the end-of-war benefits (avoided shocks, the peace dividend) in other sections and never combined them.

New: `models/peace_model.py`, Figure 15 `europe-russia-peace-partnership.svg`, and `tests/test_peace_model.py` (9 tests). Five channels, settlement assumed in 2030: ifo trade (+0.3%); energy (ECB 1.5%, tested at 0.75–2.4%); the peace dividend invested as capital (1% of GDP, 3-year lag, 3.5% depreciation, MPK 12% × efficiency 60%, tested at 8%×40% to 16%×80%); Europe's net value added from exports to a growing Russia (2021 exports 0.74% of EU GDP, 70% value added, 50% net); Russian convergence at Poland's 2004–24 rate (3.78%) for 2031–60.

Results for 2075: Europe +$7.5tn vs confrontation (+17.6%; ~80% from avoided shocks) and +$1.6tn vs ordinary growth. Russia +$6.0tn (2.4× its baseline). Combined +$7.7tn vs the same-start ordinary baseline. Peace + AI transformation: Europe $70.6tn, 1.94%/yr, below the 2.61% doubling threshold.

New limitations: the size of the avoided shocks depends on scenario C's illustrative assumptions; the capital-return and export-passthrough parameters are assumptions; the settlement date is hypothetical; Russia's PPP income (~$50k) leaves less catch-up room than Poland had in 2004.

Wording fixes from the review: the baseline is now described as an assumption; the electricity causal claim is softened; the LNG share is dated to 2025; "net fiscal cost" is specified; the categorical feasibility claim is replaced; direct energy savings are separated from induced effects.

Still open from the review: financing costs and public-debt sensitivity for defence; delivered energy prices at the frontier; the source gaps in section 4; the full Hugo build.
