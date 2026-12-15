"""Figures from results/*.json. Fig1 agreement by level vs listener ceiling; Fig2 abstention coverage-accuracy; Fig3 within-condition example."""
import os,json,numpy as np,pandas as pd,matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
B=os.path.join(os.path.dirname(__file__),".."); R=os.path.join(B,"results"); F=os.path.join(B,"figures"); os.makedirs(F,exist_ok=True)
plt.rcParams.update({"font.size":8,"font.family":"serif","figure.dpi":200})
ENC=["ge2e","ecapa","wespeaker","xvector"]; LAB={"ge2e":"GE2E","ecapa":"ECAPA","wespeaker":"ResNet34","xvector":"x-vector"}
res={}
for f in ["vcc2018_rq12.json","vcc2020_rq12.json"]:
    p=os.path.join(R,f)
    if os.path.exists(p): res.update(json.load(open(p)))
CI={}
for f in ["vcc2018_ci_cluster.json","vcc2020_ci_cluster.json"]:
    p=os.path.join(R,f)
    if os.path.exists(p): CI.update(json.load(open(p)))
DS=[d for d in ["VCC2020-en-intra","VCC2020-en-cross","VCC2018-HUB","VCC2018-SPO"] if d in res]
LV=[("L1_system","System"),("L2_cell","Pooled cells"),("L3_within","Within condition")]
fig,ax=plt.subplots(1,len(DS),figsize=(7,2.3),sharey=True)
for a,ds in zip(np.atleast_1d(ax),DS):
    r=res[ds]; x=np.arange(3); w=0.18
    for k,e in enumerate(ENC):
        v=[r["enc"][e][lv]["rho"] for lv,_ in LV]; lo=[CI[ds][e][lv][0] for lv,_ in LV]; hi=[CI[ds][e][lv][1] for lv,_ in LV]
        a.bar(x+(k-1.5)*w,v,w,label=LAB[e],yerr=[np.clip(np.array(v)-lo,0,None),np.clip(np.array(hi)-v,0,None)],capsize=1,error_kw={"lw":0.5})
    a.plot(x,[r["ceiling"][lv]["spearman_brown"] for lv,_ in LV],"k_",ms=18,mew=1.5,label="Listener ceiling")
    a.set_xticks(x); a.set_xticklabels([l for _,l in LV],rotation=20); a.set_title(ds,fontsize=8); a.axhline(0,color="grey",lw=0.5)
np.atleast_1d(ax)[0].set_ylabel("Spearman rho"); h_,l_=np.atleast_1d(ax)[0].get_legend_handles_labels(); fig.legend(h_,l_,loc="upper center",ncol=5,fontsize=7,frameon=False)
plt.tight_layout(rect=(0,0,1,0.9)); plt.savefig(os.path.join(F,"fig1_levels.pdf")); plt.savefig(os.path.join(F,"fig1_levels.png"))
fig,ax=plt.subplots(1,len(DS),figsize=(7,2.1),sharey=True)
for a,ds in zip(np.atleast_1d(ax),DS):
    r=res[ds]
    for e in ENC:
        sw=r["dec"][e]["sweep"]; cv=[sw[k]["coverage"] for k in sw]; ac=[sw[k]["accuracy"] for k in sw]
        a.plot(cv,ac,"o-",ms=2,lw=0.8,label=LAB[e])
    a.axhline(r["half_split_decision_agreement"],color="k",ls="--",lw=0.8,label="Half-panel listeners")
    a.axhline(0.5,color="grey",ls=":",lw=0.6); a.set_xlabel("Coverage"); a.set_title(ds,fontsize=8); a.set_xlim(0,1.02)
np.atleast_1d(ax)[0].set_ylabel("Decision agreement"); h_,l_=np.atleast_1d(ax)[0].get_legend_handles_labels(); fig.legend(h_,l_,loc="upper center",ncol=5,fontsize=7,frameon=False)
plt.tight_layout(rect=(0,0,1,0.88)); plt.savefig(os.path.join(F,"fig2_abstention.pdf")); plt.savefig(os.path.join(F,"fig2_abstention.png"))
# Fig3: pooled vs within for one encoder in VCC2018-HUB (or first dataset)
ds="VCC2018-HUB" if "VCC2018-HUB" in res else DS[0]; pref="vcc2018" if ds.startswith("VCC2018") else "vcc2020"
c=pd.read_csv(os.path.join(B,"features",f"cells_{pref}.csv")); c=c[c.dataset==ds]
fig,ax=plt.subplots(1,2,figsize=(6,2.4))
ax[0].scatter(c.e_ecapa,c.h,s=4,c=c.cross_gender,cmap="coolwarm",alpha=0.7); ax[0].set_xlabel("ECAPA cosine to target"); ax[0].set_ylabel("Listener 'same' share"); ax[0].set_title("All cells (colour: cross-gender)",fontsize=8)
conds=c.groupby("cond").h.std().sort_values().index[-4:]
for cd in conds:
    g=c[c.cond==cd]; ax[1].plot(g.e_ecapa-g.e_ecapa.mean(),g.h-g.h.mean(),"o",ms=2.5,label=cd.split("|",1)[1].replace("VCC2",""))
ax[1].set_xlabel("ECAPA cosine (centred within condition)"); ax[1].set_ylabel("Listener share (centred)"); ax[1].set_title("Within four conditions",fontsize=8); ax[1].legend(fontsize=5)
plt.tight_layout(); plt.savefig(os.path.join(F,"fig3_example.pdf")); plt.savefig(os.path.join(F,"fig3_example.png"))
print("figs",os.listdir(F))
