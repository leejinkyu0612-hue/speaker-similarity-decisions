"""RQ1 (agreement by level + listener noise ceiling) and RQ2 (within-condition decision agreement).
usage: python analysis.py <dataset_prefix> [n_boot] ; reads features/trials_<p>.csv, cells_<p>.csv ; writes results/<p>_rq12.json"""
import sys,os,json,itertools,numpy as np,pandas as pd
from scipy.stats import spearmanr,rankdata,norm
def bc(boot,theta):
    """bias-corrected percentile interval (listener resampling attenuates rho, so plain percentiles are shifted)"""
    b=np.asarray(boot,float); b=b[~np.isnan(b)]
    p=np.clip(np.mean(b<theta)+0.5*np.mean(b==theta),1e-3,1-1e-3); z0=norm.ppf(p)
    lo,hi=norm.cdf(2*z0-1.96),norm.cdf(2*z0+1.96)
    return [float(np.percentile(b,100*lo)),float(np.percentile(b,100*hi))]
from sklearn.metrics import roc_auc_score
B=os.path.join(os.path.dirname(__file__),"..")
ENC=["ge2e","ecapa","wespeaker","xvector"]
rng=np.random.default_rng(2026)
def sp(a,b):
    m=~(np.isnan(a)|np.isnan(b))
    if m.sum()<4 or np.std(a[m])==0 or np.std(b[m])==0: return np.nan
    return spearmanr(a[m],b[m]).statistic
def levels(h,e,cells):
    r={}
    sysg=cells.sys.values; u=np.unique(sysg)
    hs=np.array([np.nanmean(h[sysg==s]) for s in u]); es=np.array([np.nanmean(e[sysg==s]) for s in u])
    r["L1_system"]=sp(hs,es); r["L2_cell"]=sp(h,e)
    zs=[]
    for c,ix in cells.groupby("cond").indices.items():
        v=sp(h[ix],e[ix])
        if not np.isnan(v): zs.append(np.arctanh(np.clip(v,-0.999,0.999)))
    r["L3_within"]=float(np.tanh(np.mean(zs))) if zs else np.nan
    return r
