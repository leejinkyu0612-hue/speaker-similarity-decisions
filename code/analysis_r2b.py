"""Revision R2 analyses, part b (post hoc). Writes results/r2b.json
 1. pooled within-condition rank association: ranks of h and score within each condition, centred, pooled (Pearson)
 2. VCC 2018 with all four encoders on the same 12 sentences (e12_*): L3 and decision agreement on full-panel resolved pairs
 3. RQ3: LOSO R2 with fold-internal standardisation; trial-level Bayesian binomial mixed model with listener, system,
    source, target and cell random intercepts; odds ratios of the GLM coefficients
 4. abstention threshold: within-data cross-validation on 2020 EN intra (random halves of conditions, 200 splits) and
    coverage over ALL within-condition pairs for the transferred thresholds"""
import os,json,itertools,numpy as np,pandas as pd,warnings
import statsmodels.formula.api as smf
from scipy.stats import spearmanr,rankdata,pearsonr
warnings.filterwarnings("ignore")
B=os.path.join(os.path.dirname(__file__),".."); F=lambda n:os.path.join(B,"features",n)
ENC=["ge2e","ecapa","wespeaker","xvector"]; rng=np.random.default_rng(20261218); out={}
c20=pd.read_csv(F("cells_vcc2020.csv")); c18=pd.read_csv(F("cells_vcc2018.csv")); allc=pd.concat([c20,c18],ignore_index=True)
DS={d:g.reset_index(drop=True) for d,g in allc.groupby("dataset")}
# 1
pool={}
for d,c in DS.items():
    pool[d]={}
    for e in ENC:
        rh=c.groupby("cond").h.rank(); re_=c.groupby("cond")[f"e_{e}"].rank()
        rh=rh-c.assign(r=rh).groupby("cond").r.transform("mean"); re_=re_-c.assign(r=re_).groupby("cond").r.transform("mean")
        pool[d][e]=float(pearsonr(rh,re_).statistic)
    pool[d]["n_conditions_undefined"]=int(sum(1 for _,g in c.groupby("cond") if g.h.nunique()<2))
out["pooled_within_rank"]=pool; print("pooled within",{d:{e:round(v,3) for e,v in x.items()} for d,x in pool.items()},flush=True)
# helpers
def pairs(c):
    P=[]
    for _,ix in c.groupby("cond").indices.items():
        for i,j in itertools.combinations(ix,2): P.append((i,j))
    P=np.array(P); h=c.h.values; n=c.n.values; p=(h*n+0.5)/(n+1); v=p*(1-p)/n
    dh=h[P[:,0]]-h[P[:,1]]; res=np.abs(dh)>1.96*np.sqrt(v[P[:,0]]+v[P[:,1]])
    return P,dh,res
def L3(c,col):
    z=[]
    for _,g in c.groupby("cond"):
        if g.h.nunique()>1 and g[col].nunique()>1: z.append(np.arctanh(np.clip(spearmanr(g.h,g[col]).statistic,-.999,.999)))
    return float(np.tanh(np.mean(z)))
# 2
e12={}
for d in ["VCC2018-HUB","VCC2018-SPO"]:
    c=DS[d]; P,dh,res=pairs(c); e12[d]={}
    for e in ENC:
        for col in (f"e_{e}",f"e12_{e}"):
            ev=c[col].values; de=ev[P[:,0]]-ev[P[:,1]]
            e12[d][col]={"L3":L3(c,col),"decision_agreement_resolved":float(np.mean(np.sign(de[res])==np.sign(dh[res]))),"n_resolved":int(res.sum())}
