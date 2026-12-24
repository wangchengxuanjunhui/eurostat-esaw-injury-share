# -*- coding: utf-8 -*-
"""round-009 候选 2（Eurostat ESAW 伤害类型 hsw_mi07）Gate B P0 补充分析 v0.2。

回应 对抗自审_v01.md 的 P0.1 与 P0.2：
  A. 13 类合计作为主分母的 2024 主样本构成与置信区间（补 composition_2024 SUM13 缺失的 CI）。
  B1. FAT 死亡计数不少于 20 起的 2024 限制样本：构成中位与同国配对差（median、bootstrap CI、Wilcoxon、BH q）。
  B2. 国家层面二项 Wilson 95% 置信区间（2024 FAT 国家，关键类别），识别小计数极值。
  B3. 计数加权敏感性：合并计数比（sum counts / sum TOTAL）与按 FAT 死亡数加权的配对差均值及 bootstrap CI。

离线只读 injury_panel.csv，随机种子 20261224，国家整群 bootstrap B=2000。
输出 results_gateB_addendum.json 与 GateB补充分析_v02.md。
不改稿件、阶段 2 结果文件、台账与投稿锁，不联网。
"""
import json
import random
import statistics as st
from pathlib import Path

import analysis as A

HERE = Path(__file__).resolve().parent
PANEL = HERE / "injury_panel.csv"
RES2 = HERE / "results_stage2.json"
OUT_JSON = HERE / "results_gateB_addendum.json"
OUT_MD = HERE / "GateB补充分析_v02.md"

SEED = 20261224
B = 2000
Z = 1.959963984540054

INJ = A.INJ
KEY = ["INJ120", "INJ050", "INJ010", "INJ020", "INJ030", "INJ080"]
TAG = A.TAG


def r6(x):
    return A.r6(x)


def pct(x, nd=2):
    return ("%." + str(nd) + "f%%") % (x * 100.0)


def pp(x, nd=2):
    return ("%+." + str(nd) + "f pp") % (x * 100.0)


def wilson(x, n, z=Z):
    """二项 Wilson 95% 置信区间。"""
    if n <= 0:
        return None
    p = x / n
    den = 1.0 + z * z / n
    centre = (p + z * z / (2.0 * n)) / den
    half = z * ((p * (1.0 - p) / n + z * z / (4.0 * n * n)) ** 0.5) / den
    return [max(0.0, centre - half), min(1.0, centre + half)]


def boot_median_ci(vals, seed=SEED, Bn=B):
    """单值向量的 bootstrap 中位 95% CI（抽国家）。"""
    if not vals:
        return None
    rng = random.Random(seed)
    n = len(vals)
    boots = [st.median([vals[rng.randrange(n)] for _ in range(n)]) for _ in range(Bn)]
    return [r6(A.pctl(boots, 0.025)), r6(A.pctl(boots, 0.975))]


def boot_weighted_mean_ci(pairs, seed=SEED, Bn=B):
    """pairs: [(diff, weight)]，按国家重抽样，返回加权均值 95% CI。"""
    if not pairs:
        return None

    def wmean(ps):
        sw = sum(w for _, w in ps)
        return sum(d * w for d, w in ps) / sw if sw > 0 else None

    rng = random.Random(seed)
    n = len(pairs)
    boots = []
    for _ in range(Bn):
        pick = [pairs[rng.randrange(n)] for _ in range(n)]
        v = wmean(pick)
        if v is not None:
            boots.append(v)
    return {"wmean": r6(wmean(pairs)), "ci95": [r6(A.pctl(boots, 0.025)), r6(A.pctl(boots, 0.975))]}


