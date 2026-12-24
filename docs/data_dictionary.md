# 阶段 2 · 数据字典：Eurostat ESAW 伤害类型构成与严重度梯度面板（2008–2024）

> 2026-12-24 ｜ round-009 候选 2 ｜ 离线构建自阶段 1 缓存 `../阶段1-Eurostat伤害类型/_cache/hsw_mi07_NR_all.json`（Eurostat dissemination API 原始响应，只读）
> 脚本：`build_injury_panel.py` → `injury_panel.csv`（527 行 × 110 列）、`dict_meta.json`、`results_stage2_build.json`（72 项断言，0 失败）

## 1. 数据来源与请求口径

- 数据集：Eurostat ESAW `hsw_mi07`，标题 "Accidents at work by type of injury and severity (NACE Rev. 2 activity A, C-N)"，API 更新时间 2026-09-25。
- 维度 7 个：`freq`（A 年度）、`unit`（NR 事故计数）、`injury`（15 类）、`severity`（12 类）、`nace_r2`（单一取值 A_C-N）、`geo`（35 个，含 4 个 EU 聚合与 31 个国家）、`time`（2008–2024 共 17 年）。
- 行业范围：`nace_r2 = A_C-N`，即农业、工业与建筑（不含采矿）以及商务经济服务业（不含公共行政、教育、卫生等）。写作时须写明覆盖范围，不能写成全行业。
- 31 个国家：AT BE BG CH CY CZ DE DK EE EL ES FI FR HR HU IE IS IT LT LU LV MT NL NO PL PT RO SE SI SK UK。EU27_2020、EU28、EU27_2007、EU15 四个聚合码排除。UK 自 2019 年起无数据，2015–2018 年每年 31 国，2019–2024 年 D_GE4 每年 30 国。

## 2. 伤害类型编码（injury，15 类）

| 代码 | 英文名称 | 中文名称 | 是否 13 类主分析 |
|---|---|---|---|
| INJ010 | Wounds and superficial injuries | 伤口与浅表损伤 | 是 |
| INJ020 | Bone fractures | 骨折 | 是 |
| INJ030 | Dislocations, sprains and strains | 脱位、扭伤与拉伤 | 是 |
| INJ040 | Traumatic amputations (loss of body parts) | 创伤性截肢 | 是 |
| INJ050 | Concussions and internal injuries | 脑震荡与内部损伤 | 是 |
| INJ060 | Burns, scalds and frostbites | 烧伤、烫伤与冻伤 | 是 |
| INJ070 | Poisonings and infections | 中毒与感染 | 是 |
| INJ080 | Drownings and asphyxiations | 溺水与窒息 | 是 |
| INJ090 | Effects of sound, vibration and pressure | 声音、振动与压力效应 | 是 |
| INJ100 | Effects of temperature extremes, light and radiation | 极端温度、光与辐射效应 | 是 |
| INJ110 | Shocks | 电击与休克 | 是 |
| INJ120 | Multiple injuries | 多处损伤 | 是 |
| OTH | Other not elsewhere mentioned | 其他未另列 | 是 |
| UNK | Unspecified | 未指明 | 否，报 UNK 份额 |
| TOTAL | Total | 官方上报合计 | 否，主分母 |

- 13 类主分析集合 = 12 个 INJ 类 + OTH，字段短码 `s010` 至 `s120` 与 `oth`（如 `n_s010_ge4`、`share_s010_fat`）。

## 3. 严重度编码（severity，12 类）

- 主分析两类：`D_GE4`（事故后 4 个完整日历日及以上缺勤的非致死事故）与 `FAT`（致死事故，事故后 1 年内死亡）。
- 非致死选 `D_GE4` 的理由：D4-6、D7-13、D14-20、D21-M1、M1-3、M3-6、D_GE183_PI 七档是 D_GE4 的细分或子集，D_GE4 是 Eurostat 非致死事故的通行总口径，可与已有行业篇口径一致。
- 其余 10 类（TOTAL、D4-6、D7-13、D14-20、D21-M1、D_GE183_PI、M1-3、M3-6、NSP、UNK）本阶段只登记编码，不入分析。

