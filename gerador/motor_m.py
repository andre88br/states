import json, math, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from cenas import W,H,F,ctext
from registro_m import REG
from registro import wtime
from textos_m import FINAL, NUM, VOLTA
import sfx
FPS=30; parte=int(sys.argv[1]); D=f"m{parte}"
TL=json.load(open(f"{D}/timeline.json")); total=TL[-1]["ini"]+TL[-1]["dur"]
def fixw(ws):
    out=[];i=0
    while i<len(ws):
        ok=False
        for ext,num in NUM.items():
            n=len(ext.split())
            if " ".join(w[0].lower().strip(".,?") for w in ws[i:i+n])==ext:
                out.append([num,ws[i][1],ws[i+n-1][2]]); i+=n; ok=True; break
        if not ok:
            w=list(ws[i]); w[0]=VOLTA.get(w[0].strip(".,?"),w[0]); out.append(w); i+=1
    return out
for sc in TL: sc["words"]=fixw(sc["words"])

# ---------- efeitos sonoros ----------
SR=sfx.SR; track=np.zeros(int((total+4)*SR))
def put(x,t,g=1.0):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    e=min(len(track),i+len(x)); track[i:e]+=x[:e-i]*g
for k,sc in enumerate(TL):
    n,a,d=sc["cena"],sc["ini"],sc["dur"]
    if k>0: put(sfx.whoosh(),a-0.3)
    if sc.get("hit"):
        s=wtime(sc,sc["hit"])
        if s: x,off=sfx.braam(); put(x,s-off)
    if n=="m1_pipa":
        tt=a+0.6
        while tt<a+d-0.5: put(sfx.crunch(0.12),tt); tt+=0.5
    if n in("m1_corpos","m3_capsulas","m4_crime"):
        tt=a+0.3
        while tt<a+d-0.5: put(sfx.heartbeat(0.5),tt); tt+=1.0
    if n=="m1_bilhete": put(sfx.rustle(0.35),a+0.3)
    if n in("m1_luz","m4_ufo","m4_cta"): put(sfx.hum(d-0.3,0.3 if n!="m4_cta" else 0.15),a+0.2)
    if n=="m2_quem": put(sfx.static(d-0.4,0.08),a+0.2)
    if n=="m2_viagem": put(sfx.engine(d,0.3),a)
    if n=="m2_dinheiro":
        s2=wtime(sc,"nunca")
        if s2: put(sfx.whoosh(0.35),s2)
    if n=="m2_bar":
        tt=a+0.2
        while tt<a+d-0.2: put(sfx.tick(0.3),tt); tt+=0.5
    if n=="m2_gancho":
        tt=a+0.4
        while tt<a+d-0.5: put(sfx.crunch(0.15),tt); tt+=0.55
    if n=="m3_policia": put(sfx.siren(d-0.3,0.1),a+0.2)
    if n=="m3_grupo": put(sfx.static(d-0.4,0.15),a+0.2)
    if n=="m3_laudo":
        s2=wtime(sc,"causa")
        if s2: put(sfx.heartbeat(0.8)[:int(0.25*SR)],s2)
    if n=="m4_pasta":
        s2=wtime(sc,"solução")
        if s2: put(sfx.heartbeat(0.9)[:int(0.25*SR)],s2+0.1)
    if n=="m4_ritual": put(sfx.crackle(d,0.15),a)
track=np.clip(track,-1,1)
g=sfx.crickets(total+1,0.06)
with wave.open(f"{D}/grilos.wav","wb") as wv:
    wv.setnchannels(1);wv.setsampwidth(2);wv.setframerate(SR);wv.writeframes((g*32000).astype(np.int16).tobytes())
with wave.open(f"{D}/sfx.wav","wb") as wv:
    wv.setnchannels(1);wv.setsampwidth(2);wv.setframerate(SR);wv.writeframes((track*32000).astype(np.int16).tobytes())

