# Revision notes v0.2 — round-009 candidate 2 (Eurostat ESAW hsw_mi07 · type of injury)

- 稿件：`Manuscript_draft_v0.2.md`（由 `Manuscript_draft_v0.1.md` 改写，v0.1 原稿保留未改）
- 依据：`对抗自审_v01.md`（Gate B，deepseek-v4-pro，Major revision）与阶段 2 `results_sum13_primary.json`、`results_gateB_addendum.json`
- 数值核对：`check_numbers_v02.py` 198 项通过 0 失败（表 2 至表 6 每一格逐项比对 JSON）
- 范围：未改阶段 2 数据与结果、图件、文献 1–18、公开仓库、台账与投稿锁，Figure 2–4 的绘图数据源待下一轮按 v0.2 的 SUM13 口径重算，本轮仅改稿件与表

## 对 Gate B 意见的回应

### P0.1 主分母改为 13 类合计（SUM13）

- 方法 2.1：主份额改为 Share_c = N_c / N_1+...+N_13，官方上报 TOTAL 删为敏感性分母（Share^TOTAL_c = N_c / TOTAL），同时写明主分母不含 unknown 与残差，并单列 unknown 份额、覆盖比与残差。
- 摘要、结果 3.2 至 3.5、讨论、表 2 至表 6、表 6 Panel B 全部改用 SUM13 主口径。2024 年主样本：D_GE4 30 国 INJ010 42.39%、INJ030 22.71%、INJ020 17.62%，FAT 29 国 INJ120 23.13%、INJ050 23.08%。预指定 P1 +20.16pp（CI 9.79–44.20，21/3，q<0.0001）、P2 +16.64pp（CI 9.01–23.91，22/7，q=0.0003）。

### P0.2 小死亡计数处理

- 方法 2.2 增加 FAT 不少于 20 起的限制样本（2024 年 22 国），结果 3.2、3.4、3.5 与表 6 Panel B 并列报告：该样本 2024 年 FAT 中位 INJ050 23.54%、INJ120 17.89%、INJ020 9.74%，P1 +17.39pp（16/22，CI 4.90–46.32，q=0.0013）、P2 +16.21pp（17/22，CI 6.91–23.91，q=0.0013）。
- 表 2 Panel C 给国家极值的 Wilson 95% CI，正文写明 9 个 2024 年 FAT INJ120 份额不低于 50% 的国家中 7 个 Wilson 下限低于 50%。
- 表 6 Panel B 与 3.5 节加入计数加权敏感性：SUM13 29 对 INJ120 +29.35pp（CI 13.59–45.41）、INJ050 +14.77pp（CI 8.12–21.55）、INJ010 −31.59pp，TOTAL 29 对 INJ050 仅 +4.83pp（CI −7.99 至 20.04，跨零）。

### P0.3 旗标计数 42 与 43 不一致

- 全文统一为 42 对配对国年（表 1 与 3.1 节与 4 节），删去误写的 43，`check_numbers_v02.py` 断言 `43 paired` 不存在。

### P0.4 稳定性表述收敛

- 摘要改为「方向与统计显著性在各分母与子集间一致，幅度有实质变化」，3.5 节与讨论段列出 P1 从 +17.39pp（FAT≥20 限制样本）到 +35.97pp（完整报告 14 对，TOTAL 分母）的幅度范围，并写明计数加权后 TOTAL 分母 INJ050 差值 +4.83pp 置信区间跨零。

### P1 各项

- P1.1：表 2 Panel C 国家极值改带 x/n 与 Wilson 95% CI，3.2 节与讨论说明小计数极值不确定性。
- P1.2：方法 2.3 写明国家等权目标量为国家分布的中位数（median national profile），非平均事故或工人，3.5 节与表 6 Panel B 给计数加权敏感性。
- P1.3：引言「has not been reported to our knowledge」，讨论保留未报告过的限定。
- P1.4：「pre-specified」全文改为「specified in the analysis plan before analysis / specified in the analysis plan」，限制段保留「not pre-registered」。
- P1.5：表 4 不再列 2020 行，脚注与 3.3 节说明 2020 年 28/30 国带旗标仅 2 国可用，2020 的配对差在表 6 Panel B 与 3.5 节单列不作解释。

### P2 与顺带修正

- 表 4 改为仅用无旗标国年的年度中位（n 为实际纳入国年数，注明因旗标剔除的国数），与 SUM13 主分析口径一致，原 v0.1 表 4 含旗标国年。
- 讨论中的 2024 年 FAT 极端值改为带 Wilson CI 的数值（瑞典 INJ120 30/34 88.24%，CI 73.38–95.33，丹麦 INJ050 5/5 100.00%，CI 56.55–100.00）。
- 表 6 Panel C 更新秩相关（SUM13 对 TOTAL：D_GE4 ρ=1.000，FAT ρ=0.998）、2015 与 2024 配对差符号一致 11/11（非零中位类别）与 ρ=0.99、完整报告 13 国 2015→2024 变化（D_GE4 INJ010 +1.76pp，FAT INJ050 −5.93pp，TOTAL 分母）。

## 尚未处理（下一轮）

- STROBE 清单 v0.2、公开仓库同步 v0.2、v0.2_submission（作者块与全部 DECLARATIONS）、IH 排版、Cover Letter、Declaration 签署、门 A 逐页目检与投稿。

## 已完成（同轮补充）

- Figure 1 至 Figure 4 已按 SUM13 重算重绘，输出到 `figures_v02/`（PNG + 600 dpi TIFF、`figure_sources.json`、`figure_captions_v02.md`、`verify_v02.json`）：Figure 1 加入 FAT≥20 限制样本 22 国分支，Figure 2 为 2024 年 SUM13 构成与全部 13 类 bootstrap 95% CI，Figure 3 为无旗标国年年度中位（2020 不入图），Figure 4 为 2024 年 29 对与合并 505 对配对差。v0.1 图件保留未改。
- 稿件 Figure 2 图注 `for selected categories` 改为 `for all 13 categories`，与图面 13 类均绘 CI 与表 2 Panel B 一致。复跑 `check_numbers_v02.py` 198 项通过 0 失败，`writing_check.py` 与 `gate_text.py` 通过。
