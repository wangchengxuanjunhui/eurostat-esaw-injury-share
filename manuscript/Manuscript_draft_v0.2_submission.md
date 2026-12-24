> **Submission version (v0.2).** Prepared for Industrial Health, 24 December 2026. Unstructured abstract (199 words), 6 keywords, Industrial Health section headings, numeric citations in order of first citation, 6 tables, 4 figure legends, 3 Industrial Health self-citations and supplementary Table S1. Descriptive ecological analysis of published aggregate statistics with within-country-year paired comparisons; no causal claims.

# Type of injury composition of non-fatal and fatal occupational accidents in 31 European countries, 2008–2024: a descriptive ecological analysis

**Running title:** TYPE OF INJURY IN EUROPEAN WORK ACCIDENTS

**Authors and affiliations:** Chengxuan WANG1), School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**Correspondence:** Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. Telephone: +86 159 0521 3607; E-mail: 16263597@cumt.edu.cn; ORCID: 0009-0002-9609-2968

---

## Abstract

Information on how recorded occupational injuries are distributed by type of injury across European countries is scarce. We analysed Eurostat accidents-at-work data (hsw_mi07; NACE Rev. 2 activity A, C-N), 31 countries, 2008–2024. Shares of 13 injury categories used the 13-category sum as primary denominator; the reported total was a sensitivity denominator. In 2024, the main sample comprised 30 countries for non-fatal accidents (>3 days of absence; D_GE4) and 29 for fatal accidents (FAT). Median D_GE4 shares were 42.39% for wounds and superficial injuries, 22.71% for dislocations, sprains and strains, and 17.62% for fractures; median FAT shares were 23.13% for multiple injuries and 23.08% for concussion and internal injuries. In 2024, within the same country-year, the FAT share exceeded the D_GE4 share by 20.16 percentage points for multiple injuries and 16.64 for concussion and internal injuries, and was lower by 39.38 for wounds and superficial injuries. Restricting to 22 countries with at least 20 fatal accidents gave +17.39 and +16.21 points. Between 2015 and 2024 the D_GE4 wound share changed by +1.38 percentage points (Wilcoxon p = 0.38). Direction and statistical significance were consistent across denominators and subsets, while magnitudes varied. The type of injury profile differed markedly by severity.

**Key words:** Occupational injuries, Accidents at work, Type of injury, Severity, Eurostat, Europe

---

## 1. INTRODUCTION

Occupational injuries remain a substantial component of the global burden of work-related disease and death. Global estimates for 2019 attributed 2.9 million deaths to work, including 0.32 million from occupational injuries [1]. Information on the type of injury recorded in national notification and insurance systems is directly relevant to prevention, first aid, rehabilitation and compensation, yet comparable cross-country descriptions of how recorded occupational accidents are distributed by type of injury are scarce.

National accident statistics in Europe are collected under the European Statistics on Accidents at Work (ESAW) framework, which records non-fatal accidents with more than three calendar days of absence and fatal accidents, and codes the clinical nature of the injury (type of injury) alongside the body part injured, the contact mode and the severity of the accident [2,3]. Eurostat publishes the aggregate table hsw_mi07 on accidents at work by type of injury and severity for 31 countries from 2008 onward, covering NACE Rev. 2 activities A (agriculture, forestry and fishing) and C to N (industry excluding mining, construction, trade, transport and business services) [2]. The type of injury variable distinguishes 12 categories, from wounds and superficial injuries and fractures to multiple injuries and drowning and asphyxiation; it describes what the injury is, and is distinct from the body part injured and from the external agent or contact mode that caused it. The official Statistics Explained product on accidents at work by economic activity reports an analysis by type of injury for the European Union aggregate in 2023 and for ten selected NACE sections [4]; it does not describe the country-level distribution of type of injury shares, the dispersion between countries, the paired contrast between fatal and non-fatal profiles within the same country-year, or changes over time at the country level. Analyses of European Union accident statistics have described overall counts, rates and their cross-country variation [5].

Existing evidence on injury types in occupational settings comes from single-country, single-sector or clinical settings. Studies have compared the types and sources of fatal and severe non-fatal accidents in industrial maintenance [6] and the causation of fatal versus non-fatal accidents [7], described fatal occupational accidents in Spain [8], profiled work-related head injury by industry sector in Finland [9], and examined hospitalised occupational burn injuries in Finland [10]. In Industrial Health, analyses have described fractures from same-level falls among transportation workers in Japan using a national open injury database [11], non-fatal occupational accidents in Brunei Darussalam [12], and accidents and injuries in Indian agriculture [13]. These studies report injury-type patterns in particular countries, sectors or patient groups, while a cross-country description of the type of injury composition of recorded fatal and non-fatal accidents across all 13 available categories in Europe has not been reported to our knowledge.

Measurement features of ESAW limit direct comparison across countries. The reliability and validity of ESAW variable coding have been questioned [14], under-reporting of non-fatal injuries varies with employment conditions [15], and cross-country differences in accident rates have been related to economic and working conditions [16,17]. The unknown type of injury share and the small number of fatal accidents in some countries also constrain what composition shares can be calculated.

The present study describes the type of injury composition of recorded occupational injuries in 31 European countries during 2008–2024. It asked: (i) what share of recorded non-fatal and fatal accidents was attributed to each of the 13 injury categories in 2024; (ii) how the composition changed between 2015 and 2024 within countries; (iii) whether the fatal and non-fatal type of injury profiles differed within the same country-year; and (iv) how the composition was sensitive to the choice of denominator, completeness thresholds, small fatal counts, break-in-series flags and 2020. The analysis is descriptive and ecological.

---

## 2. SUBJECTS AND METHODS

### 2.1 Data source and indicators

The analysis used published aggregate statistics from Eurostat, the statistical office of the European Union: the dataset `hsw_mi07`, "Accidents at work by type of injury and severity (NACE Rev. 2 activity A, C-N)" (DOI 10.2908/HSW_MI07), last updated on September 25, 2026 [2]. Definitions and recording rules follow the ESAW summary methodology [3]. Data were retrieved from the Eurostat dissemination API (JSON-stat 2.0 format) on December 24, 2026, for 31 two-letter country codes: AT, BE, BG, CH, CY, CZ, DE, DK, EE, EL, ES, FI, FR, HR, HU, IE, IS, IT, LT, LU, LV, MT, NL, NO, PL, PT, RO, SE, SI, SK and UK. Aggregate codes were excluded. The dataset has a single activity dimension value, A_C-N, that combines NACE Rev. 2 section A with sections C to N; mining and quarrying (B), public administration and defence (O), education (P), human health and social work (Q) and sections R to U are not covered.

The query used counts in `unit = NR`. The injury dimension has 15 codes: the 12 type of injury categories INJ010 to INJ120, other types (OTH), total (TOTAL) and unknown (UNK). The 13 analysed categories were wounds and superficial injuries (INJ010), fractures (INJ020), dislocations, sprains and strains (INJ030), traumatic amputations (INJ040), concussion and internal injuries (INJ050), burns, scalds and frostbite (INJ060), poisonings and infections (INJ070), drowning and asphyxiation (INJ080), effects of sound, vibration and pressure (INJ090), effects of extreme temperatures, light and radiation (INJ100), electric shocks and effects of electric current (INJ110), multiple injuries (INJ120) and other types not elsewhere classified (OTH). Two severity categories were analysed: non-fatal accidents with more than three calendar days of absence (D_GE4) and fatal accidents (FAT).

For each category $c$ among the 13 categories, the primary share was calculated with the 13-category sum as the denominator:

$$\text{Share}_{c} = \frac{N_{c}}{\sum_{k=1}^{13} N_{k}}$$

A sensitivity share used the officially reported total as the denominator:

$$\text{Share}^{TOTAL}_{c} = \frac{N_{c}}{\text{TOTAL}}$$

Because the 13-category sum excludes the unknown type and residual counts, the primary share describes the distribution of recorded accidents with a known type of injury. Secondary indicators were the unknown type share (`UNK` divided by `TOTAL`), the coverage ratio (13-category sum divided by `TOTAL`), the residual share (one minus the coverage ratio) and the within-country-year difference between the FAT share and the D_GE4 share for each category. For country-level shares, 95% confidence intervals were also calculated with the Wilson score interval.

