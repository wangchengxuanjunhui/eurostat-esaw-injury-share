# Table S1 说明：Eurostat ESAW 伤害类型全量国年表（SUM13 主分母，含 Wilson 95% CI）

> 2026-12-24 ｜ round-009 候选 2 ｜ 对应稿件 `阶段3-Eurostat伤害类型/Manuscript_draft_v0.2.md` L89 与表 2 注 L236 引用的补充表 Table S1
> 生成脚本 `build_table_s1.py`（离线只读 `injury_panel.csv`，不联网）→ `Table_S1_country_year_full.csv`、`Table_S1_build_check.json`

## 1. 文件与规模

- `Table_S1_country_year_full.csv`：527 行 × 136 列，UTF-8 with BOM，行按 geo 字母序、year 升序排列，首行 AT 2008，末行 UK 2024。
- sha256 前 16 位：`e04f81be5e1d49e5`。
- `Table_S1_build_check.json`：32 项断言，0 失败。

## 2. 行与列块

| 列块 | 列数 | 内容 |
|---|---:|---|
| identity | 4 | geo、year、flag_b_pair（国年任一严重度带 b 旗标）、complete_pair（双严重度完整报告） |
| D_GE4 block | 65 | 样本指示、旗标、计数、13 类计数、13 类份额与 Wilson 区间 |
| FAT block | 67 | 同上，另加 fat_ge20 与 fat_ge10 两个计数门槛指示 |

每个严重度块（D_GE4 用后缀 `_ge4`，FAT 用后缀 `_fat`）依次为：

- 样本指示：`valid`、`main`、`clean`，FAT 块另有 `fat_ge20`、`fat_ge10`。
- 旗标：`flag_b`、`flag_u`、`flag_e`，沿用 Eurostat 含义（b 断序列，u 低可靠性，e 估计值）。
- 完整度：`total`（官方 TOTAL 计数）、`sum13`（13 类计数合计）、`unk`、`cov`（sum13/TOTAL）、`unk_share`（UNK/TOTAL）、`resid`（TOTAL − sum13 − UNK）、`resid_share`。
- `n_<code>_<sev>`：13 类计数，code 取 INJ010 至 INJ120 与 OTH。
- `s13_<code>_<sev>`：主分母 SUM13 下的份额，即 n_c / sum13，取值 0 至 1，保留 6 位小数。
- `wlo_<code>_<sev>` 与 `whi_<code>_<sev>`：同一份额的 Wilson 评分 95% 置信区间下限与上限，取值 0 至 1，保留 6 位小数。

份额与区间在 CSV 中一律用 0 至 1 的小数，乘以 100 即得百分数。TOTAL 分母的敏感性份额不在 Table S1 内，见阶段 2 面板的 `share_*` 列（数据字典第 6 节）。

## 3. Wilson 区间公式

对分子 x、分母 n（n = sum13）、z = 1.959963984540054：

- p = x / n
- den = 1 + z² / n
- centre = (p + z² / (2n)) / den
- half = z × sqrt(p(1 − p)/n + z²/(4n²)) / den
- 下限取 max(0, centre − half)，上限取 min(1, centre + half)。

该实现与 `results_sum13_primary.json` 的 `wilson_sum13_2024` 同一公式（`analyze_sum13_primary.py` 的 `wilson()`）。

## 4. 无效国年处理

- `valid = 0` 的国年，13 类份额与 Wilson 区间全部留空，计数与完整度字段照原样保留。
- UK 自 2019 年起无数据，2019 至 2024 各行 valid_ge4 与 valid_fat 均为 0。
- IE 2024 年 FAT 有官方 TOTAL 28 起，13 类合计为 0，valid_fat 为 0，份额留空。
- 527 个潜在国年中有效 D_GE4 为 510 个国年，有效 FAT 为 507 个国年。

## 5. 断言核对（32 项，0 失败）

- 规模与排列：527 行、136 列、31 国、17 年，首行 AT 2008，末行 UK 2024。
- 样本计数：valid D_GE4 510、FAT 507，main 与 valid 一致。2024 年 main_ge4 30、main_fat 29、clean_ge4 28、clean_fat 14、complete_pair 14、fat_ge20 22。2015 年 31、31、29、18、18。flag_b_pair 合计 42，flag_b_fat 42，flag_b_ge4 40。
- 份额恒等式：全部有效国年 13 类份额之和与 1 的最大偏差小于 5e-6，每格份额等于 round(n_c / sum13, 6)，并与阶段 2 面板 `src_*` 列逐格一致。
- Wilson 区间：13221 个有效格全部满足 0 ≤ 下限 ≤ 份额 ≤ 上限 ≤ 1。2024 年 13 类 × 2 严重度 × 最高与最低共 52 组国家极值与 `results_sum13_primary.json` 的 x、den、share、wilson_lo、wilson_hi 逐项一致。
- 中位数复核：由 CSV 复算的 2024 年主样本与合并主样本 13 类中位（D_GE4 与 FAT 共 52 项）与 `results_sum13_primary.json` 的 composition_2024 与 composition_pooled 完全一致。FAT≥20 的 22 国限制样本中位 INJ050 0.235354、INJ120 0.178922 与 JSON 一致。
- 抽查：SE 2024 FAT INJ120 为 30/34 = 0.882353，Wilson 0.733792 至 0.953286。DK 2024 FAT INJ050 为 5/5 = 1.000000，Wilson 0.565518 至 1.000000（56.55% 至 100.00%）。

## 6. 后续

投稿版 Word 与 PDF 附表在排版阶段由本 CSV 生成，版面按 527 国年分 Part A 至 Part D（D_GE4 计数、D_GE4 份额与区间、FAT 计数、FAT 份额与区间）横向排。本步未改稿件正文、表 1 至表 6、图件、阶段 2 原结果、台账与投稿锁。
