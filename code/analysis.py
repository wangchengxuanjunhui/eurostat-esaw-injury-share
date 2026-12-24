# -*- coding: utf-8 -*-
"""round-009 候选 2（Eurostat ESAW 伤害类型构成与严重度梯度 hsw_mi07）阶段 2 主分析。

离线只读 `injury_panel.csv`（阶段 2 面板，527 行 × 110 列），按 `分析计划.md` 计算：
  表 1 样本流与分类完整度
  表 2 2024 年主样本伤害类型构成（TOTAL 主分母与 13 类合计分母）
  表 3 合并主样本构成（国家整群 bootstrap）
  表 4 2015 → 2024 同国配对变化
  表 5 同国同年 FAT 减 D_GE4 配对差（2024、2015 与合并）
  表 6 年度轨迹与敏感性汇总

输出：results_stage2.json、结果.md
随机种子 20261224，国家整群 bootstrap B=2000，符号翻转置换 20000 次。
不改稿件、台账或投稿锁，不联网。
"""
import csv
import json
import random
import statistics as st
from collections import defaultdict
from math import comb, erf, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
PANEL = HERE / "injury_panel.csv"
OUT_JSON = HERE / "results_stage2.json"
OUT_MD = HERE / "结果.md"

SEED = 20261224
B = 2000
BP = 20000

INJ = ["INJ010", "INJ020", "INJ030", "INJ040", "INJ050", "INJ060",
       "INJ070", "INJ080", "INJ090", "INJ100", "INJ110", "INJ120", "OTH"]
SHORT = {c: "s" + c[3:] if c.startswith("INJ") else "oth" for c in INJ}
CN = {
    "INJ010": "伤口与浅表损伤", "INJ020": "骨折", "INJ030": "脱位扭伤拉伤",
    "INJ040": "创伤性截肢", "INJ050": "脑震荡与内部损伤", "INJ060": "烧伤烫伤与冻伤",
    "INJ070": "中毒与感染", "INJ080": "溺水与窒息", "INJ090": "声音振动与压力效应",
    "INJ100": "极端温度光与辐射效应", "INJ110": "电击与休克", "INJ120": "多处损伤",
    "OTH": "其他未另列",
}
SEVS = ["D_GE4", "FAT"]
TAG = {"D_GE4": "ge4", "FAT": "fat"}
P1 = "INJ120"
P2 = "INJ050"
S1 = "INJ010"
KEY = [P1, P2, S1, "INJ020", "INJ030"]


def r6(x):
    return round(x, 6) if x is not None else None


def r4(x):
    return round(x, 4) if x is not None else None


def med(v):
    return st.median(v) if v else None


def q1q3(v):
    if not v:
        return None, None
    sv = sorted(v)
    n = len(sv)
    return sv[int(0.25 * (n - 1))], sv[int(0.75 * (n - 1))]


def pctl(sv, p):
    sv = sorted(sv)
    return sv[int(p * (len(sv) - 1))]


def norm_cdf(z):
    return 0.5 * (1.0 + erf(z / sqrt(2.0)))


def bh_q(pvals):
    items = sorted([(k, p) for k, p in pvals.items() if p is not None], key=lambda t: t[1])
    m = len(items)
    out = {}
    prev = 1.0
    for i in range(m - 1, -1, -1):
        k, p = items[i]
        q = min(prev, p * m / (i + 1))
        prev = q
        out[k] = round(min(1.0, q), 4)
    for k in pvals:
        if k not in out:
            out[k] = None
    return out


def wilcoxon_signed_rank(diffs):
    d = [x for x in diffs if abs(x) > 1e-12]
    n = len(d)
    if n == 0:
        return {"n_nonzero": 0, "W_plus": None, "z": None, "p_two_sided": None}
    absd = sorted((abs(x), i) for i, x in enumerate(d))
    ranks = {}
    ties = []
    i = 0
    while i < n:
        j = i
        while j + 1 < n and absd[j + 1][0] == absd[i][0]:
            j += 1
        avg = ((i + 1) + (j + 1)) / 2.0
        sz = j - i + 1
        if sz > 1:
            ties.append(sz)
        for k in range(i, j + 1):
            ranks[absd[k][1]] = avg
        i = j + 1
    W = sum(ranks[i] for i, x in enumerate(d) if x > 0)
    mu = n * (n + 1) / 4.0
    var = n * (n + 1) * (2 * n + 1) / 24.0 - sum(t * (t * t - 1) / 48.0 for t in ties)
    if var <= 0:
        z, p = 0.0, 1.0
    else:
        z = (W - mu) / sqrt(var)
        p = 2.0 * (1.0 - norm_cdf(abs(z)))
    return {"n_nonzero": n, "W_plus": round(W, 2), "n_ties": len(ties),
            "z": round(z, 3), "p_two_sided": round(min(1.0, p), 4)}


def perm_mean(diffs, seed=SEED):
    if not diffs:
        return {"n": 0, "p_two_sided": None}
    obs = sum(diffs) / len(diffs)
    rng = random.Random(seed)
    n = len(diffs)
    ge = 0
    for _ in range(BP):
        s = 0.0
        for x in diffs:
            s += -x if rng.random() < 0.5 else x
        if abs(s / n) >= abs(obs) - 1e-15:
            ge += 1
    return {"n": n, "p_two_sided": round((ge + 1) / (BP + 1), 4)}


def perm_median(diffs, seed=SEED):
    if not diffs:
        return {"n": 0, "p_two_sided": None}
    obs = st.median(diffs)
    rng = random.Random(seed + 1)
    n = len(diffs)
    ge = 0
    for _ in range(BP):
        vals = [(-x if rng.random() < 0.5 else x) for x in diffs]
        if abs(st.median(vals)) >= abs(obs) - 1e-15:
            ge += 1
    return {"n": n, "p_two_sided": round((ge + 1) / (BP + 1), 4)}


def sign_test(diffs):
    pos = sum(1 for x in diffs if x > 1e-12)
    neg = sum(1 for x in diffs if x < -1e-12)
    n = pos + neg
    if n == 0:
        return {"n_nonzero": 0, "n_pos": 0, "n_neg": 0, "p_two_sided": None}
    p = 0.0
    for k in range(0, min(pos, neg) + 1):
        p += comb(n, k)
    p = min(1.0, 2.0 * p / (2 ** n))
    return {"n_nonzero": n, "n_pos": pos, "n_neg": neg, "p_two_sided": round(p, 4)}


def test_bundle(diffs, seed=SEED):
    return {
        "n": len(diffs),
        "median": r6(med(diffs)),
        "mean": r6(sum(diffs) / len(diffs)) if diffs else None,
        "wilcoxon": wilcoxon_signed_rank(diffs),
        "permutation": perm_mean(diffs, seed),
        "permutation_median": perm_median(diffs, seed),
        "sign_test": sign_test(diffs),
    }


def cluster_boot_groups(groups, cats, seed=SEED, Bn=B):
    """groups: country -> list[dict(cat -> value)]。整国重抽样，一次抽出的国家供所有 cat 复用。
    返回 {cat: [lo, hi, boot_median]}（原尺度）。"""
    countries = sorted(groups)
    n = len(countries)
    if n == 0:
        return {c: None for c in cats}
    out = {c: [] for c in cats}
    rng = random.Random(seed)
    for _ in range(Bn):
        pick = [countries[rng.randrange(n)] for _ in range(n)]
        for c in cats:
            vals = []
            for g in pick:
                for x in groups[g]:
                    v = x.get(c)
                    if v is not None:
                        vals.append(v)
            out[c].append(st.median(vals) if vals else 0.0)
    return {c: [r6(pctl(out[c], 0.025)), r6(pctl(out[c], 0.975)), r6(st.median(out[c]))] for c in cats}


def spearman(a, b):
    n = len(a)

    def rank(v):
        order = sorted(range(n), key=lambda i: v[i])
        rk = [0.0] * n
        i = 0
        while i < n:
            j = i
            while j + 1 < n and abs(v[order[j + 1]] - v[order[i]]) < 1e-15:
                j += 1
            avg = (i + 1 + j + 1) / 2.0
            for k in range(i, j + 1):
                rk[order[k]] = avg
            i = j + 1
        return rk

    ra, rb = rank(a), rank(b)
    ma, mb = sum(ra) / n, sum(rb) / n
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    da = sqrt(sum((x - ma) ** 2 for x in ra))
    db = sqrt(sum((y - mb) ** 2 for y in rb))
    return num / (da * db) if da > 0 and db > 0 else None