### 2.2 Sample construction and definitions

A country-year was considered valid for calculating composition shares when its reported total was greater than zero and its 13-category sum was greater than zero. The main sample comprised all valid country-years; the unknown type share and the residual share were reported in full rather than used as an inclusion criterion. Because the number of fatal accidents was small in several countries, a restricted fatal analysis was defined a priori as countries with at least 20 fatal accidents in 2024 (`fat_ge20`). A complete-report subset was retained as a sensitivity analysis: `clean_ge4` required an unknown type share of at most 0.20, and `clean_fat` required an unknown share of at most 0.20 and at least 20 fatal accidents. Country-years in which both severity categories met the complete-report criteria were termed complete pairs.

The dataset covered 2008–2024. The years 2015 and 2024 were selected for the paired within-country change because neither year carried a break-in-series flag; 2020, in which most country-years carried a break-in-series flag, was reported separately, and all other flagged country-years were retained in the main sample and examined in sensitivity analyses.

### 2.3 Statistical analysis

Composition shares were summarised across countries by the median and quartiles (Q1 and Q3, using the same index-based quartile method throughout), together with the number of country-years contributing (n). Percentile 95% confidence intervals (CIs) for medians and median differences were obtained by a nonparametric bootstrap that resampled countries with replacement within year (2,000 replicates, seed 20261224); the same replicates were used across severity categories. Country-level shares were accompanied by Wilson score 95% confidence intervals.

Paired differences were tested with the Wilcoxon signed-rank test (normal approximation with tie correction), a paired sign-flip permutation test (20,000 permutations) and the sign test, all two-sided. For pooled paired differences, in which a country contributed several country-years, the unit of testing was the country mean. The analysis plan specified, before analysis, two primary outcomes: the 2024 within-country-year FAT minus D_GE4 difference in the share of multiple injuries (P1) and in the share of concussion and internal injuries (P2). Two secondary outcomes were specified in the analysis plan: the 2015 to 2024 within-country change in the D_GE4 wound share (S1) and the 2015 FAT minus D_GE4 paired difference (S2). All other category-level tests were exploratory, and Benjamini–Hochberg q values were calculated within the family of 13 categories; statistical highlighting in the text rests on P1 and P2. Because the country is the unit of the distribution described, country-level summaries are country-equal weighted: each country contributes one value per year, so the target quantity is the median across national profiles and not the average accident or worker. Accident-count-weighted mean paired differences with bootstrap CIs are reported as a sensitivity analysis.

Sensitivity analyses covered the alternative official total denominator, the restricted fatal sample of countries with at least 20 fatal accidents, the complete-report subsets (`clean_ge4`, `clean_fat`), a country-year with a reported fatal total but a 13-category sum of zero (IE, 2024), exclusion of country-years with break-in-series flags, separate reporting of 2020, and accident-count-weighted paired differences. Analyses were performed in Python 3.14.7 with NumPy 2.5.3, pandas 3.1.1 and SciPy 1.18.1.

### 2.4 Study size, bias and missing data

All country-years with a valid type of injury distribution were included; no a priori sample size or power calculation was performed. In 2024, the main sample included 30 countries for D_GE4 and 29 countries for FAT; 22 of the 29 FAT countries recorded at least 20 fatal accidents. Potential sources of bias include differences between national reporting systems in the recording and classification of the type of injury, the proportion of accidents coded as unknown type, break-in-series flags, small fatal accident counts, changes in reporting practice over time, differences in self-employment coverage, and ecological confounding by national employment structure. Missing values were not imputed. The study is reported in line with the STROBE statement [18].

---

## 3. RESULTS

### 3.1 Sample coverage and data quality

The country-year matrix contained 31 countries × 17 years = 527 potential country-years. A valid type of injury distribution (reported total and 13-category sum greater than zero) was present in 510 country-years for D_GE4 and 507 for FAT, in 31 countries each. The United Kingdom had no data from 2019 onward. In 2024, the main sample comprised 30 countries for D_GE4 and 29 countries for FAT: Ireland had a reported fatal total but a 13-category sum of zero, so no share was defined; in 2015 both severity categories comprised 31 countries. The complete-report subsets in 2024 comprised 28 countries for D_GE4, 14 for FAT and 14 complete pairs; in 2015 the corresponding numbers were 29, 18 and 18. In 2024, 22 of the 29 valid FAT countries recorded at least 20 fatal accidents and formed the restricted fatal sample.

Table 1 summarises coverage and data quality. For D_GE4, the coverage ratio (13-category sum divided by TOTAL) had a median of 99.02% (Q1 96.56%; Q3 99.82%) and was at least 0.95 in 80.98% of valid country-years; the unknown type share had a median of 0.98% (Q3 3.44%) and exceeded 20% in 4.71% of valid country-years. For FAT, the median coverage ratio was 95.60% (Q1 79.59%; Q3 100.00%) and coverage was at least 0.95 in 51.28% of valid country-years; the unknown share had a median of 4.35% (Q3 20.27%), a maximum of 95.45%, and exceeded 20% in 25.25% of valid country-years. The residual share (TOTAL minus 13-category sum minus UNK) had a median of 0% and was at most 20% in all valid country-years for both severity categories.

A break-in-series flag was present in 42 paired country-years across the two datasets, concentrated in 2020 (28 countries); 2 countries were flagged in 2011, 1 in 2013, 5 in 2014, 2 in 2017, 1 in 2019, 1 in 2022 and 2 in 2023. Neither 2015 nor 2024 carried any flag. Across the 29 valid countries for FAT in 2024, the country-level fatal total had a median of 35 fatal accidents, a minimum of 3 and a maximum of 709; fewer than 10 fatal accidents were recorded in four countries, fewer than 20 in seven and fewer than 30 in 11. In 2024, an unknown type share above 20% was present in two countries for D_GE4 (Switzerland, Norway) and in eight countries for FAT (Belgium, Switzerland, Czechia, Denmark, France, Croatia, Italy and Norway).

### 3.2 Type of injury composition in 2024

Table 2 shows the 2024 cross-section. In the D_GE4 main sample of 30 countries, the largest median shares were wounds and superficial injuries (INJ010) at 42.39% (Q1 31.11%; Q3 47.80%; bootstrap 95% CI 35.92–46.70), dislocations, sprains and strains (INJ030) at 22.71% (17.18–30.86; CI 18.34–29.96) and fractures (INJ020) at 17.62% (12.61–21.15; CI 13.26–20.54). Concussion and internal injuries (INJ050) accounted for 2.50% (1.37–5.27; CI 1.80–5.13), burns, scalds and frostbite (INJ060) for 2.18% (1.85–2.63; CI 1.97–2.46), multiple injuries (INJ120) for 0.90% (0.38–1.71; CI 0.52–1.52) and traumatic amputations (INJ040) for 0.77% (0.50–1.27; CI 0.62–1.07). The remaining categories each had a median share at or below 0.55%: other types 0.55%, electric shocks 0.29%, poisonings and infections 0.23%, effects of sound, vibration and pressure 0.05%, effects of extreme temperatures, light and radiation 0.02% and drowning and asphyxiation 0.01%.

For fatal accidents in the main sample of 29 countries, the largest median shares were multiple injuries (INJ120) at 23.13% (Q1 0.00%; Q3 53.49%; bootstrap 95% CI 12.50–44.74) and concussion and internal injuries (INJ050) at 23.08% (10.20–30.77; CI 20.00–30.23), followed by fractures (INJ020) at 6.12% (0.00–13.33; CI 0.00–10.71), drowning and asphyxiation (INJ080) at 3.85% (0.00–6.58; CI 0.00–6.25), other types (OTH) at 3.85% (0.00–14.29; CI 0.00–7.69) and wounds and superficial injuries (INJ010) at 3.40% (0.00–7.69; CI 0.55–5.88). Electric shocks accounted for 0.30% (0.00–4.41), and the remaining six categories each had a median share of 0.00%: dislocations, sprains and strains, traumatic amputations, burns, scalds and frostbite, poisonings and infections, effects of sound, vibration and pressure, and effects of extreme temperatures, light and radiation.

