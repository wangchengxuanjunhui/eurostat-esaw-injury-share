# eurostat-esaw-injury-type-share

Analysis code and derived results for a descriptive ecological analysis of the type of injury composition of recorded non-fatal and fatal occupational accidents in 31 European countries, 2008–2024, using public Eurostat European Statistics on Accidents at Work (ESAW) data.

## Study summary

- Data: Eurostat ESAW table `hsw_mi07` (Accidents at work by type of injury and severity, NACE Rev. 2 activity A, C-N; DOI `10.2908/HSW_MI07`; API last update 25 September 2026), retrieved from the Eurostat dissemination API (JSON-stat 2.0) on 24 December 2026 with `unit = NR`. Dimensions returned: `freq = 1`, `unit = 1`, `injury = 15`, `severity = 12`, `nace_r2 = 1` (`A_C-N`), `geo = 35`, `time = 17` (2008–2024). The 13 injury categories analysed were INJ010–INJ120 and OTH, with the reported `TOTAL` and `UNK` retained. Two severity categories were analysed: non-fatal accidents with at least four completed calendar days of absence (`D_GE4`) and fatal accidents (`FAT`).
- Period and sample: 31 two-letter country codes (AT to UK, excluding aggregate codes), 2008–2024, 527 potential country-years. Valid country-years required a reported total above zero and a 13-category sum above zero: 510 for non-fatal accidents (31 countries; 2024: 30 countries) and 507 for fatal accidents (31 countries; 2024: 29 countries). The main denominator was the sum of the 13 injury categories (SUM13), with the reported total as a sensitivity denominator. A restricted fatal sample of 22 countries with at least 20 fatal accidents in 2024 was also analysed. A full country-year table (527 rows by 136 columns, with shares and Wilson 95% confidence intervals) is provided as `results/Table_S1_country_year_full.csv`.
- Measures: shares of the 13 injury categories, median and interquartile range across countries, percentile bootstrap 95% confidence intervals from 2,000 country-level replicates (seed 20261224), Wilson score intervals for country-level shares, within-country-year fatal minus non-fatal differences and 2015–2024 paired changes with Wilcoxon signed-rank tests and Benjamini-Hochberg adjustment, and count-weighted sensitivity analyses.
- Main results (SUM13 denominator): in 2024, median non-fatal (`D_GE4`, 30 countries) shares were 42.39% for wounds and superficial injuries (bootstrap 95% CI 35.92–46.70), 22.71% for dislocations, sprains and strains, and 17.62% for fractures. Median fatal (`FAT`, 29 countries) shares were 23.13% for multiple injuries (CI 12.50–44.74) and 23.08% for concussion and internal injuries (CI 20.00–30.23). In 2024, the within-country-year fatal minus non-fatal difference was +20.16 percentage points for multiple injuries (21 pairs increasing, 3 decreasing; CI 9.79–44.20) and +16.64 for concussion and internal injuries (22/7; CI 9.01–23.91), and −39.38 for wounds and superficial injuries (1/28). Restricting to the 22 countries with at least 20 fatal accidents gave +17.39 and +16.21 points. Across the pooled paired sample (505 country-years, 31 countries) the fatal minus non-fatal difference was +26.69 points for multiple injuries (391 of 505 pairs positive), +20.49 for concussion and internal injuries (438 of 505), −33.94 for wounds and superficial injuries (8 of 505) and +4.16 for drowning and asphyxiation (359 of 505). Between 2015 and 2024 the non-fatal wound share changed by a median +1.38 points (30 paired countries; 19 increasing, 11 decreasing) and the fatal concussion and internal injury share by −3.28 points (29 pairs; 9/19). In 2024, nine countries had a fatal multiple-injury share of at least 50% and in seven of them the Wilson lower 95% limit was below 50%. Under the reported total as sensitivity denominator, the 2024 fatal minus non-fatal differences were +20.02 points for multiple injuries and +16.51 for concussion and internal injuries, with the same direction as the primary denominator.
- Interpretation: the analysis is descriptive and ecological, based on country-year aggregates of recorded accidents. The unknown share, small fatal counts, break-in-series flags and the choice of denominator are reported as data-quality constraints. No causal claims and no individual-level inference are made.

