# -*- coding: utf-8 -*-
"""Gate checks for Manuscript_draft_v0.2_submission.md (round-009 candidate 2).

Verifies every cell of Tables 2-6 against the SUM13 primary results
(results_sum13_primary.json) and the retained TOTAL-denominator sensitivity
results (results_stage2.json), plus abstract length, citations, references
and fixed wording (42 flag count, no "pre-specified", "to our knowledge").
"""
import io, json, re, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
MD = BASE / "Manuscript_draft_v0.2_submission.md"
S13 = BASE.parent / "阶段2-Eurostat伤害类型" / "results_sum13_primary.json"
S2 = BASE.parent / "阶段2-Eurostat伤害类型" / "results_stage2.json"

text = io.open(MD, encoding="utf-8").read()
sum13 = json.load(open(S13, encoding="utf-8"))
stage2 = json.load(open(S2, encoding="utf-8"))

fail = 0
npass = 0
def check(name, cond, detail=""):
    global fail, npass
    if cond:
        npass += 1
    else:
        fail += 1
    print(("PASS " if cond else "FAIL ") + name + (" | " + detail if detail else ""))

MINUS = "\u2212"
def neg(s):
    return s.replace("-", MINUS)

def pct(x):
    return f"{x*100:.2f}%"

def num2(x):
    return neg(f"{x*100:.2f}")

def rng(a, b):
    return f"{num2(a)}–{num2(b)}"

def pp(x):
    v = round(x * 100, 2)
    if v > 0:
        return f"+{v:.2f}"
    if v < 0:
        return f"{MINUS}{abs(v):.2f}"
    return "0.00"

def pfmt(p):
    return "<0.0001" if p == 0 else f"{p:.4f}"

def block(a, b):
    i = text.index(a)
    j = text.index(b, i)
    return text[i:j]

def rows(blk):
    out = []
    for line in blk.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if all(set(c) <= set("-: ") for c in cells) or len(cells) < 3:
            continue
        out.append(cells)
    # drop header row
    return out[1:]

CAT_CODES = ["INJ010","INJ020","INJ030","INJ040","INJ050","INJ060","INJ070","INJ080","INJ090","INJ100","INJ110","INJ120","OTH"]

def code_of(s):
    m = re.search(r"(INJ\d{3}|OTH)", s)
    return m.group(1) if m else None

# ---------------------------------------------------------------- basic structure
m = re.search(r"## Abstract\s*\n(.+?)\n\n\*\*Key words", text, re.S)
abstract = m.group(1).strip() if m else ""
nwords = len(abstract.split())
check("abstract present", bool(abstract))
check("abstract <= 200 words", nwords <= 200, f"{nwords} words")

check("Submission version (v0.2) marker", "Submission version (v0.2)" in text)
SUBMISSION_EXTRA = [
    "Submission version (v0.2)",
    "Chengxuan WANG1)",
    "School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China",
    "16263597@cumt.edu.cn",
    "ORCID: 0009-0002-9609-2968",
    "Ethics approval and consent to participate:** Not applicable",
    "Consent for publication:** Not applicable (no individual-level data)",
    "Data availability:** Eurostat ESAW table hsw_mi07 (DOI 10.2908/HSW_MI07; last updated September 25, 2026)",
    "https://github.com/wangchengxuanjunhui/eurostat-esaw-injury-share",
    "Competing interests:** The author declares no competing interests",
    "Funding:** This research received no specific grant",
    "Authors' contributions:** C.W. designed the study",
    "Acknowledgements:** None",
    "Use of artificial intelligence or AI-assisted technologies:** An AI-based assistant",
    "Reporting guideline:** The study is reported in line with the STROBE statement [18]",
    "supplementary Table S1",
]
for phrase in SUBMISSION_EXTRA:
    check("submission has " + phrase[:44], phrase in text)
for ph in ["[To be confirmed]", "[To be completed", "remove before submission", "DRAFT v0.2",
           "internal review draft", "will be deposited", "to be finalised",
           "to be added in the submission version"]:
    check("placeholder absent: " + ph, ph not in text)

