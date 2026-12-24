# -*- coding: utf-8 -*-
"""round-009 候选 2（Eurostat ESAW 伤害类型 hsw_mi07）补充表 Table S1 全量国年表。

对应稿件 Manuscript_draft_v0.2.md L89 与表 2 注 L236 引用的 supplementary Table S1：
全部 527 个潜在国年的伤害类型计数、样本指示、13 类构成份额（SUM13 主分母）与 Wilson 95% CI。

离线只读 injury_panel.csv 与 results_sum13_primary.json（仅用于断言核对），不联网。
输出 Table_S1_country_year_full.csv 与 Table_S1_build_check.json。
不改稿件、阶段 2 原结果、台账与投稿锁。
"""
import csv
import hashlib
import json
import statistics as st
from pathlib import Path

import analysis as A

HERE = Path(__file__).resolve().parent
PANEL = HERE / "injury_panel.csv"
S13 = HERE / "results_sum13_primary.json"
OUT_CSV = HERE / "Table_S1_country_year_full.csv"
OUT_JSON = HERE / "Table_S1_build_check.json"

Z = 1.959963984540054
INJ = A.INJ
SHORT = A.SHORT
TAG = A.TAG


def wilson(x, n, z=Z):
    if n <= 0:
        return None
    p = x / n
    den = 1.0 + z * z / n
    centre = (p + z * z / (2.0 * n)) / den
    half = z * ((p * (1.0 - p) / n + z * z / (4.0 * n * n)) ** 0.5) / den
    return [max(0.0, centre - half), min(1.0, centre + half)]


def fmt_num(v):
    if v is None:
        return ""
    if isinstance(v, float):
        if v != v:  # NaN
            return ""
        if v == int(v):
            return str(int(v))
        return format(v, ".10g")
    return str(v)


def r6(x):
    return None if x is None else round(x, 6)


