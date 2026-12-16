"""Revision R1 analyses, part b. Writes results/r1b.json
 1. VCC2018 'VCC2SFX' exclusion check (counts by task/system/target, 'same' rate, system-level L1 with and without excluded trials)
 2. RQ3 robustness: binomial GLM on cell counts with system and target fixed effects (cluster-robust SE by system),
    trial-level Bayesian binomial mixed model (listener, system, target random intercepts), collinearity, gender split
 3. abstention threshold transfer: threshold on |embedding difference| fixed on VCC2020-en-intra, applied elsewhere
 4. cross-lingual confound: intra vs cross restricted to teams present in both tasks"""
import os,json,itertools,numpy as np,pandas as pd,warnings
import statsmodels.api as sm,statsmodels.formula.api as smf
from scipy.stats import spearmanr
warnings.filterwarnings("ignore")
B=os.path.join(os.path.dirname(__file__),".."); F=lambda n:os.path.join(B,"features",n)
ENC=["ge2e","ecapa","wespeaker","xvector"]; out={}
# 1 ------------------------------------------------------------------
raw=pd.read_csv(F("vcc2018_trials.csv")); c18=pd.read_csv(F("cells_vcc2018.csv"))
raw["excluded"]=raw.src.eq("VCC2SFX")|~raw.cell.isin(c18.cell)
ex={"total":len(raw),"excluded":int(raw.excluded.sum()),"by_task":raw.groupby("task").excluded.agg(["sum","size"]).astype(int).to_dict("index"),
    "same_rate_included":float(raw[~raw.excluded].y.mean()),"same_rate_excluded":float(raw[raw.excluded].y.mean()),
    "excluded_share_by_system_range":[float(raw.groupby("sys").excluded.mean().min()),float(raw.groupby("sys").excluded.mean().max())],
    "excluded_share_by_target":raw.groupby("tgt").excluded.mean().round(3).to_dict(),
    "excluded_src_labels":raw[raw.excluded].src.value_counts().to_dict()}
l1={}
for task in ["HUB","SPO"]:
    r=raw[raw.task==task]; cc=c18[c18.task==task]
    ha=r.groupby("sys").y.mean(); hi=r[~r.excluded].groupby("sys").y.mean()
    l1[task]={"rank_corr_all_vs_included_listener_means":float(spearmanr(ha.reindex(hi.index),hi).statistic)}
    for e in ENC:
        es=cc.groupby("sys")[f"e_{e}"].mean()
        l1[task][e]={"L1_included":float(spearmanr(hi.reindex(es.index),es).statistic),"L1_all_trials":float(spearmanr(ha.reindex(es.index),es).statistic)}
    l1[task]["top_system_all"]=ha.idxmax(); l1[task]["top_system_included"]=hi.idxmax()
ex["system_level"]=l1; out["sfx_exclusion"]=ex; print("SFX",json.dumps(ex,default=str)[:1500],flush=True)
# 2 ------------------------------------------------------------------
c=c18.copy(); c["succ"]=(c.h*c.n).round().astype(int); c["fail"]=c.n-c.succ; c["spo"]=(c.task=="SPO").astype(int)
rq3={"corr_mos_df0":float(c.mos.corr(c.df0)),"corr_mos_df0_spearman":float(spearmanr(c.mos,c.df0,nan_policy="omit").statistic)}
old=json.load(open(os.path.join(B,"results","vcc2018_rq3.json")))
rq3["lmm_ge2e_ldur_exact"]=old["ge2e"]["m4"]["coef"]["z_ldur"]
tr=pd.read_csv(F("trials_vcc2018.csv"))
for e in ENC:
    d=c.copy(); pv=[f"e_{e}",f"s_{e}","ldur","df0","drange","mos"]
    for v in pv: d["z_"+v]=(d[v]-d[v].mean())/d[v].std()
    d=d.dropna(subset=["z_"+v for v in pv])
    X=d[["z_"+v for v in pv]].values; vif={}
    for k,v in enumerate(pv):
        y=X[:,k]; Z=np.column_stack([np.ones(len(X)),np.delete(X,k,1)]); b=np.linalg.lstsq(Z,y,rcond=None)[0]; r2=1-np.var(y-Z@b)/np.var(y); vif[v]=float(1/(1-r2))
    f="succ + fail ~ z_e_{0} + z_s_{0} + z_ldur + z_df0 + z_drange + z_mos + cross_gender + C(sys) + C(tgt)".format(e)
    g=smf.glm(f,d,family=sm.families.Binomial()).fit(cov_type="cluster",cov_kwds={"groups":pd.factorize(d.sys)[0]})
    co={n:[float(g.params[n]),float(g.bse[n]),float(g.pvalues[n])] for n in g.params.index if n.startswith("z_")}
    gs={}
    for cg in (0,1):
        dd=d[d.cross_gender==cg]
        gg=smf.glm(f.replace(" + cross_gender",""),dd,family=sm.families.Binomial()).fit(cov_type="cluster",cov_kwds={"groups":pd.factorize(dd.sys)[0]})
        gs["cross" if cg else "same"]={"z_df0":[float(gg.params["z_df0"]),float(gg.bse["z_df0"]),float(gg.pvalues["z_df0"])],"z_mos":[float(gg.params["z_mos"]),float(gg.bse["z_mos"]),float(gg.pvalues["z_mos"])],"n_cells":int(len(dd))}
    # trial-level Bayesian mixed binomial
    t=tr.merge(d[["cell"]+["z_"+v for v in pv]+["cross_gender","spo"]],on="cell",how="inner")
    from statsmodels.genmod.bayes_mixed_glm import BinomialBayesMixedGLM
    fe=f"y ~ z_e_{e} + z_s_{e} + z_ldur + z_df0 + z_drange + z_mos + cross_gender + spo"
    m=BinomialBayesMixedGLM.from_formula(fe,{"listener":"0+C(listener)","sys":"0+C(sys)","tgt":"0+C(tgt)"},t).fit_vb()
    names=m.model.exog_names; mm={n:[float(m.fe_mean[i]),float(m.fe_sd[i])] for i,n in enumerate(names) if n.startswith("z_")}
    rq3[e]={"vif":vif,"glm_fe_cluster":co,"glm_by_gender":gs,"bayes_glmm_trial":mm,"n_trials":int(len(t)),"n_cells":int(len(d))}
    print(e,"glm",{k:[round(x,3) for x in v] for k,v in co.items()},"\n   bglmm",{k:[round(x,3) for x in v] for k,v in mm.items()},"\n   vif",{k:round(v,2) for k,v in vif.items()},"\n   gender",{k:{kk:[round(x,3) for x in vv] if isinstance(vv,list) else vv for kk,vv in v.items()} for k,v in gs.items()},flush=True)
