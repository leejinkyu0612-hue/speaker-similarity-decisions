"""Revision R2 analyses (post hoc, responding to review R2). usage: python analysis_r2.py [n_splits] [prefix ...]
 a. same three-panel design with additional encoder scores for VCC 2020: centroid (as before), exact-reference cell score
    (mean trial-level cosine between the presented converted file and the presented reference file; uses the stimulus list,
    not the responses), and for cross-lingual data exact-reference scores split by English / other-language references
 b. circular vs independent selection with the SAME panels B and C: pairs selected by the pooled panel (A+B+C) vs by A
 c. all pairs (no selection) binned by panel-A gap |dA| in [0,.1), [.1,.2), [.2,.3), >=.3; ties in C excluded
 d. tie rule sensitivity: ties in panel C counted 0.5 instead of excluded
 e. crossed bootstrap over systems x conditions for Delta (pairs weighted by w_cond * w_sys_i * w_sys_j)
 f. leave-one-system / source / target-out ranges of Delta
 g. 10,000 condition-bootstrap resamples for Delta; two-sided p = 2*min(P(d<=0), P(d>=0)), floored at 1/B
Writes results/r2_<prefix>.json"""
import sys,os,json,itertools,numpy as np,pandas as pd
B=os.path.join(os.path.dirname(__file__),"..")
ENC=["ge2e","ecapa","wespeaker","xvector"]
NS=int(sys.argv[1]) if len(sys.argv)>1 else 100
rng=np.random.default_rng(20261217)
def holm(p):
    p=np.asarray(p); o=np.argsort(p); m=len(p); adj=np.empty(m); run=0
    for k,i in enumerate(o): run=max(run,min(1,(m-k)*p[i])); adj[i]=run
    return adj.tolist()