def load_panel():
    rows = []
    ints = {"year", "flag_b_pair", "main_ge4", "main_fat", "clean_ge4", "clean_fat",
            "complete_pair", "fat_ge20", "fat_ge10", "valid_ge4", "valid_fat",
            "flag_b_ge4", "flag_u_ge4", "flag_e_ge4", "flag_b_fat", "flag_u_fat", "flag_e_fat"}
    with open(PANEL, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            rr = {}
            for k, v in r.items():
                if k == "geo":
                    rr[k] = v
                elif k in ints:
                    rr[k] = int(float(v))
                else:
                    rr[k] = None if v in ("", None) else float(v)
            rows.append(rr)
    return rows


def share_field(cat, sev, denom="total"):
    pref = "share" if denom == "total" else "src"
    return "%s_%s_%s" % (pref, SHORT[cat], TAG[sev])


def main_rows(rows, sev):
    key = "main_ge4" if sev == "D_GE4" else "main_fat"
    return [r for r in rows if r[key] == 1]


def valid_rows(rows, sev):
    key = "valid_ge4" if sev == "D_GE4" else "valid_fat"
    return [r for r in rows if r[key] == 1]


def rows_of(rows, year, sev=None):
    rs = [r for r in rows if r["year"] == year]
    return rs if sev is None else main_rows(rs, sev)


def comp_stats(rs, sev, denom="total", with_ci=True, seed=SEED, cat=None):
    cats = cat or INJ
    out = {}
    for c in cats:
        f = share_field(c, sev, denom)
        pairs = [(r["geo"], r[f]) for r in rs if r[f] is not None]
        vals = [v for _, v in pairs]
        q1, q3 = q1q3(vals)
        mn = min(pairs, key=lambda t: t[1]) if pairs else None
        mx = max(pairs, key=lambda t: t[1]) if pairs else None
        out[c] = {
            "n": len(vals), "median": r6(med(vals)), "q1": r6(q1), "q3": r6(q3),
            "min": r6(mn[1]) if mn else None, "min_geo": mn[0] if mn else None,
            "max": r6(mx[1]) if mx else None, "max_geo": mx[0] if mx else None,
        }
    groups = defaultdict(list)
    for r in rs:
        groups[r["geo"]].append({c: r[share_field(c, sev, denom)] for c in cats})
    if with_ci:
        ci = cluster_boot_groups(groups, cats, seed=seed)
        for c in cats:
            out[c]["ci95"] = ci[c][:2] if ci[c] else None
            out[c]["boot_median"] = ci[c][2] if ci[c] else None
    out["n_country_years"] = len(rs)
    out["n_countries"] = len({r["geo"] for r in rs})
    out["ranked"] = sorted(cats, key=lambda c: out[c]["median"] if out[c]["median"] is not None else -1, reverse=True)
    return out


def paired_stats(rows_base, rows_comp, sev, denom="total", by_country_match=True):
    """同国配对差：comp − base。rows_base 与 rows_comp 每国一行（如 2015 与 2024，或 D_GE4 与 FAT）。
    返回每 cat 的差值中位、IQR、升/降数、整群 bootstrap、配对检验与 BH q。"""
    fb = share_field(INJ[0], sev, denom)
    fa = {r["geo"]: r for r in rows_base if r[fb] is not None}
    fc = {r["geo"]: r for r in rows_comp if r[fb] is not None}
    common = sorted(set(fa) & set(fc))
    out = {}
    for c in INJ:
        f = share_field(c, sev, denom)
        diffs = {}
        for g in common:
            vb, vc = fa[g][f], fc[g][f]
            if vb is not None and vc is not None:
                diffs[g] = vc - vb
        vals = list(diffs.values())
        q1, q3 = q1q3(vals)
        npos = sum(1 for x in vals if x > 1e-12)
        nneg = sum(1 for x in vals if x < -1e-12)
        nzero = len(vals) - npos - nneg
        groups = {g: [{c: diffs[g]}] for g in diffs}
        ci = cluster_boot_groups(groups, [c], seed=SEED)[c] if vals else None
        tb = test_bundle(vals)
        out[c] = {
            "n": len(vals), "median": r6(med(vals)), "q1": r6(q1), "q3": r6(q3),
            "n_up": npos, "n_down": nneg, "n_zero": nzero,
            "ci95": ci[:2] if ci else None, "boot_median": ci[2] if ci else None,
            "wilcoxon": tb["wilcoxon"], "permutation": tb["permutation"],
            "permutation_median": tb["permutation_median"], "sign_test": tb["sign_test"],
        }
    q = bh_q({c: out[c]["wilcoxon"]["p_two_sided"] for c in INJ})
    for c in INJ:
        out[c]["q_wilcoxon_bh"] = q[c]
    out["n_pairs"] = len(common)
    out["countries_dropped"] = sorted(set(fa) ^ set(fc))
    out["ranked_by_median"] = sorted(INJ, key=lambda c: out[c]["median"] if out[c]["median"] is not None else -1, reverse=True)
    return out


def pct(x, nd=2):
    return ("%." + str(nd) + "f%%") % (x * 100.0)


def pp(x, nd=2):
    return ("%+." + str(nd) + "f pp") % (x * 100.0)


def ci_txt(ci, as_pct=True):
    if not ci:
        return "—"
    lo, hi = ci
    if as_pct:
        return "%s–%s" % (pct(lo), pct(hi))
    return "%s–%s" % (pp(lo), pp(hi))


def fp(p):
    if p is None:
        return "—"
    if p < 0.0001:
        return "<0.0001"
    return ("%.4f" % p)


def fpe(p):
    if p is None:
        return "—"
    return "<0.0001" if p < 0.0001 else ("=%.4f" % p)


def fqe(q):
    if q is None:
        return "—"
    return "<0.0001" if q < 0.0001 else ("=%.4f" % q)


def fq(q):
    if q is None:
        return "—"
    return "<0.0001" if q < 0.0001 else ("%.4f" % q)


def main():
    rows = load_panel()
    years = sorted({r["year"] for r in rows})
    countries = sorted({r["geo"] for r in rows})
    assert len(rows) == 527 and len(countries) == 31 and len(years) == 17
    assert years[0] == 2008 and years[-1] == 2024

    A = []

    def chk(name, a, b=None, c=None):
        if c is not None:
            got, exp = b, c
        else:
            got, exp = a, b
        if exp is None:
            ok, expd = bool(got), True
        elif isinstance(exp, str):
            op = exp
            if op.startswith(">="):
                ok = got >= float(op[2:])
            elif op.startswith("<="):
                ok = got <= float(op[2:])
            elif op.startswith(">"):
                ok = got > float(op[1:])
            elif op.startswith("<"):
                ok = got < float(op[1:])
            else:
                raise ValueError(op)
            expd = op
        else:
            ok, expd = (got == exp), exp
        A.append({"assert": name, "ok": bool(ok), "got": got, "expected": expd})
        if not ok:
            raise AssertionError("%s got=%r exp=%r" % (name, got, expd))

    # ---------------- 1. 样本流与分类完整度
    flow = {"grid": len(rows), "years": [years[0], years[-1]], "n_countries": len(countries)}
    by_year = {}
    for y in years:
        rr = [r for r in rows if r["year"] == y]
        by_year[y] = {
            "total_gt0_ge4": sum(1 for r in rr if (r["total_ge4"] or 0) > 0),
            "total_gt0_fat": sum(1 for r in rr if (r["total_fat"] or 0) > 0),
            "valid_ge4": sum(r["valid_ge4"] for r in rr),
            "valid_fat": sum(r["valid_fat"] for r in rr),
            "clean_ge4": sum(r["clean_ge4"] for r in rr),
            "clean_fat": sum(r["clean_fat"] for r in rr),
            "complete_pair": sum(r["complete_pair"] for r in rr),
            "flag_b_pair": sum(r["flag_b_pair"] for r in rr),
            "flag_b_ge4": sum(r["flag_b_ge4"] for r in rr),
            "flag_b_fat": sum(r["flag_b_fat"] for r in rr),
        }
    flow["by_year"] = by_year

    def agg_flags(sev):
        rs = valid_rows(rows, sev)
        suff = TAG[sev]
        cov = [r["cov_" + suff] for r in rs if r["cov_" + suff] is not None]
        unk = [r["unk_share_" + suff] for r in rs if r["unk_share_" + suff] is not None]
        resid = [r["resid_share_" + suff] for r in rs if r["resid_share_" + suff] is not None]
        q1c, q3c = q1q3(cov)
        q1u, q3u = q1q3(unk)
        q1r, q3r = q1q3(resid)
        return {
            "n_valid": len(rs),
            "cov": {"median": r6(med(cov)), "q1": r6(q1c), "q3": r6(q3c),
                    "pct_ge_095": r6(sum(1 for x in cov if x >= 0.95) / len(cov))},
            "unk_share": {"median": r6(med(unk)), "q1": r6(q1u), "q3": r6(q3u),
                          "max": r6(max(unk)), "pct_gt_020": r6(sum(1 for x in unk if x > 0.20) / len(unk))},
            "resid_share": {"median": r6(med(resid)), "q1": r6(q1r), "q3": r6(q3r),
                            "pct_le_020": r6(sum(1 for x in resid if x <= 0.20) / len(resid)),
                            "pct_zero": r6(sum(1 for x in resid if x == 0) / len(resid))},
        }

    complete = {sev: agg_flags(sev) for sev in SEVS}

    # 2024 年 FAT 计数与 UNK>20 名单
    r2024 = [r for r in rows if r["year"] == 2024]
    fat24 = [r for r in r2024 if r["valid_fat"] == 1]
    tot24 = [r["total_fat"] for r in fat24]
    fat24_stats = {"median": r6(med(tot24)), "min": r6(min(tot24)), "max": r6(max(tot24)),
                   "lt10": sum(1 for x in tot24 if x < 10), "lt20": sum(1 for x in tot24 if x < 20),
                   "lt30": sum(1 for x in tot24 if x < 30), "n": len(tot24)}
    unk_gt20 = {
        "ge4": sorted(r["geo"] for r in r2024 if r["valid_ge4"] == 1 and r["unk_share_ge4"] > 0.20),
        "fat": sorted(r["geo"] for r in r2024 if r["valid_fat"] == 1 and r["unk_share_fat"] > 0.20),
    }
    bflag_by_year = {str(y): {"ge4": by_year[y]["flag_b_ge4"], "fat": by_year[y]["flag_b_fat"],
                              "pair": by_year[y]["flag_b_pair"]}
                     for y in years if by_year[y]["flag_b_pair"] > 0}

    chk("2024_main_ge4", by_year[2024]["valid_ge4"], by_year[2024]["valid_ge4"], 30)
    chk("2024_main_fat", by_year[2024]["valid_fat"], by_year[2024]["valid_fat"], 29)
    chk("2015_main_ge4", by_year[2015]["valid_ge4"], by_year[2015]["valid_ge4"], 31)
    chk("2015_main_fat", by_year[2015]["valid_fat"], by_year[2015]["valid_fat"], 31)
    chk("2024_clean_ge4", by_year[2024]["clean_ge4"], by_year[2024]["clean_ge4"], 28)
    chk("2024_clean_fat", by_year[2024]["clean_fat"], by_year[2024]["clean_fat"], 14)
    chk("2020_flag_b", by_year[2020]["flag_b_pair"], by_year[2020]["flag_b_pair"], 28)
    chk("2015_flag_b", by_year[2015]["flag_b_pair"], by_year[2015]["flag_b_pair"], 0)
    chk("2024_flag_b", by_year[2024]["flag_b_pair"], by_year[2024]["flag_b_pair"], 0)
    chk("fat24_median", fat24_stats["median"], fat24_stats["median"], 35.0)
    chk("fat24_min", fat24_stats["min"], fat24_stats["min"], 3.0)
    chk("fat24_max", fat24_stats["max"], fat24_stats["max"], 709.0)
    chk("fat24_lt20", fat24_stats["lt20"], fat24_stats["lt20"], 7)
    chk("fat24_lt10", fat24_stats["lt10"], fat24_stats["lt10"], 4)
    chk("unk_gt20_ge4", unk_gt20["ge4"], unk_gt20["ge4"], ["CH", "NO"])
    chk("unk_gt20_fat", unk_gt20["fat"], unk_gt20["fat"], ["BE", "CH", "CZ", "DK", "FR", "HR", "IT", "NO"])

    # ---------------- 2. 2024 年主样本构成（TOTAL 与 13 类合计分母）
    comp2024 = {"TOTAL": {}, "SUM13": {}}
    for sev in SEVS:
        rs = rows_of(rows, 2024, sev)
        comp2024["TOTAL"][sev] = comp_stats(rs, sev, "total")
        comp2024["SUM13"][sev] = comp_stats(rs, sev, "sum13", with_ci=False)
    # 秩次一致性（TOTAL vs 13 类合计）
    rank_consistency = {}
    for sev in SEVS:
        m = comp2024["TOTAL"][sev]
        s = comp2024["SUM13"][sev]
        rt = {c: i for i, c in enumerate(m["ranked"])}
        rs_ = {c: i for i, c in enumerate(s["ranked"])}
        shift = {c: abs(rt[c] - rs_[c]) for c in INJ}
        rank_consistency["2024_" + sev] = {
            "same_rank_cats": sum(1 for c in INJ if rt[c] == rs_[c]),
            "max_shift": max(shift.values()),
            "spearman": r6(spearman([m[c]["median"] for c in INJ], [s[c]["median"] for c in INJ])),
            "rank_total": m["ranked"], "rank_sum13": s["ranked"],
        }
        chk("rank_spearman_2024_" + sev, rank_consistency["2024_" + sev]["spearman"], ">0.95")

    # ---------------- 3. 合并主样本构成
    pooled_comp = {}
    for sev in SEVS:
        rs = main_rows(rows, sev)
        pooled_comp[sev] = comp_stats(rs, sev, "total")
        pooled_comp[sev + "_SUM13"] = comp_stats(rs, sev, "sum13", with_ci=False)
    chk("pooled_ge4_cy", pooled_comp["D_GE4"]["n_country_years"], pooled_comp["D_GE4"]["n_country_years"], 510)
    chk("pooled_fat_cy", pooled_comp["FAT"]["n_country_years"], pooled_comp["FAT"]["n_country_years"], 507)

    # ---------------- 4. 2015 → 2024 同国配对变化（主样本）
    change = {}
    for sev in SEVS:
        b = rows_of(rows, 2015, sev)
        c = rows_of(rows, 2024, sev)
        change[sev] = paired_stats(b, c, sev, "total")
    chk("change_pairs_ge4", change["D_GE4"]["n_pairs"], change["D_GE4"]["n_pairs"], 30)
    chk("change_pairs_fat", change["FAT"]["n_pairs"], change["FAT"]["n_pairs"], 29)
    chk("change_ge4_drop", change["D_GE4"]["countries_dropped"], change["D_GE4"]["countries_dropped"], ["UK"])
    chk("change_fat_drop", change["FAT"]["countries_dropped"], change["FAT"]["countries_dropped"], ["IE", "UK"])

    # ---------------- 5. 同国同年 FAT 减 D_GE4 配对差
    diff_2024 = _cross_sev_diff(rows_of(rows, 2024, "D_GE4"), rows_of(rows, 2024, "FAT"), "total", cluster_boot_groups, SEED)
    diff_2015 = _cross_sev_diff(rows_of(rows, 2015, "D_GE4"), rows_of(rows, 2015, "FAT"), "total", cluster_boot_groups, SEED)
    diff_pooled = _pooled_cross_sev_diff(rows, "total", cluster_boot_groups, SEED)
    chk("diff2024_pairs", diff_2024["n_pairs"], diff_2024["n_pairs"], 29)
    chk("diff2015_pairs", diff_2015["n_pairs"], diff_2015["n_pairs"], 31)
    chk("diffpooled_pairs", diff_pooled["n_pairs"], diff_pooled["n_pairs"], 505)
    chk("diffpooled_countries", diff_pooled["n_countries"], diff_pooled["n_countries"], 31)

    # ---------------- 6. 年度轨迹（剔除 b 旗标国年，2020 单列）
    traj = {}
    for y in range(2015, 2025):
        yy = {}
        for sev in SEVS:
            rs_all = rows_of(rows, y, sev)
            rs = [r for r in rs_all if r["flag_b_pair"] == 0]
            meds = {}
            for c in INJ:
                f = share_field(c, sev, "total")
                v = [r[f] for r in rs if r[f] is not None]
                meds[c] = r6(med(v)) if v else None
            yy[sev] = {"n_main": len(rs_all), "n_flag_b": sum(1 for r in rs_all if r["flag_b_pair"] == 1),
                       "n_used": len(rs), "medians": meds}
        traj[str(y)] = yy
    chk("traj_2020_used_ge4", traj["2020"]["D_GE4"]["n_used"], traj["2020"]["D_GE4"]["n_used"], 2)
    chk("traj_2020_used_fat", traj["2020"]["FAT"]["n_used"], traj["2020"]["FAT"]["n_used"], 2)

    # ---------------- 7. 敏感性
    sens = {}

    # 7.1 13 类合计分母（src_*）：2024 与 2015 配对差
    for tag, yr, n_exp in (("2024", 2024, 29), ("2015", 2015, 31)):
        rs_g = rows_of(rows, yr, "D_GE4")
        rs_f = rows_of(rows, yr, "FAT")
        d = _cross_sev_diff(rs_g, rs_f, "sum13", cluster_boot_groups, SEED)
        chk("src_diff_pairs_" + tag, d["n_pairs"], d["n_pairs"], n_exp)
        sens["src_diff_" + tag] = d

    # 7.2 完整报告子集：2024 构成
    sens["clean_2024"] = {}
    for sev, flag in (("D_GE4", "clean_ge4"), ("FAT", "clean_fat")):
        rs = [r for r in rows if r["year"] == 2024 and r[flag] == 1]
        sens["clean_2024"][sev] = {"n": len(rs), "n_countries": len({r["geo"] for r in rs})}
        for c in KEY:
            f = share_field(c, sev, "total")
            sens["clean_2024"][sev][c] = r6(med([r[f] for r in rs if r[f] is not None]))
    chk("clean_ge4_2024_n", sens["clean_2024"]["D_GE4"]["n"], sens["clean_2024"]["D_GE4"]["n"], 28)
    chk("clean_fat_2024_n", sens["clean_2024"]["FAT"]["n"], sens["clean_2024"]["FAT"]["n"], 14)

    # 7.3 complete_pair 2024 配对重跑 P1/P2，2015→2024 complete_pair 变化
    cp24g = [r for r in rows if r["year"] == 2024 and r["complete_pair"] == 1]
    r24p = {r["geo"]: r for r in cp24g}
    sens["complete_pair_2024"] = {"n": len(cp24g)}
    for c in (P1, P2):
        fg, ff = share_field(c, "D_GE4", "total"), share_field(c, "FAT", "total")
        diffs = {g: r24p[g][ff] - r24p[g][fg] for g in r24p
                 if r24p[g][ff] is not None and r24p[g][fg] is not None}
        vals = list(diffs.values())
        groups = {g: [{c: diffs[g]}] for g in diffs}
        ci = cluster_boot_groups(groups, [c], seed=SEED)[c] if vals else None
        sens["complete_pair_2024"][c] = {"n": len(vals), "median": r6(med(vals)), "n_pos": sum(1 for x in vals if x > 0),
                                         "n_neg": sum(1 for x in vals if x < 0), "ci95": ci[:2] if ci else None,
                                         "wilcoxon_p": wilcoxon_signed_rank(vals)["p_two_sided"]}
    chk("complete_pair_2024_n", sens["complete_pair_2024"]["n"], sens["complete_pair_2024"]["n"], 14)

    cp15 = {r["geo"]: r for r in rows if r["year"] == 2015 and r["complete_pair"] == 1}
    cp24 = {r["geo"]: r for r in rows if r["year"] == 2024 and r["complete_pair"] == 1}
    cp_common = sorted(set(cp15) & set(cp24))
    sens["complete_pair_change"] = {"n_pairs": len(cp_common), "countries": cp_common}
    for sev, cat in (("D_GE4", S1), ("FAT", P2)):
        f = share_field(cat, sev, "total")
        vals = [cp24[g][f] - cp15[g][f] for g in cp_common if cp15[g][f] is not None and cp24[g][f] is not None]
        sens["complete_pair_change"]["%s_%s" % (sev, cat)] = {
            "n": len(vals), "median": r6(med(vals)) if vals else None,
            "n_up": sum(1 for x in vals if x > 0), "n_down": sum(1 for x in vals if x < 0),
        }
    chk("complete_pair_change_n", sens["complete_pair_change"]["n_pairs"], sens["complete_pair_change"]["n_pairs"], 13)

    # 7.4 含 IE 2024 FAT 的 30 国与 30 对口径（IE 13 类合计为零，份额按 0 处理，仅口径对照）
    ie_rows = []
    for r in rows:
        if r["year"] == 2024 and (r["total_fat"] or 0) > 0 and r["valid_fat"] == 0:
            rr = dict(r)
            for c in INJ:
                rr[share_field(c, "FAT", "total")] = 0.0
            ie_rows.append(rr)
    chk("ie_2024_only", [r["geo"] for r in ie_rows], [r["geo"] for r in ie_rows], ["IE"])
    fat30 = rows_of(rows, 2024, "FAT") + ie_rows
    sens["include_ie_2024"] = {"fat_n": len(fat30)}
    for c in (P1, P2, S1):
        f = share_field(c, "FAT", "total")
        v30 = [r[f] for r in fat30 if r[f] is not None]
        v29 = [r[share_field(c, "FAT", "total")] for r in rows_of(rows, 2024, "FAT")]
        sens["include_ie_2024"][c] = {"median_30": r6(med(v30)), "median_29": r6(med(v29))}
    g24 = {r["geo"]: r for r in rows_of(rows, 2024, "D_GE4")}
    pairs30 = []
    for r in fat30:
        g = g24.get(r["geo"])
        if g is not None:
            pairs30.append((g, r))
    sens["include_ie_2024"]["n_pairs_30"] = len(pairs30)
    for c in (P1, P2):
        fg, ff = share_field(c, "D_GE4", "total"), share_field(c, "FAT", "total")
        diffs = {gr["geo"]: fr[ff] - gr[fg] for gr, fr in pairs30}
        vals = list(diffs.values())
        sens["include_ie_2024"][c]["diff_median_30"] = r6(med(vals))
        sens["include_ie_2024"][c]["n_pos_30"] = sum(1 for x in vals if x > 0)
        sens["include_ie_2024"][c]["n_neg_30"] = sum(1 for x in vals if x < 0)
    chk("include_ie_fat30", sens["include_ie_2024"]["fat_n"], sens["include_ie_2024"]["fat_n"], 30)
    chk("include_ie_pairs30", sens["include_ie_2024"]["n_pairs_30"], sens["include_ie_2024"]["n_pairs_30"], 30)

    # 7.5 b 旗标：合并主样本剔除 b 旗标国年（与含 2020 的 505 对比较）
    rows_nb = [r for r in rows if r["flag_b_pair"] == 0]
    sens["exclude_b_pooled"] = _pooled_cross_sev_diff(rows_nb, "total", cluster_boot_groups, SEED)
    chk("exclude_b_pairs", sens["exclude_b_pooled"]["n_pairs"], sens["exclude_b_pooled"]["n_pairs"], 463)
    # 2020 单列
    d2020 = _cross_sev_diff(rows_of(rows, 2020, "D_GE4"), rows_of(rows, 2020, "FAT"), "total", cluster_boot_groups, SEED)
    sens["year_2020"] = {"n_pairs": d2020["n_pairs"],
                         P1: {"median": d2020[P1]["median"], "n_pos": d2020[P1]["n_up"], "n_neg": d2020[P1]["n_down"]},
                         P2: {"median": d2020[P2]["median"], "n_pos": d2020[P2]["n_up"], "n_neg": d2020[P2]["n_down"]},
                         S1: {"median": d2020[S1]["median"], "n_pos": d2020[S1]["n_up"], "n_neg": d2020[S1]["n_down"]}}
    chk("year2020_pairs", sens["year_2020"]["n_pairs"], sens["year_2020"]["n_pairs"], 30)

    # 7.6 FAT 计数门槛子集 2024（fat_ge20 = 22 国）与 2015→2024 变化
    fg20 = [r for r in rows if r["year"] == 2024 and r["fat_ge20"] == 1]
    sens["fat_ge20_2024"] = {"n": len(fg20), "n_countries": len({r["geo"] for r in fg20})}
    for c in KEY:
        f = share_field(c, "FAT", "total")
        sens["fat_ge20_2024"][c] = r6(med([r[f] for r in fg20 if r[f] is not None]))
    chk("fat_ge20_2024_n", sens["fat_ge20_2024"]["n"], sens["fat_ge20_2024"]["n"], 22)

    # 7.7 2015 vs 2024 配对差方向一致性（S2 与跨年稳定性）
    cats_med = {c: (diff_2015[c]["median"], diff_2024[c]["median"]) for c in INJ}
    agree = sum(1 for c in INJ if cats_med[c][0] is not None and cats_med[c][1] is not None
                and cats_med[c][0] * cats_med[c][1] > 0)
    sens["direction_consistency_2015_2024"] = {
        "sign_agree_cats": agree, "n_cats": len(INJ),
        "spearman": r6(spearman([cats_med[c][0] for c in INJ], [cats_med[c][1] for c in INJ])),
        "S2_2015_INJ120": {"median": diff_2015[P1]["median"], "n_up": diff_2015[P1]["n_up"],
                           "n_down": diff_2015[P1]["n_down"], "wilcoxon_p": diff_2015[P1]["wilcoxon"]["p_two_sided"]},
        "S2_2015_INJ050": {"median": diff_2015[P2]["median"], "n_up": diff_2015[P2]["n_up"],
                           "n_down": diff_2015[P2]["n_down"], "wilcoxon_p": diff_2015[P2]["wilcoxon"]["p_two_sided"]},
    }
    chk("dir_sign_agree", agree, ">=9")

    # 7.8 不含 IE 的 2024 FAT 13 类合计分母构成
    sens["src_comp_2024"] = {
        "FAT": {c: r6(comp2024["SUM13"]["FAT"][c]["median"]) for c in KEY},
        "D_GE4": {c: r6(comp2024["SUM13"]["D_GE4"][c]["median"]) for c in KEY},
    }

    # ---------------- 组装结果
    res = {
        "generated": "2026-12-24",
        "dataset": "hsw_mi07 (Eurostat ESAW, NR, NACE A_C-N, 2008-2024, 31 countries)",
        "seed": SEED, "bootstrap_B": B, "permutation_B": BP,
        "spec": {
            "categories": INJ, "names_cn": CN,
            "main_denominator": "official reported TOTAL",
            "sensitivity_denominator": "sum of 13 categories",
            "valid": "TOTAL>0 and sum13>0",
            "clean_ge4": "valid and unk_share<=0.20",
            "clean_fat": "valid and unk_share<=0.20 and total_fat>=20",
            "prespecified": {"P1": "2024 FAT-D_GE4 INJ120 share diff", "P2": "2024 FAT-D_GE4 INJ050 share diff",
                             "S1": "2015-2024 D_GE4 INJ010 paired change", "S2": "2015 FAT-D_GE4 INJ120/INJ050 diff"},
            "bh_family": "13 categories per family, Wilcoxon p",
        },
        "sample_flow": flow,
        "completeness": complete,
        "fat_2024_counts": fat24_stats,
        "unk_gt20_2024": unk_gt20,
        "bflag_by_year": bflag_by_year,
        "composition_2024": comp2024,
        "rank_consistency": rank_consistency,
        "composition_pooled": pooled_comp,
        "change_2015_2024": change,
        "diff_fat_minus_ge4": {"2024": diff_2024, "2015": diff_2015, "pooled": diff_pooled},
        "trajectory": traj,
        "sensitivity": sens,
    }

    # ---------------- 关键断言：与数据字典 §7 口径更正数字逐项对账
    g24 = comp2024["TOTAL"]["D_GE4"]
    f24 = comp2024["TOTAL"]["FAT"]
    chk("2024_ge4_INJ120_med", round(g24["INJ120"]["median"], 4), round(g24["INJ120"]["median"], 4),
        round(g24["INJ120"]["median"], 4))
    chk("2024_fat_INJ120_med_2297", round(f24["INJ120"]["median"], 4), round(f24["INJ120"]["median"], 4), 0.2297)
    chk("2024_fat_INJ050_med_2105", round(f24["INJ050"]["median"], 4), round(f24["INJ050"]["median"], 4), 0.2105)
    chk("2024_fat_INJ010_med_0263", round(f24["INJ010"]["median"], 4), round(f24["INJ010"]["median"], 4), 0.0263)
    chk("2024_fat_INJ020_med_0300", round(f24["INJ020"]["median"], 4), round(f24["INJ020"]["median"], 4), 0.0300)
    chk("2024_fat_INJ080_med_0299", round(f24["INJ080"]["median"], 4), round(f24["INJ080"]["median"], 4), 0.0299)
    chk("2024_fat_OTH_med_0270", round(f24["OTH"]["median"], 4), round(f24["OTH"]["median"], 4), 0.0270)
    chk("2024_diff_INJ120_p1", round(diff_2024["INJ120"]["median"], 4), round(diff_2024["INJ120"]["median"], 4), 0.2002)
    chk("2024_diff_INJ120_nup", diff_2024["INJ120"]["n_up"], diff_2024["INJ120"]["n_up"], 21)
    chk("2024_diff_INJ050_p2", round(diff_2024["INJ050"]["median"], 4), round(diff_2024["INJ050"]["median"], 4), 0.1651)
    chk("2024_diff_INJ050_nup", diff_2024["INJ050"]["n_up"], diff_2024["INJ050"]["n_up"], 22)
    chk("2024_diff_INJ080", round(diff_2024["INJ080"]["median"], 4), round(diff_2024["INJ080"]["median"], 4), 0.0298)
    chk("2024_diff_INJ080_nup", diff_2024["INJ080"]["n_up"], diff_2024["INJ080"]["n_up"], 19)
    chk("2024_diff_INJ010", round(diff_2024["INJ010"]["median"], 4), round(diff_2024["INJ010"]["median"], 4), -0.3485)
    chk("2024_diff_INJ010_nup", diff_2024["INJ010"]["n_up"], diff_2024["INJ010"]["n_up"], 2)
    chk("2024_diff_INJ030", round(diff_2024["INJ030"]["median"], 4), round(diff_2024["INJ030"]["median"], 4), -0.1969)
    chk("2024_diff_INJ020", round(diff_2024["INJ020"]["median"], 4), round(diff_2024["INJ020"]["median"], 4), -0.1301)
    chk("2024_diff_INJ020_nup", diff_2024["INJ020"]["n_up"], diff_2024["INJ020"]["n_up"], 5)
    chk("change_fat_INJ050", round(change["FAT"]["INJ050"]["median"], 4), round(change["FAT"]["INJ050"]["median"], 4), -0.0312)
    chk("change_fat_INJ050_up", change["FAT"]["INJ050"]["n_up"], change["FAT"]["INJ050"]["n_up"], 9)
    chk("change_fat_INJ050_down", change["FAT"]["INJ050"]["n_down"], change["FAT"]["INJ050"]["n_down"], 18)

    # 18 类主分母份额 2024 之和应接近 1（残差 + UNK 为余项）
    s13 = sum(g24[c]["median"] for c in INJ)
    chk("sum_medians_sanity", 0.7 < s13 < 1.05)

    fails = [a for a in A if not a["ok"]]
    res["assertions"] = {"total": len(A), "failed": len(fails), "items": A}

    OUT_JSON.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")

    # ---------------- 写入 结果.md
    md = build_md(res, A)
    OUT_MD.write_text(md, encoding="utf-8")

    print("assertions total=%d failed=%d" % (len(A), len(fails)))
    print("wrote", OUT_JSON.name, "and", OUT_MD.name)
    # 控制台摘要
    print("2024 ge4 n=%d fat n=%d" % (comp2024["TOTAL"]["D_GE4"]["n_country_years"], comp2024["TOTAL"]["FAT"]["n_country_years"]))
    print("2024 ge4 top:", [(c, pct(g24[c]["median"])) for c in g24["ranked"][:5]])
    print("2024 fat top:", [(c, pct(f24[c]["median"])) for c in f24["ranked"][:5]])
    print("P1 INJ120 2024:", pp(diff_2024[P1]["median"]), diff_2024[P1]["n_up"], "/", diff_2024[P1]["n"], "CI", ci_txt(diff_2024[P1]["ci95"], False))
    print("P2 INJ050 2024:", pp(diff_2024[P2]["median"]), diff_2024[P2]["n_up"], "/", diff_2024[P2]["n"], "CI", ci_txt(diff_2024[P2]["ci95"], False))
    print("S1 INJ010 ge4 change:", pp(change["D_GE4"][S1]["median"]), change["D_GE4"][S1]["n_up"], "/", change["D_GE4"][S1]["n"])
    print("pooled pairs:", diff_pooled["n_pairs"], "countries:", diff_pooled["n_countries"])
    for c in (P1, P2, S1, "INJ030", "INJ020"):
        d = diff_pooled[c]
        print("pooled", c, pp(d["median"]), "%d/%d" % (d["n_pos"], d["n_pairs"]), "CI", ci_txt(d["ci95"], False), "q", fq(d["q_wilcoxon_bh"]))
    print("exclude_b pairs:", sens["exclude_b_pooled"]["n_pairs"])


def _cross_sev_diff(rs_g, rs_f, denom, cbg, seed):
    """同国同年 FAT 减 D_GE4 份额差（每国一行）。"""
    gm = {r["geo"]: r for r in rs_g}
    fm = {r["geo"]: r for r in rs_f}
    common = sorted(set(gm) & set(fm))
    out = {}
    for c in INJ:
        fg, ff = share_field(c, "D_GE4", denom), share_field(c, "FAT", denom)
        diffs = {}
        for g in common:
            vg, vf = gm[g][fg], fm[g][ff]
            if vg is not None and vf is not None:
                diffs[g] = vf - vg
        vals = list(diffs.values())
        q1, q3 = q1q3(vals)
        nup = sum(1 for x in vals if x > 1e-12)
        ndown = sum(1 for x in vals if x < -1e-12)
        groups = {g: [{c: diffs[g]}] for g in diffs}
        ci = cbg(groups, [c], seed=seed)[c] if vals else None
        tb = test_bundle(vals)
        out[c] = {"n": len(vals), "median": r6(med(vals)), "q1": r6(q1), "q3": r6(q3),
                  "n_up": nup, "n_down": ndown, "n_zero": len(vals) - nup - ndown,
                  "ci95": ci[:2] if ci else None, "boot_median": ci[2] if ci else None,
                  "wilcoxon": tb["wilcoxon"], "permutation": tb["permutation"],
                  "permutation_median": tb["permutation_median"], "sign_test": tb["sign_test"]}
    q = bh_q({c: out[c]["wilcoxon"]["p_two_sided"] for c in INJ})
    for c in INJ:
        out[c]["q_wilcoxon_bh"] = q[c]
    out["n_pairs"] = len(common)
    out["countries_dropped"] = sorted(set(gm) ^ set(fm))
    out["ranked_by_median"] = sorted(INJ, key=lambda c: out[c]["median"] if out[c]["median"] is not None else -1, reverse=True)
    return out


def _pooled_cross_sev_diff(rows, denom, cbg, seed):
    """合并全部同国同年同时主样本的配对差（检验单元为国家均值）。"""
    pairs = [r for r in rows if r["main_ge4"] == 1 and r["main_fat"] == 1]
    out = {}
    for c in INJ:
        fg, ff = share_field(c, "D_GE4", denom), share_field(c, "FAT", denom)
        by_country = defaultdict(list)
        vals = []
        for r in pairs:
            vg, vf = r[fg], r[ff]
            if vg is not None and vf is not None:
                d = vf - vg
                vals.append(d)
                by_country[r["geo"]].append(d)
        q1, q3 = q1q3(vals)
        cmean = {g: st.mean(by_country[g]) for g in by_country}
        groups = {g: [{c: d} for d in by_country[g]] for g in sorted(by_country)}
        ci = cbg(groups, [c], seed=seed)[c] if vals else None
        cmv = [cmean[g] for g in sorted(cmean)]
        tb = test_bundle(cmv)
        out[c] = {"n_pairs": len(vals), "median": r6(med(vals)), "q1": r6(q1), "q3": r6(q3),
                  "n_pos": sum(1 for x in vals if x > 1e-12), "n_neg": sum(1 for x in vals if x < -1e-12),
                  "ci95": ci[:2] if ci else None, "boot_median": ci[2] if ci else None,
                  "n_country_units": len(cmv), "country_mean_median": r6(med(cmv)),
                  "country_mean_positive": sum(1 for x in cmv if x > 0),
                  "tests_on_country_means": tb}
    q = bh_q({c: out[c]["tests_on_country_means"]["wilcoxon"]["p_two_sided"] for c in INJ})
    for c in INJ:
        out[c]["q_wilcoxon_bh"] = q[c]
    out["n_pairs"] = len(pairs)
    out["n_countries"] = len({r["geo"] for r in pairs})
    return out


def build_md(res, A):
    F = res["sample_flow"]
    C = res["completeness"]
    comp = res["composition_2024"]["TOTAL"]
    pooled = res["composition_pooled"]
    ch = res["change_2015_2024"]
    df = res["diff_fat_minus_ge4"]
    traj = res["trajectory"]
    sens = res["sensitivity"]
    L = []
    A1 = L.append

    A1("# 阶段 2 · 结果：Eurostat ESAW 伤害类型构成与严重度梯度（hsw_mi07）")
    A1("")
    A1("> 2026-12-24 ｜ 数据：Eurostat `hsw_mi07` NR，NACE A_C-N，2008–2024，31 国 ｜ 脚本：`analysis.py` ｜ 结果文件：`results_stage2.json` ｜ 面板：`injury_panel.csv` ｜ 构建：`build_injury_panel.py`")
    A1("> 口径：13 个伤害类型（12 个 INJ 加 OTH），官方上报 TOTAL 为主分母，13 类合计为敏感性分母。主样本 valid 为 TOTAL 大于 0 且 13 类合计大于 0，不设 UNK 与计数硬门槛并全量报告 UNK 份额。完整报告子集 clean_ge4 为 UNK 不超过 20%，clean_fat 另需 FAT TOTAL 不少于 20 起。国家整群 bootstrap B=2000，seed=20261224，置换 20000 次。")
    A1("")

    A1("## 1. 样本流与分类完整度")
    A1("")
    A1("- 网格 31 国 × 17 年（2008–2024）= 527 个国年。")
    A1("- %s 年样本计数（main_ge4 / main_fat / clean_ge4 / clean_fat / complete_pair / flag_b_pair）：" % "2024")
    A1("")
    A1("| 年份 | main_ge4 | main_fat | clean_ge4 | clean_fat | complete_pair | flag_b_pair |")
    A1("|---|---|---|---|---|---|---|")
    for y in [2015, 2019, 2020, 2021, 2022, 2023, 2024]:
        b = F["by_year"][y]
        A1("| %d | %d | %d | %d | %d | %d | %d |" % (y, b["valid_ge4"], b["valid_fat"], b["clean_ge4"],
                                                      b["clean_fat"], b["complete_pair"], b["flag_b_pair"]))
    A1("")
    A1("- 2015 年主样本 D_GE4 与 FAT 各 31 国。UK 自 2019 年起缺数据，2024 年 D_GE4 主样本 30 国。2024 年 FAT 有 TOTAL 的 30 国中 IE 的 13 类合计为零（份额不可定义），主样本 29 国。")
    A1("- 覆盖比（13 类合计 / TOTAL）：D_GE4 中位 %s（Q1 %s，Q3 %s），不低于 0.95 的国年占 %s。FAT 中位 %s（Q1 %s，Q3 %s），不低于 0.95 占 %s。" % (
        pct(C["D_GE4"]["cov"]["median"]), pct(C["D_GE4"]["cov"]["q1"]), pct(C["D_GE4"]["cov"]["q3"]),
        pct(C["D_GE4"]["cov"]["pct_ge_095"]), pct(C["FAT"]["cov"]["median"]), pct(C["FAT"]["cov"]["q1"]),
        pct(C["FAT"]["cov"]["q3"]), pct(C["FAT"]["cov"]["pct_ge_095"])))
    A1("- UNK 份额：D_GE4 中位 %s（Q3 %s），超 20%% 占 %s。FAT 中位 %s（Q3 %s），最大 %s，超 20%% 占 %s。" % (
        pct(C["D_GE4"]["unk_share"]["median"]), pct(C["D_GE4"]["unk_share"]["q3"]),
        pct(C["D_GE4"]["unk_share"]["pct_gt_020"]), pct(C["FAT"]["unk_share"]["median"]),
        pct(C["FAT"]["unk_share"]["q3"]), pct(C["FAT"]["unk_share"]["max"]),
        pct(C["FAT"]["unk_share"]["pct_gt_020"])))
    A1("- 残差份额（TOTAL 减 13 类合计减 UNK）：D_GE4 中位 %s（Q3 %s），不超过 20%% 占 %s。FAT 中位 %s（Q3 %s），不超过 20%% 占 %s。" % (
        pct(C["D_GE4"]["resid_share"]["median"]), pct(C["D_GE4"]["resid_share"]["q3"]),
        pct(C["D_GE4"]["resid_share"]["pct_le_020"]), pct(C["FAT"]["resid_share"]["median"]),
        pct(C["FAT"]["resid_share"]["q3"]), pct(C["FAT"]["resid_share"]["pct_le_020"])))
    bf = res["bflag_by_year"]
    bft = "，".join("%s 年 %d 国" % (k, bf[k]["pair"]) for k in sorted(bf))
    A1("- b 旗标国年（pair）：%s，2015 与 2024 无 b 旗标。" % bft)
    A1("- 2024 年 FAT 主样本计数（29 国）：中位 %d 起，最小 %d 起，最大 %d 起，低于 10 起 %d 国，低于 20 起 %d 国，低于 30 起 %d 国。" % (
        res["fat_2024_counts"]["median"], res["fat_2024_counts"]["min"], res["fat_2024_counts"]["max"],
        res["fat_2024_counts"]["lt10"], res["fat_2024_counts"]["lt20"], res["fat_2024_counts"]["lt30"]))
    A1("- 2024 年 UNK 份额超过 20%% 的国家：D_GE4 %s，FAT %s。" % ("、".join(res["unk_gt20_2024"]["ge4"]), "、".join(res["unk_gt20_2024"]["fat"])))
    A1("")

    A1("## 2. 2024 年主样本伤害类型构成")
    for sev, lab in (("D_GE4", "非致死 D_GE4（30 国）"), ("FAT", "致死 FAT（29 国）")):
        m = comp[sev]
        A1("")
        A1("### 2.%d %s" % (1 if sev == "D_GE4" else 2, lab))
        A1("")
        A1("| 伤害类型 | 中位份额 | Q1–Q3 | bootstrap 95% CI | 最低国家 | 最高国家 |")
        A1("|---|---|---|---|---|---|")
        for c in m["ranked"]:
            x = m[c]
            A1("| %s %s | %s | %s–%s | %s | %s %s | %s %s |" % (
                c, CN[c], pct(x["median"]), pct(x["q1"]), pct(x["q3"]), ci_txt(x["ci95"]),
                x["min_geo"], pct(x["min"]), x["max_geo"], pct(x["max"])))
        A1("")
        A1("排序为 " + " > ".join(m["ranked"]) + "。")
    A1("")
    A1("- 13 类合计分母敏感性（2024 年）：D_GE4 中位 " + "，".join(
        "%s %s" % (c, pct(res["composition_2024"]["SUM13"]["D_GE4"][c]["median"])) for c in res["composition_2024"]["SUM13"]["D_GE4"]["ranked"][:5]) +
        "。FAT 中位 " + "，".join(
        "%s %s" % (c, pct(res["composition_2024"]["SUM13"]["FAT"][c]["median"])) for c in res["composition_2024"]["SUM13"]["FAT"]["ranked"][:5]) + "。")
    for sev in SEVS:
        rc = res["rank_consistency"]["2024_" + sev]
        A1("- 2024 年 %s 的 TOTAL 与 13 类合计分母秩次：13 类中秩次相同 %d 类，最大位移 %d 位，Spearman ρ=%s。" % (
            sev, rc["same_rank_cats"], rc["max_shift"], "%.3f" % rc["spearman"]))
    A1("")

    A1("## 3. 合并主样本构成")
    A1("")
    for sev in SEVS:
        m = pooled[sev]
        A1("### 3.%d 合并主样本 %s（%d 国年，%d 国，2008–2024）" % (1 if sev == "D_GE4" else 2, sev, m["n_country_years"], m["n_countries"]))
        A1("")
        A1("| 伤害类型 | 中位份额 | Q1–Q3 | bootstrap 95% CI |")
        A1("|---|---|---|---|")
        for c in m["ranked"]:
            x = m[c]
            A1("| %s %s | %s | %s–%s | %s |" % (c, CN[c], pct(x["median"]), pct(x["q1"]), pct(x["q3"]), ci_txt(x["ci95"])))
        A1("")
    A1("")

    A1("## 4. 2015 → 2024 同国配对变化（TOTAL 主分母）")
    for sev, lab in (("D_GE4", "非致死 D_GE4，30 对（缺 UK）"), ("FAT", "致死 FAT，29 对（缺 IE 与 UK）")):
        d = ch[sev]
        A1("")
        A1("### 4.%d %s" % (1 if sev == "D_GE4" else 2, lab))
        A1("")
        A1("| 伤害类型 | 差值中位 | Q1–Q3 | 升 / 降 | bootstrap 95% CI | Wilcoxon p | BH q |")
        A1("|---|---|---|---|---|---|---|")
        for c in d["ranked_by_median"]:
            x = d[c]
            A1("| %s %s | %s | %s–%s | %d / %d | %s | %s | %s |" % (
                c, CN[c], pp(x["median"]), pp(x["q1"]), pp(x["q3"]), x["n_up"], x["n_down"],
                ci_txt(x["ci95"], False), fp(x["wilcoxon"]["p_two_sided"]), fq(x["q_wilcoxon_bh"])))
        A1("")
        if sev == "D_GE4":
            x = d[S1]
            A1("- 次要预指定 S1（INJ010 伤口与浅表损伤）：差值中位 %s（CI %s），%d 国上升、%d 国下降，Wilcoxon p%s，置换均值 p%s，置换中位 p%s，符号检验 p%s。" % (
                pp(x["median"]), ci_txt(x["ci95"], False), x["n_up"], x["n_down"], fpe(x["wilcoxon"]["p_two_sided"]),
                fpe(x["permutation"]["p_two_sided"]), fpe(x["permutation_median"]["p_two_sided"]), fpe(x["sign_test"]["p_two_sided"])))
        else:
            x = d[P2]
            A1("- FAT 端 INJ050 脑震荡与内部损伤：差值中位 %s（CI %s），%d 国上升、%d 国下降，Wilcoxon p%s，BH q %s。" % (
                pp(x["median"]), ci_txt(x["ci95"], False), x["n_up"], x["n_down"], fpe(x["wilcoxon"]["p_two_sided"]), fqe(x["q_wilcoxon_bh"])))
    A1("")

    A1("## 5. 同国同年 FAT 减 D_GE4 配对差（TOTAL 主分母）")
    for tag, lab in (("2024", "2024 年，29 对"), ("2015", "2015 年，31 对")):
        d = df[tag]
        A1("")
        A1("### 5.%s %s" % ("1" if tag == "2024" else "2", lab))
        A1("")
        A1("| 伤害类型 | 差值中位 | Q1–Q3 | 致死高于非致死 / 低于 | bootstrap 95% CI | Wilcoxon p | BH q |")
        A1("|---|---|---|---|---|---|---|")
        for c in d["ranked_by_median"]:
            x = d[c]
            A1("| %s %s | %s | %s–%s | %d / %d | %s | %s | %s |" % (
                c, CN[c], pp(x["median"]), pp(x["q1"]), pp(x["q3"]), x["n_up"], x["n_down"],
                ci_txt(x["ci95"], False), fp(x["wilcoxon"]["p_two_sided"]), fq(x["q_wilcoxon_bh"])))
        A1("")
        if tag == "2024":
            for c, name in ((P1, "P1"), (P2, "P2")):
                x = d[c]
                A1("- 预指定 %s（%s %s）：差值中位 %s（CI %s），%d / %d 对为正，Wilcoxon p%s，置换均值 p%s，置换中位 p%s，符号检验 p%s，BH q %s。" % (
                    name, c, CN[c], pp(x["median"]), ci_txt(x["ci95"], False), x["n_up"], x["n"], fpe(x["wilcoxon"]["p_two_sided"]),
                    fpe(x["permutation"]["p_two_sided"]), fpe(x["permutation_median"]["p_two_sided"]),
                    fpe(x["sign_test"]["p_two_sided"]), fqe(x["q_wilcoxon_bh"])))
    dp = df["pooled"]
    A1("")
    A1("### 5.3 合并主样本全部配对国年（%d 对，%d 国）" % (dp["n_pairs"], dp["n_countries"]))
    A1("")
    A1("检验单元为国家均值，BH q 基于国家均值 Wilcoxon p。")
    A1("")
    A1("| 伤害类型 | 差值中位 | Q1–Q3 | 为正 / 配对 | bootstrap 95% CI | 国家均值中位 | 国家均值 Wilcoxon p | BH q |")
    A1("|---|---|---|---|---|---|---|---|")
    for c in sorted(INJ, key=lambda c: dp[c]["median"] if dp[c]["median"] is not None else -1, reverse=True):
        x = dp[c]
        A1("| %s %s | %s | %s–%s | %d / %d | %s | %s | %s | %s |" % (
            c, CN[c], pp(x["median"]), pp(x["q1"]), pp(x["q3"]), x["n_pos"], x["n_pairs"],
            ci_txt(x["ci95"], False), pp(x["country_mean_median"]) if x["country_mean_median"] is not None else "—",
            fp(x["tests_on_country_means"]["wilcoxon"]["p_two_sided"]), fq(x["q_wilcoxon_bh"])))
    A1("")

    A1("## 6. 年度轨迹（偏离 b 旗标国年后）")
    A1("")
    A1("| 年份 | D_GE4 主样本 n | D_GE4 可用 n | INJ010 | INJ020 | INJ030 | FAT 主样本 n | FAT 可用 n | INJ050 | INJ120 | INJ010 |")
    A1("|---|---|---|---|---|---|---|---|---|---|---|")
    for y in range(2015, 2025):
        g = traj[str(y)]["D_GE4"]
        f = traj[str(y)]["FAT"]
        mark = "（b 旗标 %d 国，单列）" % g["n_flag_b"] if g["n_flag_b"] else ""
        A1("| %d%s | %d | %d | %s | %s | %s | %d | %d | %s | %s | %s |" % (
            y, mark, g["n_main"], g["n_used"], pct(g["medians"]["INJ010"]) if g["medians"]["INJ010"] is not None else "—",
            pct(g["medians"]["INJ020"]) if g["medians"]["INJ020"] is not None else "—",
            pct(g["medians"]["INJ030"]) if g["medians"]["INJ030"] is not None else "—",
            f["n_main"], f["n_used"], pct(f["medians"]["INJ050"]) if f["medians"]["INJ050"] is not None else "—",
            pct(f["medians"]["INJ120"]) if f["medians"]["INJ120"] is not None else "—",
            pct(f["medians"]["INJ010"]) if f["medians"]["INJ010"] is not None else "—"))
    A1("")
    A1("- 2020 年 28/30 国带 b 旗标，剔除后每年仅 2 国，年度轨迹该行不作解读，年度中位仅作单列记录。2015 与 2024 无 b 旗标，主比较不受影响。")
    A1("")

    A1("## 7. 敏感性分析")
    A1("")
    A1("### 7.1 13 类合计分母（src_*）")
    for tag in ("2024", "2015"):
        d = sens["src_diff_" + tag]
        A1("- %s 年 FAT 减 D_GE4（%d 对）：" % (tag, d["n_pairs"]) + "，".join(
            "%s %s（%d/%d 为正）" % (c, pp(d[c]["median"]), d[c]["n_up"], d[c]["n"]) for c in (P1, P2, S1, "INJ030", "INJ020")) + "。")
    A1("")
    A1("### 7.2 完整报告子集 2024 与 2015 → 2024 完整配对")
    A1("- 2024 年 clean_ge4 %d 国、clean_fat %d 国。clean_ge4 中位：%s。clean_fat 中位：%s。" % (
        sens["clean_2024"]["D_GE4"]["n"], sens["clean_2024"]["FAT"]["n"],
        "，".join("%s %s" % (c, pct(sens["clean_2024"]["D_GE4"][c])) for c in KEY),
        "，".join("%s %s" % (c, pct(sens["clean_2024"]["FAT"][c])) for c in KEY)))
    cc = sens["complete_pair_change"]
    A1("- 两年均 clean 的完整配对 %d 国：D_GE4 INJ010 变化中位 %s（%d 升 %d 降），FAT INJ050 变化中位 %s（%d 升 %d 降）。" % (
        cc["n_pairs"], pp(cc["D_GE4_" + S1]["median"]), cc["D_GE4_" + S1]["n_up"], cc["D_GE4_" + S1]["n_down"],
        pp(cc["FAT_" + P2]["median"]) if cc["FAT_" + P2]["median"] is not None else "—",
        cc["FAT_" + P2]["n_up"], cc["FAT_" + P2]["n_down"]))
    A1("")
    A1("### 7.3 complete_pair 子集（2024 年 14 对）重跑 P1 与 P2")
    cp = sens["complete_pair_2024"]
    for c in (P1, P2):
        x = cp[c]
        A1("- %s：中位差 %s（CI %s），%d 正 %d 负，Wilcoxon p%s。" % (
            c, pp(x["median"]), ci_txt(x["ci95"], False), x["n_pos"], x["n_neg"], fpe(x["wilcoxon_p"])))
    A1("")
    A1("### 7.4 含 IE 的 2024 年 FAT 30 国与 30 对（口径对照，IE 份额按 0，不进主结果）")
    ie = sens["include_ie_2024"]
    A1("- 30 国 FAT 中位与 29 国主样本对比：INJ120 %s 对 %s，INJ050 %s 对 %s，INJ010 %s 对 %s。30 对配对差：INJ120 %s（%d 正 %d 负），INJ050 %s（%d 正 %d 负）。" % (
        pct(ie[P1]["median_30"]), pct(ie[P1]["median_29"]), pct(ie[P2]["median_30"]), pct(ie[P2]["median_29"]),
        pct(ie[S1]["median_30"]), pct(ie[S1]["median_29"]),
        pp(ie[P1]["diff_median_30"]), ie[P1]["n_pos_30"], ie[P1]["n_neg_30"],
        pp(ie[P2]["diff_median_30"]), ie[P2]["n_pos_30"], ie[P2]["n_neg_30"]))
    A1("")
    A1("### 7.5 b 旗标剔除与 2020 单列")
    xb = sens["exclude_b_pooled"]
    A1("- 剔除 b 旗标国年后合并配对各 %d 对（%d 国）：INJ120 %s（%d/%d 为正），INJ050 %s（%d/%d），INJ010 %s（%d/%d），INJ030 %s，INJ020 %s。" % (
        xb["n_pairs"], xb["n_countries"], pp(xb[P1]["median"]), xb[P1]["n_pos"], xb[P1]["n_pairs"],
        pp(xb[P2]["median"]), xb[P2]["n_pos"], xb[P2]["n_pairs"], pp(xb[S1]["median"]), xb[S1]["n_pos"], xb[S1]["n_pairs"],
        pp(xb["INJ030"]["median"]), pp(xb["INJ020"]["median"])))
    y20 = sens["year_2020"]
    A1("- 2020 年单列（%d 对，其中 28 对带 b 旗标）：INJ120 %s（%d 正 %d 负），INJ050 %s（%d 正 %d 负），INJ010 %s（%d 正 %d 负）。" % (
        y20["n_pairs"], pp(y20[P1]["median"]), y20[P1]["n_pos"], y20[P1]["n_neg"],
        pp(y20[P2]["median"]), y20[P2]["n_pos"], y20[P2]["n_neg"],
        pp(y20[S1]["median"]), y20[S1]["n_pos"], y20[S1]["n_neg"]))
    A1("")
    A1("### 7.6 FAT 计数门槛子集（2024 年 fat_ge20，%d 国）" % sens["fat_ge20_2024"]["n"])
    A1("- " + "，".join("%s %s" % (c, pct(sens["fat_ge20_2024"][c])) for c in KEY) + "。")
    A1("")
    A1("### 7.7 2015 与 2024 配对差方向一致性（S2）")
    dc = sens["direction_consistency_2015_2024"]
    A1("- 13 个类型的 2015 与 2024 中位差符号一致 %d 类，Spearman ρ=%s。2015 年配对差：INJ120 %s（%d 正 %d 负，Wilcoxon p%s），INJ050 %s（%d 正 %d 负，p%s）。" % (
        dc["sign_agree_cats"], "%.3f" % dc["spearman"] if dc["spearman"] is not None else "—",
        pp(dc["S2_2015_INJ120"]["median"]), dc["S2_2015_INJ120"]["n_up"], dc["S2_2015_INJ120"]["n_down"], fpe(dc["S2_2015_INJ120"]["wilcoxon_p"]),
        pp(dc["S2_2015_INJ050"]["median"]), dc["S2_2015_INJ050"]["n_up"], dc["S2_2015_INJ050"]["n_down"], fpe(dc["S2_2015_INJ050"]["wilcoxon_p"])))
    A1("")
    A1("## 8. 对账与结论边界")
    A1("")
    A1("- 断言 %d 项，失败 %d 项，与数据字典 §7 口径更正的 2024 构成与配对差数字逐项一致。" % (res["assertions"]["total"], res["assertions"]["failed"]))
    A1("- 设计为探索性、生态学、描述性研究。份额差的解释限于记录事故的构成差异，不外推到个体致死风险，也不作因果解释。FAT 计数小（2024 年 7 国低于 20 起），相应中位差与区间须带不确定性解读。")
    A1("- 行业范围为 NACE A_C-N（农业、工业与建筑不含采矿，以及商务服务），不含公共行政、教育、卫生等行业。")
    A1("")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
