"""Markdown tables from results json -> results/tables.md"""
import os,json
B=os.path.join(os.path.dirname(__file__),".."); R=os.path.join(B,"results")
L=lambda f:json.load(open(os.path.join(R,f))) if os.path.exists(os.path.join(R,f)) else {}
res={**L("vcc2018_rq12.json"),**L("vcc2020_rq12.json")}; ci={**L("vcc2018_ci_cluster.json"),**L("vcc2020_ci_cluster.json")}
ENC=[("ge2e","GE2E"),("ecapa","ECAPA"),("wespeaker","ResNet34"),("xvector","x-vector")]
order=[d for d in ["VCC2020-en-intra","VCC2020-en-cross","VCC2020-ja-intra","VCC2020-ja-cross","VCC2018-HUB","VCC2018-SPO"] if d in res]
o=["Table 1. Spearman agreement between embedding scores and listener 'same' shares by level (95% cluster-bootstrap interval). Ceiling = Spearman-Brown corrected agreement between listener half-panels.\n",
   "| Data | Encoder | System (L1) | Pooled cells (L2) | Within condition (L3) | L3 - L2 |","|-|-|-|-|-|-|"]
for d in order:
    r=res[d]; c=r["ceiling"]
    o.append(f"| {d} | Listener ceiling | {c['L1_system']['spearman_brown']:.2f} | {c['L2_cell']['spearman_brown']:.2f} | {c['L3_within']['spearman_brown']:.2f} | |")
    for e,n in ENC:
        x=r["enc"][e]; k=ci[d][e]
        f=lambda lv:f"{x[lv]['rho']:.2f} [{k[lv][0]:.2f}, {k[lv][1]:.2f}]"
        o.append(f"| | {n} | {f('L1_system')} | {f('L2_cell')} | {f('L3_within')} | {x['L3_minus_L2']['est']:+.3f} [{k['L3_minus_L2'][0]:.2f}, {k['L3_minus_L2'][1]:.2f}] |")
o+=["\nTable 2. Within-condition decisions on listener-resolved pairs. Agreement = same sign as listeners (95% interval over conditions); by listener gap = agreement for |Δh| in 0.1-0.2 / 0.2-0.3 / ≥0.3; top-1 and regret per condition.\n",
    "| Data | Resolved pairs | Rater | Agreement | By listener gap | Top-1 | Regret |","|-|-|-|-|-|-|-|"]
for d in order:
    r=res[d]
    o.append(f"| {d} | {r['pairs_resolved']}/{r['pairs_total']} | Listener half-panel | {r['half_split_decision_agreement']:.3f} | | {r['half_split_top1']:.2f} | {r['half_split_regret']:.3f} |")
    for e,n in ENC:
        q=r["dec"][e]; g=q["by_listener_gap"]; gs=" / ".join("-" if v[0] is None else f"{v[0]:.2f} (n={v[1]})" for k,v in g.items() if not k.startswith("[0.0"))
        o.append(f"| | | {n} | {q['agreement']:.3f} [{q['ci'][0]:.3f}, {q['ci'][1]:.3f}] | {gs} | {q['top1']:.2f} | {q['regret_mean']:.3f} |")
q3=L("vcc2018_rq3.json")
if q3:
    o+=["\nTable 3. VCC 2018 residual models (576 cells). Fixed-effects AIC (system and target dummies) and leave-one-system-out R² for nested models; standardised coefficients (SE) of the full model from the linear mixed model.\n",
        "| Encoder | AIC m1 / m2 / m3 / m4 | LOSO R² m1 / m2 / m3 / m4 | Target score | Source score | abs ΔF0 median | abs log duration ratio | ΔF0 range | MOS |","|-|-|-|-|-|-|-|-|-|"]
    for e,n in ENC:
        r=q3[e]; c=r["m4"]["coef"]; g=lambda k:f"{c[k][0]:+.2f} ({c[k][1]:.2f})"
        aic=" / ".join("%.0f"%r[m]["aic_fixed_effects"] for m in ["m1","m2","m3","m4"]); r2=" / ".join("%.2f"%r[m]["loso_r2"] for m in ["m1","m2","m3","m4"])
        cols=[g("z_e_"+e),g("z_s_"+e),g("z_df0"),g("z_ldur"),g("z_drange"),g("z_mos")]
        o.append("| "+n+" | "+aic+" | "+r2+" | "+" | ".join(cols)+" |")
open(os.path.join(R,"tables.md"),"w",encoding="utf-8").write("\n".join(o)); print("\n".join(o[:12]))