def paired_block(rows_base, rows_comp, denom="total", cats=INJ, seed=SEED):
    """同国同年 FAT 减 D_GE4 份额差（rows_base 取 D_GE4 份额字段，rows_comp 取 FAT 份额字段）。
    与 analysis._cross_sev_diff 同口径：按 INJ[0] 非空对齐国家，再逐类求差。"""
    fbg = A.share_field(INJ[0], "D_GE4", denom)
    fbf = A.share_field(INJ[0], "FAT", denom)
    fa = {r["geo"]: r for r in rows_base if r[fbg] is not None}
    fc = {r["geo"]: r for r in rows_comp if r[fbf] is not None}
    common = sorted(set(fa) & set(fc))
    out = {}
    for c in cats:
        fg = A.share_field(c, "D_GE4", denom)
        ff = A.share_field(c, "FAT", denom)
        diffs = {}
        for g in common:
            vb, vc = fa[g][fg], fc[g][ff]
            if vb is not None and vc is not None:
                diffs[g] = vc - vb
        vals = list(diffs.values())
        q1, q3 = A.q1q3(vals)
        npos = sum(1 for x in vals if x > 1e-12)
        nneg = sum(1 for x in vals if x < -1e-12)
        nzero = len(vals) - npos - nneg
        tb = A.test_bundle(vals, seed)
        out[c] = {
            "n": len(vals), "median": r6(A.med(vals)), "q1": r6(q1), "q3": r6(q3),
            "n_up": npos, "n_down": nneg, "n_zero": nzero,
            "mean": r6(sum(vals) / len(vals)) if vals else None,
            "ci95": boot_median_ci(vals, seed),
            "wilcoxon": tb["wilcoxon"],
            "permutation": tb["permutation"],
            "sign_test": tb["sign_test"],
        }
    q = A.bh_q({c: out[c]["wilcoxon"]["p_two_sided"] for c in cats})
    for c in cats:
        out[c]["q_wilcoxon_bh"] = q[c]
    out["n_pairs"] = len(common)
    out["countries"] = common
    out["countries_dropped"] = sorted(set(fa) ^ set(fc))
    out["ranked_by_median"] = sorted(
        cats, key=lambda c: out[c]["median"] if out[c]["median"] is not None else -1, reverse=True)
    return out


def comp_block(rows, sev, denom="total", cats=INJ, seed=SEED):
    """构成中位、IQR、整群 bootstrap CI。"""
    out = {}
    for c in cats:
        f = A.share_field(c, sev, denom)
        vals = [r[f] for r in rows if r[f] is not None]
        q1, q3 = A.q1q3(vals)
        out[c] = {"n": len(vals), "median": r6(A.med(vals)), "q1": r6(q1), "q3": r6(q3)}
    groups = {}
    for r in rows:
        groups.setdefault(r["geo"], []).append({c: r[A.share_field(c, sev, denom)] for c in cats})
    ci = A.cluster_boot_groups(groups, cats, seed=seed)
    for c in cats:
        out[c]["ci95"] = ci[c][:2] if ci[c] else None
    out["n_country_years"] = len(rows)
    out["n_countries"] = len({r["geo"] for r in rows})
    return out