out["vcc2018_12sentences"]=e12; print("e12",{d:{k:(round(v['L3'],3),round(v['decision_agreement_resolved'],3)) for k,v in x.items()} for d,x in e12.items()},flush=True)
# 3
c=c18.copy(); c["yl"]=np.log((c.h*c.n+0.5)/((1-c.h)*c.n+0.5)); c["spo"]=(c.task=="SPO").astype(int)
tr=pd.read_csv(F("trials_vcc2018.csv")); rq3={}
from statsmodels.genmod.bayes_mixed_glm import BinomialBayesMixedGLM
gl=json.load(open(os.path.join(B,"results","r1b.json")))["rq3_robust"]
for e in ENC:
    pv=[f"e_{e}",f"s_{e}","ldur","df0","drange","mos"]; d=c.dropna(subset=pv).reset_index(drop=True)
    forms={"m1":["e_"+e],"m2":["e_"+e,"s_"+e],"m3":["e_"+e,"s_"+e,"ldur","df0","drange"],"m4":pv}
    r2={}
    for m,vars_ in forms.items():
        pred=np.empty(len(d))
        for s in d.sys.unique():
            trm=d.sys!=s; dt=d[trm].copy(); dv=d[~trm].copy()
            for v in vars_:
                mu,sd=dt[v].mean(),dt[v].std(); dt["z_"+v]=(dt[v]-mu)/sd; dv["z_"+v]=(dv[v]-mu)/sd
            f="yl ~ "+" + ".join("z_"+v for v in vars_)+" + cross_gender + spo"
            pred[~trm.values]=smf.ols(f,dt).fit().predict(dv)
        r2[m]=float(1-np.sum((d.yl-pred)**2)/np.sum((d.yl-d.yl.mean())**2))
    dd=d.copy()
    for v in pv: dd["z_"+v]=(dd[v]-dd[v].mean())/dd[v].std()
    t=tr.merge(dd[["cell"]+["z_"+v for v in pv]+["cross_gender","spo"]],on="cell",how="inner")
    fe=f"y ~ z_e_{e} + z_s_{e} + z_ldur + z_df0 + z_drange + z_mos + cross_gender + spo"
    m=BinomialBayesMixedGLM.from_formula(fe,{"listener":"0+C(listener)","sys":"0+C(sys)","src":"0+C(src)","tgt":"0+C(tgt)","cell":"0+C(cell)"},t).fit_vb()
    mm={n:[float(m.fe_mean[i]),float(m.fe_sd[i])] for i,n in enumerate(m.model.exog_names) if n.startswith("z_")}
    orr={k:[float(np.exp(v[0])),float(np.exp(v[0]-1.96*v[1])),float(np.exp(v[0]+1.96*v[1]))] for k,v in gl[e]["glm_fe_cluster"].items()}
    rq3[e]={"loso_r2_fold_standardised":r2,"bayes_glmm_5re":mm,"glm_odds_ratio_ci":orr}
    print(e,"loso",{k:round(v,3) for k,v in r2.items()},"bglmm5",{k:[round(x,3) for x in v] for k,v in mm.items()},"OR dF0",[round(x,2) for x in orr["z_df0"]],"OR mos",[round(x,2) for x in orr["z_mos"]],flush=True)
out["rq3_r2"]=rq3
# 4
thr=json.load(open(os.path.join(B,"results","r1b.json")))["abstention_transfer"]; cv={}; cov_all={}
c=DS["VCC2020-en-intra"]; P,dh,res=pairs(c); condk=c.cond.values[P[:,0]]; uc=np.unique(condk)
grid=np.round(np.arange(0,0.15,0.0025),4)
for e in ENC:
    ev=c[f"e_{e}"].values; de=ev[P[:,0]]-ev[P[:,1]]; ag=np.sign(de)==np.sign(dh); accs=[];covs=[]
    for _ in range(200):
        half=rng.permutation(uc)[:len(uc)//2]; tr_=np.isin(condk,half)&res; te=(~np.isin(condk,half))&res; pick=None
        for g in grid:
            m=tr_&(np.abs(de)>=g)
            if m.sum() and ag[m].mean()>=0.97: pick=g; break
        if pick is None: continue
        m=te&(np.abs(de)>=pick); accs.append(ag[m].mean()); covs.append(m.sum()/te.sum())
    cv[e]={"heldout_accuracy_mean":float(np.mean(accs)),"heldout_accuracy_p5_p95":[float(np.percentile(accs,5)),float(np.percentile(accs,95))],"heldout_coverage_mean":float(np.mean(covs)),"n_splits":len(accs)}
    cov_all[e]={}
    for d,cc in DS.items():
        if cc[f"e_{e}"].isna().all(): continue
        P2,_,_=pairs(cc); ev2=cc[f"e_{e}"].values; d2=np.abs(ev2[P2[:,0]]-ev2[P2[:,1]])
        cov_all[e][d]=float(np.mean(d2>=thr[e]["threshold_for_97pct_on_en_intra"]))
out["threshold_cv_en_intra"]=cv; out["threshold_coverage_all_pairs"]=cov_all
print("cv",{e:(round(v["heldout_accuracy_mean"],3),[round(x,3) for x in v["heldout_accuracy_p5_p95"]],round(v["heldout_coverage_mean"],3)) for e,v in cv.items()},flush=True)
print("cov_all",{e:{d:round(x,3) for d,x in v.items()} for e,v in cov_all.items()},flush=True)
json.dump(out,open(os.path.join(B,"results","r2b.json"),"w"),indent=1)
