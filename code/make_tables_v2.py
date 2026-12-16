"""v2 tables (after review R1) -> results/tables_v2.md ; v2 Fig. 2 (panel-size curve) -> figures/fig2_panelsize.*
Table 1: levels, 'reliability reference' (Spearman-Brown) and sqrt bound, crossed-bootstrap intervals for L2/L3/L3-L2.
Table 2: independent three-panel decision test + fair top-1/regret. Table 3: RQ3 LMM + binomial GLM robustness."""
import os,json,numpy as np,matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
B=os.path.join(os.path.dirname(__file__),".."); R=os.path.join(B,"results"); FG=os.path.join(B,"figures")
L=lambda f:json.load(open(os.path.join(R,f)))
res={**L("vcc2018_rq12.json"),**L("vcc2020_rq12.json")}; ci={**L("vcc2018_ci_cluster.json"),**L("vcc2020_ci_cluster.json")}
r1={**L("r1_vcc2018.json"),**L("r1_vcc2020.json")}; rb=L("r1b.json"); q3=L("vcc2018_rq3.json")
ENC=[("ge2e","GE2E"),("ecapa","ECAPA"),("wespeaker","ResNet34"),("xvector","x-vector")]
order=["VCC2020-en-intra","VCC2020-en-cross","VCC2020-ja-intra","VCC2020-ja-cross","VCC2018-HUB","VCC2018-SPO"]
NM={"VCC2020-en-intra":"2020 EN intra","VCC2020-en-cross":"2020 EN cross","VCC2020-ja-intra":"2020 JA intra","VCC2020-ja-cross":"2020 JA cross","VCC2018-HUB":"2018 HUB","VCC2018-SPO":"2018 SPOKE"}
f2=lambda v:f"{v:.2f}"
o=["Table 1. Spearman agreement between embedding scores and listener 'same' shares by level. Intervals: system bootstrap (L1) and crossed system x condition bootstrap (L2, L3, L3-L2), 95%. Reference rows: estimated full-panel reliability (Spearman-Brown corrected half-panel agreement) and, in brackets, its square root, the approximate upper bound for an error-free predictor.\n",
   "| Data | Encoder | System (L1) | Pooled cells (L2) | Within condition (L3) | L3 - L2 |","|-|-|-|-|-|-|"]
for d in order:
    c=res[d]["ceiling"]; sb=lambda lv:f"{c[lv]['spearman_brown']:.2f} [{np.sqrt(c[lv]['spearman_brown']):.2f}]"
    o.append(f"| {NM[d]} | Listener reliability | {sb('L1_system')} | {sb('L2_cell')} | {sb('L3_within')} | |")
    for e,n in ENC:
        x=res[d]["enc"][e]; k=ci[d][e]; cb=r1[d]["crossed_bootstrap"][e]
        o.append(f"| | {n} | {x['L1_system']['rho']:.2f} [{k['L1_system'][0]:.2f}, {k['L1_system'][1]:.2f}] | {x['L2_cell']['rho']:.2f} [{cb['L2'][0]:.2f}, {cb['L2'][1]:.2f}] | {x['L3_within']['rho']:.2f} [{cb['L3'][0]:.2f}, {cb['L3'][1]:.2f}] | {x['L3_minus_L2']['est']:+.3f} [{cb['D'][0]:+.2f}, {cb['D'][1]:+.2f}] |")
o+=["\nTable 2. Within-condition decisions judged against an independent listener panel. Listeners were split into thirds (100 random splits x 3 role rotations): panel A selected the clearly different pairs, panel B made the listener decision and panel C served as reference for both listener panel B and the encoders. Agreement = share of selected pairs decided as panel C decided; Delta = panel B minus encoder (95% condition-bootstrap interval; Holm-adjusted p over four encoders). Regret: 'same'-share loss of the chosen system, judged by a held-out half panel, for picks made by the other half panel or by the encoder (lower is better).\n",
    "| Data | Pairs selected (mean) | Ratings per cell in panel B | Rater | Agreement with panel C | Delta (B - encoder) | Holm p | Top-1 / top-3 | Regret |","|-|-|-|-|-|-|-|-|-|"]