Country-specific D_GE4 shares in 2024 ranged from 13.12% in the Netherlands to 64.44% in Malta for wounds and superficial injuries; from 9.74% in Romania to 45.96% in Ireland for dislocations, sprains and strains; from 3.29% in Malta to 38.45% in Bulgaria for fractures; and from 0.08% in Malta to 37.09% in Germany for concussion and internal injuries. Among the FAT main-sample countries, multiple injuries ranged from 0.00% in Switzerland to 88.24% in Sweden (30 of 34 fatal accidents; Wilson 95% CI 73.38–95.33), concussion and internal injuries from 0.00% in Sweden to 100.00% in Denmark (5 of 5; CI 56.55–100.00), fractures from 0.00% in Slovakia to 42.48% in Italy, drowning and asphyxiation from 0.00% in Slovakia to 62.50% in Norway (5 of 8) and wounds and superficial injuries from 0.00% in Slovenia to 40.00% in Iceland (2 of 5). Several of these extreme shares rest on small numerators: nine countries had a 2024 FAT multiple-injury share of at least 50%, and in seven of them the Wilson lower 95% limit was below 50%. The full country-level table with Wilson intervals is provided as supplementary Table S1.

In the restricted fatal sample of 22 countries with at least 20 fatal accidents, the median shares were 23.54% for concussion and internal injuries, 17.89% for multiple injuries, 9.74% for fractures, 5.72% for drowning and asphyxiation, 3.49% for wounds and superficial injuries and 1.20% for electric shocks.

### 3.3 Pooled composition and annual medians

Table 3 shows the pooled main-sample composition over 2008–2024. Across 510 D_GE4 country-years, the median shares were 41.88% for wounds and superficial injuries (Q1 30.11%; Q3 49.31%; CI 33.71–46.84), 22.54% for dislocations, sprains and strains (16.66–32.15; CI 18.19–29.08), 16.73% for fractures (12.42–24.78; CI 13.75–20.67), 2.88% for concussion and internal injuries (1.59–5.90; CI 2.01–4.82), 2.51% for burns, scalds and frostbite (1.88–3.07; CI 2.13–2.75), 1.04% for other types (0.22–2.94; CI 0.43–1.83) and 0.83% for traumatic amputations (0.44–1.69; CI 0.65–1.23); multiple injuries had a median of 0.81% (0.20–1.75; CI 0.46–1.30). Across 507 FAT country-years, the median shares were 27.59% for multiple injuries (Q1 6.25%; Q3 47.23%; CI 18.92–38.46) and 25.00% for concussion and internal injuries (14.14–35.29; CI 21.62–29.86), followed by fractures 6.52% (0.93–14.81; CI 3.57–11.15), other types 4.21% (0.00–20.00; CI 1.19–10.00), drowning and asphyxiation 4.19% (0.00–8.33; CI 2.78–5.44), wounds and superficial injuries 2.26% (0.00–5.56; CI 0.90–3.21) and burns, scalds and frostbite 1.36% (0.00–4.00; CI 0.00–2.26); the remaining categories each had a median of 0.00%.

Table 4 shows the annual median shares in country-years without a break-in-series flag. For D_GE4, the median wound share was 40.25% in 2015 (n = 31) and 42.39% in 2024 (n = 30), with intermediate values of 40.46% in 2016, 40.95% in 2017, 41.26% in 2018, 44.47% in 2019, 42.52% in 2021, 41.26% in 2022 and 42.47% in 2023; the median fracture share was 15.89% in 2015 and 17.62% in 2024, and the median dislocation, sprain and strain share was 23.38% and 22.71%. For FAT, the median concussion and internal injury share was 29.60% in 2015 (n = 31) and 23.08% in 2024 (n = 29), the median multiple injuries share 25.00% and 23.13%, and the median wound share 2.74% and 3.40%. In 2020, 28 of 30 country-years carried a break-in-series flag, leaving two country-years for each severity category, so the 2020 row is not tabulated and was not interpreted.

### 3.4 Fatal versus non-fatal type of injury profile within country-years

Table 5 shows the within-country-year difference between the FAT share and the D_GE4 share. Across the pooled sample of 505 paired country-years in 31 countries, the median difference was +26.69 percentage points (Q1 6.30; Q3 45.79; bootstrap 95% CI 17.59–37.50) for multiple injuries (INJ120) with a higher FAT share in 391 of 505 pairs, +20.49 points (Q1 8.22; Q3 28.78; CI 15.41–24.38) for concussion and internal injuries (INJ050) with 438 of 505 pairs, and +4.16 points (Q1 0.00; Q3 8.33; CI 2.72–5.41) for drowning and asphyxiation (INJ080) with 359 of 505 pairs. In the opposite direction, the median difference was −33.94 points (Q1 −45.84; Q3 −25.98; CI −41.62 to −29.92) for wounds and superficial injuries (INJ010) with 8 of 505 pairs higher, −21.49 points (−31.93 to −15.88; CI −27.15 to −17.47) for dislocations, sprains and strains (INJ030) with 13 of 505 pairs, −9.75 points (−16.85 to −3.21; CI −13.96 to −6.74) for fractures (INJ020) with 92 of 505 pairs and −0.58 points (−1.42 to −0.02; CI −0.89 to −0.35) for traumatic amputations (INJ040) with 120 of 505 pairs. Country-mean tests gave p < 0.0001 for INJ120, INJ050, INJ080, INJ010 and INJ030, and p = 0.0005 for INJ020.

In 2024, 29 paired country-years met the criteria for both severity categories. The primary outcome P1, the FAT minus D_GE4 difference in the share of multiple injuries, was +20.16 percentage points (Q1 0.00; Q3 50.40; bootstrap 95% CI 9.79–44.20), with a higher FAT share in 21 of 29 pairs and 3 pairs lower (Wilcoxon p < 0.0001, sign test p = 0.0003, BH q < 0.0001). The primary outcome P2, the difference in the share of concussion and internal injuries, was +16.64 points (Q1 4.04; Q3 25.83; CI 9.01–23.91), with 22 of 29 pairs higher and 7 lower (Wilcoxon p = 0.0001, BH q = 0.0003). The FAT share was also higher for drowning and asphyxiation (+3.84 points; 19 of 29 pairs; q = 0.0003) and other types (+1.44; 16 of 29; q = 0.0210), and lower for wounds and superficial injuries (−39.38; 1 of 29 pairs higher; q < 0.0001), dislocations, sprains and strains (−21.98; 1 of 29; q < 0.0001), fractures (−13.14; 5 of 29; q = 0.0007), traumatic amputations (−0.73; 4 of 29; q = 0.0006) and burns, scalds and frostbite (−1.76; 8 of 29; Wilcoxon p = 0.1161, q = 0.1398). For electric shocks, effects of sound, vibration and pressure, and effects of extreme temperatures, light and radiation the median difference was 0.00 points (Wilcoxon p = 0.1183, 0.0835 and 1.0000, respectively).

In the restricted fatal sample of 22 countries with at least 20 fatal accidents, the 2024 FAT minus D_GE4 difference was +17.39 points for multiple injuries (16 of 22 pairs higher; CI 4.90–46.32; q = 0.0013) and +16.21 points for concussion and internal injuries (17 of 22; CI 6.91–23.91; q = 0.0013); the differences for wounds and superficial injuries (−32.00; 0 of 22 higher), dislocations, sprains and strains (−21.49; 1 of 21) and fractures (−9.75; 5 of 17) remained negative.

The 2015 paired comparison (31 country-years) showed the same direction: +23.33 points for multiple injuries (23 of 31 pairs higher; q < 0.0001), +23.28 for concussion and internal injuries (28 of 31; q < 0.0001), +5.47 for drowning and asphyxiation (24 of 31; q < 0.0001), −32.92 for wounds and superficial injuries (1 of 31; q < 0.0001), −22.56 for dislocations, sprains and strains (1 of 31; q < 0.0001), −14.32 for fractures (4 of 31; q = 0.0002) and −0.78 for traumatic amputations (3 of 31; q = 0.0011). Across all 13 categories the 2015 and 2024 median differences were highly rank-correlated (Spearman ρ = 0.99), with the same sign in all 11 categories whose median was non-zero in both years (secondary outcome S2 specified in the analysis plan).

