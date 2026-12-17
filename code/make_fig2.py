"""Fig. 2: panel-size curves for all six data sets (values = results/r1_*.json, same as Table S1).
Data and computation are unchanged; only the drawing differs.

JASA two-column width (7.0 in), all text >= 8 pt, serif, encoder lines distinguishable by
line style (not only colour) so the figure survives grayscale printing, legend outside the data area.

Usage: python make_fig2.py <BASE_DIR>
"""
import os, json, sys
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedLocator, FormatStrFormatter

B = sys.argv[1]
R = os.path.join(B, "results")
OUT = os.path.join(B, "figures")
os.makedirs(OUT, exist_ok=True)

r1 = {**json.load(open(os.path.join(R, "r1_vcc2018.json"), encoding="utf-8")),
      **json.load(open(os.path.join(R, "r1_vcc2020.json"), encoding="utf-8"))}
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Times", "Nimbus Roman", "Liberation Serif", "STIXGeneral", "DejaVu Serif"],
    "font.size": 8, "axes.labelsize": 8, "xtick.labelsize": 8, "ytick.labelsize": 8, "legend.fontsize": 8,
    "axes.titlesize": 8.5, "axes.linewidth": 0.6,
    "xtick.major.width": 0.6, "ytick.major.width": 0.6, "xtick.major.size": 3, "ytick.major.size": 3,
    "xtick.direction": "out", "ytick.direction": "out",
    "pdf.fonttype": 42, "ps.fonttype": 42,
})

# Okabe-Ito colours + clearly different dash patterns (colour-blind and grayscale safe)
ENC = [("ge2e", "GE2E", "#0072B2", "-"),
       ("ecapa", "ECAPA", "#D55E00", (0, (5, 2))),
       ("wespeaker", "ResNet34", "#009E73", (0, (5, 1.5, 1, 1.5))),
       ("xvector", "x-vector", "#CC79A7", (0, (1, 1.2)))]
DS = [("VCC2020-en-intra", "2020 EN intra"), ("VCC2020-en-cross", "2020 EN cross"),
      ("VCC2020-ja-intra", "2020 JA intra"), ("VCC2020-ja-cross", "2020 JA cross"),
      ("VCC2018-HUB", "2018 Hub"), ("VCC2018-SPO", "2018 Spoke")]

fig, axs = plt.subplots(2, 3, figsize=(7.0, 3.2), sharey=True, sharex=True)
for i, (a, (k, lab)) in enumerate(zip(axs.flat, DS)):
    cv = r1[k]["panel_size_curve"]; ks = sorted(cv, key=float)
    x = [cv[q]["ratings_per_cell"] for q in ks]; y = [cv[q]["agreement"] for q in ks]
    a.axhline(0.5, color="0.6", lw=0.6, ls=(0, (1, 2)), zorder=0)                    # chance level
    for e, n, c, ls in ENC:
        a.axhline(r1[k]["three_panel"][e]["A_encoder"], color=c, ls=ls, lw=1.4, zorder=2)
    a.plot(x, y, "o-", color="black", ms=3.6, lw=1.5, zorder=5)
    a.set_xscale("log")
    a.xaxis.set_major_locator(FixedLocator([0.5, 1, 2, 4, 8])); a.xaxis.set_major_formatter(FormatStrFormatter("%g"))
    a.minorticks_off(); a.set_xlim(0.45, 12)
    a.set_ylim(0.48, 1.0)
    a.yaxis.set_major_locator(FixedLocator([0.5, 0.6, 0.7, 0.8, 0.9, 1.0])); a.yaxis.set_major_formatter(FormatStrFormatter("%.1f"))
    a.set_title(f"({chr(97 + i)}) {lab}", loc="left", pad=3, fontweight="bold")
    for s in ["top", "right"]: a.spines[s].set_visible(False)
fig.supxlabel("Ratings per cell in panel B", fontsize=8, y=0.015)
fig.supylabel("Agreement with panel C", fontsize=8, x=0.012)

h = [Line2D([], [], color="black", marker="o", ms=3.6, lw=1.5, label="Listener panel B (subsampled)")] + \
    [Line2D([], [], color=c, ls=ls, lw=1.4, label=n) for e, n, c, ls in ENC]
fig.legend(handles=h, loc="upper center", ncol=5, frameon=False, bbox_to_anchor=(0.5, 1.0),
           handlelength=2.6, columnspacing=1.5, handletextpad=0.5)
fig.subplots_adjust(left=0.075, right=0.99, bottom=0.16, top=0.855, wspace=0.07, hspace=0.50)

for ext in ("pdf", "png"):
    fig.savefig(os.path.join(OUT, "Figure2." + ext), dpi=600 if ext == "png" else None)
print({k: [round(r1[k]["panel_size_curve"][q]["agreement"], 3) for q in sorted(r1[k]["panel_size_curve"], key=float)] for k, _ in DS})