# citation numbering in order of first appearance
body = text.split("## References")[0]
nums = []
for grp in re.findall(r"\[(\d+(?:[-,]\s?\d+)*)\]", body):
    for part in grp.split(","):
        part = part.strip()
        if "-" in part:
            a, b = part.split("-")
            nums.extend(range(int(a), int(b) + 1))
        else:
            nums.append(int(part))
first = []
for n in nums:
    if n not in first:
        first.append(n)
check("citation first-appearance order is 1..18", first == list(range(1, 19)), str(first))

refs = text.split("## References", 1)[1]
entries = re.findall(r"^\d+\. ", refs, re.M)
check("18 references", len(entries) == 18, str(len(entries)))
ih = re.findall(r"indhealth\.[0-9a-z.-]+", refs)
check("3 Industrial Health self-citations", len(ih) == 3, str(ih))
check("IH self-citations are #11-#13", "Muzembo" in refs and "Win KN" in refs and "Nag PK" in refs)

# fixed wording / flag count
check("no '43 paired' (flag count corrected to 42)", "43 paired" not in text)
check("'42 paired' present", "42 paired" in text)
check("no 'pre-specified'", "pre-specified" not in text.lower())
check("'to our knowledge' present", "to our knowledge" in text)
check("'not pre-registered' retained in limitations", "not pre-registered" in text)
check("'country-equal' stated", "country-equal" in text)

# ---------------------------------------------------------------- Table 2
blk = block("**Panel A. Median percentage share", "**Panel B.")
for cells in rows(blk):
    code = code_of(cells[0])
    for sev, cell in [("D_GE4", cells[1]), ("FAT", cells[2])]:
        m2 = re.match(r"([0-9.]+)% \(([0-9.\u2212-]+)–([0-9.\u2212-]+)\)", cell)
        ok = False
        if m2 and code:
            v = sum13["composition_2024"][sev][code]
            ok = (m2.group(1) == num2(v["median"]) and
                  m2.group(2) == num2(v["q1"]) and
                  m2.group(3) == num2(v["q3"]))
        check(f"Table2A {sev} {code}", ok, cell)

blk = block("**Panel B. Bootstrap 95%", "**Panel C.")
for cells in rows(blk):
    code = code_of(cells[0])
    for sev, cell in [("D_GE4", cells[1]), ("FAT", cells[2])]:
        m2 = re.match(r"([0-9.\u2212-]+)–([0-9.\u2212-]+)$", cell)
        ok = False
        if m2 and code:
            ci = sum13["composition_2024"][sev][code]["ci95"]
            ok = (m2.group(1) == num2(ci[0]) and m2.group(2) == num2(ci[1]))
        check(f"Table2B {sev} {code}", ok, cell)

blk = block("**Panel C. Country-specific extremes", "### Table 3.")
NAME2CODE = {"wounds and superficial": "INJ010", "dislocations": "INJ030", "fractures": "INJ020",
             "concussion": "INJ050", "multiple injuries": "INJ120", "drowning": "INJ080"}
for cells in rows(blk):
    sev = "D_GE4" if "D_GE4" in cells[0] else "FAT"
    code = code_of(cells[0])
    if code is None:
        low = cells[0].lower()
        for k, v in NAME2CODE.items():
            if k in low:
                code = v
                break
    w = sum13["wilson_sum13_2024"][sev][code]
    for side, cell in [("highest", cells[1]), ("lowest", cells[2])]:
        ww = w[side]
        exp = f"{ww['geo']} {pct(ww['share'])} ({ww['x']}/{ww['den']}; {num2(ww['wilson_lo'])}–{num2(ww['wilson_hi'])})"
        check(f"Table2C {sev} {code} {side}", cell == exp, cell)

# ---------------------------------------------------------------- Table 3
blk = block("### Table 3.", "### Table 4.")
for cells in rows(blk):
    code = code_of(cells[0])
    if not code:
        continue
    for sev, cell in [("D_GE4", cells[1]), ("FAT", cells[2])]:
        m2 = re.match(r"([0-9.]+)% \(([0-9.\u2212-]+)–([0-9.\u2212-]+)\); CI ([0-9.\u2212-]+)–([0-9.\u2212-]+)", cell)
        ok = False
        if m2 and code:
            v = sum13["composition_pooled"][sev][code]
            ok = (m2.group(1) == num2(v["median"]) and
                  m2.group(2) == num2(v["q1"]) and m2.group(3) == num2(v["q3"]) and
                  m2.group(4) == num2(v["ci95"][0]) and m2.group(5) == num2(v["ci95"][1]))
        check(f"Table3 {sev} {code}", ok, cell)

