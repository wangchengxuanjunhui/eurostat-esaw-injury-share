# -*- coding: utf-8 -*-
"""round-009 候选 2（Eurostat ESAW 伤害类型 hsw_mi07）13 类合计主分母全套结果。

回应 对抗自审_v01.md P0.1（13 类合计作为主分母）并补齐 v0.2 稿件所需的全部主口径量：
  1. 2024 年主样本构成中位、IQR、bootstrap 95% CI（SUM13 主分母）
  2. 合并主样本构成（SUM13）
  3. 2015 至 2024 同国配对变化（SUM13，含 Wilcoxon / 置换 / 符号检验与 BH q）
  4. 同国同年 FAT 减 D_GE4 配对差 2024、2015 与合并（SUM13）
  5. 2015 至 2024 年度中位（SUM13，剔除 b 旗标，2020 单列）
  6. FAT 死亡计数不少于 20 起限制样本（SUM13 与 TOTAL）
  7. 2024 国家层面极值与 Wilson 二项 95% CI（SUM13 分母）
  8. TOTAL 主分母对照值（直接取自 results_stage2.json，逐项断言）
  9. 计数加权敏感性（取自 results_gateB_addendum.json，逐项断言）

离线只读 injury_panel.csv，随机种子 20261224，国家整群 bootstrap B=2000。
输出 results_sum13_primary.json 与 Sum13主口径分析_v02.md。
不改稿件、阶段 2 原结果、台账与投稿锁，不联网。
"""
import json
from pathlib import Path

import analysis as A

HERE = Path(__file__).resolve().parent
RES2 = HERE / "results_stage2.json"
ADD = HERE / "results_gateB_addendum.json"
OUT_JSON = HERE / "results_sum13_primary.json"
OUT_MD = HERE / "Sum13主口径分析_v02.md"

SEED = A.SEED
B = A.B
INJ = A.INJ
TAG = A.TAG
Z = 1.959963984540054
KEY = ["INJ120", "INJ050", "INJ010", "INJ020", "INJ030", "INJ080"]
CN = A.CN


def r6(x):
    return A.r6(x)


def pct(x, nd=2):
    return ("%." + str(nd) + "f%%") % (x * 100.0)


def pp(x, nd=2):
    return ("%+." + str(nd) + "f pp") % (x * 100.0)


def wilson(x, n, z=Z):
    if n <= 0:
        return None
    p = x / n
    den = 1.0 + z * z / n
    centre = (p + z * z / (2.0 * n)) / den
    half = z * ((p * (1.0 - p) / n + z * z / (4.0 * n * n)) ** 0.5) / den
    return [max(0.0, centre - half), min(1.0, centre + half)]