## 4. 口径定义

- 主分母 `TOTAL`：`share_c = n_c / TOTAL`（官方上报事故总数），字段 `share_{短码}_{ge4|fat}`。
- 敏感性分母 13 类合计 `s13 = sum(12 个 INJ + OTH)`：`src_c = n_c / s13`，字段 `src_{短码}_{ge4|fat}`。
- `unk_share = UNK / TOTAL`，`cov = s13 / TOTAL`，`resid = TOTAL - s13 - UNK`，`resid_share = (TOTAL - s13 - UNK) / TOTAL`。
- `valid`：`TOTAL > 0` 且 `s13 > 0`（两类都成立份额才可定义）。
- `main_ge4` / `main_fat`：等于 `valid_ge4` / `valid_fat`，主样本为有官方 TOTAL 且 13 类合计大于零的国年，全量报告 UNK 份额。
- `clean_ge4`：`valid_ge4` 且 `unk_share_ge4 <= 0.20`。
- `clean_fat`：`valid_fat` 且 `unk_share_fat <= 0.20` 且 `total_fat >= 20`。
- `complete_pair`：`clean_ge4` 且 `clean_fat`，完整报告子集。
- `fat_ge20` / `fat_ge10`：`valid_fat` 且 FAT TOTAL ≥ 20 起 / ≥ 10 起。
- `flag_b_pair`：该国家年任一严重度任一单元格带 b 旗标的合并标记。旗标含义沿用 Eurostat：`b` 时间序列断点，`u` 低可靠性，`e` 估计值。
- 主比较年：2015（数据集 2015 起完整覆盖全体 31 国）与 2024（最新完整年），两年 `flag_b_pair` 均为 0。2020 年主年度轨迹单列或剔除（见样本计数）。

## 5. 面板规模与样本计数

- 网格：31 国 × 17 年 = 527 个国年。`injury_panel.csv` 527 行 × 110 列。
- 各年样本计数（括号顺序：main_ge4 / main_fat / clean_ge4 / clean_fat / complete_pair）：

| 年份 | main_ge4 | main_fat | clean_ge4 | clean_fat | complete_pair | flag_b_pair |
|---|---|---|---|---|---|---|
| 2008 | 28 | 28 | 28 | 18 | 18 | 0 |
| 2015 | 31 | 31 | 29 | 18 | 18 | 0 |
| 2020 | 30 | 30 | 29 | 15 | 15 | 28 |
| 2023 | 30 | 30 | 28 | 17 | 17 | 2 |
| 2024 | 30 | 29 | 28 | 14 | 14 | 0 |

- b 旗标按年（D_GE4 / FAT 国数）：2011 年 1/2、2013 年 1/1、2014 年 5/5、2017 年 2/2、2019 年 1/1、2020 年 28/28、2022 年 1/1、2023 年 1/2，其余年份 0。全表旗标计数 b 6,371 个、u 977 个、e 499 个。
- 2024 年 D_GE4：有 TOTAL 30 国、valid 30 国，UNK 份额超过 20% 的 2 国为 CH、NO。FAT：有 TOTAL 30 国、valid 29 国（IE 的 TOTAL 大于零但 13 类合计为零，份额不可定义，不计入 valid），UNK 份额超过 20% 的 8 国为 BE、CH、CZ、DK、FR、HR、IT、NO。FAT TOTAL 中位 35 起、最小 3 起、最大 709 起，低于 20 起 7 国、低于 10 起 4 国。
- 2015 年 D_GE4 与 FAT 各 31 国。2015 → 2024 同国配对 D_GE4 30 国、FAT 29 国，`complete_pair` 两年均成立的 13 国。

## 6. 字段说明（injury_panel.csv）