# ---------------------------------------------------------------- Table 4
blk = block("### Table 4.", "### Table 5.")
tr = rows(blk)
years = [c[0][:4] for c in tr]
check("Table4 has no 2020 row", "2020" not in years, str(years))
check("Table4 rows 2015-2024 excl 2020", years == ["2015","2016","2017","2018","2019","2021","2022","2023","2024"], str(years))
for c in tr:
    y = c[0][:4]
    t = sum13["trajectory"][y]
    exp_dn = str(t["D_GE4"]["n_used"]); exp_fn = str(t["FAT"]["n_used"])
    ok = (c[1] == exp_dn and c[5] == exp_fn)
    for col, sev, cat in [(2,"D_GE4","INJ010"), (3,"D_GE4","INJ020"), (4,"D_GE4","INJ030"),
                          (6,"FAT","INJ050"), (7,"FAT","INJ120"), (8,"FAT","INJ010")]:
        ok = ok and (c[col] == pct(t[sev]["medians"][cat]))
    check(f"Table4 {y}", ok, " | ".join(c[1:]))
    # n excluded by flag
    nb = t["D_GE4"]["n_flag_b"]
    if nb:
        check(f"Table4 {y} flag note", f"{nb} flagged excluded" in c[0], c[0])

# ---------------------------------------------------------------- Table 5
blk = block("### Table 5.", "### Table 6.")
for cells in rows(blk):
    code = code_of(cells[0])
    if not code:
        continue
    d24 = sum13["diff_fat_minus_ge4"]["2024"][code]
    d15 = sum13["diff_fat_minus_ge4"]["2015"][code]
    dp = sum13["diff_fat_minus_ge4"]["pooled"][code]
    ok = True
    ok &= cells[1] == pp(d24["median"])
    ok &= cells[2] == f"{num2(d24['q1'])}–{num2(d24['q3'])}"
    ok &= cells[3] == f"{d24['n_up']} / {d24['n_down']}"
    ok &= cells[4] == rng(*d24["ci95"])
    ok &= cells[5] == pfmt(d24["wilcoxon"]["p_two_sided"])
    ok &= cells[6] == pfmt(d24["q_wilcoxon_bh"])
    ok &= cells[7] == pp(d15["median"])
    ok &= cells[8] == str(d15["n_up"])
    ok &= cells[9] == pp(dp["median"])
    ok &= cells[10] == rng(*dp["ci95"])
    ok &= cells[11] == str(dp["n_pos"])
    check(f"Table5 {code}", ok, " | ".join(cells[1:]))

# ---------------------------------------------------------------- Table 6 Panel A
blk = block("**Panel A. Paired within-country change", "**Panel B.")
for cells in rows(blk):
    sev = "D_GE4" if cells[0].startswith("D_GE4") else "FAT"
    code = code_of(cells[0])
    v = sum13["change_2015_2024"][sev][code]
    ok = (cells[1] == pp(v["median"]) and
          cells[2] == f"{num2(v['q1'])}–{num2(v['q3'])}" and
          cells[3] == f"{v['n_up']} / {v['n_down']}" and
          cells[4] == rng(*v["ci95"]) and
          cells[5] == pfmt(v["wilcoxon"]["p_two_sided"]) and
          cells[6] == pfmt(v["q_wilcoxon_bh"]))
    check(f"Table6A {sev} {code}", ok, " | ".join(cells[1:]))