def main(p,nb):
    tr=pd.read_csv(os.path.join(B,"features",f"trials_{p}.csv")); ce=pd.read_csv(os.path.join(B,"features",f"cells_{p}.csv"))
    out={}
    for ds,cells in ce.groupby("dataset"):
        cells=cells.reset_index(drop=True); t=tr[tr.dataset==ds]
        ci={c:i for i,c in enumerate(cells.cell)}; L=sorted(t.listener.unique()); li={l:i for i,l in enumerate(L)}
        S=np.zeros((len(L),len(cells))); N=np.zeros_like(S)
        np.add.at(S,(t.listener.map(li).values,t.cell.map(ci).values),t.y.values); np.add.at(N,(t.listener.map(li).values,t.cell.map(ci).values),1)
        h=S.sum(0)/N.sum(0)
        res={"n_cells":len(cells),"n_systems":int(cells.sys.nunique()),"n_conditions":int(cells.cond.nunique()),"n_listeners":len(L),"n_trials":int(N.sum()),"h_mean":float(h.mean())}
        # bootstrap over listeners
        HB=np.empty((nb,len(cells)))
        for b in range(nb):
            w=rng.multinomial(len(L),np.ones(len(L))/len(L)).astype(float)
            with np.errstate(invalid="ignore",divide="ignore"): HB[b]=(w@S)/(w@N)
        # noise ceiling: listener half splits
        HA=[];HBs=[]
        for k in range(200):
            perm=rng.permutation(len(L)); a=perm[:len(L)//2]; bb=perm[len(L)//2:]
            with np.errstate(invalid="ignore",divide="ignore"): HA.append(S[a].sum(0)/N[a].sum(0)); HBs.append(S[bb].sum(0)/N[bb].sum(0))
        ceil={}
        for lv in ["L1_system","L2_cell","L3_within"]:
            vals=np.array([levels(HA[k],HBs[k],cells)[lv] for k in range(200)])
            r=np.nanmean(vals); ceil[lv]={"half_r":float(r),"spearman_brown":float(2*r/(1+r))}
        res["ceiling"]=ceil
        # RQ1 per encoder
        res["enc"]={}
        for e in ENC:
            ev=cells[f"e_{e}"].values; pt=levels(h,ev,cells)
            bs=[levels(HB[b],ev,cells) for b in range(nb)]
            d={lv:{"rho":float(pt[lv]),"ci":bc([x[lv] for x in bs],pt[lv]),"ci_percentile":[float(np.nanpercentile([x[lv] for x in bs],2.5)),float(np.nanpercentile([x[lv] for x in bs],97.5))],"rel_ceiling":float(pt[lv]/ceil[lv]["spearman_brown"]),"rel_sqrt_ceiling":float(pt[lv]/np.sqrt(ceil[lv]["spearman_brown"]))} for lv in pt}
            d["L3_minus_L2"]={"est":float(pt["L3_within"]-pt["L2_cell"]),"ci":bc([x["L3_within"]-x["L2_cell"] for x in bs],pt["L3_within"]-pt["L2_cell"])}
            res["enc"][e]=d
        # RQ2 decision agreement within condition
        pairs=[]
        for c,ix in cells.groupby("cond").indices.items():
            for i,j in itertools.combinations(ix,2):
                dif=HB[:,i]-HB[:,j]; lo,hi=np.nanpercentile(dif,[2.5,97.5])
                pairs.append((c,i,j,h[i]-h[j],lo>0 or hi<0))
        P=pd.DataFrame(pairs,columns=["cond","i","j","dh","resolved"])
        res["pairs_total"]=len(P); res["pairs_resolved"]=int(P.resolved.sum())
        R=P[P.resolved]
        # listener half-split decision agreement on resolved pairs
        ag=[]
        for k in range(200):
            da=HA[k][R.i.values]-HA[k][R.j.values]; db=HBs[k][R.i.values]-HBs[k][R.j.values]; m=~(np.isnan(da)|np.isnan(db))
            ag.append(np.mean(np.sign(da[m])==np.sign(db[m])))
        res["half_split_decision_agreement"]=float(np.mean(ag))
        # also: half-listener vs full sign (how often half the listeners recover the full-panel decision)
        ag2=[]
        for k in range(200):
            da=HA[k][R.i.values]-HA[k][R.j.values]; m=~np.isnan(da); ag2.append(np.mean(np.sign(da[m])==np.sign(R.dh.values[m])))
        res["half_vs_full_decision_agreement"]=float(np.mean(ag2))
        # listener reference for top-1 and regret: half panel picks, judged by the other half
        t1=[];rg=[]
        for k in range(200):
            for c,ix in cells.groupby("cond").indices.items():
                a_=HA[k][ix]; b_=HBs[k][ix]
                if np.isnan(a_).all() or np.isnan(b_).all(): continue
                t1.append(int(np.nanargmax(a_)==np.nanargmax(b_))); rg.append(float(np.nanmax(b_)-b_[np.nanargmax(a_)]))
        res["half_split_top1"]=float(np.mean(t1)); res["half_split_regret"]=float(np.nanmean(rg))
        bins=[0,0.1,0.2,0.3,1.01]; R=R.assign(adh=np.abs(R.dh.values),bin=pd.cut(np.abs(R.dh.values),bins,right=False))
        res["dec"]={}
        for e in ENC:
            ev=cells[f"e_{e}"].values; de=ev[R.i.values]-ev[R.j.values]
            agree=np.sign(de)==np.sign(R.dh.values)
            sweep={}
            for dl in [0,0.01,0.02,0.03,0.05]:
                m=np.abs(de)>=dl; sweep[str(dl)]={"coverage":float(m.mean()),"accuracy":float(agree[m].mean()) if m.sum() else None,"n":int(m.sum())}
            # top-1 and regret per condition
            top=[];reg=[]
            for c,ix in cells.groupby("cond").indices.items():
                hb=h[ix]; eb=ev[ix]; top.append(int(np.argmax(eb)==np.argmax(hb))); reg.append(float(hb.max()-hb[np.argmax(eb)]))
            # bootstrap CI of agreement over conditions
            conds=R.cond.values; uc=np.unique(conds); acc=[]
            for b in range(1000):
                sel=rng.choice(uc,len(uc)); m=np.concatenate([np.where(conds==s)[0] for s in sel]); acc.append(agree[m].mean())
            byb={str(b):[float(agree[(R.bin==b).values].mean()) if (R.bin==b).sum() else None,int((R.bin==b).sum())] for b in R.bin.cat.categories}
            res["dec"][e]={"by_listener_gap":byb,"agreement":float(agree.mean()),"ci":[float(np.percentile(acc,2.5)),float(np.percentile(acc,97.5))],"sweep":sweep,"top1":float(np.mean(top)),"regret_mean":float(np.mean(reg)),"regret_max":float(np.max(reg)),"n_conditions":len(top)}
        # trial-level AUC (when trial-level scores exist)
        tl=[c for c in t.columns if c.startswith("t_")]
        if tl:
            res["trial_auc"]={}
            for e in ENC:
                if f"t_{e}" not in t: continue
                a_all=roc_auc_score(t.y,t[f"t_{e}"]); aw=[]
                for c,g in t.groupby("cond"):
                    if g.y.nunique()==2: aw.append(roc_auc_score(g.y,g[f"t_{e}"]))
                res["trial_auc"][e]={"pooled":float(a_all),"within_condition_mean":float(np.mean(aw))}
        out[ds]=res; print(ds,json.dumps({k:res[k] for k in ["n_cells","n_systems","n_conditions","n_listeners","n_trials","pairs_resolved","pairs_total"]}),flush=True)
    os.makedirs(os.path.join(B,"results"),exist_ok=True)
    json.dump(out,open(os.path.join(B,"results",f"{p}_rq12.json"),"w"),indent=1)
if __name__=="__main__": main(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 2000)
