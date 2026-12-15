"""RQ3: residual factors (VCC2018 cells). Mixed model logit(h) ~ predictors + (1|system) + vc(target). Writes results/vcc2018_rq3.json"""
import os,json,numpy as np,pandas as pd,statsmodels.formula.api as smf,warnings
warnings.filterwarnings("ignore")
B=os.path.join(os.path.dirname(__file__),"..")
c=pd.read_csv(os.path.join(B,"features","cells_vcc2018.csv"))
c["yl"]=np.log((c.h*c.n+0.5)/((1-c.h)*c.n+0.5))
c["spo"]=(c.task=="SPO").astype(int)
out={}
for e in ["ge2e","ecapa","wespeaker","xvector"]:
    d=c.copy()
    for v in [f"e_{e}",f"s_{e}","ldur","df0","drange","mos","dpause"]: d["z_"+v]=(d[v]-d[v].mean())/d[v].std()
    d=d.dropna(subset=["z_"+v for v in [f"e_{e}",f"s_{e}","ldur","df0","drange","mos"]])
    F={"m1":f"yl ~ z_e_{e} + cross_gender + spo","m2":f"yl ~ z_e_{e} + z_s_{e} + cross_gender + spo",
       "m3":f"yl ~ z_e_{e} + z_s_{e} + z_ldur + z_df0 + z_drange + cross_gender + spo","m4":f"yl ~ z_e_{e} + z_s_{e} + z_ldur + z_df0 + z_drange + z_mos + cross_gender + spo"}
    res={}
    for k,f in F.items():
        m=smf.mixedlm(f,d,groups=d["sys"],vc_formula={"tgt":"0+C(tgt)"}).fit(reml=False,method="lbfgs")
        # leave-one-system-out R2 with OLS fixed effects (prediction for unseen system)
        pred=np.empty(len(d))
        for s in d.sys.unique():
            tr=d.sys!=s; o=smf.ols(f,d[tr]).fit(); pred[~tr.values]=o.predict(d[~tr])
        r2=1-np.sum((d.yl-pred)**2)/np.sum((d.yl-d.yl.mean())**2)
        fe=smf.ols(f+" + C(sys) + C(tgt)",d).fit()
        res[k]={"aic_fixed_effects":float(fe.aic),"converged":bool(m.converged),"aic":float(m.aic),"loso_r2":float(r2),"coef":{n:[float(m.params[n]),float(m.bse[n]),float(m.pvalues[n])] for n in m.params.index if n.startswith("z_") or n in("cross_gender","spo")},"n":int(len(d))}
    out[e]=res
    print(e,{k:(round(v["aic"],1),round(v["aic_fixed_effects"],1),v["converged"],round(v["loso_r2"],3)) for k,v in res.items()})
    print("  m4",{n:[round(x,3) for x in v] for n,v in res["m4"]["coef"].items()})
json.dump(out,open(os.path.join(B,"results","vcc2018_rq3.json"),"w"),indent=1)