### 3.5 Changes between 2015 and 2024 and sensitivity analyses

Table 6 shows the 2015 to 2024 paired within-country change. Among the 30 paired countries for D_GE4, the secondary outcome S1, the change in the wound share, was +1.38 percentage points (Q1 −2.22; Q3 2.07; bootstrap 95% CI −0.80 to 1.88) with 19 countries increasing and 11 decreasing (Wilcoxon p = 0.3820, BH q = 0.6692). The fracture share changed by +0.49 points (18 increasing, 12 decreasing; p = 0.7655) and the dislocation, sprain and strain share by +0.41 points (16 and 14; p = 0.3820). Negative median changes were seen for traumatic amputations (−0.18 points; 7 increasing, 23 decreasing; p = 0.0117), burns, scalds and frostbite (−0.16; 9 increasing, 20 decreasing; p = 0.0118) and concussion and internal injuries (−0.15; 12 increasing, 18 decreasing; p = 0.2623); no category reached a BH q value below 0.05. Among the 29 paired countries for FAT, the concussion and internal injury share changed by −3.28 points (Q1 −13.06; Q3 0.71; CI −11.11 to 0.00) with 9 countries increasing and 19 decreasing (Wilcoxon p = 0.0382, BH q = 0.4966); multiple injuries changed by +0.38 points (15 increasing, 7 decreasing; CI 0.00–5.12; p = 0.1779); no FAT category reached a BH q value below 0.05. Among the 13 countries with complete-report data in both years, the D_GE4 wound share changed by +1.76 points (11 increasing, 2 decreasing) and the FAT concussion and internal injury share by −5.93 points (3 increasing, 9 decreasing) in the reported-total denominator analysis.

The direction and statistical significance of the primary paired differences P1 and P2 were consistent across sensitivity analyses, whereas their magnitudes varied. With the reported total as the sensitivity denominator in 2024 (29 pairs), the FAT minus D_GE4 difference was +20.02 points for multiple injuries (21 of 29 pairs higher), +16.51 for concussion and internal injuries (22 of 29), −34.85 for wounds and superficial injuries (2 of 27), −19.69 for dislocations, sprains and strains (2 of 29) and −13.01 for fractures (5 of 24). In 2015 the corresponding values were +21.85 (23 of 31), +19.12 (27 of 31), −31.99 (2 of 31), −22.56 (1 of 31) and −14.32 (4 of 31). In 2024, the rank order of the 13 categories was essentially identical under the two denominators (Spearman ρ = 1.000 for D_GE4 and 0.998 for FAT). In the complete-report subset of 2024 (14 pairs, reported-total denominator), the differences were +35.97 points for multiple injuries (CI 15.98–51.78; 12 positive, 0 negative; p = 0.0022) and +17.64 for concussion and internal injuries (CI 11.57–22.24; 12 positive, 2 negative; p = 0.0023). Including Ireland (2024 FAT total reported, 13-category sum zero; 30 countries and 30 pairs, reported-total denominator) gave paired differences of +18.48 (21 positive, 4 negative) and +16.15 (22 positive, 8 negative). Excluding all break-flagged country-years left 463 pooled pairs (reported-total denominator), with differences of +22.63 points for multiple injuries (363 of 463) and +18.10 for concussion and internal injuries (394 of 463). In 2020 (30 paired country-years, reported-total denominator) the differences were +22.49 and +17.93 points and were not interpreted because 28 of 30 country-years carried a break-in-series flag.

The FAT count restriction and the weighting of countries changed the estimated magnitudes. In the 22 countries with at least 20 fatal accidents, P1 was +17.39 points and P2 +16.21 points (Section 3.4), compared with +20.16 and +16.64 in the 29-country main sample. Using an accident-count-weighted mean paired difference under the primary denominator (29 pairs), the differences were +29.35 points for multiple injuries (CI 13.59–45.41), +14.77 for concussion and internal injuries (CI 8.12–21.55) and −31.59 for wounds and superficial injuries (CI −38.32 to −25.97); under the reported-total denominator they were +21.42 (CI 8.47–40.47), +4.83 (CI −7.99 to 20.04) and −29.38 (CI −36.14 to −24.72), respectively. The count-weighted concussion difference under the reported-total denominator crossed zero and was much smaller than the country-equal median. Between 2015 and 2024 in the reported-total denominator, the D_GE4 wound share changed by +1.13 points (18 increasing, 12 decreasing; p = 0.1846, q = 0.4800) and the FAT concussion and internal injury share by −3.12 points (9 increasing, 18 decreasing; p = 0.0488, q = 0.3244).

---

## 4. DISCUSSION

This descriptive ecological analysis of Eurostat ESAW data for 31 European countries found that the type of injury composition of recorded occupational injuries differed markedly by severity. In 2024, non-fatal accidents were concentrated in wounds and superficial injuries (median 42.39% of the 13-category sum), dislocations, sprains and strains (22.71%) and fractures (17.62%). Fatal accidents were concentrated in multiple injuries (23.13%) and concussion and internal injuries (23.08%). Within the same country-year, the fatal profile exceeded the non-fatal profile by 20.16 percentage points for multiple injuries and 16.64 points for concussion and internal injuries, and was 39.38 points lower for wounds and superficial injuries. Between 2015 and 2024, the non-fatal wound share changed by +1.38 points in 19 of 30 paired countries, and no category showed a BH-adjusted significant change.

The official EU-level description of accidents at work by economic activity likewise reports wounds and superficial injuries as the most frequent type in most selected industries for non-fatal accidents [5]; our country-level analysis extends that product by quantifying the median share across countries, its dispersion, the paired contrast between fatal and non-fatal profiles within the same country-year, and changes between 2015 and 2024. The contrast between the fatal and non-fatal type of injury profiles was large and consistent: multiple injuries and concussion and internal injuries had higher shares among fatal than among non-fatal accidents in 391 and 438 of 505 paired country-years respectively, while wounds and superficial injuries, dislocations, sprains and strains and fractures had lower shares in most pairs. This contrast is a difference in case composition only. Because these shares are proportions of recorded accidents without an employment denominator, they cannot be read as the risk of a given injury type per worker; the contrast describes how the mix of injury types differs between accidents of different severity.

The findings are consistent with single-country and sector studies. Studies of fatal and severe non-fatal accidents in industrial maintenance [6] and of the differential causation of fatal and non-fatal accidents [7] report that fatal events involve different injury patterns and mechanisms from non-fatal events, and analyses of fatal occupational accidents [8] and of work-related head injury by industry [9] describe the contribution of severe head and internal injuries. The fracture analysis from a national open database of occupational injuries in Japan [11] and the study of burn injuries in Finland [10] show how a single injury type can be described in detail within a national or clinical setting; the present analysis differs in covering all 13 available categories across 31 countries and both severity categories. The Industrial Health analyses of non-fatal accidents in Brunei Darussalam [12] and of agricultural injuries in India [13] report injury-type and severity distributions within one country and sector, which are complementary to the cross-country composition described here. Drowning and asphyxiation accounted for 3.85% of fatal accidents in 2024 and 4.19% pooled, and its share was higher among fatal than non-fatal accidents in 359 of 505 pooled pairs, consistent with the high case fatality of this mechanism.

The change in the type of injury composition between 2015 and 2024 was modest. For non-fatal accidents, the wound share changed by +1.38 points with 19 of 30 countries increasing, and the fracture share by +0.49 points; for fatal accidents, the only median change of note was a −3.28 point change in the share of concussion and internal injuries with 19 of 29 countries decreasing, which did not survive BH correction (q = 0.4966). Several explanations are possible and cannot be distinguished with these data: changes in reporting and coding practice, changes in the industry and employment composition of the covered economy, and genuine changes in the distribution of injury types could each produce a shift of this size. The reliability and validity of ESAW variable coding have been questioned [14], under-reporting of non-fatal injuries varies with employment conditions [15], and cross-country differences in accident rates have been linked to economic and working conditions [16,17]. The change should therefore be read as a change in the recorded composition rather than as evidence of a change in injury risk.