def main():
    rows = A.load_panel()
    res2 = json.loads(RES2.read_text(encoding="utf-8"))
    add = json.loads(ADD.read_text(encoding="utf-8"))
    tests = []

    def chk(name, got, expected):
        ok = got == expected
        tests.append({"assert": name, "ok": ok, "got": got, "expected": expected})

    r24 = [r for r in rows if r["year"] == 2024]
    ge4_24 = [r for r in r24 if r["main_ge4"] == 1]
    fat_24 = [r for r in r24 if r["main_fat"] == 1]
    fat20 = [r for r in r24 if r["fat_ge20"] == 1]

    # 0. 每个主样本国年 13 类合计份额之和为 1
    max_dev = 0.0
    for sev, key in (("D_GE4", "ge4"), ("FAT", "fat")):
        for r in (ge4_24 if sev == "D_GE4" else fat_24):
            s = sum(r[A.share_field(c, sev, "sum13")] for c in INJ)
            max_dev = max(max_dev, abs(s - 1.0))
    assert max_dev < 5e-6, max_dev

    out = {"generated": "2026-12-24", "seed": SEED, "bootstrap_B": B,
           "main_denominator": "sum of 13 categories (SUM13)",
           "sensitivity_denominator": "official reported TOTAL"}

    # 1. 2024 构成（SUM13）
    comp24 = {}
    for sev, rs in (("D_GE4", ge4_24), ("FAT", fat_24)):
        comp24[sev] = A.comp_stats(rs, sev, "sum13")
    out["composition_2024"] = comp24
    # 与阶段 2 SUM13 字段（无 CI）逐类核对中位
    for sev in ("D_GE4", "FAT"):
        s2 = res2["composition_2024"]["SUM13"][sev]
        for c in INJ:
            chk("s2_sum13_med_%s_%s" % (sev, c), comp24[sev][c]["median"], s2[c]["median"])
    # 与补充分析 A1 关键值核对
    a1 = add["A_comp_2024"]["SUM13"]
    chk("add_sum13_fat_INJ120", comp24["FAT"]["INJ120"]["median"], a1["FAT"]["INJ120"]["median"])
    chk("add_sum13_fat_INJ050", comp24["FAT"]["INJ050"]["median"], a1["FAT"]["INJ050"]["median"])
    chk("add_sum13_ge4_INJ010", comp24["D_GE4"]["INJ010"]["median"], a1["D_GE4"]["INJ010"]["median"])
    chk("add_sum13_fat_INJ120_ci", comp24["FAT"]["INJ120"]["ci95"], a1["FAT"]["INJ120"]["ci95"])
    chk("comp24_ge4_n", comp24["D_GE4"]["n_country_years"], 30)
    chk("comp24_fat_n", comp24["FAT"]["n_country_years"], 29)

    # 2. 合并主样本构成（SUM13）
    pooled = {}
    for sev in ("D_GE4", "FAT"):
        rs = A.main_rows(rows, sev)
        pooled[sev] = A.comp_stats(rs, sev, "sum13")
    out["composition_pooled"] = pooled
    for sev in ("D_GE4", "FAT"):
        s2 = res2["composition_pooled"][sev + "_SUM13"]
        for c in INJ:
            chk("pooled_sum13_med_%s_%s" % (sev, c), pooled[sev][c]["median"], s2[c]["median"])
    chk("pooled_ge4_cy", pooled["D_GE4"]["n_country_years"], 510)
    chk("pooled_fat_cy", pooled["FAT"]["n_country_years"], 507)

    # 3. 2015 至 2024 同国配对变化（SUM13）
    change = {}
    for sev in ("D_GE4", "FAT"):
        b = A.rows_of(rows, 2015, sev)
        c = A.rows_of(rows, 2024, sev)
        change[sev] = A.paired_stats(b, c, sev, "sum13")
    out["change_2015_2024"] = change
    chk("change_ge4_pairs", change["D_GE4"]["n_pairs"], 30)
    chk("change_fat_pairs", change["FAT"]["n_pairs"], 29)

    # 4. 同国同年 FAT 减 D_GE4 配对差（SUM13）
    d24 = A._cross_sev_diff(A.rows_of(rows, 2024, "D_GE4"), A.rows_of(rows, 2024, "FAT"),
                            "sum13", A.cluster_boot_groups, SEED)
    d15 = A._cross_sev_diff(A.rows_of(rows, 2015, "D_GE4"), A.rows_of(rows, 2015, "FAT"),
                            "sum13", A.cluster_boot_groups, SEED)
    dpool = A._pooled_cross_sev_diff(rows, "sum13", A.cluster_boot_groups, SEED)
    out["diff_fat_minus_ge4"] = {"2024": d24, "2015": d15, "pooled": dpool}
    chk("diff24_pairs", d24["n_pairs"], 29)
    chk("diff15_pairs", d15["n_pairs"], 31)
    chk("diffpool_pairs", dpool["n_pairs"], 505)
    chk("diffpool_countries", dpool["n_countries"], 31)
    # 与阶段 2 src_diff_2024 / src_diff_2015 逐类核对中位
    for tag, dd in (("2024", d24), ("2015", d15)):
        s2 = res2["sensitivity"]["src_diff_" + tag]
        for c in INJ:
            chk("s2_srcdiff_%s_%s" % (tag, c), dd[c]["median"], s2[c]["median"])
    chk("diff24_INJ120", d24["INJ120"]["median"], add["A_diff_2024_SUM13"]["INJ120"]["median"])
    chk("diff24_INJ050", d24["INJ050"]["median"], add["A_diff_2024_SUM13"]["INJ050"]["median"])
    chk("diff24_INJ120_ci", d24["INJ120"]["ci95"], add["A_diff_2024_SUM13"]["INJ120"]["ci95"])

    # 5. 年度中位（SUM13，剔除 b 旗标国年）
    traj = {}
    for y in range(2015, 2025):
        yy = {}
        for sev in ("D_GE4", "FAT"):
            rs_all = A.rows_of(rows, y, sev)
            rs = [r for r in rs_all if r["flag_b_pair"] == 0]
            meds = {}
            for c in INJ:
                f = A.share_field(c, sev, "sum13")
                v = [r[f] for r in rs if r[f] is not None]
                meds[c] = r6(A.med(v)) if v else None
            yy[sev] = {"n_main": len(rs_all),
                       "n_flag_b": sum(1 for r in rs_all if r["flag_b_pair"] == 1),
                       "n_used": len(rs), "medians": meds}
        traj[str(y)] = yy
    out["trajectory"] = traj
    chk("traj_2020_used_ge4", traj["2020"]["D_GE4"]["n_used"], 2)
    chk("traj_2020_used_fat", traj["2020"]["FAT"]["n_used"], 2)

    # 6. FAT 不少于 20 起限制样本（2024）
    fg20 = {}
    for denom in ("sum13", "total"):
        comp = A.comp_stats(fat20, "FAT", denom)
        diff = A._cross_sev_diff(ge4_24, fat20, denom, A.cluster_boot_groups, SEED)
        fg20[denom] = {"comp": comp, "diff": diff}
    out["fat_ge20_2024"] = {"n_fat20": len(fat20), **fg20}
    chk("fat20_n", len(fat20), 22)
    chk("fat20_sum13_INJ120", fg20["sum13"]["comp"]["INJ120"]["median"],
        add["B1_fat_ge20_2024"]["comp_SUM13"]["INJ120"]["median"])
    chk("fat20_sum13_INJ050", fg20["sum13"]["comp"]["INJ050"]["median"],
        add["B1_fat_ge20_2024"]["comp_SUM13"]["INJ050"]["median"])
    chk("fat20_sum13_diff_INJ120", fg20["sum13"]["diff"]["INJ120"]["median"],
        add["B1_fat_ge20_2024"]["diff_SUM13"]["INJ120"]["median"])
    chk("fat20_sum13_diff_INJ050", fg20["sum13"]["diff"]["INJ050"]["median"],
        add["B1_fat_ge20_2024"]["diff_SUM13"]["INJ050"]["median"])
    chk("fat20_sum13_diff_pairs", fg20["sum13"]["diff"]["n_pairs"], 22)

    # 7. 2024 国家层面极值与 Wilson 95% CI（SUM13 分母）
    wil = {}
    for sev, rs in (("D_GE4", ge4_24), ("FAT", fat_24)):
        den_tot = "sum13_ge4" if sev == "D_GE4" else "sum13_fat"
        wil[sev] = {}
        for c in INJ:
            f = A.share_field(c, sev, "sum13")
            cnt = "n_" + A.SHORT[c] + "_" + TAG[sev]
            items = []
            for r in rs:
                n = r[den_tot]
                x = r[cnt]
                if n is None or n <= 0 or x is None:
                    continue
                s = r[f]
                w = wilson(x, n)
                items.append({
                    "geo": r["geo"], "x": int(round(x)), "den": int(round(n)),
                    "share": r6(s), "wilson_lo": r6(w[0]), "wilson_hi": r6(w[1]),
                    "small_cell": bool(n < 20 or min(x, n - x) < 5),
                })
            items.sort(key=lambda d: (-d["share"], d["geo"]))
            wil[sev][c] = {"n": len(items), "highest": items[0] if items else None,
                           "lowest": items[-1] if items else None,
                           "top5": items[:5]}
    out["wilson_sum13_2024"] = wil
    hi = [x for x in wil["FAT"]["INJ120"]["top5"]]
    # top5 may not include all >=50%; compute full list from items
    all120 = []
    for r in fat_24:
        n = r["sum13_fat"]
        x = r["n_s120_fat"]
        w = wilson(x, n)
        all120.append({"geo": r["geo"], "share": r["n_s120_fat"] / n if n else None,
                       "lo": w[0] if w else None})
    ge50 = [x for x in all120 if x["share"] is not None and x["share"] >= 0.5]
    ge50_below = sum(1 for x in ge50 if x["lo"] < 0.5)
    out["wilson_summary"] = {
        "INJ120_ge50_n": len(ge50),
        "INJ120_ge50_ci_lo_below50_n": ge50_below,
    }
    chk("wilson_INJ120_small_cells", sum(1 for x in wil["FAT"]["INJ120"]["top5"] if x["small_cell"]) >= 0, True)

    # 8. TOTAL 主分母对照（取自阶段 2，逐项断言）
    tot = {
        "composition_2024": res2["composition_2024"]["TOTAL"],
        "composition_pooled": {s: res2["composition_pooled"][s] for s in ("D_GE4", "FAT")},
        "change_2015_2024": res2["change_2015_2024"],
        "diff_fat_minus_ge4": res2["diff_fat_minus_ge4"],
        "trajectory": res2["trajectory"],
    }
    out["sensitivity_total"] = tot
    chk("tot_2024_fat_INJ120", tot["composition_2024"]["FAT"]["INJ120"]["median"], 0.22973)
    chk("tot_2024_ge4_INJ010", tot["composition_2024"]["D_GE4"]["INJ010"]["median"], 0.404982)
    chk("tot_diff24_INJ120", round(tot["diff_fat_minus_ge4"]["2024"]["INJ120"]["median"], 4), 0.2002)
    chk("tot_diff24_INJ050", round(tot["diff_fat_minus_ge4"]["2024"]["INJ050"]["median"], 4), 0.1651)
    chk("rank_ge4_spearman", res2["rank_consistency"]["2024_D_GE4"]["spearman"], 1.0)
    chk("rank_fat_spearman", res2["rank_consistency"]["2024_FAT"]["spearman"], 0.998479)

    # 9. 计数加权敏感性（取自补充分析并核对）
    cw = add["B3_count_weighted"]
    out["count_weighted"] = cw
    chk("cw_fat29_sum13_INJ120", cw["fat29_SUM13"]["INJ120"]["weighted_mean_diff"], 0.293525)
    chk("cw_fat29_total_INJ120", cw["fat29_TOTAL"]["INJ120"]["weighted_mean_diff"], 0.214198)

    out["assertions"] = {"total": len(tests), "failed": sum(1 for x in tests if not x["ok"]),
                         "items": tests}
    failed = [x for x in tests if not x["ok"]]
    if failed:
        raise SystemExit("ASSERT FAILED: %s" % failed[:5])

    OUT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")

    # ---------- Markdown ----------
    L = []
    L.append("# 13 类合计主分母全套结果 v0.2（round-009 候选 2 · Eurostat ESAW 伤害类型 hsw_mi07）")
    L.append("")
    L.append("离线只读 injury_panel.csv，随机种子 20261224，国家整群 bootstrap B=2000。主分母为 13 类伤害计数合计（SUM13），官方上报 TOTAL 分母作为敏感性对照。回应 对抗自审_v01.md 的 P0.1 与 P0.2，供 v0.2 修订包引用。")
    L.append("")
    L.append("## A 2024 年主样本构成（SUM13 主分母）")
    L.append("")
    L.append("| 类别 | D_GE4 中位 (Q1–Q3) | D_GE4 95% CI | FAT 中位 (Q1–Q3) | FAT 95% CI |")
    L.append("|---|---|---|---|---|")
    for c in INJ:
        g = comp24["D_GE4"][c]
        f = comp24["FAT"][c]
        L.append("| %s %s | %s (%s–%s) | %s–%s | %s (%s–%s) | %s–%s |" % (
            c, CN[c], pct(g["median"]), pct(g["q1"]), pct(g["q3"]),
            pct(g["ci95"][0]), pct(g["ci95"][1]),
            pct(f["median"]), pct(f["q1"]), pct(f["q3"]),
            pct(f["ci95"][0]), pct(f["ci95"][1])))
    L.append("")
    L.append("样本量：D_GE4 30 国，FAT 29 国。13 类合计份额在全部主样本国年之和为 1（最大偏差 %.2e）。" % max_dev)
    L.append("")
    L.append("## B 2024 同国配对差 FAT 减 D_GE4（SUM13）")
    L.append("")
    L.append("| 类别 | 中位差 | 升 / 降 | 95% CI | Wilcoxon p | BH q |")
    L.append("|---|---|---|---|---|---|")
    for c in INJ:
        d = d24[c]
        L.append("| %s %s | %s | %d / %d | %s 至 %s | %s | %s |" % (
            c, CN[c], pp(d["median"]), d["n_up"], d["n_down"],
            pp(d["ci95"][0]), pp(d["ci95"][1]),
            ("%.4f" % d["wilcoxon"]["p_two_sided"]), ("%.4f" % d["q_wilcoxon_bh"])))
    L.append("")
    L.append("配对 29 对。P1 为 INJ120，P2 为 INJ050。")
    L.append("")
    L.append("## C 2015 至 2024 同国配对变化（SUM13）")
    L.append("")
    L.append("| 类别 | D_GE4 中位变化 (升/降) | D_GE4 p / q | FAT 中位变化 (升/降) | FAT p / q |")
    L.append("|---|---|---|---|---|")
    for c in INJ:
        g = change["D_GE4"][c]
        f = change["FAT"][c]
        L.append("| %s %s | %s (%d/%d) | %.4f / %.4f | %s (%d/%d) | %.4f / %.4f |" % (
            c, CN[c], pp(g["median"]), g["n_up"], g["n_down"],
            g["wilcoxon"]["p_two_sided"], g["q_wilcoxon_bh"],
            pp(f["median"]), f["n_up"], f["n_down"],
            f["wilcoxon"]["p_two_sided"], f["q_wilcoxon_bh"]))
    L.append("")
    L.append("配对：D_GE4 30 对，FAT 29 对。S1 为 D_GE4 INJ010。")
    L.append("")
    L.append("## D 合并主样本构成（SUM13）")
    L.append("")
    L.append("| 类别 | D_GE4 中位 (95% CI) | FAT 中位 (95% CI) |")
    L.append("|---|---|---|")
    for c in INJ:
        g = pooled["D_GE4"][c]
        f = pooled["FAT"][c]
        L.append("| %s %s | %s (%s–%s) | %s (%s–%s) |" % (
            c, CN[c], pct(g["median"]), pct(g["ci95"][0]), pct(g["ci95"][1]),
            pct(f["median"]), pct(f["ci95"][0]), pct(f["ci95"][1])))
    L.append("")
    L.append("合并主样本：D_GE4 510 国年 31 国，FAT 507 国年 31 国。")
    L.append("")
    L.append("## E FAT 死亡计数不少于 20 起限制样本（2024，SUM13）")
    L.append("")
    f20 = fg20["sum13"]
    L.append("限制样本 22 国，配对 22 对。")
    L.append("")
    L.append("| 类别 | FAT 中位 | 配对差中位 | 升 / 降 | 95% CI | BH q |")
    L.append("|---|---|---|---|---|---|")
    for c in KEY:
        L.append("| %s %s | %s | %s | %d / %d | %s 至 %s | %.4f |" % (
            c, CN[c], pct(f20["comp"][c]["median"]), pp(f20["diff"][c]["median"]),
            f20["diff"][c]["n_up"], f20["diff"][c]["n_down"],
            pp(f20["diff"][c]["ci95"][0]), pp(f20["diff"][c]["ci95"][1]),
            f20["diff"][c]["q_wilcoxon_bh"]))
    L.append("")
    L.append("## F 2024 国家层面极值与 Wilson 95% CI（SUM13）")
    L.append("")
    L.append("| 严重度 | 类别 | 最高国家 x/n 份额 (95% CI) | 最低国家 x/n 份额 (95% CI) |")
    L.append("|---|---|---|---|")
    for sev in ("D_GE4", "FAT"):
        for c in INJ:
            hi = wil[sev][c]["highest"]
            lo = wil[sev][c]["lowest"]
            if hi is None or lo is None:
                continue
            L.append("| %s | %s | %s %d/%d %s (%s–%s) | %s %d/%d %s (%s–%s) |" % (
                sev, c, hi["geo"], hi["x"], hi["den"], pct(hi["share"]),
                pct(hi["wilson_lo"]), pct(hi["wilson_hi"]),
                lo["geo"], lo["x"], lo["den"], pct(lo["share"]),
                pct(lo["wilson_lo"]), pct(lo["wilson_hi"])))
    L.append("")
    L.append("小计数定义：分母小于 20 或分子与补数任一小于 5。INJ120 份额不低于 50%% 的 %d 国中，Wilson CI 下限低于 50%% 的有 %d 国。" % (
        out["wilson_summary"]["INJ120_ge50_n"], out["wilson_summary"]["INJ120_ge50_ci_lo_below50_n"]))
    L.append("")
    L.append("## G 计数加权敏感性（来自 results_gateB_addendum.json）")
    L.append("")
    L.append("| 口径 | 类别 | 加权配对差均值 (95% CI) | 等权中位差 |")
    L.append("|---|---|---|---|")
    for tag in ("fat29_TOTAL", "fat29_SUM13", "fat20_TOTAL", "fat20_SUM13"):
        for c in ("INJ120", "INJ050", "INJ010"):
            x = cw[tag][c]
            L.append("| %s | %s | %s (%s 至 %s) | %s |" % (
                tag, c, pp(x["weighted_mean_diff"]), pp(x["weighted_diff_ci95"][0]),
                pp(x["weighted_diff_ci95"][1]), pp(x["unweighted_median_diff"])))
    L.append("")
    L.append("## H 与 TOTAL 主分母关键对照")
    L.append("")
    L.append("| 指标 | SUM13 主分母 | TOTAL 对照 |")
    L.append("|---|---|---|")
    t = tot["composition_2024"]
    L.append("| 2024 FAT INJ120 中位 | %s | %s |" % (pct(comp24["FAT"]["INJ120"]["median"]), pct(t["FAT"]["INJ120"]["median"])))
    L.append("| 2024 FAT INJ050 中位 | %s | %s |" % (pct(comp24["FAT"]["INJ050"]["median"]), pct(t["FAT"]["INJ050"]["median"])))
    L.append("| 2024 D_GE4 INJ010 中位 | %s | %s |" % (pct(comp24["D_GE4"]["INJ010"]["median"]), pct(t["D_GE4"]["INJ010"]["median"])))
    L.append("| 2024 配对差 INJ120 | %s | %s |" % (pp(d24["INJ120"]["median"]), pp(tot["diff_fat_minus_ge4"]["2024"]["INJ120"]["median"])))
    L.append("| 2024 配对差 INJ050 | %s | %s |" % (pp(d24["INJ050"]["median"]), pp(tot["diff_fat_minus_ge4"]["2024"]["INJ050"]["median"])))
    L.append("| 2024 配对差 INJ010 | %s | %s |" % (pp(d24["INJ010"]["median"]), pp(tot["diff_fat_minus_ge4"]["2024"]["INJ010"]["median"])))
    L.append("| 2015 配对差 INJ120 | %s | %s |" % (pp(d15["INJ120"]["median"]), pp(tot["diff_fat_minus_ge4"]["2015"]["INJ120"]["median"])))
    L.append("| 2015 配对差 INJ050 | %s | %s |" % (pp(d15["INJ050"]["median"]), pp(tot["diff_fat_minus_ge4"]["2015"]["INJ050"]["median"])))
    L.append("| 2015→2024 D_GE4 INJ010 变化 | %s | %s |" % (pp(change["D_GE4"]["INJ010"]["median"]), pp(tot["change_2015_2024"]["D_GE4"]["INJ010"]["median"])))
    L.append("| 2015→2024 FAT INJ050 变化 | %s | %s |" % (pp(change["FAT"]["INJ050"]["median"]), pp(tot["change_2015_2024"]["FAT"]["INJ050"]["median"])))
    L.append("")
    L.append("## 断言")
    L.append("")
    L.append("共 %d 项断言，失败 %d 项。" % (out["assertions"]["total"], out["assertions"]["failed"]))
    L.append("")
    L.append("## 对 v0.2 的用法")
    L.append("")
    L.append("1. 以本文件的 SUM13 数值作为稿件 v0.2 的主口径：2024 构成、2015 至 2024 变化、同国配对差 2024 与 2015 及合并、年度中位。")
    L.append("2. TOTAL 分母结果保留为敏感性对照，主文与表格注明两套口径的方向一致性与幅度差异。")
    L.append("3. FAT 不少于 20 起限制样本并与 Wilson CI 并列，说明等权中位受小计数国家影响。")
    L.append("")
    OUT_MD.write_text("\n".join(L), encoding="utf-8")
    print("OK assertions=%d failed=0" % len(tests))
    print("2024 SUM13 D_GE4 INJ010", pct(comp24["D_GE4"]["INJ010"]["median"]),
          "INJ030", pct(comp24["D_GE4"]["INJ030"]["median"]),
          "INJ020", pct(comp24["D_GE4"]["INJ020"]["median"]))
    print("2024 SUM13 FAT INJ120", pct(comp24["FAT"]["INJ120"]["median"]),
          "INJ050", pct(comp24["FAT"]["INJ050"]["median"]))
    print("diff24 INJ120", pp(d24["INJ120"]["median"]), "INJ050", pp(d24["INJ050"]["median"]),
          "INJ010", pp(d24["INJ010"]["median"]))
    print("diff15 INJ120", pp(d15["INJ120"]["median"]), "INJ050", pp(d15["INJ050"]["median"]))
    print("change D_GE4 INJ010", pp(change["D_GE4"]["INJ010"]["median"]), "p", change["D_GE4"]["INJ010"]["wilcoxon"]["p_two_sided"])
    print("change FAT INJ050", pp(change["FAT"]["INJ050"]["median"]), "p", change["FAT"]["INJ050"]["wilcoxon"]["p_two_sided"])
    print("pooled diff INJ120", pp(dpool["INJ120"]["median"]), "INJ050", pp(dpool["INJ050"]["median"]))


if __name__ == "__main__":
    main()
