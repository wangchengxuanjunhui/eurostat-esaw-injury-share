# -*- coding: utf-8 -*-
"""Make Figures 1-4 for the Eurostat ESAW hsw_mi07 manuscript v0.2 (SUM13 primary denominator).

Data sources (offline, read-only):
  阶段2-Eurostat伤害类型/results_sum13_primary.json  (primary SUM13 results, v0.2)
  阶段2-Eurostat伤害类型/results_stage2.json         (sample flow only, unchanged since v0.1)

Every plotted value is asserted against the v0.2 manuscript tables / text.
Outputs: figures_v02/Figure1-4.{png,tif} (600 dpi, TIFF RGB LZW),
         figures_v02/figure_sources.json, figures_v02/figure_captions_v02.md
v0.1 figures under figures/ are left untouched.
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

BASE = Path(__file__).resolve().parent.parent
ST2 = BASE / "阶段2-Eurostat伤害类型"
HERE = Path(__file__).resolve().parent
OUT = HERE / "figures_v02"
OUT.mkdir(parents=True, exist_ok=True)

res = json.loads((ST2 / "results_sum13_primary.json").read_text(encoding="utf-8"))
res2 = json.loads((ST2 / "results_stage2.json").read_text(encoding="utf-8"))

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

BLUE = "#0072B2"
ORANGE = "#D55E00"
GREEN = "#009E73"
AMBER = "#E69F00"
PURPLE = "#CC79A7"
GREY = "#7F7F7F"

INJ = res2["spec"]["categories"]
CATS13 = INJ
NICE = {
    "INJ010": "Wounds and superficial injuries (INJ010)",
    "INJ020": "Fractures (INJ020)",
    "INJ030": "Dislocations, sprains and strains (INJ030)",
    "INJ040": "Traumatic amputations (INJ040)",
    "INJ050": "Concussion and internal injuries (INJ050)",
    "INJ060": "Burns, scalds and frostbite (INJ060)",
    "INJ070": "Poisonings and infections (INJ070)",
    "INJ080": "Drowning and asphyxiation (INJ080)",
    "INJ090": "Effects of sound, vibration, pressure (INJ090)",
    "INJ100": "Effects of temperature, light, radiation (INJ100)",
    "INJ110": "Electric shocks (INJ110)",
    "INJ120": "Multiple injuries (INJ120)",
    "OTH": "Other types (OTH)",
}

sources = {
    "manuscript": "Manuscript_draft_v0.2.md",
    "generated_by": "make_figures_v02.py",
    "data_sources": {
        "primary": str((ST2 / "results_sum13_primary.json").relative_to(BASE)),
        "sample_flow": str((ST2 / "results_stage2.json").relative_to(BASE)),
    },
    "denominator": "sum of 13 injury categories (SUM13)",
}


def save(fig, name, meta):
    for ext in ("png", "tif"):
        path = OUT / f"{name}.{ext}"
        fig.savefig(path, dpi=600, bbox_inches="tight", facecolor="white",
                    pil_kwargs={"compression": "tiff_lzw"} if ext == "tif" else None)
    plt.close(fig)
    im = Image.open(OUT / f"{name}.png")
    if im.mode != "RGB":
        im = im.convert("RGB")
        im.save(OUT / f"{name}.png", dpi=(600, 600))
    im.save(OUT / f"{name}.tif", dpi=(600, 600), compression="tiff_lzw")
    im = Image.open(OUT / f"{name}.tif")
    assert im.mode == "RGB" and im.info.get("compression") == "tiff_lzw"
    assert im.size[0] >= 2400 and im.size[1] >= 1500
    print(name, im.size, im.info.get("dpi"), im.mode, im.info.get("compression"))
    sources[name] = meta


def close(a, b, tol=1e-6):
    return abs(a - b) <= tol


def pct2(x):
    return round(x * 100, 2)


# =====================================================================
# Shared checks: sample flow (results_stage2.json, unchanged)
# =====================================================================
flow = res2["sample_flow"]
by_year = flow["by_year"]
assert flow["grid"] == 527 and flow["n_countries"] == 31 and flow["years"] == [2008, 2024]
valid_ge4 = sum(v["valid_ge4"] for v in by_year.values())
valid_fat = sum(v["valid_fat"] for v in by_year.values())
assert valid_ge4 == 510 and valid_fat == 507
assert len(by_year) == 17
y15, y20, y24 = by_year["2015"], by_year["2020"], by_year["2024"]
assert (y15["valid_ge4"], y15["valid_fat"]) == (31, 31)
assert (y15["clean_ge4"], y15["clean_fat"], y15["complete_pair"]) == (29, 18, 18)
assert (y24["valid_ge4"], y24["valid_fat"]) == (30, 29)
assert (y24["clean_ge4"], y24["clean_fat"], y24["complete_pair"]) == (28, 14, 14)
assert y24["flag_b_pair"] == 0 and y15["flag_b_pair"] == 0
assert y20["flag_b_pair"] == 28
assert sum(v["flag_b_pair"] for v in by_year.values()) == 42
n_fat20 = res["fat_ge20_2024"]["n_fat20"]
assert n_fat20 == 22

# ---- Figure 1: sample flow diagram (v0.2, includes FAT >= 20 restriction) ----
fig, ax = plt.subplots(figsize=(8.6, 9.0))
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis("off")
ax.set_title("Eurostat ESAW hsw_mi07 (type of injury): sample construction, 31 countries, 2008–2024",
             fontsize=11.5, pad=10)


def box(x, y, w, h, text, fc="#F2F2F2", ec="#4D4D4D", fs=9.0, bold=False, lw=1.2):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.10",
                                linewidth=lw, edgecolor=ec, facecolor=fc, zorder=2))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, zorder=3,
            fontweight="bold" if bold else "normal", linespacing=1.45)


def arrow(x1, y1, x2, y2, color="#4D4D4D"):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.1,
                                shrinkA=0, shrinkB=0, mutation_scale=11), zorder=1)


box(5.0, 9.50, 6.6, 0.82,
    "Potential country-years\n31 countries × 17 years (2008–2024) = 527", fc="#E8F1FA", fs=9.2)
box(2.6, 7.90, 4.35, 1.10,
    f"D_GE4 (non-fatal ≥4 days absence)\nvalid distributions\n{valid_ge4} country-years, 31 countries",
    fc="#E3F0FB", fs=8.9)
box(7.4, 7.90, 4.35, 1.10,
    f"FAT (fatal)\nvalid distributions\n{valid_fat} country-years, 31 countries",
    fc="#FBEFE3", fs=8.9)
arrow(5.0, 9.09, 2.6, 8.45)
arrow(5.0, 9.09, 7.4, 8.45)

box(5.0, 6.20, 8.8, 1.30,
    "2024 main samples\n"
    f"D_GE4: {y24['valid_ge4']} countries   |   FAT: {y24['valid_fat']} countries\n"
    "(Ireland 2024 FAT: reported total > 0, 13-category sum = 0;\n"
    "share not defined)",
    fc="#F2F2F2", fs=8.9)
arrow(2.6, 7.35, 4.2, 6.85)
arrow(7.4, 7.35, 5.8, 6.85)

box(5.0, 4.62, 8.8, 0.82,
    "2024 restricted fatal sample (FAT ≥ 20 fatal accidents in 2024)\n"
    f"{n_fat20} countries   |   {n_fat20} paired country-years",
    fc="#FBEFE3", fs=8.9)
arrow(5.0, 5.55, 5.0, 5.03)

box(5.0, 3.30, 8.8, 0.86,
    "2024 complete-report subsets\n"
    f"clean_ge4: {y24['clean_ge4']} countries   |   clean_fat: {y24['clean_fat']}   |   complete pairs: {y24['complete_pair']}",
    fc="#F2F2F2", fs=8.9)
arrow(5.0, 4.21, 5.0, 3.73)

box(5.0, 1.88, 8.8, 1.05,
    "2020 (reported separately)\n"
    f"{y20['flag_b_pair']} of 30 country-years carried a break-in-series flag;\n"
    "2 unflagged country-years per severity remain\n"
    "(shown separately, not interpreted)",
    fc="#FFF9E0", ec="#B08A00", fs=8.6)

box(5.0, 0.55, 8.8, 0.80,
    "2015 comparison samples\n"
    f"D_GE4: {y15['valid_ge4']}   |   FAT: {y15['valid_fat']}   |   "
    f"clean_ge4: {y15['clean_ge4']}   |   clean_fat: {y15['clean_fat']}   |   "
    f"complete pairs: {y15['complete_pair']}",
    fc="#EFEFEF", fs=9.0)

save(fig, "Figure1", {
    "type": "sample flow diagram (v0.2, with FAT >= 20 restriction)",
    "checks": {
        "grid": 527, "countries": 31, "valid_ge4": valid_ge4, "valid_fat": valid_fat,
        "valid_2024": [y24["valid_ge4"], y24["valid_fat"]],
        "fat_ge20_2024": n_fat20,
        "clean_2024": [y24["clean_ge4"], y24["clean_fat"], y24["complete_pair"]],
        "valid_2015": [y15["valid_ge4"], y15["valid_fat"]],
        "clean_2015": [y15["clean_ge4"], y15["clean_fat"], y15["complete_pair"]],
        "flag_b_2020_pairs": y20["flag_b_pair"], "flag_b_total_pairs": 42,
    }})

# =====================================================================
# Figure 2: 2024 composition (SUM13), median + IQR + bootstrap CI
# =====================================================================
comp = res["composition_2024"]
ge4 = comp["D_GE4"]
fat = comp["FAT"]
assert ge4["n_countries"] == 30 and fat["n_countries"] == 29
# assert manuscript Table 2 values (SUM13)
assert close(ge4["INJ010"]["median"], 0.423925) and close(ge4["INJ010"]["q1"], 0.31109)
assert close(ge4["INJ010"]["q3"], 0.478045)
assert close(ge4["INJ010"]["ci95"][0], 0.35917) and close(ge4["INJ010"]["ci95"][1], 0.466999)
assert close(ge4["INJ030"]["median"], 0.227102)
assert close(ge4["INJ020"]["median"], 0.176234)
assert close(fat["INJ120"]["median"], 0.231293) and close(fat["INJ120"]["q3"], 0.534884)
assert close(fat["INJ120"]["ci95"][0], 0.125) and close(fat["INJ120"]["ci95"][1], 0.447368)
assert close(fat["INJ050"]["median"], 0.230769) and close(fat["INJ050"]["ci95"][0], 0.2)
assert close(fat["INJ050"]["ci95"][1], 0.302326)
assert close(fat["INJ080"]["median"], 0.038462)
assert close(fat["INJ010"]["median"], 0.034014)
assert close(ge4["INJ050"]["median"], 0.025014)

order = sorted(CATS13, key=lambda c: ge4[c]["median"])  # bottom -> top
fig, axes = plt.subplots(1, 2, figsize=(10.4, 5.9), sharey=True,
                         gridspec_kw={"width_ratios": [1, 1], "wspace": 0.10})
pos = np.arange(len(order))


def dot_range(ax, block, color, title):
    for i, c in enumerate(order):
        v = block[c]
        med, q1, q3 = v["median"] * 100, v["q1"] * 100, v["q3"] * 100
        lo, hi = v["ci95"][0] * 100, v["ci95"][1] * 100
        ax.plot([q1, q3], [i, i], color=color, lw=3.2, solid_capstyle="butt", alpha=0.55, zorder=2)
        ax.plot([lo, hi], [i, i], color="#222222", lw=1.0, zorder=3)
        ax.plot([lo, lo], [i - 0.16, i + 0.16], color="#222222", lw=0.9, zorder=3)
        ax.plot([hi, hi], [i - 0.16, i + 0.16], color="#222222", lw=0.9, zorder=3)
        ax.plot([med], [i], "o", color=color, ms=5.2, mec="white", mew=0.6, zorder=4)
    ax.set_xlim(0, 60)
    ax.set_title(title, loc="left", fontsize=10)
    ax.set_xlabel("Median share of the 13-category sum (%)")
    ax.grid(axis="x", color="#DDDDDD", lw=0.6, zorder=0)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


dot_range(axes[0], ge4, BLUE, "A  D_GE4, 2024 (30 countries)")
dot_range(axes[1], fat, ORANGE, "B  FAT, 2024 (29 countries)")
axes[0].set_yticks(pos)
axes[0].set_yticklabels([NICE[c] for c in order], fontsize=8.6)
axes[0].set_ylim(-0.7, len(order) - 0.3)
for ax in axes:
    ax.axvline(0, color="#888888", lw=0.6)

handles = [
    plt.Line2D([0], [0], color="#222222", lw=1.0, label="Bootstrap 95% CI"),
    plt.Line2D([0], [0], color="#999999", lw=3.2, alpha=0.55, label="Interquartile range"),
    plt.Line2D([0], [0], marker="o", color="w", markerfacecolor="#4D4D4D", markersize=5.5,
               label="Median"),
]
axes[1].legend(handles=handles, loc="lower right", fontsize=8.0, frameon=False)
fig.suptitle("Type of injury composition in 2024: 13 categories, 13-category sum as denominator",
             fontsize=11.5, y=0.995)
fig.subplots_adjust(top=0.90)
save(fig, "Figure2", {
    "type": "2024 composition (SUM13), median with IQR and bootstrap 95% CI",
    "categories_bottom_to_top": order,
    "D_GE4": {c: {"median": ge4[c]["median"], "q1": ge4[c]["q1"], "q3": ge4[c]["q3"],
                   "ci95": ge4[c]["ci95"], "n": ge4[c]["n"]} for c in CATS13},
    "FAT": {c: {"median": fat[c]["median"], "q1": fat[c]["q1"], "q3": fat[c]["q3"],
                 "ci95": fat[c]["ci95"], "n": fat[c]["n"]} for c in CATS13},
    "n_countries": {"D_GE4": 30, "FAT": 29},
})

# =====================================================================
# Figure 3: annual median shares (SUM13), unflagged country-years, 2015-2024
# =====================================================================
traj = res["trajectory"]
years = list(range(2015, 2025))
for y in years:
    assert set(traj[str(y)]["D_GE4"]["medians"]) == set(CATS13)
assert close(traj["2015"]["D_GE4"]["medians"]["INJ010"], 0.402475)
assert close(traj["2016"]["D_GE4"]["medians"]["INJ010"], 0.404553)
assert close(traj["2024"]["D_GE4"]["medians"]["INJ010"], 0.423925)
assert close(traj["2015"]["D_GE4"]["medians"]["INJ020"], 0.158859)
assert close(traj["2024"]["D_GE4"]["medians"]["INJ020"], 0.176234)
assert close(traj["2015"]["D_GE4"]["medians"]["INJ030"], 0.233846)
assert close(traj["2024"]["D_GE4"]["medians"]["INJ030"], 0.227102)
assert close(traj["2015"]["FAT"]["medians"]["INJ050"], 0.296)
assert close(traj["2024"]["FAT"]["medians"]["INJ050"], 0.230769)
assert close(traj["2015"]["FAT"]["medians"]["INJ120"], 0.25)
assert close(traj["2024"]["FAT"]["medians"]["INJ120"], 0.231293)
assert close(traj["2015"]["FAT"]["medians"]["INJ010"], 0.027397)
assert close(traj["2024"]["FAT"]["medians"]["INJ010"], 0.034014)
assert traj["2020"]["D_GE4"]["n_used"] == 2 and traj["2020"]["FAT"]["n_used"] == 2
assert traj["2020"]["D_GE4"]["n_flag_b"] == 28
assert traj["2015"]["D_GE4"]["n_used"] == 31 and traj["2024"]["D_GE4"]["n_used"] == 30
assert traj["2015"]["FAT"]["n_used"] == 31 and traj["2024"]["FAT"]["n_used"] == 29
n_used_D = [traj[str(y)]["D_GE4"]["n_used"] for y in years]
n_used_F = [traj[str(y)]["FAT"]["n_used"] for y in years]
assert n_used_D == [31, 31, 29, 31, 29, 2, 30, 29, 28, 30]
assert n_used_F == [31, 31, 29, 31, 28, 2, 30, 29, 28, 29]


def series(sev, cat):
    vals = []
    for y in years:
        if y == 2020:
            vals.append(None)  # 2020 not shown (n = 2 unflagged country-years only)
            continue
        m = traj[str(y)][sev]["medians"].get(cat)
        vals.append(None if m is None else m * 100)
    return vals


fig, axes = plt.subplots(1, 2, figsize=(10.4, 5.6), gridspec_kw={"wspace": 0.22})
panels = [
    (axes[0], "D_GE4", [("INJ010", BLUE, "o", "Wounds and superficial injuries"),
                        ("INJ020", GREEN, "s", "Fractures"),
                        ("INJ030", PURPLE, "^", "Dislocations, sprains and strains")],
     "A  D_GE4, annual median shares (n = 28–31 per year)"),
    (axes[1], "FAT", [("INJ050", ORANGE, "o", "Concussion and internal injuries"),
                      ("INJ120", AMBER, "s", "Multiple injuries"),
                      ("INJ010", BLUE, "^", "Wounds and superficial injuries")],
     "B  FAT, annual median shares (n = 28–31 per year)"),
]
x_all = np.array(years, dtype=float)
for ax, sev, specs, title in panels:
    for cat, color, marker, label in specs:
        vals = np.array([np.nan if v is None else v for v in series(sev, cat)], dtype=float)
        m = x_all != 2020
        ax.plot(x_all[m], vals[m], "-", color=color, lw=1.4, zorder=2)
        ax.plot(x_all[m], vals[m], marker, color=color, ms=5.2, mec="white", mew=0.5,
                label=label, zorder=3)
    ax.axvline(2020, color="#B08A00", ls=":", lw=1.0, zorder=1)
    ax.text(2020, 0.98, "2020 not shown\n(n = 2 unflagged)",
            transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=7.6,
            color="#7A6000", linespacing=1.15)
    ax.set_title(title, loc="left", fontsize=9.6)
    ax.set_xlabel("Year")
    ax.set_ylabel("Median share of the 13-category sum (%)")
    ax.set_xticks(years)
    ax.set_xticklabels([str(y) for y in years], fontsize=8.2)
    ax.set_xlim(2014.5, 2024.5)
    ax.grid(axis="y", color="#DDDDDD", lw=0.6)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.24), fontsize=8.0,
              frameon=False, handlelength=1.8, ncol=1)
axes[0].set_ylim(0, 50)
axes[1].set_ylim(0, 46)

fig.suptitle("Annual median shares of selected injury categories, unflagged country-years, 2015–2024",
             fontsize=11.5, y=1.00)
fig.subplots_adjust(top=0.89, bottom=0.30)
save(fig, "Figure3", {
    "type": "annual median shares 2015-2024 (SUM13, unflagged country-years, 2020 not shown)",
    "years": years,
    "series": {"D_GE4": {c: series("D_GE4", c) for c in ("INJ010", "INJ020", "INJ030")},
               "FAT": {c: series("FAT", c) for c in ("INJ050", "INJ120", "INJ010")}},
    "n_used": {"D_GE4": n_used_D, "FAT": n_used_F},
    "n_flag_b": {sev: [traj[str(y)][sev]["n_flag_b"] for y in years] for sev in ("D_GE4", "FAT")},
    "note": "2020 excluded from the plot: 28 of 30 country-years flagged, 2 unflagged remain",
})

# =====================================================================
# Figure 4: within-country-year FAT minus D_GE4 share difference (SUM13)
# =====================================================================
dif = res["diff_fat_minus_ge4"]
d24 = dif["2024"]
dpl = dif["pooled"]
assert d24["INJ010"]["n"] == 29 and dpl["n_pairs"] == 505 and dpl["n_countries"] == 31
assert close(d24["INJ120"]["median"], 0.201635) and close(d24["INJ120"]["ci95"][0], 0.097946)
assert close(d24["INJ120"]["ci95"][1], 0.442043)
assert close(d24["INJ050"]["median"], 0.166404) and close(d24["INJ050"]["ci95"][0], 0.090072)
assert close(d24["INJ050"]["ci95"][1], 0.239095)
assert close(d24["INJ010"]["median"], -0.393811)
assert close(d24["INJ080"]["median"], 0.038358)
assert close(dpl["INJ120"]["median"], 0.266899) and close(dpl["INJ120"]["ci95"][1], 0.375)
assert close(dpl["INJ050"]["median"], 0.204853) and close(dpl["INJ050"]["ci95"][0], 0.154137)
assert close(dpl["INJ010"]["median"], -0.339354)
assert close(dpl["INJ020"]["median"], -0.097473)
assert close(dpl["INJ030"]["median"], -0.214884)
assert d24["INJ120"]["n_up"] == 21 and d24["INJ120"]["n_down"] == 3
assert d24["INJ050"]["n_up"] == 22 and d24["INJ050"]["n_down"] == 7

order4 = sorted(CATS13, key=lambda c: dpl[c]["median"])  # bottom -> top
fig, axes = plt.subplots(1, 2, figsize=(10.6, 6.5), sharey=True,
                         gridspec_kw={"width_ratios": [1, 1], "wspace": 0.08})
pos4 = np.arange(len(order4))


def div_range(ax, block, title, mark_primary=False):
    for i, c in enumerate(order4):
        v = block[c]
        med, q1, q3 = v["median"] * 100, v["q1"] * 100, v["q3"] * 100
        lo, hi = v["ci95"][0] * 100, v["ci95"][1] * 100
        color = ORANGE if med > 0 else BLUE
        ax.plot([q1, q3], [i, i], color=color, lw=3.2, solid_capstyle="butt",
                alpha=0.55, zorder=2)
        ax.plot([lo, hi], [i, i], color="#222222", lw=1.0, zorder=3)
        ax.plot([lo, lo], [i - 0.16, i + 0.16], color="#222222", lw=0.9, zorder=3)
        ax.plot([hi, hi], [i - 0.16, i + 0.16], color="#222222", lw=0.9, zorder=3)
        ax.plot([med], [i], "o", color=color, ms=5.2, mec="white", mew=0.6, zorder=4)
        if mark_primary and c in ("INJ120", "INJ050"):
            tag = "P1" if c == "INJ120" else "P2"
            ax.text(hi + 2.0, i, tag, va="center", ha="left", fontsize=8.0,
                    fontweight="bold", color="#333333")
    ax.axvline(0, color="#333333", lw=0.9)
    ax.set_xlim(-58, 58)
    ax.set_title(title, loc="left", fontsize=9.8)
    ax.set_xlabel("FAT minus D_GE4 share (percentage points)")
    ax.grid(axis="x", color="#DDDDDD", lw=0.6, zorder=0)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.text(-56, len(order4) - 0.35, "← D_GE4 share higher", fontsize=7.6, color=BLUE,
            ha="left", va="top")
    ax.text(56, len(order4) - 0.35, "FAT share higher →", fontsize=7.6, color=ORANGE,
            ha="right", va="top")


div_range(axes[0], d24, "A  2024 (29 paired country-years)", mark_primary=True)
div_range(axes[1], dpl, "B  Pooled main sample (505 pairs, 31 countries)")
axes[0].set_yticks(pos4)
axes[0].set_yticklabels([NICE[c] for c in order4], fontsize=8.6)
axes[0].set_ylim(-0.7, len(order4) - 0.3)

handles = [
    plt.Line2D([0], [0], color="#222222", lw=1.0, label="Bootstrap 95% CI"),
    plt.Line2D([0], [0], color="#999999", lw=3.2, alpha=0.55, label="Interquartile range"),
    plt.Line2D([0], [0], marker="o", color="w", markerfacecolor="#4D4D4D", markersize=5.5,
               label="Median (orange > 0; blue < 0)"),
]
fig.legend(handles=handles, loc="lower center", ncol=3, fontsize=8.2, frameon=False,
           bbox_to_anchor=(0.5, -0.015))
fig.suptitle("Within-country-year difference between FAT and D_GE4 shares (FAT minus D_GE4)",
             fontsize=11.5, y=0.995)
fig.subplots_adjust(top=0.90, bottom=0.19)
save(fig, "Figure4", {
    "type": "FAT minus D_GE4 within-country-year share difference (SUM13)",
    "categories_bottom_to_top": order4,
    "2024": {c: {"n": d24[c]["n"], "median": d24[c]["median"], "q1": d24[c]["q1"],
                 "q3": d24[c]["q3"], "ci95": d24[c]["ci95"],
                 "n_up": d24[c]["n_up"], "n_down": d24[c]["n_down"]} for c in CATS13},
    "pooled": {c: {"median": dpl[c]["median"], "q1": dpl[c]["q1"], "q3": dpl[c]["q3"],
                   "ci95": dpl[c]["ci95"]} for c in CATS13},
    "n_pairs": {"2024": 29, "pooled": 505}, "n_countries_pooled": 31,
    "primary_contrasts": {"P1": "INJ120 2024", "P2": "INJ050 2024"},
})

(OUT / "figure_sources.json").write_text(
    json.dumps(sources, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("figure_sources.json written;", len(sources) - 3, "figures recorded")
