import ssl, asyncio, os, json, subprocess, sys, wave, re
import numpy as np
import edge_tts.communicate as c
c.SSL_CTX = ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")
import forcapt, edge_tts
import importlib
SERIE=sys.argv[2] if len(sys.argv)>2 else 'textos'
TX=importlib.import_module(SERIE); PARTES,VOZ=TX.PARTES,TX.VOZ
from faster_whisper import WhisperModel
M=WhisperModel('small',device='cpu',compute_type='int8')
SR=44100; LEAD,TAIL,GAP=0.4,0.8,0.35
FON0={"Dyatlov":"Diátlov","Yuri":"Iúri","Yudin":"Iúdin","Yeti":"Iéti","1959":"mil novecentos e cinquenta e nove","2019":"dois mil e dezenove","2021":"dois mil e vinte e um"}
FON=getattr(TX,"FON",FON0)
parte=int(sys.argv[1]); PD=getattr(TX,"PASTA","m" if SERIE!="textos" else "p")+str(parte); os.makedirs(PD,exist_ok=True)
async def tts(text,out,rate):
    com=edge_tts.Communicate(text,VOZ,rate=rate,pitch="-4Hz",boundary="WordBoundary",proxy=os.environ.get("HTTPS_PROXY"))
    words=[]
    with open(out,"wb") as f:
        async for ch in com.stream():
            if ch["type"]=="audio": f.write(ch["data"])
            elif ch["type"]=="WordBoundary": words.append([ch["text"],ch["offset"]/1e7,(ch["offset"]+ch["duration"])/1e7])
    return words
def pcm(fn):
    r=subprocess.run(["ffmpeg","-v","error","-i",fn,"-f","s16le","-ac","1","-ar",str(SR),"-"],capture_output=True)
    return np.frombuffer(r.stdout,dtype=np.int16)
def idioma(fn):
    r=subprocess.run(["ffmpeg","-v","error","-i",fn,"-f","f32le","-ac","1","-ar","16000","-"],capture_output=True)
    _,info=M.transcribe(np.frombuffer(r.stdout,dtype=np.float32),beam_size=1,without_timestamps=True)
    return info.language,info.language_probability
def falar(frase,tag):
    txt=frase.replace('...',',').replace(',,',',')
    for k,v in FON.items(): txt=txt.replace(k,v)
    best=None
    for tent,rate in enumerate(["-10%","-12%","-8%","-14%","-6%"]):
        fn=f"{PD}/{tag}_{tent}.mp3"; w=asyncio.run(tts(txt,fn,rate)); lang,pr=idioma(fn)
        print(f"  [{lang} {pr:.2f}] {frase[:60]}",flush=True)
        if best is None or (lang=="pt" and pr>best[2]): best=(fn,w,pr if lang=="pt" else 0)
        if lang=="pt" and pr>=0.85: break
    return best
tl=[];aud=[];t=0.0;cenas=PARTES[parte];ruins=0
for i,(nome,txt,hit) in enumerate(cenas):
    brutas=[s for s in re.split(r'(?<=[^.][.?!])\s+',txt) if s.strip()]
    frases=[]
    for s in brutas:
        if frases and len(frases[-1].split())<6: frases[-1]+=" "+s
        else: frases.append(s)
    if len(frases)>1 and len(frases[-1].split())<6:
        ult=frases.pop(); frases[-1]+=" "+ult
    partes=[np.zeros(int(LEAD*SR),np.int16)]; words=[]; cur=LEAD
    for j,fr in enumerate(frases):
        fn,w,pr=falar(fr,f"s{i}_{j}"); ruins+=pr<0.85
        a=pcm(fn); orig=fr.split()
        for x,s,e in w: words.append((x,t+cur+s,t+cur+e))
        partes+= [a,np.zeros(int(GAP*SR),np.int16)]; cur+=len(a)/SR+GAP
    dur=cur-GAP+TAIL+(2.2 if i==len(cenas)-1 else 0)
    seg=np.concatenate(partes); seg=np.concatenate([seg,np.zeros(max(0,int(dur*SR)-len(seg)),np.int16)])[:int(dur*SR)]
    aud.append(seg); tl.append({"cena":nome,"ini":t,"dur":dur,"hit":hit,"words":words}); t+=dur
with wave.open(f"{PD}/voz.wav","wb") as wv:
    wv.setnchannels(1);wv.setsampwidth(2);wv.setframerate(SR);wv.writeframes(np.concatenate(aud).tobytes())
json.dump(tl,open(f"{PD}/timeline.json","w"),ensure_ascii=False,indent=1)
print("parte",parte,"total",round(t,1),"frases duvidosas:",ruins)
