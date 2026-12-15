"""VCC2020: attach embedding scores to trials and build cell table. Writes features/trials_vcc2020.csv, cells_vcc2020.csv"""
import os,numpy as np,pandas as pd
B=os.path.join(os.path.dirname(__file__),"..","features")
ENC=["ge2e","ecapa","wespeaker","xvector"]
files=[l.strip() for l in open(os.path.join(B,"vcc2020_files.txt"),encoding="utf-8-sig") if l.strip()]
key=[os.path.splitext(os.path.basename(f))[0] for f in files]
idx={k:i for i,k in enumerate(key)}
E={}
for e in ENC:
    X=np.load(os.path.join(B,f"vcc2020_{e}.npy")).astype(np.float64); X/=np.linalg.norm(X,axis=1,keepdims=True); E[e]=X
tr=pd.read_csv(os.path.join(B,"vcc2020_trials.csv"))
sim=tr[(tr.q=="sim")&(tr.team.notna())&(~tr.team.isin(["ref","team34"]))].copy()
mos=tr[(tr.q=="mos")&(tr.team.notna())&(~tr.team.isin(["ref","team34"]))].copy()
sim["y"]=(sim.score>=3).astype(int); sim["y4"]=sim.score
miss=[n for n in set(sim.a)|set(sim.b) if n not in idx]; print("missing files",len(miss),miss[:3])
sim=sim[sim.a.isin(idx)&sim.b.isin(idx)]
# centroids
def cen(names,X):
    v=X[[idx[n] for n in names]].mean(0); return v/np.linalg.norm(v)
refs={}
for k in key:
    if k.startswith("ref-"): refs.setdefault(k.split("-")[1].split("_")[0],[]).append(k)
srcs={}
for k in key:
    if k.startswith("team34_"):
        s=k.split("_")[2]; srcs.setdefault(s,[]).append(k)
print("targets",{t:len(v) for t,v in refs.items()}); print("sources",{s:len(v) for s,v in srcs.items()})
for e in ENC:
    X=E[e]
    ia=sim.a.map(idx).values; ib=sim.b.map(idx).values
    sim[f"t_{e}"]=(X[ia]*X[ib]).sum(1)  # trial-level cosine to presented reference
sim["sys"]=sim.team; sim["src"]=sim.source; sim["tgt"]=sim.target
sim["cell"]=sim.lang+"|"+sim.task+"|"+sim.team+"|"+sim.source+"|"+sim.target
sim["cond"]=sim.task+"|"+sim.source+"|"+sim.target
sim["dataset"]="VCC2020-"+sim.lang+"-"+sim.task
cells=sim.groupby("cell").agg(dataset=("dataset","first"),task=("task","first"),sys=("sys","first"),src=("src","first"),tgt=("tgt","first"),cond=("cond","first"),h=("y","mean"),h4=("y4","mean"),n=("y","size")).reset_index()
mos["cell"]=mos.lang+"|"+mos.task+"|"+mos.team+"|"+mos.source+"|"+mos.target
cells=cells.merge(mos.groupby("cell").score.mean().rename("mos"),on="cell",how="left")
# cell-level embedding: converted utterances of the cell vs target/source centroid
byc={}
for k in key:
    if k.startswith("team"):
        try:
            tm,rest=k.split("_",1); tk,rest=rest.split("-",1); tg,sr,u=rest.split("_"); byc.setdefault((tm,tk,tg,sr),[]).append(idx[k])
        except ValueError: pass
for e in ENC:
    X=E[e]; ct={t:cen(v,X) for t,v in refs.items()}; cs={s:cen(v,X) for s,v in srcs.items()}
    et=[];es=[]
    for _,r in cells.iterrows():
        V=X[byc[(r.sys,r.task,r.tgt,r.src)]]
        et.append(float((V@ct[r.tgt]).mean())); es.append(float((V@cs[r.src]).mean()) if r.src in cs else np.nan)
    cells[f"e_{e}"]=et; cells[f"s_{e}"]=es
cells["cross_gender"]=(cells.src.str[2]!=cells.tgt.str[2]).astype(int)
sim.to_csv(os.path.join(B,"trials_vcc2020.csv"),index=False); cells.to_csv(os.path.join(B,"cells_vcc2020.csv"),index=False)
print(cells.groupby("dataset").agg(cells=("cell","size"),systems=("sys","nunique"),conds=("cond","nunique"),trials=("n","sum")))