def run(prefix):
    tr=pd.read_csv(os.path.join(B,"features",f"trials_{prefix}.csv"))
    ce=pd.read_csv(os.path.join(B,"features",f"cells_{prefix}.csv"))
    out={}
    for ds,cells in ce.groupby("dataset"):
        cells=cells.reset_index(drop=True); t=tr[tr.dataset==ds]
        SC={f"cent_{e}":cells[f"e_{e}"].values for e in ENC}
        if "t_ge2e" in t:
            isen=t.b.astype(str).str.split("_").str[-1].str.startswith("E")
            for e in ENC:
                g=t.groupby("cell")[f"t_{e}"].mean(); SC[f"exact_{e}"]=cells.cell.map(g).values
                if "cross" in ds:
                    SC[f"exactEN_{e}"]=cells.cell.map(t[isen].groupby("cell")[f"t_{e}"].mean()).values
                    SC[f"exactL2_{e}"]=cells.cell.map(t[~isen].groupby("cell")[f"t_{e}"].mean()).values
        ci={c:i for i,c in enumerate(cells.cell)}; Ls=sorted(t.listener.unique()); li={l:i for i,l in enumerate(Ls)}
        S=np.zeros((len(Ls),len(cells))); N=np.zeros_like(S)
        np.add.at(S,(t.listener.map(li).values,t.cell.map(ci).values),t.y.values); np.add.at(N,(t.listener.map(li).values,t.cell.map(ci).values),1)
        cond=cells.cond.values; uc=np.unique(cond); cix={c:k for k,c in enumerate(uc)}
        PI=[];PJ=[]
        for c in uc:
            for i,j in itertools.combinations(np.where(cond==c)[0],2): PI.append(i);PJ.append(j)
        PI=np.array(PI);PJ=np.array(PJ); PC=np.array([cix[cond[i]] for i in PI]); P=len(PI)
        sysv=cells.sys.values; us=np.unique(sysv); sid={s:k for k,s in enumerate(us)}; SI=np.array([sid[sysv[i]] for i in PI]); SJ=np.array([sid[sysv[j]] for j in PJ])
        keys=list(SC)
        # per-pair accumulators (independent selection, C ties excluded)
        ph=np.zeros(P); pn=np.zeros(P); pe={k:np.zeros(P) for k in keys}
        circ_h=0.0; circ_n=0; circ_e={k:0.0 for k in keys}; circ_sel=[]
        tie_h=0.0; tie_n=0; tie_e={k:0.0 for k in keys}
        bins=[0,0.1,0.2,0.3,1.01]; bh=np.zeros(4); bn=np.zeros(4); be={k:np.zeros(4) for k in keys}; bnsel=np.zeros(4)
        ctie=[]; miss=[]
        for s in range(NS):
            perm=rng.permutation(len(Ls)); parts=np.array_split(perm,3)
            Sp=[S[p].sum(0) for p in parts]; Np=[N[p].sum(0) for p in parts]
            for rot in range(3):
                a,b,c=rot,(rot+1)%3,(rot+2)%3
                def zsel(s_,n_):
                    p_=(s_+0.5)/(n_+1); v=p_*(1-p_)/np.maximum(n_,1); d=p_[PI]-p_[PJ]
                    return (np.abs(d)>1.96*np.sqrt(v[PI]+v[PJ]))&(n_[PI]>0)&(n_[PJ]>0), d
                selA,dA=zsel(Sp[a],Np[a]); selF,_=zsel(Sp[a]+Sp[b]+Sp[c],Np[a]+Np[b]+Np[c])
                with np.errstate(invalid="ignore",divide="ignore"): hb=Sp[b]/Np[b]; hc=Sp[c]/Np[c]
                db=hb[PI]-hb[PJ]; dc=hc[PI]-hc[PJ]
                valid=~np.isnan(dc)&~np.isnan(db)
                ctie.append(float(np.mean(dc[valid]==0))); miss.append(float(np.mean(np.isnan(dc)|np.isnan(db))))
                ok=selA&valid&(dc!=0); ref=np.sign(dc)
                hum=np.where(db==0,0.5,(np.sign(db)==ref).astype(float))
                ph[ok]+=hum[ok]; pn[ok]+=1
                for k in keys:
                    d_=SC[k][PI]-SC[k][PJ]; ag=np.where(np.isnan(d_),0.5,(np.sign(d_)==ref).astype(float)); pe[k][ok]+=ag[ok]
                okF=selF&valid&(dc!=0); circ_sel.append(int(okF.sum())); circ_h+=hum[okF].sum(); circ_n+=okF.sum()
                for k in keys:
                    d_=SC[k][PI]-SC[k][PJ]; circ_e[k]+=np.where(np.isnan(d_),0.5,(np.sign(d_)==ref).astype(float))[okF].sum()
                # tie rule: C ties count 0.5 for everyone
                okT=selA&valid
                ht=np.where(dc==0,0.5,hum); tie_h+=ht[okT].sum(); tie_n+=okT.sum()
                for k in keys:
                    d_=SC[k][PI]-SC[k][PJ]; et=np.where((dc==0)|np.isnan(d_),0.5,(np.sign(d_)==ref).astype(float)); tie_e[k]+=et[okT].sum()
                # all pairs by panel-A gap
                okB=valid&(dc!=0)&(Np[a][PI]>0)&(Np[a][PJ]>0); gb=np.clip(np.digitize(np.abs(dA),bins)-1,0,3)
                np.add.at(bh,gb[okB],hum[okB]); np.add.at(bn,gb[okB],1); np.add.at(bnsel,gb[okB&selA],1)
                for k in keys:
                    d_=SC[k][PI]-SC[k][PJ]; np.add.at(be[k],gb[okB],np.where(np.isnan(d_),0.5,(np.sign(d_)==ref).astype(float))[okB])
        res={"pairs_total":P,"splits":NS*3,"panelC_tie_rate":float(np.mean(ctie)),"missing_rate":float(np.mean(miss)),"aggregation":"pooled over all evaluated pairs in all splits (weighted by pair evaluations)"}
        res["A_human"]=float(ph.sum()/pn.sum())
        res["scores"]={k:{"A":float(pe[k].sum()/pn.sum())} for k in keys}
        # g. condition bootstrap 10,000
        cs_h=np.bincount(PC,ph,len(uc)); cs_n=np.bincount(PC,pn,len(uc))
        BB=10000; idx=rng.integers(0,len(uc),(BB,len(uc)))
        pv=[]
        for k in keys:
            cs_e=np.bincount(PC,pe[k],len(uc)); d=(cs_h[idx].sum(1)-cs_e[idx].sum(1))/cs_n[idx].sum(1)
            p=max(1/BB,min(1.0,2*min(np.mean(d<=0),np.mean(d>=0)))); res["scores"][k].update({"delta":float(res["A_human"]-res["scores"][k]["A"]),"ci_cond_10k":[float(np.percentile(d,2.5)),float(np.percentile(d,97.5))],"p_cond_10k":float(p)})
            if k.startswith("cent_"): pv.append(p)
        for k,pa in zip([k for k in keys if k.startswith("cent_")],holm(pv)): res["scores"][k]["p_holm_10k"]=pa
        # e. crossed bootstrap systems x conditions
        for k in keys:
            dd=[]
            for _ in range(2000):
                wc=np.bincount(rng.integers(0,len(uc),len(uc)),minlength=len(uc)); ws=np.bincount(rng.integers(0,len(us),len(us)),minlength=len(us))
                w=wc[PC]*ws[SI]*ws[SJ]
                if (w*pn).sum()==0: continue
                dd.append(((w*ph).sum()-(w*pe[k]).sum())/(w*pn).sum())
            res["scores"][k]["ci_crossed"]=[float(np.percentile(dd,2.5)),float(np.percentile(dd,97.5))]
        # f. leave-one-out ranges
        src=cells.src.values; tgt=cells.tgt.values
        loo={}
        for nm,arrs in (("system",(sysv[PI],sysv[PJ])),("source",(src[PI],src[PI])),("target",(tgt[PI],tgt[PI]))):
            vals={k:[] for k in keys if k.startswith("cent_")}
            for u in np.unique(np.concatenate(arrs)):
                m=(arrs[0]!=u)&(arrs[1]!=u)
                for k in vals: vals[k].append(float((ph[m].sum()-pe[k][m].sum())/pn[m].sum()))
            loo[nm]={k:[min(v),max(v)] for k,v in vals.items()}
        res["loo_delta_range"]=loo
        res["circular_same_panels"]={"pairs_selected_mean":float(np.mean(circ_sel)),"A_human":float(circ_h/circ_n),**{k:float(circ_e[k]/circ_n) for k in keys if k.startswith("cent_")}}
        res["ties_as_half"]={"A_human":float(tie_h/tie_n),**{k:float(tie_e[k]/tie_n) for k in keys if k.startswith("cent_")}}
        res["all_pairs_by_panelA_gap"]={"bins":["[0,0.1)","[0.1,0.2)","[0.2,0.3)",">=0.3"],"n_per_split":(bn/(NS*3)).round(1).tolist(),"selected_share":(bnsel/np.maximum(bn,1)).round(3).tolist(),"human":(bh/np.maximum(bn,1)).round(3).tolist(),**{k:(be[k]/np.maximum(bn,1)).round(3).tolist() for k in keys if k.startswith("cent_")}}
        out[ds]=res
        print(ds,"Ah",round(res["A_human"],3),{k:(round(v["A"],3),round(v["delta"],3),[round(x,3) for x in v["ci_crossed"]],round(v["p_cond_10k"],4)) for k,v in res["scores"].items()},flush=True)
        print("   circular",{k:(round(v,3) if isinstance(v,float) else v) for k,v in res["circular_same_panels"].items()},"ties0.5",{k:round(v,3) for k,v in res["ties_as_half"].items()},"Ctie",round(res["panelC_tie_rate"],3),flush=True)
        print("   bins",res["all_pairs_by_panelA_gap"],flush=True)
        print("   loo",{n:{k:[round(x,3) for x in v] for k,v in d.items()} for n,d in loo.items()},flush=True)
    json.dump(out,open(os.path.join(B,"results",f"r2_{prefix}.json"),"w"),indent=1)
if __name__=="__main__":
    for p in (sys.argv[2:] or ["vcc2020","vcc2018"]): run(p)
