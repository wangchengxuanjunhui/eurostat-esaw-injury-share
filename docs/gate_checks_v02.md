# 门禁核验记录 v0.2 — round-009 候选 2（Eurostat ESAW 伤害类型 hsw_mi07）

- 对象：`Manuscript_draft_v0.2.md`（v0.2 修订稿，SUM13 主分母）
- 日期：2026-12-24

| 检查 | 结果 |
|---|---|
| `check_numbers_v02.py` | 198 项通过，失败 0：表 2 至表 6 每格逐项对 `results_sum13_primary.json` 与 `results_stage2.json` 核验，摘要 199 词（≤200），引文首现 1–18，18 条文献，3 条 Industrial Health 自引，`43 paired` 不存在，无 `pre-specified` |
| `writing_check.py Manuscript_draft_v0.2.md` | 通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无） |
| `gate_text.py Manuscript_draft_v0.2.md` | FAIL 0 / WARN 0，可交付（WARN 需人工判） |
| `writing-gate.py Manuscript_draft_v0.2.md` | PASS_WITH_WARN：AI 率 62.8（low，警告阈值 60，较 v0.1 的 63.5 略降），防御性命中 1，AI 腔命中 0 |
| `writing_check.py Revision_notes_v0.2.md` | 通过（引号 0、破折号 0、分号 0、省略号 0、AI 腔无） |

## v0.2 配图与图注（2026-12-24 同轮补充）

- 新建 `make_figures_v02.py`（离线只读 `results_sum13_primary.json` 与 `results_stage2.json` 样本流），查 `_src\round009_injury\verify_figures_v02.py`：图注与稿件 Figure legends 4/4 逐字一致，8 个图像文件均为 600 dpi、RGB、TIFF LZW、尺寸 ≥4395×3302。
- 输出 `figures_v02\Figure1–4.png/.tif`、`figure_sources.json`、`figure_captions_v02.md`、`verify_v02.json`。v0.1 图件保留在 `figures\` 未改。
- 四图均为 SUM13 主口径。Figure 1 加入 2024 年 FAT≥20 限制样本 22 国分支。Figure 2 为 2024 年 13 类中位份额、IQR 与 bootstrap 95% CI（D_GE4 30 国，FAT 29 国）。Figure 3 为无旗标国年 2015–2024 年度中位（n = 28–31，2020 只留断线标注不入图）。Figure 4 为 2024 年 29 对与合并 505 对的 FAT 减 D_GE4 配对差并标 P1/P2。
- 同步改动 1 处：稿件 Figure 2 图注 `for selected categories` 改为 `for all 13 categories`，与图面 13 类均绘 CI 及表 2 Panel B 一致。改后复跑 `check_numbers_v02.py` 198 项通过 0 失败，`writing_check.py` 稿件与图注均通过，`gate_text.py` FAIL 0 / WARN 0，`writing-gate.py` PASS_WITH_WARN（AI 率 62.8）。

未做（留待后续轮次）：STROBE v0.2，公开仓库同步，v0.2_submission 与 IH 排版，门 A 逐页目检，投稿。未改阶段 2 数据与结果、阶段 3 表 2–6 数值、文献、台账与投稿锁，未推飞书。
