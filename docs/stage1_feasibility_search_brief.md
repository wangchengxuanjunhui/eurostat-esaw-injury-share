# Eurostat ESAW 伤害类型构成与严重度梯度：阶段 1 正式查新与可行性简报（round-009 候选 2）

> 日期：2026-12-24 ｜ 性质：阶段 1 正式查新与数据可行性核查
> 数据依据：同目录 `stage1_injury_check.py`、`stage1_injury_check.json`、`_cache/hsw_mi07_NR_all.json`（Eurostat API 只读取数，unit=NR，nace_r2=A_C-N，2008 至 2024 全量。未改任何稿件、台账或锁）
> 检索工具与时间：paper_search（OpenAlex、Crossref、Europe PMC 合并检索）与 Eurostat Statistics Explained 网页读取，2026-12-24 下午

## 1. 检索式与覆盖

- 检索式 A：`Eurostat ESAW occupational accidents type of injury severity distribution fatal non-fatal European countries`，OpenAlex、Crossref、Europe PMC 返回 10 条，PubMed 无命中。
- 检索式 B：`type of injury fatal versus non-fatal occupational accidents comparison countries Europe shares`，OpenAlex、Crossref、Europe PMC 返回 10 条，PubMed 无命中。
- 官方产品核对：读取 Eurostat Statistics Explained 两页。《Accidents at work - statistics by economic activity》（Data extracted in October 2025）含 Analysis by type of injury 小节，给出 EU 合计口径 2023 年 10 个选定 NACE 大类的伤害类型构成，其中伤口与浅表损伤在 7 个选定行业中份额最高，骨折在采矿与采石 19.5%、农林渔 18.1%。《Accidents at work - statistics on causes and circumstances》（Data extracted in November 2025）按工作站、作业环境、作业过程与事故原因展开，不含伤害类型维度的国家层面比较。

## 2. 检出的邻近文献与官方统计产品

