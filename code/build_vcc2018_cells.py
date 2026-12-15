"""VCC2018 cell table: embedding target/source scores + prosodic mismatch + MOS. Writes features/cells_vcc2018.csv and trials_vcc2018.csv"""
import os,re,numpy as np,pandas as pd
B=os.path.join(os.path.dirname(__file__),"..","features")
ENC=["ge2e","ecapa","wespeaker","xvector"]
rd=lambda n:[l.strip() for l in open(os.path.join(B,n),encoding="utf-8-sig") if l.strip()]
files=rd("vcc2018_files_A.txt")+rd("vcc2018_files_B.txt"); f12=rd("vcc2018_files_S12.txt")
EMB={}
for e in ["ge2e","wespeaker","xvector"]:
    X=np.concatenate([np.load(os.path.join(B,f"vcc2018A_{e}.npy")),np.load(os.path.join(B,f"vcc2018B_{e}.npy"))]).astype(np.float64)
    EMB[e]=dict(zip(files,X/np.linalg.norm(X,axis=1,keepdims=True)))
X=np.load(os.path.join(B,"vcc2018S12_ecapa.npy")).astype(np.float64); EMB["ecapa"]=dict(zip(f12,X/np.linalg.norm(X,axis=1,keepdims=True)))
S12=set(os.path.basename(p).split("_")[3] for p in f12 if os.path.basename(p).count("_")==4)
def meta(p):
    b=os.path.basename(p)[:-4]; m=re.match(r"([A-Z]\d\d)_(VCC2T\w+?)_(VCC2S\w+?)_(\d+)_(HUB|SPO)$",b)
    if m: return ("conv",)+m.groups()
    spk=os.path.basename(os.path.dirname(p)); return ("nat",None,spk if spk.startswith("VCC2T") else None,spk if spk.startswith("VCC2S") else None,b,None)
M=pd.DataFrame([meta(p) for p in files],columns=["kind","sys","tgt","src","utt","task"]); M["path"]=files
pr=pd.concat([pd.read_csv(os.path.join(B,"vcc2018A_prosody.csv")),pd.read_csv(os.path.join(B,"vcc2018B_prosody.csv"))]); M=M.merge(pr,on="path",how="left")
nat=M[M.kind=="nat"]; conv=M[M.kind=="conv"].copy()
conv["cell"]=conv.task+"|"+conv.sys+"|"+conv.src+"|"+conv.tgt
tn=nat[nat.tgt.notna()]; sn=nat[nat.src.notna()]
tdur=tn.set_index(["tgt","utt"]).speech_dur
tf0={t:(g.f0_med_st.median(),g.f0_range_st.mean()) for t,g in tn.groupby("tgt")}
conv["ldur"]=[abs(np.log(r.speech_dur/tdur.get((r.tgt,r.utt),np.nan))) if r.speech_dur>0 else np.nan for r in conv.itertuples()]
conv["df0"]=[abs(r.f0_med_st-tf0[r.tgt][0]) for r in conv.itertuples()]
conv["drange"]=[r.f0_range_st-tf0[r.tgt][1] for r in conv.itertuples()]
conv["dpause"]=[r.pause_ratio-tn[tn.tgt==r.tgt].pause_ratio.mean() for r in conv.itertuples()]
nrm=lambda v:v/np.linalg.norm(v)
conv["in12"]=conv.utt.isin(S12)
for e in ENC:
    D=EMB[e]
    ct={t:nrm(np.mean([D[p] for p in g.path],0)) for t,g in tn.groupby("tgt")}
    cs={s:nrm(np.mean([D[p] for p in g.path],0)) for s,g in sn.groupby("src")}
    conv[f"e_{e}"]=[float(D[p]@ct[t]) if p in D else np.nan for p,t in zip(conv.path,conv.tgt)]
    conv[f"s_{e}"]=[float(D[p]@cs[s]) if p in D else np.nan for p,s in zip(conv.path,conv.src)]
    conv[f"e12_{e}"]=np.where(conv.in12,conv[f"e_{e}"],np.nan)
agg={c:"mean" for c in ["ldur","df0","drange","dpause"]+[f"e_{e}" for e in ENC]+[f"s_{e}" for e in ENC]+[f"e12_{e}" for e in ENC]}
cells=conv.groupby("cell").agg({**agg,"utt":"size"}).rename(columns={"utt":"n_utt"}).reset_index()
tr=pd.read_csv(os.path.join(B,"vcc2018_trials.csv"))
h=tr.groupby("cell").agg(dataset=("dataset","first"),task=("task","first"),sys=("sys","first"),src=("src","first"),tgt=("tgt","first"),cond=("cond","first"),h=("y","mean"),h4=("y4","mean"),n=("y","size")).reset_index()
cells=h.merge(cells,on="cell",how="inner").merge(pd.read_csv(os.path.join(B,"vcc2018_mos.csv")),on="cell",how="left")
cells["cross_gender"]=(cells.src.str[5]!=cells.tgt.str[5]).astype(int)
tr=tr[tr.cell.isin(cells.cell)]
cells.to_csv(os.path.join(B,"cells_vcc2018.csv"),index=False); tr.to_csv(os.path.join(B,"trials_vcc2018.csv"),index=False)
print(cells.groupby("dataset").agg(cells=("cell","size"),utt=("n_utt","mean"),mos=("mos","mean")))
print("12-vs-35 sentence cell score correlation",{e:round(cells[f"e12_{e}"].corr(cells[f"e_{e}"]),4) for e in ["ge2e","wespeaker","xvector"]})
print(cells[["ldur","df0","drange","dpause","mos"]+[f"e_{e}" for e in ENC]].describe().round(3).to_string())
