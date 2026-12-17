"""Gera a narração com a voz clonada (Chatterbox) e confere cada trecho com o Whisper.
uso: gera.py <entrada> <saida>; entrada tem voz.wav, grupos.json e num.json"""
import sys,os,re,json,time,wave,unicodedata,difflib,warnings
warnings.filterwarnings("ignore")
import torch,numpy as np,librosa
from transformers import pipeline
from chatterbox.mtl_tts import ChatterboxMultilingualTTS as M
I,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True); D="cuda" if torch.cuda.is_available() else "cpu"; t0=time.time()
G=json.load(open(I+"/grupos.json",encoding="utf8")); print("Processador:",torch.cuda.get_device_name(0) if D=="cuda" else "CPU (lento: ative a GPU)",flush=True)
NUM=json.load(open(I+"/num.json",encoding="utf8")) if os.path.exists(I+"/num.json") else []
def norm(s):
    s=s.lower()
    for a,b in NUM: s=s.replace(a,b)
    s=re.sub(r"\bpara\b","pra",s); s=re.sub(r"\best[aá]\b","tá",s)
    return re.sub(r"[^a-z0-9]","",unicodedata.normalize("NFD",s))
asr=pipeline("automatic-speech-recognition",model="openai/whisper-small",device=D)
m=M.from_pretrained(device=D); m.prepare_conditionals(I+"/voz.wav",exaggeration=.7); print(f"Modelos prontos em {time.time()-t0:.0f}s",flush=True)
ck={}; t1=time.time(); total=0
for i,g in enumerate(G):
    best=0
    for seed in (11,23,42,77):
        torch.manual_seed(seed)
        with torch.inference_mode(): o=m.generate(g["say"],language_id="pt",cfg_weight=.3,exaggeration=.7,temperature=.8)
        o=o.squeeze().cpu().numpy(); k=f"{i:02d}_{seed}"; total+=len(o)/m.sr
        w=wave.open(f"{O}/{k}.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(m.sr); w.writeframes((np.clip(o,-1,1)*32767).astype("<i2").tobytes()); w.close()
        y=librosa.resample(o,orig_sr=m.sr,target_sr=16000)
        r=asr({"raw":y,"sampling_rate":16000},return_timestamps="word",generate_kwargs={"language":"pt","task":"transcribe"})
        s=difflib.SequenceMatcher(None,norm(g["text"]),norm(r["text"]),autojunk=False).ratio(); best=max(best,s)
        ck[k]={"score":round(s,3),"text":r["text"],"dur":len(y)/16000,"words":[[c["text"],*c["timestamp"]] for c in r["chunks"]]}
        print(f"[{time.time()-t1:.0f}s] trecho {i+1}/{len(G)} nota {s:.2f} |{r['text']}",flush=True)
        if s>=.96: break
json.dump(ck,open(O+"/check.json","w",encoding="utf8"),ensure_ascii=False); json.dump(G,open(O+"/grupos.json","w",encoding="utf8"),ensure_ascii=False)
print(f"PRONTO: {total:.0f}s de audio em {time.time()-t1:.0f}s",flush=True)