Completeness of the type of injury variable was lower than that of the industry variable in the same data source, particularly for fatal accidents. The median D_GE4 coverage ratio was 99.02% and the unknown share 0.98%, whereas for FAT the median coverage ratio was 95.60% and the unknown share 4.35%, exceeding 20% in a quarter of valid country-years. In 2024, seven valid FAT countries recorded fewer than 20 fatal accidents, and the country-level fatal total had a median of 35. The country median FAT multiple-injury share was 23.13% in the main sample and 17.89% in the 22 countries with at least 20 fatal accidents; in seven of nine countries whose point estimate for this share reached 50%, the Wilson lower 95% limit was below 50%. The direction and statistical significance of the primary differences were unchanged across denominators, the fatal-count restriction, the complete-report subset and the exclusion of break-flagged country-years, but the magnitude depended on these choices: P1 ranged from +17.39 points in the restricted fatal sample to +35.97 points in the complete-report subset under the reported-total denominator, and the accident-count-weighted concussion difference under the reported-total denominator was +4.83 points with a confidence interval crossing zero. Country-equal summaries describe the median national profile; a worker- or accident-weighted average gives a different quantity, as the count-weighted sensitivity shows.

Several aspects of measurement limit what can be concluded. First, type-of-injury codes reflect national recording and classification practice, and the unknown type was not imputed; the primary denominator excludes unknown and residual counts. Second, a break-in-series flag was present in 42 paired country-years, mainly in 2020, and the 2020 row was reported separately because only two country-years remained unflagged. Third, the dataset covers only NACE activities A and C to N, so the composition does not describe mining, public administration, education, health and social work, or other service sections. Fourth, the counts have no employment denominator, so shares describe the composition of recorded accidents and not injury risk or incidence per worker. Fifth, the data are published annual aggregates with a small number of qualifying countries in some years, including 29 countries for FAT in 2024 and none comparable in 2020 after flag exclusion. Sixth, the fatal and non-fatal definitions refer to death within one year and more than three calendar days of absence, respectively, so the two severity categories are not interchangeable measures of severity.

### Limitations

This is an ecological analysis of published aggregate statistics and cannot estimate individual-level risk, occupational exposure or causal effects of national policies. The type of injury classification is limited to 13 categories and the activity dimension to NACE A and C to N, and no age or sex dimension is available. Coverage of the type of injury variable was incomplete in a minority of country-years; the main analysis used the 13-category sum as the primary denominator without an inclusion threshold, the reported total was retained as a sensitivity denominator, and the complete-report subset was restricted to country-years with an unknown share of at most 20% and at least 20 fatal accidents. Country-equal medians describe the median national profile; accident-count-weighted estimates were reported as a sensitivity analysis. No information on reporting-system quality, employment structure, self-employment coverage or injury mechanism was included. The analysis was not pre-registered, and STROBE reporting was followed where applicable [18].

### Conclusions

Across 31 European countries in 2008–2024, recorded non-fatal occupational injuries were concentrated in wounds and superficial injuries, dislocations, sprains and strains and fractures, whereas fatal accidents were concentrated in multiple injuries and concussion and internal injuries. Within the same country-year, the fatal type of injury profile differed markedly from the non-fatal profile in the same directions across countries and years, and the non-fatal wound share changed little between 2015 and 2024. Comparisons of occupational injury by type of injury should report the unknown share, small fatal counts, break-in-series flags and the choice of denominator on which composition shares rest.

---

## DECLARATIONS

- **Ethics approval and consent to participate:** Not applicable. This study analysed publicly available aggregate country-year statistics from the Eurostat European Statistics on Accidents at Work (ESAW) database (indicator hsw_mi07); no individual-level records were accessed or linked, and no human participants were involved.
- **Consent for publication:** Not applicable (no individual-level data).
- **Data availability:** Eurostat ESAW table hsw_mi07 (DOI 10.2908/HSW_MI07; last updated September 25, 2026) is publicly available from https://ec.europa.eu/eurostat/databrowser/ (accessed December 24, 2026). Analysis scripts, derived country-year datasets (including the full country-year table, Supplementary Table S1), results, figure-generation code and the exact Eurostat API query definitions (docs/api_queries.md) are publicly available at https://github.com/wangchengxuanjunhui/eurostat-esaw-injury-share. No individual-level data were used.
- **Competing interests:** The author declares no competing interests.
- **Funding:** This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.
- **Authors' contributions:** C.W. designed the study, acquired and analysed the data, drafted the manuscript and approved the final version.
- **Acknowledgements:** None.
- **Use of artificial intelligence or AI-assisted technologies:** An AI-based assistant was used for language editing and for drafting parts of the analysis code. All estimates were checked and verified by the author, who takes responsibility for the content.
- **Reporting guideline:** The study is reported in line with the STROBE statement [18]; the completed STROBE checklist is provided as supplementary information.

---

## Tables

### Table 1. Sample construction, completeness of the type of injury variable and data quality, Eurostat ESAW hsw_mi07, 31 countries, 2008–2024

| Item | Value |
|---|---|
| Potential country-years (31 countries × 17 years) | 527 |
| Valid D_GE4 country-years (total > 0 and 13-category sum > 0) | 510 (31 countries; 2024: 30 countries) |
| Valid FAT country-years (total > 0 and 13-category sum > 0) | 507 (31 countries; 2024: 29 countries) |
| 2024 main sample | D_GE4 30 countries; FAT 29 countries (IE 2024 FAT total reported, 13-category sum 0) |
| 2024 restricted fatal sample (FAT ≥ 20 accidents) | 22 countries |
| 2024 complete-report subset | clean_ge4 28 countries; clean_fat 14 countries; complete pairs 14 |
| 2015 complete-report subset | clean_ge4 29 countries; clean_fat 18 countries; complete pairs 18 |
| D_GE4 coverage ratio (13-category sum / TOTAL), median (Q1–Q3) | 99.02% (96.56–99.82) |
| D_GE4 coverage ratio ≥ 0.95 | 80.98% of valid country-years |
| FAT coverage ratio (13-category sum / TOTAL), median (Q1–Q3) | 95.60% (79.59–100.00) |
| FAT coverage ratio ≥ 0.95 | 51.28% of valid country-years |
| Unknown type share, D_GE4 median (Q3); country-years > 20% | 0.98% (3.44%); 4.71% |
| Unknown type share, FAT median (Q3); maximum; country-years > 20% | 4.35% (20.27%); 95.45%; 25.25% |
| Residual share (TOTAL minus 13-category sum minus UNK) ≤ 20% | 100% of valid country-years in both severity categories (median 0%) |
| Paired country-years with break-in-series flag (b) | 42 (2011: 2; 2013: 1; 2014: 5; 2017: 2; 2019: 1; 2020: 28; 2022: 1; 2023: 2) |
| 2024 FAT count across 29 valid countries, median (minimum; maximum) | 35 (3; 709) fatal accidents |
| 2024 countries with FAT count <10 / <20 / <30 | 4 / 7 / 11 |
| 2024 countries with unknown type share > 20% | D_GE4: CH, NO; FAT: BE, CH, CZ, DK, FR, HR, IT, NO |

Coverage ratio = 13-category sum divided by the severity-specific total count. Valid country-years = total count reported and 13-category sum > 0. Complete-report subset = valid country-years with unknown type share ≤ 20%; for FAT, additionally at least 20 fatal accidents. Complete pairs = country-years in which both severity categories met the complete-report criteria. The United Kingdom had no data from 2019 onward.

### Table 2. Type of injury composition in 2024, main sample (13-category sum as denominator)

**Panel A. Median percentage share (Q1–Q3) of the 13 injury categories**

