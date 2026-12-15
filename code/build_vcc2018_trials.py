"""VCC2018 raw listening results -> to-target similarity trials and cell MOS. Writes features/vcc2018_trials.csv, vcc2018_mos.csv
Columns (inferred, verified against official HUB summary): 1 listener, 4 stimulus A system, 5 stimulus B system (\\N = quality trial),
6 source, 7 target, 8 task, 10 quality score (1-5), 11 similarity response (1-4)."""
import os,pandas as pd
B=os.path.join(os.path.dirname(__file__),"..")
d=pd.read_csv(os.path.join(B,"data","vcc2018","vcc2018_evaluation_listening_test_raw_results.txt"),header=None,dtype=str,keep_default_na=False)
NAT={"S00","T00"}
q=d[(d[5]=="\\N")&(~d[4].isin(NAT))&(d[8]!="NAT")].copy()
q["sys"]=q[4]; q["task"]=q[8]; q["src"]=q[6]; q["tgt"]=q[7]; q["mos"]=q[10].astype(int)
s=d[d[5]!="\\N"].copy()
a=s[(~s[4].isin(NAT))&(s[5]=="T00")].assign(sys=lambda x:x[4])
b=s[(s[4]=="T00")&(~s[5].isin(NAT))].assign(sys=lambda x:x[5])
t=pd.concat([a,b]); t["listener"]=t[1]; t["task"]=t[8]; t["src"]=t[6]; t["tgt"]=t[7]; t["score"]=t[11].astype(int); t["y"]=(t.score>=3).astype(int); t["y4"]=t.score
t["cond"]=t.task+"|"+t.src+"|"+t.tgt; t["cell"]=t.task+"|"+t.sys+"|"+t.src+"|"+t.tgt; t["dataset"]="VCC2018-"+t.task
t=t[["dataset","listener","task","sys","src","tgt","cond","cell","score","y","y4"]]
t.to_csv(os.path.join(B,"features","vcc2018_trials.csv"),index=False)
q["cell"]=q.task+"|"+q.sys+"|"+q.src+"|"+q.tgt
q.groupby("cell").mos.mean().to_csv(os.path.join(B,"features","vcc2018_mos.csv"))
print(t.groupby("dataset").agg(trials=("y","size"),cells=("cell","nunique"),systems=("sys","nunique"),conds=("cond","nunique"),listeners=("listener","nunique"),h=("y","mean")))
print(t.groupby("cell").size().describe())
h=t[t.task=="HUB"].groupby("sys").y.mean().sort_values(); print(h.round(3).to_dict())
