"""Cluster bootstrap CIs (deviation from plan, see Appendix A): listener resampling attenuates rho, so intervals for
L1 resample systems and L2/L3 resample conditions (source-target pairs). usage: python ci_cluster.py <prefix>"""
import sys,os,json,numpy as np,pandas as pd
from scipy.stats import spearmanr
B=os.path.join(os.path.dirname(__file__),".."); p=sys.argv[1]; rng=np.random.default_rng(7)
ce=pd.read_csv(os.path.join(B,"features",f"cells_{p}.csv")); ENC=[e for e in ["ge2e","ecapa","wespeaker","xvector"] if f"e_{e}" in ce]
def sp(a,b):
    if len(a)<4 or np.std(a)==0 or np.std(b)==0: return np.nan
    return spearmanr(a,b).statistic
out={}
for ds,c in ce.groupby("dataset"):
    out[ds]={}
    conds=c.cond.unique(); G={k:g for k,g in c.groupby("cond")}; S={k:g for k,g in c.groupby("sys")}
    syss=c.sys.unique()
    for e in ENC:
        L1=[];L2=[];L3=[];D=[]
        for b in range(2000):
            ss=rng.choice(syss,len(syss)); m=pd.concat([S[s] for s in ss])
            # system means over resampled systems (duplicates count as separate systems)
            hs=[S[s].h.mean() for s in ss]; es=[S[s][f"e_{e}"].mean() for s in ss]; L1.append(sp(np.array(hs),np.array(es)))
            cs=rng.choice(conds,len(conds)); d=pd.concat([G[k] for k in cs]); l2=sp(d.h.values,d[f"e_{e}"].values)
            z=[np.arctanh(np.clip(sp(G[k].h.values,G[k][f"e_{e}"].values),-0.999,0.999)) for k in cs]; l3=np.tanh(np.nanmean(z))
            L2.append(l2);L3.append(l3);D.append(l3-l2)
        q=lambda v:[float(np.nanpercentile(v,2.5)),float(np.nanpercentile(v,97.5))]
        out[ds][e]={"L1_system":q(L1),"L2_cell":q(L2),"L3_within":q(L3),"L3_minus_L2":q(D)}
    print(ds,{e:{k:[round(x,2) for x in v] for k,v in out[ds][e].items()} for e in ENC},flush=True)
json.dump(out,open(os.path.join(B,"results",f"{p}_ci_cluster.json"),"w"),indent=1)