| Injury category | D_GE4 main (n = 30) | FAT main (n = 29) |
|---|---|---|
| INJ010 Wounds and superficial injuries | 42.39% (31.11–47.80) | 3.40% (0.00–7.69) |
| INJ020 Fractures | 17.62% (12.61–21.15) | 6.12% (0.00–13.33) |
| INJ030 Dislocations, sprains and strains | 22.71% (17.18–30.86) | 0.00% (0.00–0.00) |
| INJ040 Traumatic amputations | 0.77% (0.50–1.27) | 0.00% (0.00–0.00) |
| INJ050 Concussion and internal injuries | 2.50% (1.37–5.27) | 23.08% (10.20–30.77) |
| INJ060 Burns, scalds and frostbite | 2.18% (1.85–2.63) | 0.00% (0.00–2.79) |
| INJ070 Poisonings and infections | 0.23% (0.12–0.44) | 0.00% (0.00–0.65) |
| INJ080 Drowning and asphyxiation | 0.01% (0.00–0.02) | 3.85% (0.00–6.58) |
| INJ090 Effects of sound, vibration and pressure | 0.05% (0.00–0.08) | 0.00% (0.00–0.00) |
| INJ100 Effects of extreme temperatures, light and radiation | 0.02% (0.00–0.05) | 0.00% (0.00–0.00) |
| INJ110 Electric shocks and effects of electric current | 0.29% (0.11–0.75) | 0.30% (0.00–4.41) |
| INJ120 Multiple injuries | 0.90% (0.38–1.71) | 23.13% (0.00–53.49) |
| OTH Other types not elsewhere classified | 0.55% (0.17–1.89) | 3.85% (0.00–14.29) |

**Panel B. Bootstrap 95% confidence intervals for the median shares**

| Injury category | D_GE4 main (n = 30) | FAT main (n = 29) |
|---|---|---|
| INJ010 Wounds and superficial injuries | 35.92–46.70 | 0.55–5.88 |
| INJ020 Fractures | 13.26–20.54 | 0.00–10.71 |
| INJ030 Dislocations, sprains and strains | 18.34–29.96 | 0.00–0.00 |
| INJ040 Traumatic amputations | 0.62–1.07 | 0.00–0.00 |
| INJ050 Concussion and internal injuries | 1.80–5.13 | 20.00–30.23 |
| INJ060 Burns, scalds and frostbite | 1.97–2.46 | 0.00–1.91 |
| INJ070 Poisonings and infections | 0.15–0.33 | 0.00–0.00 |
| INJ080 Drowning and asphyxiation | 0.00–0.02 | 0.00–6.25 |
| INJ090 Effects of sound, vibration and pressure | 0.00–0.07 | 0.00–0.00 |
| INJ100 Effects of extreme temperatures, light and radiation | 0.00–0.03 | 0.00–0.00 |
| INJ110 Electric shocks and effects of electric current | 0.16–0.48 | 0.00–3.40 |
| INJ120 Multiple injuries | 0.52–1.52 | 12.50–44.74 |
| OTH Other types not elsewhere classified | 0.21–1.69 | 0.00–7.69 |

**Panel C. Country-specific extremes in 2024 with Wilson 95% confidence intervals**

| Category and sample | Highest country: share (x/n; Wilson 95% CI) | Lowest country: share (x/n; Wilson 95% CI) |
|---|---|---|
| D_GE4 wounds and superficial injuries (30 countries) | MT 64.44% (763/1184; 61.67–67.12) | NL 13.12% (7407/56435; 12.85–13.41) |
| D_GE4 dislocations, sprains and strains | IE 45.96% (5872/12776; 45.10–46.83) | RO 9.74% (302/3102; 8.74–10.83) |
| D_GE4 fractures | BG 38.45% (722/1878; 36.27–40.67) | MT 3.29% (39/1184; 2.42–4.47) |
| D_GE4 concussion and internal injuries | DE 37.09% (228574/616335; 36.97–37.21) | MT 0.08% (1/1184; 0.01–0.48) |
| FAT multiple injuries (29 countries) | SE 88.24% (30/34; 73.38–95.33) | NO 0.00% (0/8; 0.00–32.44) |
| FAT concussion and internal injuries | DK 100.00% (5/5; 56.55–100.00) | SE 0.00% (0/34; 0.00–10.15) |
| FAT fractures | IT 42.48% (130/306; 37.07–48.08) | SK 0.00% (0/17; 0.00–18.43) |
| FAT drowning and asphyxiation | NO 62.50% (5/8; 30.57–86.32) | SK 0.00% (0/17; 0.00–18.43) |
| FAT wounds and superficial injuries | IS 40.00% (2/5; 11.76–76.93) | SI 0.00% (0/13; 0.00–22.81) |

Shares use the 13-category sum as denominator and are proportions of recorded accidents with a known type of injury, not per-worker risks. Q1 and Q3 are index-based. Panel B gives percentile bootstrap 95% confidence intervals based on 2,000 country-level replicates (seed 20261224). Panel C gives the lowest and highest country shares with numerator/denominator and Wilson score 95% confidence intervals; several extreme shares rest on small counts and their intervals are wide. The full country-year table, including Wilson intervals, is provided as supplementary Table S1.

### Table 3. Pooled type of injury composition, main sample, 2008–2024 (13-category sum as denominator)

| Injury category | D_GE4 (510 country-years, 31 countries) | FAT (507 country-years, 31 countries) |
|---|---|---|
| INJ010 Wounds and superficial injuries | 41.88% (30.11–49.31); CI 33.71–46.84 | 2.26% (0.00–5.56); CI 0.90–3.21 |
| INJ020 Fractures | 16.73% (12.42–24.78); CI 13.75–20.67 | 6.52% (0.93–14.81); CI 3.57–11.15 |
| INJ030 Dislocations, sprains and strains | 22.54% (16.66–32.15); CI 18.19–29.08 | 0.00% (0.00–0.00); CI 0.00–0.00 |
| INJ040 Traumatic amputations | 0.83% (0.44–1.69); CI 0.65–1.23 | 0.00% (0.00–0.83); CI 0.00–0.00 |
| INJ050 Concussion and internal injuries | 2.88% (1.59–5.90); CI 2.01–4.82 | 25.00% (14.14–35.29); CI 21.62–29.86 |
| INJ060 Burns, scalds and frostbite | 2.51% (1.88–3.07); CI 2.13–2.75 | 1.36% (0.00–4.00); CI 0.00–2.26 |
| INJ080 Drowning and asphyxiation | 0.00% (0.00–0.03); CI 0.00–0.01 | 4.19% (0.00–8.33); CI 2.78–5.44 |
| INJ120 Multiple injuries | 0.81% (0.20–1.75); CI 0.46–1.30 | 27.59% (6.25–47.23); CI 18.92–38.46 |
| OTH Other types not elsewhere classified | 1.04% (0.22–2.94); CI 0.43–1.83 | 4.21% (0.00–20.00); CI 1.19–10.00 |
| INJ110 Electric shocks and effects of electric current | 0.24% (0.08–0.83); CI 0.13–0.48 | 0.00% (0.00–3.40); CI 0.00–1.99 |
| INJ070 Poisonings and infections | 0.20% (0.11–0.40); CI 0.15–0.27 | 0.00% (0.00–1.27); CI 0.00–0.00 |
| INJ090 Effects of sound, vibration and pressure | 0.05% (0.00–0.09); CI 0.03–0.07 | 0.00% (0.00–0.00); CI 0.00–0.00 |
| INJ100 Effects of extreme temperatures, light and radiation | 0.03% (0.00–0.06); CI 0.02–0.04 | 0.00% (0.00–0.00); CI 0.00–0.00 |

Values are median percentage shares (Q1–Q3) with bootstrap 95% confidence intervals (CI), 13-category sum as denominator.

### Table 4. Annual median type of injury shares in country-years without a break-in-series flag, 2015–2024