| 字段 | 类型 | 说明 |
|---|---|---|
| geo | 字符 | 两字母国家代码 |
| year | 整数 | 年份，2008–2024 |
| flag_b_pair | 0/1 | 国年任一严重度带 b 旗标 |
| main_ge4 / main_fat | 0/1 | 等于 valid，主样本 |
| clean_ge4 / clean_fat | 0/1 | 完整报告子集（UNK ≤ 20%，FAT 另需 TOTAL ≥ 20） |
| complete_pair | 0/1 | 双严重度完整报告 |
| fat_ge20 / fat_ge10 | 0/1 | FAT TOTAL 计数门槛子集 |
| total_ge4 / total_fat | 数值 | 官方 TOTAL 计数 |
| sum13_ge4 / sum13_fat | 数值 | 13 类计数合计 |
| unk_ge4 / unk_fat | 数值 | UNK 计数 |
| valid_ge4 / valid_fat | 0/1 | TOTAL > 0 且 sum13 > 0 |
| cov_ge4 / cov_fat | 数值 | 覆盖比 sum13 / TOTAL |
| unk_share_ge4 / unk_share_fat | 数值 | UNK / TOTAL |
| resid_ge4 / resid_fat | 数值 | TOTAL − sum13 − UNK |
| resid_share_ge4 / resid_share_fat | 数值 | 残差份额 |
| flag_b_ge4 / flag_b_fat 等三组 | 0/1 | 该严重度该国年任一单元格的 b / u / e 旗标 |
| n_{短码}_{ge4\|fat} | 数值 | 13 个伤害类型计数 |
| share_{短码}_{ge4\|fat} | 数值 | 主分母 TOTAL 份额 |
| src_{短码}_{ge4\|fat} | 数值 | 敏感性分母 13 类合计份额 |

## 7. 与阶段 1 的对账与口径更正

- 72 项断言全部通过：31 国、17 年、527 行、2024 年 D_GE4 30 国与 FAT 29 国、2015 年各 31 国、UNK 超 20% 的国家名单、FAT 计数门槛与国家数、2020 年 b 旗标 28 国、2015 与 2024 无 b 旗标、FAT TOTAL 中位 35 起与最小 3 最大 709，以及阶段 1 JSON 的 2015 与 2024 各年 13 类中位份额 52 项逐一相等。
- 口径更正（阶段 1 简报文字与 JSON 的不一致）：阶段 1 简报文字写 2024 年 FAT 30 国与配对 30 对，口径是把 2024 年 FAT TOTAL 大于零的 30 国都算入，其中含 IE（TOTAL 大于零但 13 类合计为零，份额按全零处理）。阶段 1 JSON 的 `paired` 与 `by_year` 实际按 13 类合计大于零筛，为 29 对 29 国。阶段 2 锁定 `valid` 要求 13 类合计大于零，2024 年 FAT 主样本 29 国、2024 年 FAT 减 D_GE4 配对 29 对、2015 → 2024 FAT 配对 29 国。
- 受 29 对口径影响的更正数字（TOTAL 主分母）：2024 年 FAT 中位份额 INJ120 22.97%（简报 20.15% 过时）、INJ080 2.99%（简报 2.96%）、INJ020 3.00%（简报 2.72%）、INJ010 2.63%（简报 2.38%），INJ050 21.05% 与 OTH 2.70% 不变。2024 年配对差：INJ120 +20.02pp（21/29，简报 +18.48 与 21/30）、INJ050 +16.51pp（22/29）、INJ080 +2.98pp（19/29）、INJ010 −34.85pp（2/29）、INJ030 −19.69pp（2/29）、INJ020 −13.01pp（5/29）。2015 → 2024 FAT 配对变化：INJ050 −3.12pp（9 升 18 降，简报 −3.20 与 9 升 19 降）。
- 其它阶段 1 数字不变（2015 年 31 国各口径、2024 年 D_GE4 全部数字、2015 → 2024 D_GE4 变化 30 国、13 类合计分母配对差 29 对）。阶段 1 原始简报与 JSON 未改，差异以本文件与 `results_stage2_build.json` 为准。