# ---------- vídeo ----------
v=Image.new("L",(W,H),0); ImageDraw.Draw(v).ellipse([-300,-200,W+300,H+200],fill=255)
VIG=np.asarray(v.filter(ImageFilter.GaussianBlur(220)),dtype=np.float32)[...,None]/255
random.seed(99)
FLAKES=[[random.uniform(0,W),random.uniform(0,H),random.choice([2,3,3,4,6]),random.uniform(60,160),random.uniform(0,6)] for _ in range(240)]
SEMNEVE_={"p3_raiox","p3_rosto","p3_radiacao","p3_roupas","p3_gancho","p4_pasta","p4_teorias","p4_duvida"}
DEST={"NITERÓI":"y","1966":"y","MORRO":"y","CHUMBO":"y","MÁSCARAS":"y","MORTOS":"r","TERNO":"y","BILHETE":"y","ESTRANHAS":"r","LARANJA":"o","LUZ":"o","CÁPSULAS":"r","DINHEIRO":"g","NUNCA":"r","NERVOSO":"r","RELÓGIO":"y","LUTA":"r","CAUSA":"r","MORTE":"r","EXPERIÊNCIAS":"y","SECRETAS":"r","MUNDOS":"b","SOLUÇÃO":"r","EXTRATERRESTRE":"b","RITUAL":"r","TÓXICA":"r","CRIME":"r","SINAL":"y","VIDA":"y","MANOEL":"y","MIGUEL":"y","GOYTACAZES":"y","PAULO":"y","PIPA":"y","VINTÉM":"y","CHUVA":"b","ÁGUA":"b","DEZESSEIS":"y","DEZOITO":"y","INGERIR":"r","PROTEGER":"y","METAIS":"y","AGUARDAR":"y","POLÍCIA":"b","AUTÓPSIA":"y","OUTRO":"b","MUNDO":"b","PROTEGER?":"y","1959":"y","NOVE":"y","MONTANHA":"y","MORTA":"r","YUDIN":"y","SALVAR":"y","VIDA":"y","BARRACA":"y","DENTRO":"r","FORA":"r","DESESPERADOS":"r",
"DESCALÇOS":"b","MEIAS":"b","TRINTA":"b","GRAUS":"b","NEGATIVOS":"b","ASSUSTADOR":"r","ASSUSTADORA":"r","DOIS":"y","TRÊS":"y","DYATLOV":"y","NINGUÉM":"r",
"PEGADAS":"y","CEDRO":"y","GIGANTE":"y","CORPOS":"r","FOGUEIRA":"y","CINCO":"y","METROS":"y","ALGUÉM":"r","VOLTAR":"y","CAÍDOS":"r","QUATRO":"r",
"MAIO":"y","RAVINA":"y","COSTELAS":"r","ESMAGADAS":"r","LÍNGUA":"r","OLHOS":"r","RADIAÇÃO":"b","MORRIDO":"r","AMIGOS":"y","ÚLTIMA":"y",
"IRRESISTÍVEL":"r","SEGREDO":"r","MÍSSIL":"y","CAÇADORES":"y","PÂNICO":"r","YETI":"y","AVALANCHE":"b","2019":"y","2021":"y","POSSÍVEL":"y",
"FRIO":"b","ESCURO":"r","GALHOS":"y","MAIS":"r","COMENTA":"y","MISTÉRIO":"y","SUÍÇOS":"y","QUILÔMETRO":"y"}
COR={"o":(255,150,40),"g":(120,230,140),"y":(255,210,40),"r":(255,60,60),"b":(120,200,255),"w":(255,255,255)}
def chunks(words):
    out=[];cur=[]
    for i,(w,s,e) in enumerate(words):
        cur.append((w,s,e)); gap=(words[i+1][1]-e) if i+1<len(words) else 9
        if len(cur)>=3 or gap>0.3: out.append(cur); cur=[]
    if cur: out.append(cur)
    return [(c,c[0][1],min(out[i+1][0][1] if i+1<len(out) else 1e9,c[-1][2]+0.6)) for i,c in enumerate(out)]