def main():
    rows = A.load_panel()
    res2 = json.loads(RES2.read_text(encoding="utf-8"))
    asserts = []

    def chk(name, got, expected):
        ok = got == expected
        asserts.append({"assert": name, "ok": ok, "got": got, "expected": expected})

    r24 = [r for r in rows if r["year"] == 2024]
    ge4 = [r for r in r24 if r["main_ge4"] == 1]
    fat = [r for r in r24 if r["main_fat"] == 1]
    fat20 = [r for r in r24 if r["fat_ge20"] == 1]
    fat20_ge4 = [r for r in fat20 if r["main_ge4"] == 1]

    # ---------------- A. 13 类合计主分母 2024 构成
    res = {"generated": "2026-12-24", "seed": SEED, "bootstrap_B": B}
    comp_sum13 = {
        "D_GE4": comp_block(ge4, "D_GE4", "sum13"),
        "FAT": comp_block(fat, "FAT", "sum13"),
    }
    comp_total = {
        "D_GE4": comp_block(ge4, "D_GE4", "total"),
        "FAT": comp_block(fat, "FAT", "total"),
    }
    res["A_comp_2024"] = {"SUM13": comp_sum13, "TOTAL": comp_total}

    # 对照 results_stage2.json 的 SUM13 中位（无 CI 的旧字段）
    s2_sum13_fat = res2["composition_2024"]["SUM13"]["FAT"]
    s2_sum13_ge4 = res2["composition_2024"]["SUM13"]["D_GE4"]
    chk("sum13_fat_INJ120_median", comp_sum13["FAT"]["INJ120"]["median"], s2_sum13_fat["INJ120"]["median"])
    chk("sum13_fat_INJ050_median", comp_sum13["FAT"]["INJ050"]["median"], s2_sum13_fat["INJ050"]["median"])
    chk("sum13_ge4_INJ120_median", comp_sum13["D_GE4"]["INJ120"]["median"], s2_sum13_ge4["INJ120"]["median"])
    chk("sum13_fat_n", comp_sum13["FAT"]["n_country_years"], 29)
    chk("sum13_ge4_n", comp_sum13["D_GE4"]["n_country_years"], 30)
    chk("total_fat_INJ120_median", comp_total["FAT"]["INJ120"]["median"], 0.22973)
    chk("total_ge4_INJ010_median", comp_total["D_GE4"]["INJ010"]["median"], 0.404982)

    # 13 类合计分母下的 2024 配对差（读阶段 2 结果并带入）
    src_diff = res2["sensitivity"]["src_diff_2024"]
    res["A_diff_2024_SUM13"] = {
        "n_pairs": src_diff["n_pairs"],
        "INJ120": {k: src_diff["INJ120"][k] for k in ("n", "median", "n_up", "n_down", "ci95", "q_wilcoxon_bh")},
        "INJ050": {k: src_diff["INJ050"][k] for k in ("n", "median", "n_up", "n_down", "ci95", "q_wilcoxon_bh")},
        "INJ010": {k: src_diff["INJ010"][k] for k in ("n", "median", "n_up", "n_down", "ci95", "q_wilcoxon_bh")},
        "INJ080": {k: src_diff["INJ080"][k] for k in ("n", "median", "n_up", "n_down", "ci95", "q_wilcoxon_bh")},
        "ranked_by_median": src_diff["ranked_by_median"],
    }
    chk("src_diff_2024_pairs", src_diff["n_pairs"], 29)
    chk("src_diff_2024_INJ120", round(src_diff["INJ120"]["median"], 4), 0.2016)
    chk("src_diff_2024_INJ050", round(src_diff["INJ050"]["median"], 4), 0.1664)

    # UNK 与残差份额（2024 主样本中位）
    def med_field(rs, f):
        return A.med([r[f] for r in rs if r[f] is not None])

    res["A_quality_2024"] = {
        "D_GE4": {
            "n": len(ge4),
            "unk_share_median": r6(med_field(ge4, "unk_share_ge4")),
            "resid_share_median": r6(med_field(ge4, "resid_share_ge4")),
            "cov_median": r6(med_field(ge4, "cov_ge4")),
        },
        "FAT": {
            "n": len(fat),
            "unk_share_median": r6(med_field(fat, "unk_share_fat")),
            "resid_share_median": r6(med_field(fat, "resid_share_fat")),
            "cov_median": r6(med_field(fat, "cov_fat")),
        },
    }
    for sev, key in (("D_GE4", "ge4"), ("FAT", "fat")):
        ratios = [r["sum13_" + key] / r["total_" + key] for r in (ge4 if sev == "D_GE4" else fat)
                  if r["total_" + key] and r["sum13_" + key] is not None]
        res["A_quality_2024"][sev]["sum13_over_total_median"] = r6(A.med(ratios))
    chk("unk_ge4_median", round(res["A_quality_2024"]["D_GE4"]["unk_share_median"], 4), 0.0126)
    chk("unk_fat_median", round(res["A_quality_2024"]["FAT"]["unk_share_median"], 4), 0.0286)

    # ---------------- B1. FAT ≥ 20 起限制（2024）
    comp_fat20_total = comp_block(fat20, "FAT", "total")
    comp_fat20_sum13 = comp_block(fat20, "FAT", "sum13")
    diff_fat20_total = paired_block(ge4, fat20, "total")
    diff_fat20_sum13 = paired_block(ge4, fat20, "sum13")
    res["B1_fat_ge20_2024"] = {
        "n_fat20": len(fat20),
        "comp_TOTAL": comp_fat20_total,
        "comp_SUM13": comp_fat20_sum13,
        "diff_TOTAL": diff_fat20_total,
        "diff_SUM13": diff_fat20_sum13,
    }
    chk("fat20_n", len(fat20), 22)
    chk("fat20_diff_pairs", diff_fat20_total["n_pairs"], 22)
    chk("fat20_INJ120_median", comp_fat20_total["INJ120"]["median"], 0.164791)
    chk("fat20_INJ050_median", comp_fat20_total["INJ050"]["median"], 0.210526)
    chk("fat20_INJ010_median", comp_fat20_total["INJ010"]["median"], 0.029825)
    chk("fat20_INJ020_median", comp_fat20_total["INJ020"]["median"], 0.087369)
    chk("fat20_INJ030_median", comp_fat20_total["INJ030"]["median"], 0.0)

    # ---------------- B2. 国家层面 Wilson 二项 95% CI（2024 FAT 29 国）
    cat_count = {c: "n_" + A.SHORT[c] + "_fat" for c in INJ}
    wilson_out = {}
    for c in ("INJ120", "INJ050", "INJ010", "INJ080"):
        items = []
        share_f = A.share_field(c, "FAT", "total")
        cnt_f = cat_count[c]
        for r in fat:
            n = int(round(r["total_fat"]))
            x = int(round(r[cnt_f]))
            s = r[share_f]
            if n <= 0:
                continue
            # 份额字段应与计数比值一致（四舍五入到 6 位以内）
            if s is not None and abs(s - x / n) > 1e-5:
                raise AssertionError("share/count mismatch %s %s %s %s" % (c, r["geo"], s, x / n))
            w = wilson(x, n)
            items.append({
                "geo": r["geo"], "x": x, "n": n, "p": r6(x / n),
                "wilson_lo": r6(w[0]), "wilson_hi": r6(w[1]),
                "ci_width": r6(w[1] - w[0]),
                "small_cell": bool(n < 20 or min(x, n - x) < 5),
            })
        items.sort(key=lambda d: (-d["p"], d["geo"]))
        wilson_out[c] = items
    res["B2_wilson_2024_FAT"] = wilson_out

    # 断言：点估计在 CI 内；小计数示例
    for c in ("INJ120", "INJ050"):
        for it in wilson_out[c]:
            assert it["wilson_lo"] <= it["p"] + 1e-9 and it["p"] <= it["wilson_hi"] + 1e-9
    cy = next(x for x in wilson_out["INJ120"] if x["geo"] == "CY")
    chk("CY_INJ120_x", cy["x"], 3)
    chk("CY_INJ120_n", cy["n"], 4)
    chk("CY_INJ120_p", cy["p"], 0.75)
    # 高份额国家里有多少 CI 下限低于 0.50（即 95% CI 不支持超过半数）
    hi_share = [x for x in wilson_out["INJ120"] if x["p"] >= 0.50]
    n_ci_below50 = sum(1 for x in hi_share if x["wilson_lo"] < 0.50)
    res["B2_summary"] = {
        "INJ120_ge50_n": len(hi_share),
        "INJ120_ge50_ci_lo_below50_n": n_ci_below50,
        "INJ120_small_cell_n": sum(1 for x in wilson_out["INJ120"] if x["small_cell"]),
        "INJ050_small_cell_n": sum(1 for x in wilson_out["INJ050"] if x["small_cell"]),
    }

    # ---------------- B3. 计数加权敏感性
    def weighted_block(rows_sel, rows_ge4, denom="total"):
        out = {}
        for c in ("INJ120", "INJ050", "INJ010"):
            cnt_f = cat_count[c]
            share_f = A.share_field(c, "FAT", denom)
            src_f = "n_" + A.SHORT[c] + "_fat"  # 计数不随分母变
            tot_f = "total_fat" if denom == "total" else "sum13_fat"
            # 合并计数比（按国汇总计数）
            sx = sum(r[cnt_f] or 0 for r in rows_sel)
            sn = sum(r[tot_f] or 0 for r in rows_sel)
            pooled = sx / sn if sn > 0 else None
            # 国家份额的死亡数加权均值
            wsum = sum((r[tot_f] or 0) for r in rows_sel if r[share_f] is not None)
            wmean = sum(r[share_f] * (r[tot_f] or 0) for r in rows_sel if r[share_f] is not None) / wsum if wsum > 0 else None
            # 配对差加权（权重为 FAT 死亡数），同国配对
            fc = {r["geo"]: r for r in rows_sel if r[cnt_f] is not None}
            fg = {r["geo"]: r for r in rows_ge4 if r[A.share_field(c, "D_GE4", denom)] is not None}
            common = sorted(set(fc) & set(fg))
            pairs = []
            for g in common:
                d = fc[g][share_f] - fg[g][A.share_field(c, "D_GE4", denom)]
                pairs.append((d, fc[g][tot_f] or 0))
            wb = boot_weighted_mean_ci(pairs)
            out[c] = {
                "pooled_count_ratio": r6(pooled),
                "weighted_mean_share": r6(wmean),
                "unweighted_median_share": r6(A.med([r[share_f] for r in rows_sel if r[share_f] is not None])),
                "n_weighted_pairs": len(pairs),
                "weighted_mean_diff": wb["wmean"] if wb else None,
                "weighted_diff_ci95": wb["ci95"] if wb else None,
                "unweighted_median_diff": r6(A.med([d for d, _ in pairs])) if pairs else None,
            }
        return out

    res["B3_count_weighted"] = {
        "fat29_TOTAL": weighted_block(fat, ge4, "total"),
        "fat20_TOTAL": weighted_block(fat20, ge4, "total"),
        "fat29_SUM13": weighted_block(fat, ge4, "sum13"),
        "fat20_SUM13": weighted_block(fat20, ge4, "sum13"),
    }

    res["assertions"] = {
        "total": len(asserts),
        "failed": sum(1 for a in asserts if not a["ok"]),
        "items": asserts,
    }
    OUT_JSON.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    OUT_MD.write_text(build_md(res, asserts), encoding="utf-8")
    print("assertions total=%d failed=%d" % (len(asserts), res["assertions"]["failed"]))
    for a in asserts:
        if not a["ok"]:
            print("FAIL", a)
    print("fat20 pairs", diff_fat20_total["n_pairs"],
          "INJ120", pp(diff_fat20_total["INJ120"]["median"]), diff_fat20_total["INJ120"]["n_up"],
          "INJ050", pp(diff_fat20_total["INJ050"]["median"]), diff_fat20_total["INJ050"]["n_up"])
    print("wilson hi-share CI<50:", res["B2_summary"])
    print("wmean diff fat29 INJ120:", res["B3_count_weighted"]["fat29_TOTAL"]["INJ120"]["weighted_mean_diff"])