## Repository contents

- `code/stage1_injury_check.py` — stage-1 offline checks of the Eurostat `hsw_mi07` JSON-stat cache: metadata, country coverage, unknown shares, category-sum to total ratios and break-in-series flags; writes `results/stage1_injury_check.json`.
- `code/build_injury_panel.py` — builds the country-year panel from the stage-1 cache; writes `results/injury_panel.csv`, `results/results_stage2_build.json`.
- `code/analysis.py` — stage-2 main analysis with the reported total as denominator; writes `results/results_stage2.json`.
- `code/analyze_gateB_addendum.py` — additive analyses (13-category sum denominator, fatal count restriction, Wilson intervals, count-weighted sensitivity); writes `results/results_gateB_addendum.json`.
- `code/analyze_sum13_primary.py` — full results with the 13-category sum as primary denominator; writes `results/results_sum13_primary.json`.
- `code/build_table_s1.py` — builds the full country-year supplementary table with Wilson intervals; writes `results/Table_S1_country_year_full.csv` and `results/Table_S1_build_check.json`.
- `code/make_figures_v02.py` — Figures 1–4 (600 dpi PNG/TIF) and `figures/figure_sources.json`; all plotted values are asserted against the results files.
- `code/check_numbers_v02.py` — assertions confirming manuscript v0.2 numbers against the results files and Table S1.
- `results/` — stage-1 check JSON, country-year panel, stage-2 results, addendum results, SUM13 primary results, Table S1 and its build check.
- `figures/` — Figures 1–4 (600 dpi PNG), figure captions, `figure_sources.json` and verification output.
- `docs/` — API query log (`api_queries.md`), stage-1 feasibility and search brief, data dictionary, analysis plan, stage-2 results summary, addendum results, SUM13 primary results, Table S1 notes, adversarial self-review (v0.1), v0.2 revision notes, numbers traceability, verified references, gate checks (v0.2) and STROBE checklist (v0.2). Several documents are in Chinese, the working language of the pipeline.
- `data_cache/` — raw Eurostat JSON-stat 2.0 response used by stages 1–2 (`hsw_mi07`).
- `manuscript/Manuscript_draft_v0.2.md` — manuscript draft v0.2 (Industrial Health format).

## Reproducing

1. Run `python code/stage1_injury_check.py` to check the cached Eurostat `hsw_mi07` JSON-stat file in `data_cache/` (retrieved from the Eurostat dissemination API; request parameters are logged in `docs/api_queries.md`).
2. Run `python code/build_injury_panel.py` to rebuild the country-year panel.
3. Run `python code/analysis.py`, `python code/analyze_gateB_addendum.py` and `python code/analyze_sum13_primary.py` for the reported-total, addendum and SUM13 primary results.
4. Run `python code/build_table_s1.py`, `python code/make_figures_v02.py` and `python code/check_numbers_v02.py`.

Later-stage scripts read the stage-1 cache from the original project directory layout (`阶段1-Eurostat伤害类型/_cache`); adjust the path constants at the top of a script if you clone the repository elsewhere. The country-level bootstrap uses 2,000 resamples (seed 20261224).

## Data availability

Eurostat table `hsw_mi07` is publicly available from the Eurostat Data Browser (https://ec.europa.eu/eurostat/databrowser/) and the Eurostat dissemination API. Dataset identifier, query parameters and retrieval date are recorded in `docs/api_queries.md`. This repository contains aggregate derived data, analysis code, results, figures and documentation only; no individual-level data are included.

## Contact

Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. ORCID: 0009-0002-9609-2968.