def legenda(d,chunk,t0,t,y):
    pop=min(1,(t-t0)/0.12); size=86*(0.8+0.2*pop); f=F(size); sp=d.textlength(" ",font=f)
    ws=[(w.upper(),COR[DEST.get(w.upper().strip(".,?:"),"w")]) for w,_,_ in chunk]
    tot=sum(d.textlength(w,font=f) for w,_ in ws)+sp*(len(ws)-1)
    lines=[ws] if tot<W-120 else [ws[:(len(ws)+1)//2],ws[(len(ws)+1)//2:]]
    for li,L in enumerate(lines):
        x=(W-(sum(d.textlength(w,font=f) for w,_ in L)+sp*(len(L)-1)))/2
        for w,col in L:
            d.text((x,y+li*size*1.15),w,font=f,fill=col,stroke_width=int(size/9),stroke_fill=(0,0,0)); x+=d.textlength(w,font=f)+sp
def badge(d):
    f=F(40); txt=f"PARTE {parte} de 4"; w=d.textlength(txt,font=f)
    d.rounded_rectangle([(W-w)/2-30,120,(W+w)/2+30,195],radius=36,fill=(200,20,40)); d.text(((W-w)/2,133),txt,font=f,fill="white")
BGS={sc["cena"]:REG[sc["cena"]][0]() for sc in TL}
CH={sc["cena"]:chunks(sc["words"]) for sc in TL}
N=int(total*FPS)
ff=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
 "-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p",f"{D}/mudo.mp4"],stdin=subprocess.PIPE)
for fi in range(N):
    t=fi/FPS; sc=next((s for s in TL if s["ini"]<=t<s["ini"]+s["dur"]),TL[-1]); nome=sc["cena"]
    _,dyn,capy,(z0,z1,cx,cy)=REG[nome]; p=(t-sc["ini"])/sc["dur"]
    base=BGS[nome].copy()
    if dyn: dyn(base,p,t,sc)
    e=p*p*(3-2*p); z=z0+(z1-z0)*e; cw,ch=W/z,H/z
    x0=min(max(cx-cw/2,0),W-cw); y0=min(max(cy-ch/2,0),H-ch)
    if nome=="barraca" and 0.1<p<0.5: x0=min(max(x0+random.uniform(-6,6),0),W-cw); y0=min(max(y0+random.uniform(-6,6),0),H-ch)
    fr=base.resize((W,H),Image.BILINEAR,box=(x0,y0,x0+cw,y0+ch)); d=ImageDraw.Draw(fr)
    d2=ImageDraw.Draw(fr,"RGBA")
    for fl in FLAKES[:70]:
        x=(fl[0]+math.sin(t*0.5+fl[4])*40)%W; y=(fl[1]-t*fl[3]*0.15)%H; r=max(2,fl[2]-2); d2.ellipse([x-r,y-r,x+r,y+r],fill=(255,230,180,int(70+50*math.sin(t*2+fl[4]))))
    a=np.asarray(fr,dtype=np.float32)*VIG*max(0,min(1,(t-sc["ini"])/0.35,(sc["ini"]+sc["dur"]-t)/0.35))
    fr=Image.fromarray(a.clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(fr)
    if nome=="m1_capa":
        ctext(d,"O CASO DAS",70,(255,255,255),430); ctext(d,"MÁSCARAS",120,(255,210,40),520); ctext(d,"DE CHUMBO",120,(255,210,40),650); ctext(d,"Niterói, 1966",56,(220,220,235),800)
    badge(d)
    fim=sc is TL[-1] and t>sc["words"][-1][2]+0.2
    if not fim:
        for c,t0,t1 in CH[nome]:
            if t0<=t<t1: legenda(d,c,t0,t,capy)
    else:
        L=FINAL[parte]; y=1480 if parte==3 else 960-len(L)*60
        for k,(txt,col) in enumerate(L): ctext(d,txt,92,col,y+k*120)
    ff.stdin.write(fr.tobytes())
ff.stdin.close(); ff.wait()
T=f"{total:.2f}"
subprocess.run(["ffmpeg","-y","-v","error","-i",f"{D}/mudo.mp4","-i",f"{D}/voz.wav","-i",f"{D}/sfx.wav",
 "-i",f"{D}/grilos.wav",
 "-f","lavfi","-t",T,"-i","sine=frequency=55:sample_rate=44100","-f","lavfi","-t",T,"-i","sine=frequency=82.4:sample_rate=44100",
 "-filter_complex",f"[1:a]volume=1.6,acompressor=threshold=0.2:ratio=3[v];[2:a]volume=0.9[s];[3:a]volume=0.9[w];[4:a][5:a]amix=2,volume=0.3,tremolo=f=0.1:d=0.4[dr];[v][s][w][dr]amix=inputs=4:normalize=0,afade=t=out:st={total-2:.2f}:d=2,alimiter=limit=0.95[a]",
 "-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","160k","-shortest",f"{D}/Mascaras_Parte{parte}.mp4"],check=True)
print("ok",parte,round(total,1))