def build_md(res, asserts):
    L = []
    L.append("# Gate B P0 补充分析 v0.2（round-009 候选 2 · Eurostat ESAW 伤害类型 hsw_mi07）")
    L.append("")
    L.append("离线只读 injury_panel.csv，随机种子 20261224，国家整群 bootstrap B=2000。回应 对抗自审_v01.md 的 P0.1 与 P0.2，供 v0.2 修订包引用。")
    L.append("")
    L.append("## A 13 类合计主分母口径（P0.1）")
    L.append("")
    L.append("### A1 2024 主样本构成中位与 95% CI（13 类合计分母对 TOTAL 分母）")
    L.append("")
    L.append("| 类别 | 严重度 | 13 类合计中位 (95% CI) | TOTAL 中位 (95% CI) |")
    L.append("|---|---|---|---|")
    for c in KEY:
        for sev in ("D_GE4", "FAT"):
            s = res["A_comp_2024"]["SUM13"][sev][c]
            t = res["A_comp_2024"]["TOTAL"][sev][c]
            L.append("| %s | %s | %s (%s–%s) | %s (%s–%s) |" % (
                c, sev, pct(s["median"]), pct(s["ci95"][0]), pct(s["ci95"][1]),
                pct(t["median"]), pct(t["ci95"][0]), pct(t["ci95"][1])))
    L.append("")
    L.append("13 类合计分母样本量：D_GE4 %d 国，FAT %d 国。" % (
        res["A_comp_2024"]["SUM13"]["D_GE4"]["n_country_years"], res["A_comp_2024"]["SUM13"]["FAT"]["n_country_years"]))
    L.append("")
    L.append("### A2 2024 同国配对差 FAT 减 D_GE4（13 类合计分母）")
    L.append("")
    L.append("配对 %d 对。" % res["A_diff_2024_SUM13"]["n_pairs"])
    L.append("")
    L.append("| 类别 | 中位差 | n 升 / n 降 | 95% CI | BH q |")
    L.append("|---|---|---|---|---|")
    for c in ("INJ120", "INJ050", "INJ010", "INJ080"):
        d = res["A_diff_2024_SUM13"][c]
        ci = d["ci95"]
        ci_txt = ("%s 至 %s" % (pp(ci[0]), pp(ci[1]))) if ci else "无"
        L.append("| %s | %s | %d / %d | %s | %s |" % (c, pp(d["median"]), d["n_up"], d["n_down"], ci_txt, d["q_wilcoxon_bh"]))
    L.append("")
    L.append("### A3 完整度与残差（2024 主样本中位）")
    L.append("")
    q = res["A_quality_2024"]
    L.append("- D_GE4（%d 国）：UNK 份额 %s，残差份额 %s，覆盖比 %s，13 类合计与 TOTAL 之比 %s。" % (
        q["D_GE4"]["n"], pct(q["D_GE4"]["unk_share_median"]), pct(q["D_GE4"]["resid_share_median"]),
        pct(q["D_GE4"]["cov_median"]), q["D_GE4"]["sum13_over_total_median"]))
    L.append("- FAT（%d 国）：UNK 份额 %s，残差份额 %s，覆盖比 %s，13 类合计与 TOTAL 之比 %s。" % (
        q["FAT"]["n"], pct(q["FAT"]["unk_share_median"]), pct(q["FAT"]["resid_share_median"]),
        pct(q["FAT"]["cov_median"]), q["FAT"]["sum13_over_total_median"]))
    L.append("")
    L.append("## B 小死亡计数处理（P0.2）")
    L.append("")
    b1 = res["B1_fat_ge20_2024"]
    L.append("### B1 FAT 死亡计数不少于 20 起的 2024 限制样本（%d 国，配对 %d 对）" % (b1["n_fat20"], b1["diff_TOTAL"]["n_pairs"]))
    L.append("")
    L.append("| 类别 | TOTAL 中位 | SUM13 中位 | 配对差 FAT 减 D_GE4 中位 | n 升 / n 降 | 95% CI | BH q |")
    L.append("|---|---|---|---|---|---|---|")
    for c in KEY:
        a = b1["comp_TOTAL"][c]
        b = b1["comp_SUM13"][c]
        d = b1["diff_TOTAL"][c]
        ci = d["ci95"]
        ci_txt = ("%s 至 %s" % (pp(ci[0]), pp(ci[1]))) if ci else "无"
        L.append("| %s | %s | %s | %s | %d / %d | %s | %s |" % (
            c, pct(a["median"]), pct(b["median"]), pp(d["median"]), d["n_up"], d["n_down"], ci_txt,
            d["q_wilcoxon_bh"]))
    L.append("")
    L.append("### B2 国家层面 Wilson 二项 95% CI（2024 FAT，按份额降序）")
    L.append("")
    for c in ("INJ120", "INJ050"):
        L.append("#### %s" % c)
        L.append("")
        L.append("| 国家 | x / n | 份额 | Wilson 95% CI | 小计数标记 |")
        L.append("|---|---|---|---|---|")
        for it in res["B2_wilson_2024_FAT"][c][:12]:
            L.append("| %s | %d / %d | %s | %s 至 %s | %s |" % (
                it["geo"], it["x"], it["n"], pct(it["p"]), pct(it["wilson_lo"]), pct(it["wilson_hi"]),
                "是" if it["small_cell"] else "否"))
        L.append("")
    s = res["B2_summary"]
    L.append("汇总：INJ120 份额不低于 50%% 的国家 %d 个，其中 Wilson CI 下限低于 50%% 的有 %d 个。INJ120 小计数国家 %d 个，INJ050 小计数国家 %d 个。" % (
        s["INJ120_ge50_n"], s["INJ120_ge50_ci_lo_below50_n"], s["INJ120_small_cell_n"], s["INJ050_small_cell_n"]))
    L.append("")
    L.append("### B3 计数加权敏感性")
    L.append("")
    L.append("| 口径 | 类别 | 合并计数比 | 死亡数加权均值份额 | 等权中位份额 | 加权配对差均值 (95% CI) | 等权中位差 |")
    L.append("|---|---|---|---|---|---|---|")
    for k in ("fat29_TOTAL", "fat20_TOTAL", "fat29_SUM13", "fat20_SUM13"):
        for c in ("INJ120", "INJ050", "INJ010"):
            d = res["B3_count_weighted"][k][c]
            ci = d["weighted_diff_ci95"]
            ci_txt = ("%s 至 %s" % (pp(ci[0]), pp(ci[1]))) if ci else "无"
            L.append("| %s | %s | %s | %s | %s | %s (%s) | %s |" % (
                k, c, pct(d["pooled_count_ratio"]), pct(d["weighted_mean_share"]),
                pct(d["unweighted_median_share"]), pp(d["weighted_mean_diff"]), ci_txt,
                pp(d["unweighted_median_diff"])))
    L.append("")
    L.append("## 断言")
    L.append("")
    L.append("共 %d 项断言，失败 %d 项。" % (res["assertions"]["total"], res["assertions"]["failed"]))
    L.append("")
    L.append("## 对 v0.2 的用法")
    L.append("")
    L.append("1. P0.1：以 A1 与 A2 的 13 类合计分母数字替换 v0.1 中 TOTAL 主分母的对应表述，UNK 与残差按 A3 单列，TOTAL 分母结果保留为敏感性。")
    L.append("2. P0.2：方法与结果并列报告 B1 限制样本（FAT 不少于 20 起）的构成与配对差，B2 给国家极值的 Wilson CI 并标明小计数标记，B3 给计数加权敏感性。")
    L.append("3. 2024 年 29 个 FAT 国家中 7 国少于 20 起、11 国少于 30 起，B2 与 B1 共同说明等权中位的极值不稳定。")
    L.append("")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