| Year | D_GE4 n | D_GE4 INJ010 | D_GE4 INJ020 | D_GE4 INJ030 | FAT n | FAT INJ050 | FAT INJ120 | FAT INJ010 |
|---|---|---|---|---|---|---|---|---|
| 2015 | 31 | 40.25% | 15.89% | 23.38% | 31 | 29.60% | 25.00% | 2.74% |
| 2016 | 31 | 40.46% | 15.95% | 23.63% | 31 | 27.63% | 32.20% | 2.38% |
| 2017 (2 flagged excluded) | 29 | 40.95% | 17.07% | 23.50% | 29 | 24.83% | 35.00% | 0.00% |
| 2018 | 31 | 41.26% | 16.90% | 23.24% | 31 | 16.67% | 35.71% | 1.64% |
| 2019 (1 flagged excluded) | 29 | 44.47% | 17.30% | 22.74% | 28 | 26.42% | 27.06% | 1.97% |
| 2021 | 30 | 42.52% | 16.97% | 22.55% | 30 | 24.46% | 25.84% | 2.27% |
| 2022 (1 flagged excluded) | 29 | 41.26% | 17.83% | 22.17% | 29 | 18.75% | 29.17% | 2.53% |
| 2023 (2 flagged excluded) | 28 | 42.47% | 17.52% | 23.01% | 28 | 20.76% | 39.58% | 3.57% |
| 2024 | 30 | 42.39% | 17.62% | 22.71% | 29 | 23.08% | 23.13% | 3.40% |

Shares use the 13-category sum as denominator. Annual medians are restricted to country-years without a break-in-series flag (n = country-years included); flagged country-years are retained in the pooled and paired analyses. The 2020 row is not tabulated: 28 of 30 country-years carried a break-in-series flag, leaving two usable country-years for each severity category, so the 2020 medians were not interpreted.

### Table 5. Within-country-year difference between FAT and D_GE4 shares (percentage points), 2015, 2024 and pooled (13-category sum as denominator)

| Injury category | 2024 (29 pairs) median | Q1–Q3 | 2024 pairs higher / lower | 2024 bootstrap 95% CI | 2024 Wilcoxon p | 2024 BH q | 2015 (31 pairs) median | 2015 pairs higher | Pooled (505 pairs) median | Pooled CI | Pooled pairs higher |
|---|---|---|---|---|---|---|---|---|---|---|---|
| INJ120 Multiple injuries | +20.16 | 0.00–50.40 | 21 / 3 | 9.79–44.20 | <0.0001 | <0.0001 | +23.33 | 23 | +26.69 | 17.59–37.50 | 391 |
| INJ050 Concussion and internal injuries | +16.64 | 4.04–25.83 | 22 / 7 | 9.01–23.91 | 0.0001 | 0.0003 | +23.28 | 28 | +20.49 | 15.41–24.38 | 438 |
| INJ080 Drowning and asphyxiation | +3.84 | 0.00–6.37 | 19 / 4 | 0.00–6.23 | 0.0001 | 0.0003 | +5.47 | 24 | +4.16 | 2.72–5.41 | 359 |
| OTH Other types | +1.44 | −0.15–9.87 | 16 / 8 | 0.00–4.45 | 0.0129 | 0.0210 | +2.23 | 20 | +2.16 | 0.00–5.13 | 302 |
| INJ110 Electric shocks | 0.00 | −0.39–3.33 | 13 / 13 | −0.25–2.52 | 0.1183 | 0.1398 | 0.00 | 13 | 0.00 | −0.07–1.12 | 218 |
| INJ100 Extreme temperatures, light and radiation | 0.00 | −0.03–0.00 | 6 / 14 | −0.02–0.00 | 1.0000 | 1.0000 | 0.00 | 9 | −0.02 | −0.03–0.00 | 91 |
| INJ090 Sound, vibration and pressure | −0.03 | −0.08–0.00 | 3 / 16 | −0.06–0.00 | 0.0835 | 0.1206 | −0.04 | 5 | −0.03 | −0.05–0.00 | 50 |
| INJ070 Poisonings and infections | −0.16 | −0.37–0.17 | 8 / 21 | −0.24–−0.09 | 0.4174 | 0.4522 | −0.10 | 13 | −0.10 | −0.16–−0.04 | 179 |
| INJ040 Traumatic amputations | −0.73 | −1.27–−0.36 | 4 / 25 | −0.90–−0.50 | 0.0003 | 0.0006 | −0.78 | 3 | −0.58 | −0.89–−0.35 | 120 |
| INJ060 Burns, scalds and frostbite | −1.76 | −2.16–0.05 | 8 / 20 | −2.11–−0.31 | 0.1161 | 0.1398 | −0.76 | 7 | −0.64 | −1.32–0.00 | 184 |
| INJ020 Fractures | −13.14 | −20.02–−5.82 | 5 / 24 | −17.17–−6.42 | 0.0004 | 0.0007 | −14.32 | 4 | −9.75 | −13.96–−6.74 | 92 |
| INJ030 Dislocations, sprains and strains | −21.98 | −27.96–−16.98 | 1 / 28 | −27.02–−17.41 | <0.0001 | <0.0001 | −22.56 | 1 | −21.49 | −27.15–−17.47 | 13 |
| INJ010 Wounds and superficial injuries | −39.38 | −45.12–−24.34 | 1 / 28 | −43.36–−27.18 | <0.0001 | <0.0001 | −32.92 | 1 | −33.94 | −41.62–−29.92 | 8 |

A positive difference indicates a higher share among fatal accidents. Pairs require both D_GE4 and FAT to be valid in the same country-year. P1 is the primary outcome for INJ120 in 2024 and P2 for INJ050 in 2024; 2015 is the secondary outcome S2. Pairs higher / lower count the sign of the difference and omit zero differences. For the pooled panel, p values were based on country means (31 countries). Q1–Q3 and bootstrap CIs are for the median difference.

### Table 6. Paired 2015–2024 change and sensitivity analyses

**Panel A. Paired within-country change 2015 to 2024, main sample (13-category sum as denominator)**

| Sample and category | Median change (pp) | Q1–Q3 | Countries up / down | Bootstrap 95% CI | Wilcoxon p | BH q |
|---|---|---|---|---|---|---|
| D_GE4 (30 pairs): INJ010 Wounds and superficial injuries (S1) | +1.38 | −2.22–2.07 | 19 / 11 | −0.80–1.88 | 0.3820 | 0.6692 |
| D_GE4: INJ020 Fractures | +0.49 | −2.08–1.35 | 18 / 12 | −0.67–1.00 | 0.7655 | 0.8464 |
| D_GE4: INJ030 Dislocations, sprains and strains | +0.41 | −1.43–2.97 | 16 / 14 | −1.06–1.79 | 0.3820 | 0.6692 |
| D_GE4: INJ040 Traumatic amputations | −0.18 | −0.52–−0.01 | 7 / 23 | −0.37–−0.02 | 0.0117 | 0.0767 |
| D_GE4: INJ050 Concussion and internal injuries | −0.15 | −1.42–0.10 | 12 / 18 | −0.85–0.08 | 0.2623 | 0.6692 |
| D_GE4: INJ060 Burns, scalds and frostbite | −0.16 | −0.67–0.00 | 9 / 20 | −0.29–−0.02 | 0.0118 | 0.0767 |
| FAT (29 pairs): INJ050 Concussion and internal injuries | −3.28 | −13.06–0.71 | 9 / 19 | −11.11–0.00 | 0.0382 | 0.4966 |
| FAT: INJ120 Multiple injuries | +0.38 | 0.00–14.69 | 15 / 7 | 0.00–5.12 | 0.1779 | 0.5185 |
| FAT: INJ010 Wounds and superficial injuries | 0.00 | −1.67–3.57 | 12 / 11 | −0.90–2.82 | 0.4291 | 0.6198 |

**Panel B. Sensitivity analyses of the 2024 FAT minus D_GE4 paired difference (percentage points)**

