"""Prosodic descriptors per wav: active-speech duration, internal pause ratio, F0 median and 10-90 range (semitones re 100 Hz).
usage: python prosody.py <filelist> <out.csv>"""
import sys,numpy as np,soundfile as sf,librosa,pyworld as pw,pandas as pd
from concurrent.futures import ProcessPoolExecutor
SR=16000
def feat(p):
    try:
        x,sr=sf.read(p,dtype="float64",always_2d=False)
        if x.ndim>1: x=x.mean(1)
        if sr!=SR: x=librosa.resample(x,orig_sr=sr,target_sr=SR)
        iv=librosa.effects.split(x,top_db=35,frame_length=512,hop_length=160)
        if len(iv)==0: return (p,np.nan,np.nan,np.nan,np.nan,np.nan)
        speech=sum(e-s for s,e in iv)/SR; span=(iv[-1][1]-iv[0][0])/SR
        f0,t=pw.dio(x,SR,frame_period=10); f0=pw.stonemask(x,f0,t,SR)
        v=f0[f0>0]
        if len(v)<5: return (p,speech,1-speech/span if span>0 else np.nan,np.nan,np.nan,len(x)/SR)
        st=12*np.log2(v/100.0)
        return (p,speech,1-speech/span,float(np.median(st)),float(np.percentile(st,90)-np.percentile(st,10)),len(x)/SR)
    except Exception as e:
        return (p,np.nan,np.nan,np.nan,np.nan,np.nan)
if __name__=="__main__":
    files=[l.strip() for l in open(sys.argv[1],encoding="utf-8") if l.strip()]
    with ProcessPoolExecutor(int(__import__('os').environ.get('PROS_W','10'))) as ex: R=list(ex.map(feat,files,chunksize=32))
    pd.DataFrame(R,columns=["path","speech_dur","pause_ratio","f0_med_st","f0_range_st","total_dur"]).to_csv(sys.argv[2],index=False)
    print("done",len(R))