for d in order:
    r=r1[d]; fr=r["fair_top1_regret"]["human"]; rpc=r["panel_size_curve"]["1.0"]["ratings_per_cell"]
    o.append(f"| {NM[d]} | {r['selected_pairs_mean']:.0f} of {r['pairs_total']} | {rpc:.1f} | Listener panel B | {r['A_human_panelB']:.3f} [{r['A_human_ci'][0]:.3f}, {r['A_human_ci'][1]:.3f}] | | | {fr['top1']:.2f} / {fr['top3']:.2f} | {fr['regret']:.3f} |")
    for e,n in ENC:
        t=r["three_panel"][e]; fe=r["fair_top1_regret"][e]
        o.append(f"| | | | {n} | {t['A_encoder']:.3f} [{t['ci'][0]:.3f}, {t['ci'][1]:.3f}] | {t['delta']:+.3f} [{t['delta_ci'][0]:+.3f}, {t['delta_ci'][1]:+.3f}] | {t['p_holm']:.3f} | {fe['top1']:.2f} / {fe['top3']:.2f} | {fe['regret']:.3f} |")
g=rb["rq3_robust"]
o+=["\nTable 3. VCC 2018 residual models (576 cells). AIC of nested fixed-effects models (m1 target score, cross-gender, task; m2 + source score; m3 + prosody; m4 + MOS) and leave-one-system-out R². Standardised coefficients of m4: linear mixed model on logit 'same' share (LMM, SE) and binomial GLM with system and target fixed effects and system-clustered SE (GLM, SE).\n",
    "| Encoder | AIC m1 / m2 / m3 / m4 | LOSO R² m1 / m2 / m3 / m4 | Model | Target score | Source score | abs ΔF0 median | abs log duration ratio | ΔF0 range | MOS |","|-|-|-|-|-|-|-|-|-|-|"]
for e,n in ENC:
    r=q3[e]; c=r["m4"]["coef"]; gl=g[e]["glm_fe_cluster"]
    aic=" / ".join("%.0f"%r[m]["aic_fixed_effects"] for m in ["m1","m2","m3","m4"]); r2=" / ".join("%.2f"%r[m]["loso_r2"] for m in ["m1","m2","m3","m4"])
    keys=["z_e_"+e,"z_s_"+e,"z_df0","z_ldur","z_drange","z_mos"]
    o.append(f"| {n} | {aic} | {r2} | LMM | "+" | ".join(f"{c[k][0]:+.2f} ({c[k][1]:.2f})" for k in keys)+" |")
    o.append(f"| | | | GLM | "+" | ".join(f"{gl[k][0]:+.2f} ({gl[k][1]:.2f})" for k in keys)+" |")
open(os.path.join(R,"tables_v2.md"),"w",encoding="utf-8").write("\n".join(o)); print("\n".join(o))
# Fig. 2 panel-size curve
plt.rcParams.update({"font.size":8,"font.family":"serif","figure.dpi":200})
DS=["VCC2020-en-intra","VCC2020-en-cross","VCC2018-HUB","VCC2018-SPO"]
fig,ax=plt.subplots(1,4,figsize=(7,2.2),sharey=True)
for a,d in zip(ax,DS):
    cv=r1[d]["panel_size_curve"]; x=[cv[k]["ratings_per_cell"] for k in cv]; y=[cv[k]["agreement"] for k in cv]
    a.plot(x,y,"ko-",ms=2.5,lw=1,label="Listener panel B (subsampled)")
    for (e,n),ls in zip(ENC,["-","--","-.",":"]): a.axhline(r1[d]["three_panel"][e]["A_encoder"],ls=ls,lw=0.9,label=n,color="C%d"%ENC.index((e,n)))
    a.set_xscale("log"); a.set_xticks([0.5,1,2,4,8]); a.set_xticklabels(["0.5","1","2","4","8"]); a.minorticks_off(); a.set_xlim(0.45,11); a.set_xlabel("Ratings per cell (panel B)"); a.set_title(NM[d],fontsize=8); a.axhline(0.5,color="grey",lw=0.5,ls=":")
ax[0].set_ylabel("Agreement with panel C"); h_,l_=ax[0].get_legend_handles_labels(); fig.legend(h_,l_,loc="upper center",ncol=5,fontsize=7,frameon=False)
plt.tight_layout(rect=(0,0,1,0.88)); plt.savefig(os.path.join(FG,"fig2_panelsize.pdf")); plt.savefig(os.path.join(FG,"fig2_panelsize.png"))
