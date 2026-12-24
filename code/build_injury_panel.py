# -*- coding: utf-8 -*-
"""round-009 候选 2（Eurostat ESAW 伤害类型构成与严重度梯度 hsw_mi07）阶段 2 面板构建。

离线只读 `../阶段1-Eurostat伤害类型/_cache/hsw_mi07_NR_all.json`（Eurostat API 2026-12-24 取数，
unit=NR，nace_r2=A_C-N，freq=A）。输出：
  injury_panel.csv  31 国 × 2008–2024 国年面板
  dict_meta.json    维度、编码、旗标与样本计数元数据（供数据字典引用）
  results_stage2_build.json  与阶段 1 对账的断言与样本计数
不改任何稿件、台账或锁。
"""
import csv
import json
import statistics as st
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
CACHE = HERE.parent / "阶段1-Eurostat伤害类型" / "_cache" / "hsw_mi07_NR_all.json"
STAGE1_JSON = HERE.parent / "阶段1-Eurostat伤害类型" / "stage1_injury_check.json"
PANEL = HERE / "injury_panel.csv"
META = HERE / "dict_meta.json"
OUT = HERE / "results_stage2_build.json"

INJ = ["INJ010", "INJ020", "INJ030", "INJ040", "INJ050", "INJ060",
       "INJ070", "INJ080", "INJ090", "INJ100", "INJ110", "INJ120", "OTH"]
