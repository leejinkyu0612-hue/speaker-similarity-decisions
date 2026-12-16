"""Revision R1 analyses (S08, responding to review R1). usage: python analysis_r1.py [n_splits]
 A. independent three-panel decision test: panel A selects resolved pairs, panel B = human decision, panel C = reference;
    encoder and panel B are judged against the same panel C on the same pairs (removes selection bias of the v1 baseline).
    Delta = A_human - A_encoder, paired condition-cluster bootstrap, Holm over 4 encoders.
 B. fair top-1 / regret: half panel A picks, embedding picks, both judged by held-out half B; random tie break; top-3.
 C. dependence: crossed system x condition bootstrap for L2, L3, L3-L2; leave-one-target / leave-one-source speaker L3.
Writes results/r1_<prefix>.json"""
import sys,os,json,itertools,numpy as np,pandas as pd
from scipy.stats import spearmanr
B=os.path.join(os.path.dirname(__file__),"..")
ENC=["ge2e","ecapa","wespeaker","xvector"]
NS=int(sys.argv[1]) if len(sys.argv)>1 else 100
rng=np.random.default_rng(20261216)
def sp(a,b):
    m=~(np.isnan(a)|np.isnan(b))
    if m.sum()<4 or np.std(a[m])==0 or np.std(b[m])==0: return np.nan
    return spearmanr(a[m],b[m]).statistic
def L3(h,e,groups):
    z=[]
    for ix in groups:
        v=sp(h[ix],e[ix])
        if not np.isnan(v): z.append(np.arctanh(np.clip(v,-0.999,0.999)))
    return float(np.tanh(np.mean(z))) if z else np.nan
def holm(p):
    p=np.asarray(p); o=np.argsort(p); m=len(p); adj=np.empty(m); run=0
    for k,i in enumerate(o): run=max(run,min(1,(m-k)*p[i])); adj[i]=run
    return adj.tolist()
