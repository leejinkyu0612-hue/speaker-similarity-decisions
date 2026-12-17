"""Fig. 2: panel-size curves for all six data sets (values = results/r1_*.json, same as Table S1)."""
import os,json,sys
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
B=sys.argv[1]; R=os.path.join(B,"results"); OUT=os.path.join(B,"figures")
r1={**json.load(open(os.path.join(R,"r1_vcc2018.json"))),**json.load(open(os.path.join(R,"r1_vcc2020.json")))}
plt.rcParams.update({"font.family":"serif","font.serif":["Times New Roman","DejaVu Serif"],"font.size":8.5,"axes.linewidth":0.6,"xtick.major.width":0.6,"ytick.major.width":0.6,"pdf.fonttype":42})
ENC=[("ge2e","GE2E","#1f4e79","-"),("ecapa","ECAPA","#c0504d","--"),("wespeaker","ResNet34","#4f8a3c","-."),("xvector","x-vector","#7f5fa8",":")]
DS=[("VCC2020-en-intra","2020 EN intra"),("VCC2020-en-cross","2020 EN cross"),("VCC2020-ja-intra","2020 JA intra"),("VCC2020-ja-cross","2020 JA cross"),("VCC2018-HUB","2018 HUB"),("VCC2018-SPO","2018 SPOKE")]
fig,axs=plt.subplots(2,3,figsize=(7.0,3.0),sharey=True,sharex=True)
for a,(k,lab) in zip(axs.flat,DS):
    cv=r1[k]["panel_size_curve"]; ks=sorted(cv,key=float); x=[cv[q]["ratings_per_cell"] for q in ks]; y=[cv[q]["agreement"] for q in ks]
    for e,n,c,ls in ENC: a.axhline(r1[k]["three_panel"][e]["A_encoder"],color=c,ls=ls,lw=1.0)
    a.plot(x,y,"o-",color="black",ms=3,lw=1.1,zorder=5)
    a.axhline(0.5,color="0.6",lw=0.5,ls=(0,(1,2)))
    a.set_xscale("log"); a.set_xticks([0.5,1,2,4,8]); a.set_xticklabels(["0.5","1","2","4","8"]); a.minorticks_off(); a.set_xlim(0.45,12); a.set_ylim(0.48,1.0)
    a.text(0.96,0.1,lab,transform=a.transAxes,ha="right",va="bottom",fontsize=8.5)
    for s in ["top","right"]: a.spines[s].set_visible(False)
for a in axs[1]: a.set_xlabel("Ratings per cell in panel B")
for a in axs[:,0]: a.set_ylabel("Agreement with panel C")
h=[Line2D([],[],color="black",marker="o",ms=3,lw=1.1,label="Listener panel B (subsampled)")]+[Line2D([],[],color=c,ls=ls,lw=1.0,label=n) for e,n,c,ls in ENC]
fig.legend(handles=h,loc="upper center",ncol=5,frameon=False,fontsize=8,bbox_to_anchor=(0.5,1.0),handlelength=2.2,columnspacing=1.2)
fig.subplots_adjust(left=0.08,right=0.99,bottom=0.14,top=0.89,wspace=0.08,hspace=0.12)
for ext in ("pdf","png"): fig.savefig(os.path.join(OUT,"Figure2."+ext),dpi=600 if ext=="png" else None)
print({k:[round(r1[k]["panel_size_curve"][q]["agreement"],3) for q in sorted(r1[k]["panel_size_curve"],key=float)] for k,_ in DS})


