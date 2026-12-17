"""Fig. 1 (post hoc): Delta A under independent vs circular pair selection.
Values from results/r2_vcc2020.json, r2_vcc2018.json.
Data and computation are unchanged; only the drawing differs.

JASA single column (3.4 in wide), all text >= 8 pt, serif, readable in grayscale
(hollow circle vs filled diamond + colour), no legend/data overlap.

Usage: python make_fig1.py <BASE_DIR>
"""
import json, os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter, FixedLocator

B = sys.argv[1]
R = os.path.join(B, "results")
OUT = os.path.join(B, "figures")
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    # STIXGeneral ships with matplotlib (Times-like) -> same look on any machine
    "font.serif": ["Times New Roman", "Times", "Nimbus Roman", "Liberation Serif", "STIXGeneral", "DejaVu Serif"],
    "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.major.size": 3, "xtick.direction": "out",
    "mathtext.fontset": "stix", "axes.unicode_minus": True,
    "pdf.fonttype": 42, "ps.fonttype": 42,
})

# ---------------------------------------------------------------- data (unchanged)
J = {**json.load(open(os.path.join(R, "r2_vcc2020.json"), encoding="utf-8")),
     **json.load(open(os.path.join(R, "r2_vcc2018.json"), encoding="utf-8"))}
DS = [("VCC2020-en-intra", "2020 EN intra"), ("VCC2020-en-cross", "2020 EN cross"),
      ("VCC2020-ja-intra", "2020 JA intra"), ("VCC2020-ja-cross", "2020 JA cross"),
      ("VCC2018-HUB", "2018 Hub"), ("VCC2018-SPO", "2018 Spoke")]
EN = [("cent_ge2e", "GE2E"), ("cent_ecapa", "ECAPA"), ("cent_wespeaker", "ResNet34"), ("cent_xvector", "x-vector")]
rows = []
for k, lab in DS:
    v = J[k]; c = v["circular_same_panels"]
    for e, el in EN:
        ind = v["A_human"] - v["scores"][e]["A"]; cir = c["A_human"] - c[e]
        rows.append((lab, el, ind, cir))
json.dump([dict(data=a, encoder=b, deltaA_independent=round(c, 4), deltaA_circular=round(d, 4)) for a, b, c, d in rows],
          open(os.path.join(OUT, "fig1_values.json"), "w"), indent=1)

# ---------------------------------------------------------------- style
C_IND, C_CIR = "#0072B2", "#D55E00"      # Okabe-Ito blue / vermillion (colour-blind safe)
FW, FH = 3.4, 4.6
L, RT, T, BT = 0.19, 0.745, 0.93, 0.125
GAP = 0.5

fig, ax = plt.subplots(figsize=(FW, FH))
fig.subplots_adjust(left=L, right=RT, top=T, bottom=BT)

# x range from the data (zero kept far enough from the left edge for the direction label)
vals = [r[2] for r in rows] + [r[3] for r in rows]
lo = min(-0.10, -0.02 * np.ceil((-min(vals) + 0.005) / 0.02))
hi = max(0.12, 0.02 * np.ceil((max(vals) + 0.005) / 0.02))
ax.set_xlim(lo, hi)

ax.set_axisbelow(True)
ax.xaxis.grid(True, color="0.86", lw=0.4)
ax.axvline(0, color="0.15", lw=0.7, ls=(0, (3, 2)), zorder=1)

# rows: four encoders per data set, alternating grey band, data label on the right
y = 0.0; yt = []; yl = []
for gi, (k, lab) in enumerate(DS):
    top = y
    for r in [r for r in rows if r[0] == lab]:
        ax.plot([r[2], r[3]], [y, y], color="0.45", lw=0.9, zorder=2, solid_capstyle="butt")
        ax.scatter(r[2], y, s=24, marker="o", facecolor="white", edgecolor=C_IND, linewidth=1.1, zorder=4)
        ax.scatter(r[3], y, s=22, marker="D", facecolor=C_CIR, edgecolor="0.15", linewidth=0.4, zorder=5)
        yt.append(y); yl.append(r[1]); y += 1.0
    bot = y - 1.0
    if gi % 2 == 0:
        ax.axhspan(top - 0.5, bot + 0.5, color="0.92", lw=0, zorder=-1)
    ax.text(1.04, (top + bot) / 2, lab, transform=ax.get_yaxis_transform(), ha="left", va="center", fontweight="bold")
    y += GAP
ymax = y - GAP

ax.set_ylim(ymax - 0.5, -3.3)             # top strip (y < -0.5) is reserved for the direction labels
ax.set_yticks(yt); ax.set_yticklabels(yl); ax.tick_params(axis="y", length=0, pad=4)
major = [v for v in np.arange(-0.24, 0.48, 0.08) if lo - 1e-9 <= v <= hi + 1e-9]
ax.xaxis.set_major_locator(FixedLocator(major))
ax.xaxis.set_minor_locator(FixedLocator([v for v in np.arange(-0.24, 0.48, 0.04) if lo - 1e-9 <= v <= hi + 1e-9]))
ax.tick_params(axis="x", which="minor", length=1.8, width=0.5)
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: "0" if abs(v) < 1e-9 else f"{v:+.2f}".replace("-", "\u2212")))
for s in ["top", "right", "left"]: ax.spines[s].set_visible(False)
ax.set_xlabel(r"$\Delta A$ = agreement of panel B" + "\n" + r"$-$ agreement of encoder", linespacing=1.15)

# direction labels (above the first data set, never on top of data)
ax.text(-0.004, -1.9, "$\\leftarrow$ encoder\nmore consistent", ha="right", va="center", color="0.15", linespacing=1.05)
ax.text(+0.004, -1.9, "panel B $\\rightarrow$\nmore consistent", ha="left", va="center", color="0.15", linespacing=1.05)

# legend centred above the axes
h = [Line2D([], [], marker="o", ls="", mfc="white", mec=C_IND, mew=1.1, ms=5.2, label="Independent (A)"),
     Line2D([], [], marker="D", ls="", mfc=C_CIR, mec="0.15", mew=0.4, ms=4.6, label="Circular (A, B, C)")]
ax.legend(handles=h, loc="lower center", bbox_to_anchor=(0.5, 1.005), ncol=2, frameon=False,
          handletextpad=0.2, columnspacing=1.0, borderaxespad=0.2)

for ext in ("pdf", "png"):
    fig.savefig(os.path.join(OUT, "Figure1." + ext), dpi=600 if ext == "png" else None)

n_c = sum(r[3] > 0 for r in rows); n_i = sum(r[2] > 0 for r in rows); sh = [r[3] - r[2] for r in rows]
print("panel B ahead circular", n_c, "independent", n_i, "shift range", round(min(sh), 4), round(max(sh), 4))
