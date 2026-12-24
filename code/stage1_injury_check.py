# -*- coding: utf-8 -*-
"""round-009 候选 2（Eurostat ESAW 伤害类型构成与严重度梯度 hsw_mi07）阶段 1 数据核查。

离线只读 `_cache/hsw_mi07_NR_all.json`（Eurostat API 2026-12-24 取数，unit=NR, nace_r2=A_C-N 全available severity×injury×geo×time）。
输出 stage1_injury_check.json，不改任何稿件、台账或锁。
"""
import json
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE / "_cache" / "hsw_mi07_NR_all.json"
OUT = HERE / "stage1_injury_check.json"

INJ = ["INJ010", "INJ020", "INJ030", "INJ040", "INJ050", "INJ060",
       "INJ070", "INJ080", "INJ090", "INJ100", "INJ110", "INJ120", "OTH"]
GEO_OK = lambda g: len(g) == 2 and g.isalpha() and g not in ("EU", "ZK")
SEVS = ["D_GE4", "FAT"]


def unpack(d):
    ids, sizes = d["id"], d["size"]
    strides, s = {}, 1
    for dim in reversed(ids):
        strides[dim] = s
        s *= sizes[ids.index(dim)]
    rev = {}
    for dim in ids:
        cats = d["dimension"][dim]["category"]
        idx = cats.get("index", {})
        if isinstance(idx, list):
            idx = {k: i for i, k in enumerate(idx)}
        rev[dim] = {i: n for n, i in idx.items()}
    recs = {}
    for k, v in d.get("value", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids}
        key = (rec["severity"], rec["injury"], rec["geo"], rec["time"])
        recs[key] = float(v)
    status = {}
    for k, sflag in d.get("status", {}).items():
        pos = int(k)
        rec = {dim: rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids}
        status[(rec["severity"], rec["injury"], rec["geo"], rec["time"])] = sflag
    labs = {dim: d["dimension"][dim]["category"].get("label", {}) for dim in ids}
    return recs, status, labs


def med(vals):
    return round(st.median(vals), 4) if vals else None


def q1q3(vals):
    if not vals:
        return None, None
    sv = sorted(vals)
    n = len(sv)
    return round(sv[int(0.25 * (n - 1))], 4), round(sv[int(0.75 * (n - 1))], 4)


