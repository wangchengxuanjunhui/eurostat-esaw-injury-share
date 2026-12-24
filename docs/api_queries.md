# Eurostat API query and retrieval log

All requests were made on 24 December 2026 to the Eurostat dissemination API (JSON-stat 2.0):
`https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/<dataset>?<parameters>`

Common parameters in all requests: `format=JSON`, `lang=EN`.

## Dataset

- `hsw_mi07` — Accidents at work by type of injury and severity (NACE Rev. 2 activity A, C-N); DOI `10.2908/HSW_MI07`; API last update 25 September 2026.
  - Parameters: `unit = NR` (counts), `nace_r2 = A_C-N`. No explicit `geo`, `time`, `injury` or `severity` filter was applied in the request; all categories returned by the API were cached and the analysis then selected the 31 countries, the 13 injury categories, `TOTAL` and `UNK`, and the severities `D_GE4` and `FAT`.
  - Dimensions returned: `freq = 1`, `unit = 1`, `injury = 15`, `severity = 12`, `nace_r2 = 1`, `geo = 35`, `time = 17` (2008–2024). The cache holds 92,567 values and 7,847 status-flagged cells.
  - `injury`: 13 categories analysed (INJ010 wounds and superficial injuries, INJ020 bone fractures, INJ030 dislocations, sprains and strains, INJ040 traumatic amputations, INJ050 concussions and internal injuries, INJ060 burns, scalds and frostbites, INJ070 poisonings and infections, INJ080 drownings and asphyxiations, INJ090 effects of sound, vibration and pressure, INJ100 effects of temperature extremes, light and radiation, INJ110 shocks, INJ120 multiple injuries, OTH other not elsewhere mentioned), plus `TOTAL` and `UNK`.
  - `severity`: 12 codes (`D4-6`, `D7-13`, `D14-20`, `D21-M1`, `D_GE4`, `D_GE183_PI`, `FAT`, `M1-3`, `M3-6`, `NSP`, `TOTAL`, `UNK`). The analysis used `D_GE4` (non-fatal, more than three days of absence) and `FAT` (fatal).
  - `nace_r2`: single value `A_C-N`.
  - `geo`: the 31 two-letter country codes AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK, plus aggregate codes. Aggregates are excluded from the country-level analysis.
  - `time`: 2008–2024 (17 years).

## Request and cache

- Request 1 — `hsw_mi07` counts, cache `data_cache/hsw_mi07_NR_all.json` (size 1, 1, 15, 12, 1, 35, 17). Used by `code/stage1_injury_check.py`, and required offline by `code/build_injury_panel.py` and every later script.

## Flag and status handling

- Status flags recorded in the cache are break-in-series (`b`), low reliability (`u`) and estimated (`e`).
- Break-in-series (`b`) flags by severity: non-fatal (`D_GE4`) affected 2008: 0, 2009: 0, 2010: 0, 2011: 1, 2012: 0, 2013: 1, 2014: 5, 2015: 0, 2016: 0, 2017: 2, 2018: 0, 2019: 1, 2020: 28, 2021: 0, 2022: 1, 2023: 1, 2024: 0 countries. Fatal (`FAT`): 2008: 0, 2009: 0, 2010: 0, 2011: 2, 2012: 0, 2013: 1, 2014: 5, 2015: 0, 2016: 0, 2017: 2, 2018: 0, 2019: 1, 2020: 28, 2021: 0, 2022: 1, 2023: 2, 2024: 0 countries.
- In the paired country-year file, the `b` flag appears in 40 country-years for non-fatal and 42 for fatal accidents, concentrated in 2020 (28 countries in both severities). Neither 2015 nor 2024 carries a `b` flag, which supports their use as the paired endpoint years.

## Data-quality notes

- The 13-category sum divided by the reported total had a median of 0.9874 for non-fatal and 0.9714 for fatal accidents across valid country-years. The unknown (`UNK`) share had a median of 1.26% for non-fatal and 2.86% for fatal accidents.
- In 2024, the fatal total across the 29 main-sample countries had a median of 35 fatal accidents, with 7 countries below 20 and 4 below 10.
- Valid country-years required a reported total above zero and a 13-category sum above zero: 510 of 527 for non-fatal (31 countries; 2024: 30 countries) and 507 of 527 for fatal (31 countries; 2024: 29 countries). Ireland in 2024 had a positive total but a zero 13-category sum for fatal accidents and is therefore excluded from the fatal 2024 sample.