| 来源 | 做了什么 | 与本篇的差别 |
|---|---|---|
| Statistics Explained《Accidents at work - statistics by economic activity》（2025 年 10 月取数，2023 年数据） | 给出 EU 合计口径 2023 年按 10 个选定 NACE 大类的非致死与致死事故，并在 Analysis by type of injury 小节报告伤口与浅表损伤在 7 个选定行业份额最高、骨折在采矿与采石 19.5% 与农林渔 18.1% | 只有 EU 合计口径与 10 个选定行业，不做 31 个国家层面的伤害类型构成分布、国家间离散度、同国致死减非致死配对差，也不做 2015 至 2024 年同国配对变化 |
| [Descriptive analysis and a proposal for a predictive model of fatal occupational accidents in Spain](https://doi.org/10.1016/j.heliyon.2023.e22219)（Fuentes Bargues 等 2023，Heliyon） | 西班牙致死职业事故的描述分析与预测模型 | 单国，非 ESAW 跨国伤害类型构成比较 |
| [European Countries Social and Working Conditions Association with Fatal and Non-fatal Occupational Accidents](https://doi.org/10.1007/978-3-319-60525-8_10)（Coelho 2017，AISC） | 欧洲各国社会与工作条件同致死和非致死事故的关联 | 分析对象是国家层面宏观条件，不是伤害类型构成 |
| [Social, cultural and working conditions determinants of fatal and non-fatal occupational accidents in Europe](https://doi.org/10.31306/s.62.3.5)（Coelho 2020，Sigurnost） | 用 Eurostat 2014 年数据做社会文化与劳动条件决定因素相关分析 | 同上，不含伤害类型分布 |
| [Fatal occupational accidents in the Nordic countries 2003–2008](https://doi.org/10.6027/tn2011-501)（Gústafsson 与 Tómasson 2011，TemaNord） | 北欧四国致死职业事故描述 | 地区限定，非 ESAW 全欧伤害类型构成与严重度配对 |
| [Occupational burn injuries in Finland 2011–2015](https://doi.org/10.1186/s40621-022-00387-5)（Purola 等 2022，Injury Epidemiology） | 芬兰烧伤住院的工伤病例 | 单国单伤害类型，非跨国构成比较 |
| [Evaluation of occupational accidents in forestry in Europe and Turkey by k-means clustering analysis](https://doi.org/10.3906/tar-2010-55)（Akay 等 2021，Turkish Journal of Agriculture and Forestry） | 23 个 EU 国家与土耳其林业事故指标聚类 | 单行业聚类，不涉伤害类型构成 |
| [Fatal Occupational Injuries in Cross-National Perspective: Panel Evidence from 46 Countries, 2008–2024](https://doi.org/10.1016/j.shaw.2026.08.006)（Isik 2026，Safety and Health at Work） | ILOSTAT 46 国致死率面板与国家层面决定因素 | 国家总率面板，不含 ESAW 伤害类型构成与严重度配对差 |
| [The Causes of Occupational Accidents and Injuries in Romanian Firms](https://doi.org/10.3390/ijerph18147634)（Ivaşcu 等 2021，IJERPH） | 罗马尼亚企业事故原因的时间序列分析 | 单国企业层面，非跨国伤害类型构成 |

## 3. 查新判定

- 直接同题未检出：两组检索式在 OpenAlex、Crossref、Europe PMC 可返回范围内均未检出以 ESAW 伤害类型（type of injury）行政数据做多国、致死与非致死双口径构成比较的同行评议论文。
- 官方产品为 EU 合计口径且行业限定：Statistics Explained 只在 EU 合计与 10 个选定行业下报告 2023 年伤害类型构成，没有 31 国国家层面的伤害类型构成分布、国家间离散度、同国致死减非致死配对的伤害类型谱差，也没有 2015 至 2024 年同国配对变化。本篇须在引言与讨论中正面引用并区分。
- 与在投论文的区分：本流水线在投 Industrial Health 稿中，0596 用 `bodypart`（伤害部位），0599 用 `modinj`（接触方式），0592 用 Phase III `deviation`（事故情形），0594 用 ISCO 职业大类，0590 用企业规模，0593 用缺勤时长，0589 用总发生率跨国趋同。本篇变量为 `injury`（伤害类型，即损伤的临床性质编码），数据集为 `hsw_mi07`，与伤害部位、接触方式、事故情形在概念与字段上均不同，须在引言明确写出伤害类型与伤害部位的区别。
- 新颖性缺口定位：现有研究只到 EU 合计与单国单伤害类型，缺少国家层面伤害类型构成份额的跨国分布、同国致死与非致死配对谱差（多处损伤与脑震荡及内部损伤在致死端份额抬高、伤口与浅表损伤与脱位扭伤在非致死端占优）、2020 年断点约束下的稳健性以及 2015 至 2024 年同国配对变化。
- 检索缺口如实记录：Semantic Scholar、Google Scholar、arXiv 与 PubMed 本轮未跑或四组检索式无命中，写作阶段补检，不在方法中宣称全库穷尽。

## 4. 数据实测结果与口径风险

数据源：Eurostat `hsw_mi07`，label 为 Accidents at work by type of injury and severity (NACE Rev. 2 activity A, C-N)，更新日期 2026-09-25。维度为 freq、unit（NR）、injury（15 类：INJ010 至 INJ120 共 12 类、OTH、TOTAL、UNK）、severity（12 类，含 D_GE4 与 FAT）、nace_r2（单一取值 A_C-N）、geo（31 个欧洲国家）、time（2008 至 2024 共 17 年）。旗标只有 b、u、e 三类，全表 b 6,371 个、u 977 个、e 499 个。注意数据集只覆盖 NACE 的 A 与 C-N（农林渔加工商服务业，不含 B 采矿、O 公共行政、P 教育、Q 卫生等），写作时须写明行业范围。

- 样本与国家数（以官方上报 TOTAL 存在计）：2015 年 D_GE4 31 国、FAT 31 国。2024 年 D_GE4 30 国、FAT 30 国（按 13 类合计大于零计为 29 国）。
- 完整度：2024 年 13 类合计除以 TOTAL 的中位 0.9874（D_GE4）与 0.9714（FAT），UNK 份额中位 1.26% 与 2.86%。UNK 份额最大 95.22% 与 76.19%。UNK 超过 20% 的国家 2024 年 D_GE4 为 2 国（NO、CH）、FAT 为 8 国（BE、CZ、DK、FR、HR、IT、NO、CH），2015 年同为 2 国与 8 国。
- 致死端计数：2024 年 FAT TOTAL 每国中位 35 起、最小 3 起、最大 709 起，低于 20 起 7 国、低于 10 起 4 国。2015 年中位 43 起、最小 2 起、低于 20 起 5 国。
- 旗标：b 旗标在 2020 年 28 国（D_GE4 与 FAT 皆同），2014 年 5 国，2017 年 2 国，2019 年 1 国，2022 年 1 国，2023 年 D_GE4 1 国与 FAT 2 国。2015 与 2024 两年均为 0。
- 2024 年主值（官方上报 TOTAL 为主分母的国家中位份额）：D_GE4 为伤口与浅表损伤 INJ010 40.50%、脱位扭伤与拉伤 INJ030 21.98%、骨折 INJ020 17.05%、脑震荡与内部损伤 INJ050 2.48%、烧伤烫伤冻伤 INJ060 2.10%、多处损伤 INJ120 0.88%。FAT 为 INJ050 21.05%、INJ120 20.15%、溺水与窒息 INJ080 2.96%、INJ020 2.72%、OTH 2.67%、INJ010 2.38%。
- 2015 年对照（TOTAL 主分母）：D_GE4 为 INJ010 38.75%、INJ030 22.78%、INJ020 15.60%、INJ050 3.42%、INJ060 2.54%。FAT 为 INJ050 22.73%、INJ120 22.35%、INJ080 4.94%、OTH 4.21%、INJ020 2.58%、INJ010 1.56%。
- 2024 年同国年 FAT 减 D_GE4 配对差（TOTAL 主分母，30 对）：INJ120 +18.48pp（21/30 为正）、INJ050 +16.15pp（22/30）、INJ080 +2.96pp（19/30）、INJ010 −34.61pp（2/30）、INJ030 −20.60pp（2/30）、INJ020 −13.93pp（5/30）。2015 年同口径 31 对方向一致：INJ120 +21.85pp（23/31）、INJ050 +19.12pp（27/31）、INJ080 +4.91pp（24/31）、INJ010 −31.99pp（2/31）、INJ030 −19.45pp（2/31）、INJ020 −11.55pp（4/31）。
- 以 13 类合计为主分母的敏感性（2024 年 29 对）：INJ120 +20.16pp（21/29）、INJ050 +16.64pp（22/29）、INJ010 −39.38pp（1/29）、INJ030 −21.98pp（1/29）、INJ020 −13.14pp（5/29），方向与 TOTAL 主分母一致，幅度约大 2 至 5 个百分点，差值来自 UNK 与 TOTAL 的差额。
- 2015 至 2024 同国配对变化（TOTAL 主分母）：D_GE4 30 对，INJ010 +1.13pp（18 升 12 降）、INJ020 +0.65pp（19 升 11 降）、INJ030 −0.15pp、其余接近零。FAT 30 对，INJ050 −3.20pp（9 升 19 降），其余中位变化为零。十年间伤害类型构成基本稳定，仅在致死端脑震荡与内部损伤份额有小幅下降。
- 若沿用候选 1 的 UNK 不超过 20% 加 FAT TOTAL 不少于 20 起的主样本硬门槛，2024 年 D_GE4 主样本 28 国、FAT 主样本仅 14 国，2015 年 FAT 仅 18 国，FAT 配对变化仅 13 国，配对差样本偏小。伤害类型数据集的致死端 UNK 高发国家较多，因此阶段 2 建议以官方上报 TOTAL 为主分母并全量报告 UNK 份额，另设完整报告子集即 UNK 不超过 20% 作为敏感性，把硬门槛剔除只留作敏感性分析，避免主样本过薄。

## 5. 阶段性结论

GO（有条件）：直接同题未检出，官方统计产品为 EU 合计口径且只看 10 个选定行业，本篇的国家层面构成分布、国家间离散度、同国致死与非致死配对差与 2015 至 2024 配对变化有明确增量空间，但属同数据源结局构成维度的第五篇切片，增量偏窄，须按探索性描述定位并在引言、方法与限制中正面区分伤害部位、接触方式与事故情形三篇在投稿。进入阶段 2 建 `阶段2-Eurostat伤害类型/`，数据字典与分析计划须写入以下约束：主分母用官方上报 TOTAL 并报告 UNK 份额，13 类合计分母为敏感性。主样本为 TOTAL 存在且大于零的国家，另报 UNK 不超过 20% 且 FAT TOTAL 不少于 20 起的完整报告子集。主比较年 2015 与 2024，2020 年单列或剔除 b 旗标年。同国年配对用 bootstrap 与配对检验且按国家整群。主结局预指定为 2024 年 FAT 减 D_GE4 的多处损伤与脑震荡及内部损伤差。写作时交代 hsw_mi07 只覆盖 NACE 的 A 与 C-N。

## 6. 下一步

阶段 2：建 `阶段2-Eurostat伤害类型/`，落数据字典（hsw_mi07 维度、31 国代码、13 类伤害类型与 OTH、UNK 与覆盖率口径、b u e 旗标定义）与分析计划（主表 4 至 6 张、图 4 幅、敏感性清单与预指定结局），复用本轮缓存 `_cache/hsw_mi07_NR_all.json` 不再重复拉全量原始数据。