| Analysis | INJ120 Multiple injuries | INJ050 Concussion and internal injuries | INJ010 Wounds and superficial injuries |
|---|---|---|---|
| Primary analysis, SUM13, 29 pairs | +20.16 (21/29 higher) | +16.64 (22/29) | −39.38 (1/28) |
| FAT ≥ 20 accidents, SUM13, 22 pairs | +17.39 (16/22) | +16.21 (17/22) | −32.00 (0/22) |
| Reported-total denominator, 29 pairs | +20.02 (21/29) | +16.51 (22/29) | −34.85 (2/27) |
| Accident-count-weighted mean difference, SUM13, 29 pairs | +29.35 (CI 13.59–45.41) | +14.77 (CI 8.12–21.55) | −31.59 (CI −38.32 to −25.97) |
| Accident-count-weighted mean difference, TOTAL, 29 pairs | +21.42 (CI 8.47–40.47) | +4.83 (CI −7.99 to 20.04) | −29.38 (CI −36.14 to −24.72) |
| Complete-report pairs, TOTAL, 14 pairs | +35.97 (12 positive, 0 negative; p = 0.0022) | +17.64 (12 positive, 2 negative; p = 0.0023) | — |
| Including IE, TOTAL, 30 pairs | +18.48 (21/4) | +16.15 (22/8) | — |
| Excluding all b-flagged country-years, pooled, TOTAL, 463 pairs | +22.63 (363/463) | +18.10 (394/463) | −33.04 (17/463) |
| 2020 separately, TOTAL, 30 pairs | +22.49 | +17.93 | −33.31 |
| 2015, SUM13, 31 pairs (S2) | +23.33 (23/31) | +23.28 (28/31) | −32.92 (1/31) |

**Panel C. Correlates and sensitivity contrasts reported in the text**

| Item | Value |
|---|---|
| Rank correlation, SUM13 vs reported total, 2024 D_GE4 | Spearman ρ = 1.000 |
| Rank correlation, SUM13 vs reported total, 2024 FAT | Spearman ρ = 0.998 |
| 2024 restricted fatal sample (22 countries, SUM13): medians INJ050 / INJ120 / INJ020 / INJ080 / INJ010 | 23.54% / 17.89% / 9.74% / 5.72% / 3.49% |
| 2024 FAT countries with INJ120 share ≥ 50%; with Wilson lower limit < 50% | 9 countries; 7 countries |
| 2015 vs 2024 paired-difference sign concordance (13 categories; S2) | same sign in 11 of 11 categories with non-zero median in both years; Spearman ρ = 0.99 |
| Complete-report pairs in both years (13 countries, TOTAL): D_GE4 INJ010 change; FAT INJ050 change | +1.76 pp (11 up, 2 down); −5.93 pp (3 up, 9 down) |

Pairs require both D_GE4 and FAT to be valid in the same country-year. Complete-report pairs require an unknown type share ≤ 20% for both categories and, for FAT, ≥ 20 fatal accidents. SUM13 = 13-category sum denominator; TOTAL = officially reported total denominator. FAT medians in Panel C are medians of country shares. Wilson score 95% intervals are given in Table 2 Panel C and supplementary Table S1.

### Figure legends

- **Figure 1.** Flow diagram of sample construction: Eurostat ESAW hsw_mi07 country-years for 31 countries, 2008–2024 (527 potential country-years), valid country-years (D_GE4 510; FAT 507), main samples (D_GE4 30 countries; FAT 29 countries in 2024), the restricted fatal sample (22 countries with at least 20 fatal accidents in 2024), complete-report subsets (clean_ge4 28; clean_fat 14; complete pairs 14 in 2024) and the 2015 comparison samples (31/31/29/18/18).
- **Figure 2.** Type of injury composition in 2024, main sample: median share and interquartile range of the 13 injury categories for D_GE4 (30 countries) and FAT (29 countries), 13-category sum as denominator, with bootstrap 95% confidence intervals for all 13 categories.
- **Figure 3.** Annual median shares of selected injury categories in country-years without a break-in-series flag, 2015–2024: D_GE4 wounds and superficial injuries, fractures and dislocations, sprains and strains; FAT concussion and internal injuries, multiple injuries and wounds and superficial injuries; 2020 not shown.
- **Figure 4.** Within-country-year difference between FAT and D_GE4 shares (FAT minus D_GE4), 2024 and pooled main sample, by injury category, 13-category sum as denominator.

---

## References

1. Takala J, Hämäläinen P, Sauni R, Nygård CH, Gagliardi D, Neupane S (2023) Global-, regional- and country-level estimates of the work-related burden of diseases and accidents in 2019. Scand J Work Environ Health **50**, 73–82. DOI: 10.5271/sjweh.4132.
2. Eurostat. Accidents at work by type of injury and severity (NACE Rev. 2 activity A, C-N) (hsw_mi07) [online database]. DOI 10.2908/HSW_MI07. https://ec.europa.eu/eurostat/databrowser/ (accessed December 24, 2026; data updated September 25, 2026).
3. European Commission, Eurostat (2013) European Statistics on Accidents at Work (ESAW): summary methodology. Publications Office of the European Union, Luxembourg. DOI: 10.2785/40882.
4. Eurostat. Accidents at work - statistics by economic activity. Statistics Explained. https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Accidents_at_work_-_statistics_by_economic_activity (accessed December 24, 2026).
5. Rađenović T (2023) Analysis of the accidents at work in the European Union. Facta Universitatis, Series: Working and Living Environmental Protection, 157. DOI: 10.22190/fuwlep2303157r.
6. Lind S (2008) Types and sources of fatal and severe non-fatal accidents in industrial maintenance. Int J Ind Ergon **38**, 927–933. DOI: 10.1016/j.ergon.2008.03.002.
7. Salminen S, Saari J, Saarela KL, Räsänen T (1992) Fatal and non-fatal occupational accidents: identical versus differential causation. Safety Science **15**, 109–118. DOI: 10.1016/0925-7535(92)90011-N.
8. Fuentes-Bargues JL, Sánchez-Lite A, González-Gaya C, Artacho-Ramírez MA (2023) Descriptive analysis and a proposal for a predictive model of fatal occupational accidents in Spain. Heliyon **9**, e22219. DOI: 10.1016/j.heliyon.2023.e22219.
9. Heimonen A, Nousiainen K, Lassila H, Kaukiainen A (2023) Work-related head injury and industry sectors in Finland: causes and circumstances. Int Arch Occup Environ Health **96**, 577–586. DOI: 10.1007/s00420-022-01950-9.
10. Purola L, Kavola H, Vuola J (2022) Occupational burn injuries in Finland 2011–2015. Injury Epidemiology **9**. DOI: 10.1186/s40621-022-00387-5.
11. Muzembo BA, Hayashi C, Okano T, Toyoda H (2026) Fractures from same-level falls among workers in the transportation sector: a retrospective analysis of the national open database of occupational injuries in Japan. Ind Health **64**, 310–317. DOI: 10.2486/indhealth.2025-0099.
12. Win KN, Trivedi A, Lai A, Hasylin H, Abdul-Mumin KH (2021) Non-fatal occupational accidents in Brunei Darussalam. Ind Health **59**, 193–200. DOI: 10.2486/indhealth.2020-0174.
13. Nag PK, Nag A (2004) Drudgery, accidents and injuries in Indian agriculture. Ind Health **42**, 149–162. DOI: 10.2486/indhealth.42.149.
14. Molinero-Ruiz E, Pitarque S, Fondevila-McDonald Y, Martín-Bustamante M (2015) How reliable and valid is the coding of the variables of the European Statistics on Accidents at Work (ESAW)? A need to improve preventive public policies. Safety Science **79**, 72–79. DOI: 10.1016/j.ssci.2015.05.005.
15. Kreshpaj B, Bodin T, Wegman DH, Matilla-Santander N, Burström B, Kjellberg K, Davis LK, Hemmingsson T, Jönsson J, Håkansta C, Orellana C (2021) Under-reporting of non-fatal occupational injuries among precarious and non-precarious workers in Sweden. Occup Environ Med **79**, 3–9. DOI: 10.1136/oemed-2021-107856.
16. Castaldo A, Germani AR, Marrocco A, Forti M, Salustri A (2023) Drivers and frictions of workplace accidents: an empirical investigation of cross-country European heterogeneity. Applied Economics **56**, 2931–2946. DOI: 10.1080/00036846.2023.2203458.
17. Coelho DA (2020) Social, cultural and working conditions determinants of fatal and non-fatal occupational accidents in Europe. Sigurnost **62**(3). DOI: 10.31306/s.62.3.5.
18. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP (2007) The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet **370**, 1453–1457. DOI: 10.1016/S0140-6736(07)61602-X.
