"""Speaker embeddings for a list of wav files with four public pretrained encoders (CPU).
usage: python embed.py <filelist.txt> <out_prefix> [models=ge2e,ecapa,wespeaker,wavlm]
Writes <out_prefix>_<model>.npy (rows follow filelist) and <out_prefix>_timing.json."""
import sys,os,json,time,numpy as np,soundfile as sf,librosa,torch
NT=int(os.environ.get("EMB_THREADS","8")); torch.set_num_threads(NT)
SR=16000
def load(p):
    x,sr=sf.read(p,dtype="float32",always_2d=False)
    if x.ndim>1: x=x.mean(1)
    if sr!=SR: x=librosa.resample(x,orig_sr=sr,target_sr=SR)
    return x
class GE2E:
    def __init__(s):
        from resemblyzer import VoiceEncoder,preprocess_wav; s.e=VoiceEncoder("cpu",verbose=False); s.pp=preprocess_wav
    def __call__(s,x): return s.e.embed_utterance(s.pp(x,source_sr=SR))
class ECAPA:
    def __init__(s):
        from speechbrain.inference.speaker import EncoderClassifier; from speechbrain.utils.fetching import LocalStrategy
        s.m=EncoderClassifier.from_hparams(source="speechbrain/spkrec-ecapa-voxceleb",savedir=os.path.join(os.path.dirname(__file__),"..","models","ecapa"),run_opts={"device":"cpu"},local_strategy=LocalStrategy.COPY)
    def __call__(s,x):
        with torch.no_grad(): return s.m.encode_batch(torch.from_numpy(x)[None]).squeeze().numpy()
class WeSpeaker:
    def __init__(s):
        import onnxruntime as ort,urllib.request
        p=os.path.join(os.path.dirname(__file__),"..","models","voxceleb_resnet34.onnx")
        if not os.path.exists(p):
            os.makedirs(os.path.dirname(p),exist_ok=True)
            urllib.request.urlretrieve("https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34/resolve/main/voxceleb_resnet34.onnx",p)
        so=ort.SessionOptions(); so.intra_op_num_threads=NT
        s.s=ort.InferenceSession(p,so,providers=["CPUExecutionProvider"]); s.n=s.s.get_inputs()[0].name
    def __call__(s,x):
        import torchaudio.compliance.kaldi as k
        f=k.fbank(torch.from_numpy(x)[None]*32768,num_mel_bins=80,frame_length=25,frame_shift=10,dither=0.0,sample_frequency=SR,window_type="hamming")
        f=f-f.mean(0,keepdim=True)
        return s.s.run(None,{s.n:f[None].numpy()})[0].squeeze()
class WavLM:
    def __init__(s):
        from transformers import AutoFeatureExtractor,WavLMForXVector
        s.fe=AutoFeatureExtractor.from_pretrained("microsoft/wavlm-base-plus-sv"); s.m=WavLMForXVector.from_pretrained("microsoft/wavlm-base-plus-sv").eval()
    def __call__(s,x):
        i=s.fe(x,sampling_rate=SR,return_tensors="pt")
        with torch.no_grad(): return s.m(**i).embeddings.squeeze().numpy()
class XVEC(ECAPA):
    def __init__(s):
        from speechbrain.inference.speaker import EncoderClassifier; from speechbrain.utils.fetching import LocalStrategy
        s.m=EncoderClassifier.from_hparams(source="speechbrain/spkrec-xvect-voxceleb",savedir=os.path.join(os.path.dirname(__file__),"..","models","xvect"),run_opts={"device":"cpu"},local_strategy=LocalStrategy.COPY)
M={"xvector":XVEC,"ge2e":GE2E,"ecapa":ECAPA,"wespeaker":WeSpeaker,"wavlm":WavLM}
if __name__=="__main__":
    files=[l.strip() for l in open(sys.argv[1],encoding="utf-8") if l.strip()]
    out=sys.argv[2]; names=(sys.argv[3] if len(sys.argv)>3 else "ge2e,ecapa,wespeaker,xvector").split(",")
    wavs=files
    tim={}
    for n in names:
        m=M[n](); t=time.time(); E=[]
        for i,f in enumerate(wavs):
            x=load(f)
            E.append(np.asarray(m(x),dtype=np.float32))
            if i%500==0: print(n,i,round(time.time()-t,1),flush=True)
        np.save(f"{out}_{n}.npy",np.stack(E)); tim[n]={"files":len(wavs),"sec":round(time.time()-t,2),"ms_per_file":round(1000*(time.time()-t)/len(wavs),1)}
        print(n,tim[n],flush=True)
    json.dump(tim,open(f"{out}_timing_{'-'.join(names)}.json","w"),indent=1)