out["rq3_robust"]=rq3
# 3,4 ----------------------------------------------------------------
def pairs(cells):
    cond=cells.cond.values; P=[]
    for cnd,ix in cells.groupby("cond").indices.items():
        for i,j in itertools.combinations(ix,2): P.append((i,j))
    P=np.array(P); h=cells.h.values; n=cells.n.values; p=(h*n+0.5)/(n+1); v=p*(1-p)/n
    dh=h[P[:,0]]-h[P[:,1]]; res=np.abs(dh)>1.96*np.sqrt(v[P[:,0]]+v[P[:,1]])
    return P[res],dh[res]
c20=pd.read_csv(F("cells_vcc2020.csv")); allc=pd.concat([c20,c18],ignore_index=True)
DS={ds:g.reset_index(drop=True) for ds,g in allc.groupby("dataset")}
thr={}; ref="VCC2020-en-intra"
for e in ENC:
    P,dh=pairs(DS[ref]); de=DS[ref][f"e_{e}"].values; dd=de[P[:,0]]-de[P[:,1]]
    grid=np.round(np.arange(0,0.101,0.0025),4); pick=None
    for tval in grid:
        m=np.abs(dd)>=tval
        if m.sum() and np.mean(np.sign(dd[m])==np.sign(dh[m]))>=0.97: pick=float(tval); break
    rows={}
    for ds,cc in DS.items():
        if f"e_{e}" not in cc or cc[f"e_{e}"].isna().all(): continue
        P2,dh2=pairs(cc); ev=cc[f"e_{e}"].values; d2=ev[P2[:,0]]-ev[P2[:,1]]; ag=np.sign(d2)==np.sign(dh2)
        m=np.abs(d2)>=(pick if pick is not None else 0)
        rows[ds]={"n_resolved":int(len(P2)),"all_accuracy":float(ag.mean()),"coverage":float(m.mean()),"accuracy_kept":float(ag[m].mean()) if m.sum() else None,"accuracy_abstained":float(ag[~m].mean()) if (~m).sum() else None}
    thr[e]={"threshold_for_97pct_on_en_intra":pick,"transfer":rows}
    print("thr",e,pick,{k:(round(v["coverage"],3),round(v["accuracy_kept"] or 0,3)) for k,v in rows.items()},flush=True)
out["abstention_transfer"]=thr
cl={}
for lang in ["en","ja"]:
    a=DS[f"VCC2020-{lang}-intra"]; b=DS[f"VCC2020-{lang}-cross"]; common=sorted(set(a.sys)&set(b.sys))
    cl[lang]={"teams_intra":int(a.sys.nunique()),"teams_cross":int(b.sys.nunique()),"common":len(common)}
    for nm,cc in (("intra",a),("cross",b)):
        cc=cc[cc.sys.isin(common)].reset_index(drop=True); P,dh=pairs(cc)
        cl[lang][nm]={"n_resolved":int(len(P)),"h_mean":float(cc.h.mean()),"h_sd_within_cond":float(cc.groupby("cond").h.std().mean())}
        for e in ENC:
            ev=cc[f"e_{e}"].values; d2=ev[P[:,0]]-ev[P[:,1]]; cl[lang][nm][e]=float(np.mean(np.sign(d2)==np.sign(dh)))
    print("cross-lingual",lang,cl[lang],flush=True)
out["crosslingual_common_teams"]=cl
json.dump(out,open(os.path.join(B,"results","r1b.json"),"w"),indent=1,default=str)