def main():
    d = json.loads(CACHE.read_text(encoding="utf-8"))
    recs, status, labs = unpack(d)
    inj_labs = labs.get("injury", {})
    geo_labs = labs.get("geo", {})
    years = sorted(labs.get("time", {}).keys())
    out = {
        "dataset": "hsw_mi07",
        "label": d.get("label"),
        "updated": d.get("updated"),
        "dimensions": d.get("id"),
        "years": years,
        "nace_r2": sorted(labs.get("nace_r2", {}).keys()),
        "injury_labels": {c: inj_labs.get(c, c) for c in INJ + ["TOTAL", "UNK"]},
        "severity_codes": sorted(labs.get("severity", {}).keys()),
        "n_geos": len([g for g in geo_labs if GEO_OK(g)]),
        "status_flag_counts": {},
    }
    from collections import Counter
    fl = Counter(status.values())
    out["status_flag_counts"] = dict(fl)

    # index: sev -> time -> geo -> {injury: value}; and flags
    idx = {}
    status_geo_year = {}
    for (sev, inj, g, y), v in recs.items():
        if not GEO_OK(g):
            continue
        idx.setdefault(sev, {}).setdefault(y, {}).setdefault(g, {})[inj] = v
        status_geo_year.setdefault((sev, g, y), []).append(status.get((sev, inj, g, y), ""))

    def shares_for(sev, y):
        out_s, unk, cov, tot, nonzero = {}, {}, {}, {}, {}
        for g, dd in idx.get(sev, {}).get(y, {}).items():
            cats = {c: dd.get(c, 0.0) for c in INJ}
            ssum = sum(cats.values())
            T = dd.get("TOTAL")
            if ssum <= 0 or T is None or T <= 0:
                continue
            out_s[g] = {c: cats[c] / ssum for c in INJ}
            cov[g] = round(ssum / T, 4)
            unk[g] = round(dd.get("UNK", 0.0) / T, 4)
            tot[g] = int(T)
            nonzero[g] = sum(1 for c in INJ if cats[c] > 0)
        return out_s, unk, cov, tot, nonzero

    out["by_year"] = {}
    for y in years:
        yrec = {}
        for sev in SEVS:
            if y not in idx.get(sev, {}):
                yrec[sev] = {"n_countries": 0}
                continue
            sh, unk, cov, tot, nz = shares_for(sev, y)
            rows = []
            for c in INJ:
                vals = [s[c] for s in sh.values()]
                q1_, q3_ = q1q3(vals)
                rows.append({"cat": c, "label": inj_labs.get(c, c), "median": med(vals),
                             "q1": q1_, "q3": q3_, "n": len(vals)})
            ranked = sorted(rows, key=lambda r: (r["median"] or 0), reverse=True)
            nflag_b = sum(1 for (sv, g, yy), fls in status_geo_year.items()
                          if sv == sev and yy == y and "b" in fls)
            yrec[sev] = {
                "n_countries": len(sh),
                "countries": sorted(sh),
                "top": ranked[:6],
                "all_medians": {r["cat"]: r["median"] for r in rows},
                "unk_share_median": med(list(unk.values())),
                "unk_share_max": max(unk.values()) if unk else None,
                "coverage_median": med(list(cov.values())),
                "coverage_min": min(cov.values()) if cov else None,
                "total_median": med(list(tot.values())) if tot else None,
                "total_min": min(tot.values()) if tot else None,
                "total_max": max(tot.values()) if tot else None,
                "total_lt10": sum(1 for v in tot.values() if v < 10),
                "total_lt20": sum(1 for v in tot.values() if v < 20),
                "nonzero_cats_median": med([float(x) for x in nz.values()]) if nz else None,
                "flag_b_country_years": nflag_b,
            }
        out["by_year"][y] = yrec

    # 2024 & 2015 paired FAT - D_GE4
    out["paired"] = {}
    for y in ["2015", "2024"]:
        shD, _, _, _, _ = shares_for("D_GE4", y)
        shF, _, _, _, _ = shares_for("FAT", y)
        common = sorted(set(shD) & set(shF))
        by_c = {}
        for c in INJ:
            diffs = [shF[g][c] - shD[g][c] for g in common]
            q1_, q3_ = q1q3(diffs)
            by_c[c] = {"median_diff": med(diffs), "q1": q1_, "q3": q3_,
                       "n_pos": sum(1 for x in diffs if x > 0),
                       "n_neg": sum(1 for x in diffs if x < 0), "n": len(diffs)}
        ranked_pos = sorted(INJ, key=lambda c: by_c[c]["median_diff"] or 0, reverse=True)
        out["paired"][y] = {"n_pairs": len(common), "countries": common,
                            "by_category": by_c,
                            "top_positive": ranked_pos[:5],
                            "top_negative": ranked_pos[-5:]}

    # 2015 -> 2024 paired change
    out["change_2015_2024"] = {}
    for sev in SEVS:
        sh15, _, _, _, _ = shares_for(sev, "2015")
        sh24, _, _, _, _ = shares_for(sev, "2024")
        common = sorted(set(sh15) & set(sh24))
        ch = {}
        for c in INJ:
            diffs = [sh24[g][c] - sh15[g][c] for g in common]
            ch[c] = {"median_change": med(diffs), "n": len(diffs),
                     "n_up": sum(1 for x in diffs if x > 0),
                     "n_down": sum(1 for x in diffs if x < 0)}
        out["change_2015_2024"][sev] = {"n_countries": len(common),
                                        "countries": common, "by_category": ch}

    # flag details for main years and 2020/flag years
    out["flag_b_by_year"] = {}
    for y in years:
        n = sum(1 for (sv, g, yy), fls in status_geo_year.items()
                if sv == "D_GE4" and yy == y and "b" in fls)
        n2 = sum(1 for (sv, g, yy), fls in status_geo_year.items()
                 if sv == "FAT" and yy == y and "b" in fls)
        out["flag_b_by_year"][y] = {"D_GE4": n, "FAT": n2}

    # 严重度全 12 类在 2024 的总量分布（用于核对 D_GE4 与 FAT 之外是否可合并）
    sev_tot_2024 = {}
    for sev in sorted(labs.get("severity", {}).keys()):
        if sev in ("UNK",):
            continue
        vals = [recs[(sev, "TOTAL", g, "2024")] for g in geo_labs
                if GEO_OK(g) and (sev, "TOTAL", g, "2024") in recs]
        if vals:
            sev_tot_2024[sev] = {"n_countries": len(vals), "total_sum": int(sum(vals)),
                                 "median": med(vals)}
    out["severity_totals_2024"] = sev_tot_2024

    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("written", OUT.name, OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
