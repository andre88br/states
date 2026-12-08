import json,wave,re,sys,importlib,unicodedata
import numpy as np
from faster_whisper import WhisperModel
M=WhisperModel('small',device='cpu',compute_type='int8')
def nz(s): return unicodedata.normalize("NFKD",s.lower()).encode("ascii","ignore").decode().strip(".,?!:;")
mod=sys.argv[1]; TX=importlib.import_module(mod); pasta=getattr(TX,"PASTA","p")
FON=getattr(TX,"FON",{"Dyatlov":"Diátlov","Yuri":"Iúri","Yudin":"Iúdin","Yeti":"Iéti","1959":"mil novecentos e cinquenta e nove","2019":"dois mil e dezenove","2021":"dois mil e vinte e um"})
ruins=[]
for parte in sys.argv[2:]:
    tl=json.load(open(f"{pasta}{parte}/timeline.json"))
    w=wave.open(f"{pasta}{parte}/voz.wav"); sr=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
    for sc,(nome,txt,_) in zip(tl,TX.PARTES[int(parte)]):
        for k,v in FON.items(): txt=txt.replace(k,v)
        txt=txt.replace("...",",")
        frases=[f for f in re.split(r'(?<=[.?!:])\s+',txt) if len(f.split())>=2]
        ws=sc["words"]; pos=0
        for f in frases:
            toks=[nz(x) for x in f.split() if nz(x)]
            i=pos
            while i<len(ws) and nz(ws[i][0])!=toks[0]: i+=1
            if i>=len(ws): continue
            j=min(len(ws)-1,i+len(toks)-1); pos=j+1
            s=ws[i][1]-0.05; e=ws[j][2]+0.1; seg=a[int(s*sr):int(e*sr)]
            if len(seg)<sr*0.5: continue
            seg16=np.interp(np.arange(0,len(seg),sr/16000),np.arange(len(seg)),seg).astype(np.float32)
            _,info=M.transcribe(seg16,beam_size=1,without_timestamps=True)
            if info.language!="pt" or info.language_probability<0.8:
                ruins.append((parte,nome,f,info.language,round(info.language_probability,2)))
print("SUSPEITAS:",len(ruins))
for r in ruins: print(r)