def build():
    tests = []

    def chk(name, got, expected):
        ok = got == expected
        tests.append({"assert": name, "ok": bool(ok), "got": got, "expected": expected})

    rows = A.load_panel()
    s13 = json.loads(S13.read_text(encoding="utf-8"))

    # ---- column layout -------------------------------------------------
    ge4_block = ["valid_ge4", "main_ge4", "clean_ge4", "flag_b_ge4", "flag_u_ge4", "flag_e_ge4",
                 "total_ge4", "sum13_ge4", "unk_ge4", "cov_ge4", "unk_share_ge4", "resid_ge4", "resid_share_ge4"]
    ge4_block += ["n_%s_ge4" % c for c in INJ]
    ge4_block += ["s13_%s_ge4" % c for c in INJ]
    ge4_block += ["wlo_%s_ge4" % c for c in INJ]
    ge4_block += ["whi_%s_ge4" % c for c in INJ]
    fat_block = ["valid_fat", "main_fat", "clean_fat", "fat_ge20", "fat_ge10", "flag_b_fat", "flag_u_fat", "flag_e_fat",
                 "total_fat", "sum13_fat", "unk_fat", "cov_fat", "unk_share_fat", "resid_fat", "resid_share_fat"]
    fat_block += ["n_%s_fat" % c for c in INJ]
    fat_block += ["s13_%s_fat" % c for c in INJ]
    fat_block += ["wlo_%s_fat" % c for c in INJ]
    fat_block += ["whi_%s_fat" % c for c in INJ]
    header = ["geo", "year", "flag_b_pair", "complete_pair"] + ge4_block + fat_block
    assert len(header) == len(set(header)), "duplicate header"

    # ---- assemble -------------------------------------------------------
    out_rows = []
    nan_share_invalid = 0
    for r in rows:
        rec = {"geo": r["geo"], "year": r["year"], "flag_b_pair": r["flag_b_pair"], "complete_pair": r["complete_pair"]}
        for sev, tag, block in (("D_GE4", "ge4", ge4_block), ("FAT", "fat", fat_block)):
            valid = r["valid_" + tag]
            for k in block:
                if k in ("valid_" + tag, "main_" + tag, "clean_" + tag, "flag_b_" + tag, "flag_u_" + tag,
                         "flag_e_" + tag, "fat_ge20", "fat_ge10"):
                    rec[k] = r[k] if k in r else 0
            for k in ("total_", "sum13_", "unk_", "cov_", "unk_share_", "resid_", "resid_share_"):
                field = k + tag
                if k in ("cov_", "unk_share_", "resid_share_"):
                    rec[field] = r.get(field)
                else:
                    v = r.get(field)
                    rec[field] = None if v is None else (int(v) if float(v).is_integer() else v)
            for c in INJ:
                sh = SHORT[c]
                n = r["n_%s_%s" % (sh, tag)]
                rec["n_%s_%s" % (c, tag)] = None if n is None else (int(n) if float(n).is_integer() else n)
                if valid == 1 and n is not None:
                    den = r["sum13_" + tag]
                    share = n / den
                    w = wilson(n, den)
                    rec["s13_%s_%s" % (c, tag)] = r6(share)
                    rec["wlo_%s_%s" % (c, tag)] = r6(w[0])
                    rec["whi_%s_%s" % (c, tag)] = r6(w[1])
                else:
                    for k in ("s13_%s_%s" % (c, tag), "wlo_%s_%s" % (c, tag), "whi_%s_%s" % (c, tag)):
                        rec[k] = None
            if valid != 1:
                nan_share_invalid += 1
        out_rows.append(rec)

    # ---- write csv ------------------------------------------------------
    with OUT_CSV.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for rec in out_rows:
            w.writerow([fmt_num(rec[h]) if h not in ("geo",) else rec[h] for h in header])

    # ---- assertions on written CSV -------------------------------------
    with OUT_CSV.open(encoding="utf-8-sig", newline="") as f:
        rd = list(csv.DictReader(f))
    chk("csv_rows", len(rd), 527)
    chk("csv_cols", len(rd[0].keys()), len(header))
    chk("csv_countries", len({x["geo"] for x in rd}), 31)
    chk("csv_years", len({x["year"] for x in rd}), 17)
    chk("csv_first", (rd[0]["geo"], rd[0]["year"]), ("AT", "2008"))
    chk("csv_last", (rd[-1]["geo"], rd[-1]["year"]), ("UK", "2024"))

    def col(x, name):
        v = x[name]
        return None if v == "" else float(v)

    chk("valid_ge4", sum(int(x["valid_ge4"]) for x in rd), 510)
    chk("valid_fat", sum(int(x["valid_fat"]) for x in rd), 507)
    chk("main_eq_valid",
        all(int(x["main_ge4"]) == int(x["valid_ge4"]) and int(x["main_fat"]) == int(x["valid_fat"]) for x in rd), True)
    y24 = [x for x in rd if x["year"] == "2024"]
    y15 = [x for x in rd if x["year"] == "2015"]
    chk("y2024_counts", [sum(int(x[k]) for x in y24) for k in ("main_ge4", "main_fat", "clean_ge4", "clean_fat", "complete_pair", "fat_ge20")],
        [30, 29, 28, 14, 14, 22])
    chk("y2015_counts", [sum(int(x[k]) for x in y15) for k in ("main_ge4", "main_fat", "clean_ge4", "clean_fat", "complete_pair")],
        [31, 31, 29, 18, 18])
    chk("flag_b_pair_sum", sum(int(x["flag_b_pair"]) for x in rd), 42)
    chk("flag_b_fat_sum", sum(int(x["flag_b_fat"]) for x in rd), 42)
    chk("flag_b_ge4_sum", sum(int(x["flag_b_ge4"]) for x in rd), 40)

    max_sum_dev = 0.0
    max_share_dev = 0.0
    n_wilson = 0
    bad_wilson = 0
    blank_invalid = 0
    for x in rd:
        for sev, tag in (("D_GE4", "ge4"), ("FAT", "fat")):
            valid = int(x["valid_" + tag])
            shares = [col(x, "s13_%s_%s" % (c, tag)) for c in INJ]
            if valid == 1:
                max_sum_dev = max(max_sum_dev, abs(sum(shares) - 1.0))
                sum13 = float(x["sum13_" + tag])
                for c in INJ:
                    s = col(x, "s13_%s_%s" % (c, tag))
                    n = float(x["n_%s_%s" % (c, tag)])
                    lo = col(x, "wlo_%s_%s" % (c, tag))
                    hi = col(x, "whi_%s_%s" % (c, tag))
                    max_share_dev = max(max_share_dev, abs(s - round(n / sum13, 6)))
                    n_wilson += 1
                    if not (0.0 <= lo <= s <= hi <= 1.0):
                        bad_wilson += 1
            else:
                if any(v is not None for v in shares):
                    blank_invalid += 1
    chk("share_sum_dev_lt_5e-6", max_sum_dev < 5e-6, True)
    chk("share_equals_n_over_sum13", max_share_dev, 0.0)
    chk("wilson_ordered_count", bad_wilson, 0)
    chk("wilson_computed_cells", n_wilson, 510 * 13 + 507 * 13)
    chk("invalid_rows_blank_shares", blank_invalid, 0)

    # compare shares to panel src_ fields
    panel_src = {}
    for r in rows:
        for sev, tag in (("D_GE4", "ge4"), ("FAT", "fat")):
            for c in INJ:
                panel_src[(r["geo"], str(r["year"]), tag, c)] = r["src_%s_%s" % (SHORT[c], tag)]
    max_src_dev = 0.0
    for x in rd:
        for sev, tag in (("D_GE4", "ge4"), ("FAT", "fat")):
            if int(x["valid_" + tag]) != 1:
                continue
            for c in INJ:
                v = panel_src[(x["geo"], x["year"], tag, c)]
                s = col(x, "s13_%s_%s" % (c, tag))
                max_src_dev = max(max_src_dev, abs(s - v))
    chk("share_matches_panel_src", max_src_dev < 1e-9, True)

    # compare 2024 Wilson extremes with results_sum13_primary.json
    by_key = {(x["geo"], x["year"]): x for x in rd}
    wsum_bad = 0
    wsum_n = 0
    for sev in ("D_GE4", "FAT"):
        tag = TAG[sev]
        for c in INJ:
            blk = s13["wilson_sum13_2024"][sev][c]
            for side in ("highest", "lowest"):
                ww = blk[side]
                x = by_key[(ww["geo"], "2024")]
                wsum_n += 1
                if not (int(x["n_%s_%s" % (c, tag)]) == ww["x"] and int(x["sum13_" + tag]) == ww["den"]
                        and col(x, "s13_%s_%s" % (c, tag)) == ww["share"]
                        and col(x, "wlo_%s_%s" % (c, tag)) == ww["wilson_lo"]
                        and col(x, "whi_%s_%s" % (c, tag)) == ww["wilson_hi"]):
                    wsum_bad += 1
    chk("wilson_2024_extremes_checked", wsum_n, 52)
    chk("wilson_2024_extremes_match", wsum_bad, 0)

    # spot checks quoted in manuscript
    se = by_key[("SE", "2024")]
    chk("SE2024_fat_INJ120", (int(se["n_INJ120_fat"]), int(se["sum13_fat"]), col(se, "s13_INJ120_fat"),
                              col(se, "wlo_INJ120_fat"), col(se, "whi_INJ120_fat")),
        (30, 34, 0.882353, 0.733792, 0.953286))
    dk = by_key[("DK", "2024")]
    chk("DK2024_fat_INJ050", (int(dk["n_INJ050_fat"]), int(dk["sum13_fat"]), col(dk, "s13_INJ050_fat"),
                              col(dk, "wlo_INJ050_fat"), col(dk, "whi_INJ050_fat")),
        (5, 5, 1.0, r6(wilson(5, 5)[0]), 1.0))
    chk("DK2024_fat_INJ050_pct", "%.2f" % (col(dk, "wlo_INJ050_fat") * 100), "56.55")
    il = by_key[("IE", "2024")]
    chk("IE2024_fat_invalid_blank", (il["valid_fat"], il["s13_INJ010_fat"], il["wlo_INJ010_fat"], il["whi_INJ010_fat"]), ("0", "", "", ""))
    uk = by_key[("UK", "2019")]
    chk("UK2019_ge4_blank", (uk["valid_ge4"], uk["s13_INJ010_ge4"]), ("0", ""))

    # medians computed from written CSV vs results JSON
    def med_from_csv(rs, sev, c):
        tag = TAG[sev]
        vals = [col(x, "s13_%s_%s" % (c, tag)) for x in rs if int(x["main_" + tag]) == 1]
        return round(st.median(vals), 6) if vals else None

    med_bad = 0
    for sev in ("D_GE4", "FAT"):
        for c in INJ:
            a = med_from_csv(y24, sev, c)
            b = s13["composition_2024"][sev][c]["median"]
            if a != b:
                med_bad += 1
    chk("median_2024_match", med_bad, 0)
    med_pool_bad = 0
    r24 = [x for x in rd if x["year"] == "2024"]
    r15 = [x for x in rd if x["year"] == "2015"]
    for sev in ("D_GE4", "FAT"):
        for c in INJ:
            vals = [col(x, "s13_%s_%s" % (c, TAG[sev])) for x in rd if int(x["main_%s" % TAG[sev]]) == 1]
            a = round(st.median(vals), 6)
            b = s13["composition_pooled"][sev][c]["median"]
            if a != b:
                med_pool_bad += 1
    chk("median_pooled_match", med_pool_bad, 0)
    fat20 = [x for x in y24 if int(x["fat_ge20"]) == 1]
    chk("fat20_n", len(fat20), 22)
    chk("fat20_INJ050_median", med_from_csv(fat20, "FAT", "INJ050"), s13["fat_ge20_2024"]["sum13"]["comp"]["INJ050"]["median"])
    chk("fat20_INJ120_median", med_from_csv(fat20, "FAT", "INJ120"), s13["fat_ge20_2024"]["sum13"]["comp"]["INJ120"]["median"])

    failed = [t for t in tests if not t["ok"]]
    sha = hashlib.sha256(OUT_CSV.read_bytes()).hexdigest()
    report = {
        "generated": "2026-12-24",
        "source": "injury_panel.csv (阶段 2 面板, 527 行)",
        "output": OUT_CSV.name,
        "rows": len(rd),
        "columns": len(header),
        "sha256": sha,
        "denominator": "SUM13 = sum of 13 injury categories (INJ010-INJ120, OTH)",
        "wilson": "95% score interval, z=1.959963984540054, x = n_c, n = sum13",
        "units": "shares and Wilson limits are fractions 0-1 rounded to 6 decimals; multiply by 100 for %",
        "column_blocks": {
            "identity": ["geo", "year", "flag_b_pair", "complete_pair"],
            "ge4_block": ge4_block,
            "fat_block": fat_block,
        },
        "assertions_total": len(tests),
        "assertions_failed": len(failed),
        "tests": tests,
    }
    OUT_JSON.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print("rows=%d cols=%d assertions=%d failed=%d sha256=%s" % (len(rd), len(header), len(tests), len(failed), sha[:16]))
    for t in failed:
        print("FAIL:", t)
    return 0 if not failed else 1


if __name__ == "__main__":
    raise SystemExit(build())