def run(prefix):
    tr=pd.read_csv(os.path.join(B,"features",f"trials_{prefix}.csv"),usecols=lambda c:c in("dataset","listener","cell","y"))
    ce=pd.read_csv(os.path.join(B,"features",f"cells_{prefix}.csv"))
    out={}
    for ds,cells in ce.groupby("dataset"):
        cells=cells.reset_index(drop=True); t=tr[tr.dataset==ds]
        ci={c:i for i,c in enumerate(cells.cell)}; Ls=sorted(t.listener.unique()); li={l:i for i,l in enumerate(Ls)}
        S=np.zeros((len(Ls),len(cells))); N=np.zeros_like(S)
        np.add.at(S,(t.listener.map(li).values,t.cell.map(ci).values),t.y.values); np.add.at(N,(t.listener.map(li).values,t.cell.map(ci).values),1)
        h=S.sum(0)/N.sum(0)
        cond=cells.cond.values; uc=np.unique(cond); cidx={c:np.where(cond==c)[0] for c in uc}
        PI=[];PJ=[];PC=[]
        for k,c in enumerate(uc):
            for i,j in itertools.combinations(cidx[c],2): PI.append(i);PJ.append(j);PC.append(k)
        PI=np.array(PI);PJ=np.array(PJ);PC=np.array(PC); nc=len(uc)
        E={e:cells[f"e_{e}"].values for e in ENC}
        # ---- A. three-panel test
        acc_h=np.zeros(nc); acc_e={e:np.zeros(nc) for e in ENC}; npair=np.zeros(nc); nsel=[]; gap_bins=[0,0.1,0.2,0.3,1.01]
        gb_h=np.zeros(4); gb_e={e:np.zeros(4) for e in ENC}; gb_n=np.zeros(4)
        FR=[0.125,0.25,0.5,0.75,1.0]; curve={f:[0.0,0,0.0] for f in FR}
        for s in range(NS):
            perm=rng.permutation(len(Ls)); parts=np.array_split(perm,3)
            Sp=[S[p].sum(0) for p in parts]; Np=[N[p].sum(0) for p in parts]
            for rot in range(3):
                a,b,c=rot,(rot+1)%3,(rot+2)%3
                with np.errstate(invalid="ignore",divide="ignore"):
                    pa=(Sp[a]+0.5)/(Np[a]+1); va=pa*(1-pa)/np.maximum(Np[a],1)
                    hb=Sp[b]/Np[b]; hc=Sp[c]/Np[c]
                da=pa[PI]-pa[PJ]; se=np.sqrt(va[PI]+va[PJ])
                sel=(np.abs(da)>1.96*se)&(Np[a][PI]>0)&(Np[a][PJ]>0)
                dc=hc[PI]-hc[PJ]; db=hb[PI]-hb[PJ]
                ok=sel&~np.isnan(dc)&(dc!=0)&~np.isnan(db)
                nsel.append(int(ok.sum()))
                ref=np.sign(dc[ok]); hum=np.where(db[ok]==0,0.5,(np.sign(db[ok])==ref).astype(float))
                pc=PC[ok]; np.add.at(acc_h,pc,hum); np.add.at(npair,pc,1)
                gbin=np.digitize(np.abs(da[ok]),gap_bins)-1
                np.add.at(gb_h,gbin,hum); np.add.at(gb_n,gbin,1)
                for e in ENC:
                    de=E[e][PI][ok]-E[e][PJ][ok]; ag=(np.sign(de)==ref).astype(float)
                    np.add.at(acc_e[e],pc,ag); np.add.at(gb_e[e],gbin,ag)
                # D. panel-size curve: subsample panel B (ties / unrated = coin flip)
                for f in FR:
                    pb=parts[b] if f==1.0 else rng.choice(parts[b],max(1,int(round(f*len(parts[b])))),replace=False)
                    sb=S[pb].sum(0); nb_=N[pb].sum(0)
                    with np.errstate(invalid="ignore",divide="ignore"): hbf=sb/nb_
                    dbf=hbf[PI][ok]-hbf[PJ][ok]
                    agf=np.where(np.isnan(dbf)|(dbf==0),0.5,(np.sign(dbf)==ref).astype(float))
                    curve[f][0]+=agf.sum(); curve[f][1]+=len(agf); curve[f][2]+=nb_.mean()/(3*NS)
        res={"n_listeners":len(Ls),"n_cells":len(cells),"n_conditions":nc,"pairs_total":len(PI),"splits":NS*3,
             "selected_pairs_mean":float(np.mean(nsel)),"selected_pairs_range":[int(np.min(nsel)),int(np.max(nsel))]}
        Ah=acc_h.sum()/npair.sum(); res["A_human_panelB"]=float(Ah)
        bs_ix=[rng.integers(0,nc,nc) for _ in range(2000)]
        res["A_human_ci"]=[float(np.percentile([acc_h[i].sum()/npair[i].sum() for i in bs_ix],q)) for q in (2.5,97.5)]
        enc={};pv=[]
        for e in ENC:
            Ae=acc_e[e].sum()/npair.sum(); d=[(acc_h[i].sum()-acc_e[e][i].sum())/npair[i].sum() for i in bs_ix]
            p=min(1.0,2*min(np.mean(np.array(d)<=0),np.mean(np.array(d)>=0))); pv.append(max(p,1/2000))
            enc[e]={"A_encoder":float(Ae),"ci":[float(np.percentile([acc_e[e][i].sum()/npair[i].sum() for i in bs_ix],q)) for q in (2.5,97.5)],
                    "delta":float(Ah-Ae),"delta_ci":[float(np.percentile(d,2.5)),float(np.percentile(d,97.5))],"p_boot":float(max(p,1/2000)),
                    "by_panelA_gap":[[float(gb_e[e][k]/gb_n[k]) if gb_n[k] else None,float(gb_n[k]/(NS*3))] for k in range(4)]}
        for e,pa_ in zip(ENC,holm(pv)): enc[e]["p_holm"]=pa_
        res["by_panelA_gap_human"]=[[float(gb_h[k]/gb_n[k]) if gb_n[k] else None,float(gb_n[k]/(NS*3))] for k in range(4)]
        res["three_panel"]=enc
        res["panel_size_curve"]={str(f):{"ratings_per_cell":float(curve[f][2]),"agreement":float(curve[f][0]/curve[f][1])} for f in FR}
        xs=np.array([curve[f][2] for f in FR]); ys=np.array([curve[f][0]/curve[f][1] for f in FR])
        for e in ENC:
            a=enc[e]["A_encoder"]
            if a<=ys[0]: eq="<=%.2f"%xs[0]
            elif a>=ys[-1]: eq=">=%.2f"%xs[-1]
            else: eq=float(np.exp(np.interp(a,ys,np.log(xs))))
            enc[e]["listener_equivalent_ratings_per_cell"]=eq
        res["total_ratings_per_cell"]=float(N.sum(0).mean())
        # ---- B. fair top-1 / regret (two halves, both rotations)
        ties=[]; T={"human":[],**{e:[] for e in ENC}}; R={"human":[],**{e:[] for e in ENC}}; T3={"human":[],**{e:[] for e in ENC}}
        for s in range(NS):
            perm=rng.permutation(len(Ls)); halves=np.array_split(perm,2)
            Hh=[S[p].sum(0)/np.maximum(N[p].sum(0),1e-9) for p in halves]; Nh=[N[p].sum(0) for p in halves]
            for a,b in ((0,1),(1,0)):
                for k,c in enumerate(uc):
                    ix=cidx[c]; ix=ix[Nh[b][ix]>0]
                    if len(ix)<2: continue
                    ha=np.where(Nh[a][ix]>0,Hh[a][ix],np.nan); hb_=Hh[b][ix]
                    if np.isnan(ha).all(): continue
                    best=np.nanmax(hb_); top3=np.flatnonzero(hb_>=np.sort(hb_)[-min(3,len(hb_))]); truth=np.flatnonzero(hb_==best); ties.append(len(truth))
                    def pick(v):
                        m=np.nanmax(v); cand=np.flatnonzero(v==m); return int(rng.choice(cand))
                    picks={"human":pick(np.where(np.isnan(ha),-np.inf,ha)),**{e:pick(E[e][ix]) for e in ENC}}
                    for r_,j in picks.items():
                        T[r_].append((k,float(j in truth))); R[r_].append((k,float(best-hb_[j]))); T3[r_].append((k,float(j in top3)))
        def agg(D):
            a=np.array(D); return a
        fair={}
        base={r_:agg(R[r_]) for r_ in R}
        for r_ in T:
            ta=agg(T[r_]); ra=base[r_]; t3=agg(T3[r_])
            fair[r_]={"top1":float(ta[:,1].mean()),"top3":float(t3[:,1].mean()),"regret":float(ra[:,1].mean())}
        # paired regret difference human - encoder, condition bootstrap
        hr=pd.DataFrame(base["human"],columns=["k","v"]).groupby("k").v.mean()
        for e in ENC:
            er=pd.DataFrame(base[e],columns=["k","v"]).groupby("k").v.mean(); d=(hr-er).dropna().values
            bs=[d[rng.integers(0,len(d),len(d))].mean() for _ in range(2000)]
            fair[e]["regret_human_minus_encoder"]=float(d.mean()); fair[e]["ci"]=[float(np.percentile(bs,2.5)),float(np.percentile(bs,97.5))]
        res["fair_top1_regret"]=fair; res["fair_tied_best_mean"]=float(np.mean(ties)); res["fair_candidates_mean"]=float(np.mean([len(cidx[c]) for c in uc]))
        # ---- C. dependence
        syss=cells.sys.unique(); sidx={s:np.where(cells.sys.values==s)[0] for s in syss}
        cr={e:{"L2":[],"L3":[],"D":[]} for e in ENC}
        for b in range(500):
            ss=rng.choice(syss,len(syss)); cs=rng.choice(uc,len(uc))
            wsys=pd.Series(ss).value_counts(); wc=pd.Series(cs).value_counts()
            rows=[];groups=[];off=0
            for c,wcn in wc.items():
                ix=cidx[c]; keep=[i for i in ix for _ in range(int(wsys.get(cells.sys.values[i],0)))]
                for _ in range(int(wcn)):
                    if len(keep)>=4: groups.append(np.arange(off,off+len(keep)))
                    rows+=keep; off+=len(keep)
            rows=np.array(rows)
            if len(rows)<10: continue
            hh=h[rows]
            for e in ENC:
                ee=E[e][rows]; l2=sp(hh,ee); l3=L3(hh,ee,groups); cr[e]["L2"].append(l2); cr[e]["L3"].append(l3); cr[e]["D"].append(l3-l2)
        q=lambda v:[float(np.nanpercentile(v,2.5)),float(np.nanpercentile(v,97.5))]
        res["crossed_bootstrap"]={e:{k:q(v) for k,v in cr[e].items()} for e in ENC}
        loo={}
        for col in ("tgt","src"):
            loo[col]={}
            for e in ENC:
                vals=[]
                for spk in cells[col].unique():
                    keep=np.where(cells[col].values!=spk)[0]; g=[np.intersect1d(cidx[c],keep) for c in uc]; g=[x for x in g if len(x)>=4]
                    vals.append(L3(h,E[e],g))
                loo[col][e]=[float(np.nanmin(vals)),float(np.nanmax(vals)),len(vals)]
        res["leave_one_speaker_out_L3"]=loo
        out[ds]=res
        print(ds,"sel",round(res["selected_pairs_mean"]),"Ah",round(Ah,3),{e:(round(enc[e]["A_encoder"],3),[round(x,3) for x in enc[e]["delta_ci"]],round(enc[e]["p_holm"],4)) for e in ENC},flush=True)
        print("   curve",{f:(round(v["ratings_per_cell"],2),round(v["agreement"],3)) for f,v in res["panel_size_curve"].items()},"equiv",{e:enc[e]["listener_equivalent_ratings_per_cell"] for e in ENC},"total/cell",round(res["total_ratings_per_cell"],1),flush=True)
        print("   fair",{r_:{k:round(v,3) for k,v in fair[r_].items() if not isinstance(v,list)} for r_ in fair},flush=True)
        print("   crossed",{e:{k:[round(x,3) for x in v] for k,v in res["crossed_bootstrap"][e].items()} for e in ENC},flush=True)
        print("   loo",loo,flush=True)
    json.dump(out,open(os.path.join(B,"results",f"r1_{prefix}.json"),"w"),indent=1)
if __name__=="__main__":
    for p in (sys.argv[2:] or ["vcc2020","vcc2018"]): run(p)