# ---------------------------------------------------------------- Table 6 Panel B checks
s = sum13["sensitivity_total"]["diff_fat_minus_ge4"]["2024"]
f20 = sum13["fat_ge20_2024"]["sum13"]["diff"]
cw = sum13["count_weighted"]
checks_b = [
    ("primary SUM13 INJ120", pp(sum13["diff_fat_minus_ge4"]["2024"]["INJ120"]["median"]) in text, "+20.16"),
    ("primary SUM13 INJ050", pp(sum13["diff_fat_minus_ge4"]["2024"]["INJ050"]["median"]) in text, "+16.64"),
    ("FAT>=20 SUM13 INJ120", pp(f20["INJ120"]["median"]) in text and f20["INJ120"]["n_up"] == 16, pp(f20["INJ120"]["median"])),
    ("FAT>=20 SUM13 INJ050", pp(f20["INJ050"]["median"]) in text, pp(f20["INJ050"]["median"])),
    ("FAT>=20 SUM13 INJ010", pp(f20["INJ010"]["median"]) in text and f20["INJ010"]["n_up"] == 0, pp(f20["INJ010"]["median"])),
    ("TOTAL INJ120", pp(s["INJ120"]["median"]) in text, pp(s["INJ120"]["median"])),
    ("TOTAL INJ050", pp(s["INJ050"]["median"]) in text, pp(s["INJ050"]["median"])),
    ("TOTAL INJ010", pp(s["INJ010"]["median"]) in text, pp(s["INJ010"]["median"])),
    ("cw SUM13 INJ120", pp(cw["fat29_SUM13"]["INJ120"]["weighted_mean_diff"]) in text, pp(cw["fat29_SUM13"]["INJ120"]["weighted_mean_diff"])),
    ("cw SUM13 INJ050", pp(cw["fat29_SUM13"]["INJ050"]["weighted_mean_diff"]) in text, pp(cw["fat29_SUM13"]["INJ050"]["weighted_mean_diff"])),
    ("cw TOTAL INJ050", pp(cw["fat29_TOTAL"]["INJ050"]["weighted_mean_diff"]) in text, pp(cw["fat29_TOTAL"]["INJ050"]["weighted_mean_diff"])),
]
for name, cond, val in checks_b:
    check("Table6B " + name, cond, val)

# retained TOTAL sensitivities from stage2
sens = stage2["sensitivity"]
check("complete-pair 2024 INJ120 35.97", "+35.97" in text and abs(sens["complete_pair_2024"]["INJ120"]["median"]*100 - 35.97) < 0.01)
check("complete-pair 2024 INJ050 17.64", "+17.64" in text and abs(sens["complete_pair_2024"]["INJ050"]["median"]*100 - 17.64) < 0.01)
check("complete-pair change FAT INJ050 -5.93", "−5.93" in text and abs(sens["complete_pair_change"]["FAT_INJ050"]["median"]*100 + 5.93) < 0.01)
check("complete-pair change D_GE4 INJ010 +1.76", "+1.76" in text and abs(sens["complete_pair_change"]["D_GE4_INJ010"]["median"]*100 - 1.76) < 0.01)
check("include IE INJ120 +18.48", "+18.48" in text)
check("include IE INJ050 +16.15", "+16.15" in text)
check("exclude b pooled INJ120 +22.63", "+22.63" in text)
check("exclude b pooled INJ050 +18.10", "+18.10" in text)
check("2020 separate +22.49", "+22.49" in text)
check("2020 separate +17.93", "+17.93" in text)
for tok in ["+20.02", "+16.51", "−34.85", "+21.85", "+19.12", "−31.99", "+1.13", "−3.12", "+29.35", "+14.77", "−31.59", "+21.42", "+4.83", "−29.38"]:
    check(f"retained sensitivity token {tok} present", tok in text)

# ---------------------------------------------------------------- sample flow anchors
check("valid totals 510/507", "510 country-years for D_GE4 and 507 for FAT" in text)
check("grid 527", "527 potential country-years" in text)
check("2024 main 30/29", "30 countries for D_GE4 and 29 countries for FAT" in text)
check("2024 fat_ge20 22", "22 of the 29 valid FAT countries recorded at least 20 fatal accidents" in text)
check("wilson summary 9/7", sum13["wilson_summary"]["INJ120_ge50_n"] == 9 and sum13["wilson_summary"]["INJ120_ge50_ci_lo_below50_n"] == 7 and "nine countries had a 2024 FAT multiple-injury share of at least 50%" in text)

# abstract headline numbers
for tok in ["42.39%", "22.71%", "17.62%", "23.13%", "23.08%", "20.16", "16.64", "39.38", "+17.39", "+16.21", "+1.38"]:
    check(f"abstract contains {tok}", tok in abstract)

print(f"PASSED: {npass} FAILURES: {fail}")
sys.exit(0 if fail == 0 else 1)