SHORT = {c: "s" + c[3:] if c.startswith("INJ") else "oth" for c in INJ}
SEVS = ["D_GE4", "FAT"]
SEV_TAG = {"D_GE4": "ge4", "FAT": "fat"}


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
    recs, status = {}, {}
    for src, dst in ((d.get("value", {}), recs), (d.get("status", {}), status)):
        for k, v in src.items():
            pos = int(k)
            rec = {dim: rev[dim][(pos // strides[dim]) % sizes[ids.index(dim)]] for dim in ids}
            dst[(rec["severity"], rec["injury"], rec["geo"], rec["time"])] = v
    labs = {dim: d["dimension"][dim]["category"].get("label", {}) for dim in ids}
    return recs, status, labs


def main():
    d = json.loads(CACHE.read_text(encoding="utf-8"))
    recs, status, labs = unpack(d)
    geo_labs = labs["geo"]
    countries = sorted(g for g in geo_labs if len(g) == 2 and g.isalpha() and g not in ("EU", "ZK"))
    years = sorted(y for y in labs["time"] if y.isdigit())
    assert len(countries) == 31, len(countries)
    assert len(years) == 17 and years[0] == "2008" and years[-1] == "2024", years

    # 索引：sev -> year -> geo -> {injury: value}
    idx = {}
    flag_by = {}  # (sev, geo, year) -> set of flags across injury cells
    for (sev, inj, g, y) in recs:
        if g not in countries:
            continue
        idx.setdefault(sev, {}).setdefault(y, {}).setdefault(g, {})[inj] = float(recs[(sev, inj, g, y)])
        fl = status.get((sev, inj, g, y), "")
        if fl:
            flag_by.setdefault((sev, g, y), set()).update(fl.split())

    rows = {}
    for y in years:
        for g in countries:
            rows[(g, y)] = {"geo": g, "year": int(y)}

    counts = {}
    for sev in SEVS:
        tag = SEV_TAG[sev]
        for y in years:
            for g in countries:
                dd = idx.get(sev, {}).get(y, {}).get(g, {})
                T = dd.get("TOTAL")
                vals = {c: dd.get(c, 0.0) for c in INJ}
                s13 = sum(vals.values())
                unk = dd.get("UNK", 0.0)
                row = rows[(g, y)]
                rows[(g, y)][f"total_{tag}"] = int(T) if T is not None else None
                row[f"sum13_{tag}"] = int(round(s13)) if s13 > 0 else None
                row[f"unk_{tag}"] = int(round(unk)) if unk > 0 else 0
                valid = (T is not None and T > 0 and s13 > 0)
                row[f"valid_{tag}"] = int(valid)
                if valid:
                    row[f"cov_{tag}"] = round(s13 / T, 6)
                    row[f"unk_share_{tag}"] = round(unk / T, 6)
                    row[f"resid_{tag}"] = int(round(T - s13 - unk))
                    row[f"resid_share_{tag}"] = round((T - s13 - unk) / T, 6)
                else:
                    for k in ("cov", "unk_share", "resid", "resid_share"):
                        row[f"{k}_{tag}"] = None
                for c in INJ:
                    row[f"n_{SHORT[c]}_{tag}"] = int(round(vals[c])) if dd else None
                    if valid:
                        row[f"share_{SHORT[c]}_{tag}"] = round(vals[c] / T, 6)
                        row[f"src_{SHORT[c]}_{tag}"] = round(vals[c] / s13, 6)
                    else:
                        row[f"share_{SHORT[c]}_{tag}"] = None
                        row[f"src_{SHORT[c]}_{tag}"] = None
                # 旗标：该国年该严重度任一单元格
                fl = flag_by.get((sev, g, y), set())
                row[f"flag_b_{tag}"] = int("b" in fl)
                row[f"flag_u_{tag}"] = int("u" in fl)
                row[f"flag_e_{tag}"] = int("e" in fl)

    # 国年层面合并旗标与样本标记
    for (g, y), row in rows.items():
        row["flag_b_pair"] = int(row["flag_b_ge4"] or row["flag_b_fat"])
        vg, vf = row["valid_ge4"], row["valid_fat"]
        usg, usf, tf = row["unk_share_ge4"], row["unk_share_fat"], row["total_fat"]
        row["main_ge4"] = vg
        row["main_fat"] = vf
        row["clean_ge4"] = int(bool(vg) and usg is not None and usg <= 0.20)
        row["clean_fat"] = int(bool(vf) and usf is not None and usf <= 0.20 and (tf or 0) >= 20)
        row["complete_pair"] = int(row["clean_ge4"] and row["clean_fat"])
        row["fat_ge20"] = int(bool(vf) and (tf or 0) >= 20)
        row["fat_ge10"] = int(bool(vf) and (tf or 0) >= 10)

    # 列顺序
    base = ["geo", "year", "flag_b_pair", "main_ge4", "main_fat", "clean_ge4", "clean_fat",
            "complete_pair", "fat_ge20", "fat_ge10"]
    per = ["total", "sum13", "unk", "valid", "cov", "unk_share", "resid", "resid_share",
           "flag_b", "flag_u", "flag_e"]
    cols = base[:]
    for tag in ("ge4", "fat"):
        cols += [f"{k}_{tag}" for k in per]
        cols += [f"n_{SHORT[c]}_{tag}" for c in INJ]
        cols += [f"share_{SHORT[c]}_{tag}" for c in INJ]
        cols += [f"src_{SHORT[c]}_{tag}" for c in INJ]
    # 去重保序
    seen, ordered = set(), []
    for c in cols:
        if c not in seen:
            seen.add(c)
            ordered.append(c)
    ordered = [c for c in ordered if c in rows[(countries[0], years[0])]]

    with PANEL.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=ordered)
        w.writeheader()
        for y in years:
            for g in countries:
                w.writerow(rows[(g, y)])

    def yr_stats(y, sev, key):
        tag = SEV_TAG[sev]
        vals = [rows[(g, y)][key] for g in countries if rows[(g, y)][f"valid_{tag}"]]
        return vals

    # 断言与阶段 1 对账
    assertions = []
    def chk(name, got, want):
        ok = (got == want)
        assertions.append({"check": name, "got": got, "want": want, "ok": ok})
        assert ok, (name, got, want)

    def n_total(y, tag):
        return len([g for g in countries if (rows[(g, y)][f"total_{tag}"] or 0) > 0])

    chk("2024 D_GE4 total>0 countries", n_total("2024", "ge4"), 30)
    chk("2024 FAT total>0 countries", n_total("2024", "fat"), 30)
    chk("2024 D_GE4 valid countries", len([g for g in countries if rows[(g, "2024")]["valid_ge4"]]), 30)
    chk("2024 FAT valid countries", len([g for g in countries if rows[(g, "2024")]["valid_fat"]]), 29)
    chk("2015 D_GE4 valid countries", len([g for g in countries if rows[(g, "2015")]["valid_ge4"]]), 31)
    chk("2015 FAT valid countries", len([g for g in countries if rows[(g, "2015")]["valid_fat"]]), 31)
    chk("2024 FAT total>0 but sum13=0 countries",
        sorted(g for g in countries if (rows[(g, "2024")]["total_fat"] or 0) > 0 and not rows[(g, "2024")]["valid_fat"]),
        ["IE"])
    chk("2024 D_GE4 unk>20 countries", sorted(g for g in countries if rows[(g, "2024")]["valid_ge4"] and rows[(g, "2024")]["unk_share_ge4"] > 0.20), ["CH", "NO"])
    chk("2024 FAT unk>20 countries", sorted(g for g in countries if rows[(g, "2024")]["valid_fat"] and rows[(g, "2024")]["unk_share_fat"] > 0.20), ["BE", "CH", "CZ", "DK", "FR", "HR", "IT", "NO"])
    chk("2024 FAT total<20 countries", len([g for g in countries if rows[(g, "2024")]["valid_fat"] and rows[(g, "2024")]["total_fat"] < 20]), 7)
    chk("2024 FAT total<10 countries", len([g for g in countries if rows[(g, "2024")]["valid_fat"] and rows[(g, "2024")]["total_fat"] < 10]), 4)
    chk("2020 flag_b D_GE4 countries", len([g for g in countries if rows[(g, "2020")]["flag_b_ge4"]]), 28)
    chk("2020 flag_b FAT countries", len([g for g in countries if rows[(g, "2020")]["flag_b_fat"]]), 28)
    chk("2015 flag_b_pair", sum(rows[(g, "2015")]["flag_b_pair"] for g in countries), 0)
    chk("2024 flag_b_pair", sum(rows[(g, "2024")]["flag_b_pair"] for g in countries), 0)
    chk("grid rows", len(rows), 527)
    chk("2024 FAT median total", int(st.median(yr_stats("2024", "FAT", "total_fat"))), 35)
    chk("2024 FAT total min", min(yr_stats("2024", "FAT", "total_fat")), 3)
    chk("2024 FAT total max", max(yr_stats("2024", "FAT", "total_fat")), 709)
    chk("2015 FAT median total", int(st.median(yr_stats("2015", "FAT", "total_fat"))), 43)

    # 与阶段 1 JSON 的 top medians 对账（TOTAL 分母口径）
    s1 = json.loads(STAGE1_JSON.read_text(encoding="utf-8"))
    raw_src = {}
    for y in years:
        for g in countries:
            for sev in SEVS:
                tag = SEV_TAG[sev]
                dd = idx.get(sev, {}).get(y, {}).get(g, {})
                T = dd.get("TOTAL")
                vals = {c: dd.get(c, 0.0) for c in INJ}
                s13 = sum(vals.values())
                if T is not None and T > 0 and s13 > 0:
                    raw_src[(y, sev, g)] = {c: vals[c] / s13 for c in INJ}
    for y in ("2015", "2024"):
        for sev in SEVS:
            for c, m in s1["by_year"][y][sev]["all_medians"].items():
                # 阶段1为13类合计分母，对应 src_* 字段
                vals = [raw_src[(y, sev, g)][c] for g in countries if (y, sev, g) in raw_src]
                med = round(st.median(vals), 4)
                chk(f"s1 {y} {sev} {c} median(s13)", med, m)

    # 样本计数汇总
    def cnt(y, key):
        return sum(rows[(g, y)][key] for g in countries)

    summary = {}
    for y in years:
        summary[y] = {k: cnt(y, k) for k in ("main_ge4", "main_fat", "clean_ge4", "clean_fat", "complete_pair", "flag_b_pair", "fat_ge20")}

    meta = {
        "dataset": "hsw_mi07",
        "label": d.get("label"),
        "updated": d.get("updated"),
        "dimensions": d.get("id"),
        "sizes": d.get("size"),
        "years": years,
        "countries": countries,
        "country_labels": {g: geo_labs.get(g, g) for g in countries},
        "injury_codes": INJ + ["TOTAL", "UNK"],
        "injury_labels": {c: labs["injury"].get(c, c) for c in INJ + ["TOTAL", "UNK"]},
        "severity_codes": sorted(labs["severity"].keys()),
        "severity_labels": {c: labs["severity"].get(c, c) for c in sorted(labs["severity"].keys())},
        "nace_r2": {k: labs["nace_r2"].get(k, k) for k in labs["nace_r2"]},
        "status_flags": dict(Counter(d.get("status", {}).values())),
        "panel_rows": len(rows),
        "panel_cols": len(ordered),
        "columns": ordered,
    }
    META.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")

    # 旗标按年（D_GE4 / FAT 分开）
    flag_year = {y: {"D_GE4": sum(rows[(g, y)]["flag_b_ge4"] for g in countries),
                     "FAT": sum(rows[(g, y)]["flag_b_fat"] for g in countries)} for y in years}
    out = {"assertions": assertions, "n_assertions": len(assertions),
           "n_failed": sum(1 for a in assertions if not a["ok"]),
           "summary_by_year": summary, "flag_b_by_year": flag_year,
           "panel_rows": len(rows), "panel_cols": len(ordered)}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("panel", len(rows), "x", len(ordered), "| assertions", len(assertions), "failed", out["n_failed"])
    print("2024 sample counts:", summary["2024"])
    print("2020 flag_b:", flag_year["2020"])


if __name__ == "__main__":
    main()
