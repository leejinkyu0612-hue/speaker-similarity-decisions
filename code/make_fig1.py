"""Fig. 1 (post hoc): Delta A under independent vs circular pair selection. Values from results/r2_vcc2020.json, r2_vcc2018.json."""
import json,os,sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
B=sys.argv[1]; R=os.path.join(B,"results"); OUT=os.path.join(B,"figures")
plt.rcParams.update({"font.family":"serif","font.serif":["Times New Roman","DejaVu Serif"],"font.size":8.5,"axes.linewidth":0.6,"xtick.major.width":0.6,"ytick.major.width":0.6,"mathtext.fontset":"stix","pdf.fonttype":42})
J={**json.load(open(os.path.join(R,"r2_vcc2020.json"),encoding="utf-8")),**json.load(open(os.path.join(R,"r2_vcc2018.json"),encoding="utf-8"))}
DS=[("VCC2020-en-intra","2020 EN intra"),("VCC2020-en-cross","2020 EN cross"),("VCC2020-ja-intra","2020 JA intra"),("VCC2020-ja-cross","2020 JA cross"),("VCC2018-HUB","2018 HUB"),("VCC2018-SPO","2018 SPOKE")]
EN=[("cent_ge2e","GE2E"),("cent_ecapa","ECAPA"),("cent_wespeaker","ResNet34"),("cent_xvector","x-vector")]
rows=[]
for k,lab in DS:
    v=J[k]; c=v["circular_same_panels"]
    for e,el in EN:
        ind=v["A_human"]-v["scores"][e]["A"]; cir=c["A_human"]-c[e]
        rows.append((lab,el,ind,cir))
json.dump([dict(data=a,encoder=b,deltaA_independent=round(c,4),deltaA_circular=round(d,4)) for a,b,c,d in rows],open(os.path.join(OUT,"fig1_values.json"),"w"),indent=1)
fig,ax=plt.subplots(figsize=(3.4,4.3))
y=0; yt=[]; yl=[]; gy=[]
for i,(k,lab) in enumerate(DS):
    sub=[r for r in rows if r[0]==lab]
    top=y
    for r in sub:
        ax.plot([r[2],r[3]],[y,y],color="0.55",lw=0.9,zorder=1)
        ax.scatter(r[2],y,s=16,facecolor="white",edgecolor="#1f4e79",lw=0.9,zorder=3)
        ax.scatter(r[3],y,s=16,color="#c0504d",zorder=3)
        yt.append(y); yl.append(r[1]); y+=1
    gy.append((lab,(top+y-1)/2,top,y-1)); y+=0.9
ax.axvline(0,color="0.2",lw=0.6,ls="--",zorder=0)
ax.set_yticks(yt); ax.set_yticklabels(yl,fontsize=7.5); ax.invert_yaxis()
for lab,mid,t0,t1 in gy:
    ax.text(1.02,mid,lab,transform=ax.get_yaxis_transform(),va="center",ha="left",fontsize=7.5)
    ax.axhspan(t0-0.45,t1+0.45,color="0.94" if DS.index(next(d for d in DS if d[1]==lab))%2==0 else "white",zorder=-1,lw=0)
ax.set_xlabel(r"$\Delta A$ = agreement of panel B $-$ agreement of encoder")
ax.set_xlim(-0.08,0.14); ax.tick_params(axis="y",length=0)
for s in ["top","right"]: ax.spines[s].set_visible(False)
from matplotlib.lines import Line2D
h=[Line2D([],[],marker="o",ls="",mfc="white",mec="#1f4e79",ms=4.5,label="Independent (panel A)"),Line2D([],[],marker="o",ls="",color="#c0504d",ms=4.5,label="Circular (panels A, B, C)")]
ax.legend(handles=h,loc="lower center",bbox_to_anchor=(0.5,1.06),ncol=2,frameon=False,fontsize=7.5,handletextpad=0.3,columnspacing=1.0)
ax.text(-0.004,-0.9,"$\\leftarrow$ encoder\nmore consistent",fontsize=6.8,color="0.3",ha="right",va="bottom",linespacing=1.0)
ax.text(0.004,-0.9,"panel B $\\rightarrow$\nmore consistent",fontsize=6.8,color="0.3",ha="left",va="bottom",linespacing=1.0)
fig.subplots_adjust(left=0.2,right=0.76,top=0.87,bottom=0.1)
for ext in ("pdf","png"): fig.savefig(os.path.join(OUT,"Figure1."+ext),dpi=600 if ext=="png" else None)
n_c=sum(r[3]>0 for r in rows); n_i=sum(r[2]>0 for r in rows); sh=[r[3]-r[2] for r in rows]
print("panel B ahead circular",n_c,"independent",n_i,"shift range",round(min(sh),4),round(max(sh),4))

