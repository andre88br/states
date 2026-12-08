from cenas import *
from registro import wtime, bg_mesa, bg_escuro, stamp, folder
import sfx
PELE_ET=(110,78,50)
def casas(d,y,seed,cores=None,janelas=None,escala=1.0):
    random.seed(seed); x=-40
    while x<W+40:
        w=int(random.randint(140,240)*escala); h=int(random.randint(120,220)*escala)
        c=random.choice(cores or [(200,190,170),(180,170,150),(210,200,180),(170,180,190)])
        d.rectangle([x,y-h,x+w,y],fill=c); d.polygon([(x-15,y-h),(x+w/2,y-h-70*escala),(x+w+15,y-h)],fill=(140,70,50))
        for k in range(2):
            jx=x+25+k*(w-80); d.rectangle([jx,y-h+40*escala,jx+45*escala,y-h+90*escala],fill=janelas or (90,110,130))
        x+=w+random.randint(10,40)
def menina(d,x,y,s=1.0,col=(15,15,22),ph=None,run=False,flip=False):
    f=-1 if flip else 1
    d.polygon([(x-30*s,y-205*s),(x+30*s,y-205*s),(x+38*s,y-120*s),(x-38*s,y-120*s)],fill=col)
    d.ellipse([x-26*s,y-240*s,x+26*s,y-188*s],fill=col)
    d.polygon([(x-30*s,y-150*s),(x+30*s,y-150*s),(x+55*s,y-55*s),(x-55*s,y-55*s)],fill=col)
    sw=math.sin(ph)*(30 if run else 14)*s if ph is not None else 0
    d.line([(x-12*s,y-60*s),(x-14*s+sw,y)],fill=col,width=int(13*s)); d.line([(x+12*s,y-60*s),(x+14*s-sw,y)],fill=col,width=int(13*s))
    if run: d.line([(x+20*s*f,y-140*s),(x+60*s*f-sw,y-100*s)],fill=col,width=int(11*s)); d.line([(x-20*s*f,y-140*s),(x-55*s*f+sw,y-95*s)],fill=col,width=int(11*s))
def criatura(d,x,y,s=1.0,t=0,brilho=1.0):
    c=PELE_ET; d.ellipse([x-120*s,y-200*s,x+120*s,y],fill=c)
    d.ellipse([x-150*s,y-110*s,x-40*s,y+10*s],fill=c); d.ellipse([x+40*s,y-110*s,x+150*s,y+10*s],fill=c)
    d.ellipse([x-110*s,y-380*s,x+110*s,y-170*s],fill=c)
    for k in (-60,0,60): d.ellipse([x+k*s-30*s,y-420*s+abs(k)*0.4*s,x+k*s+30*s,y-350*s+abs(k)*0.4*s],fill=c)
    g=int(150+105*brilho)
    for ex in (-48,48): d.ellipse([x+ex*s-38*s,y-300*s,x+ex*s+38*s,y-240*s],fill=(g,20,20))
    d.arc([x-80*s,y-360*s,x+20*s,y-300*s],200,260,fill=(170,130,95),width=int(6*s))
def cabeca_et(d,cx,cy,s,t):
    c=PELE_ET; d.ellipse([cx-300*s,cy-340*s,cx+300*s,cy+360*s],fill=c)
    for k in (-170,0,170): d.ellipse([cx+k*s-85*s,cy-450*s+abs(k)*0.35*s,cx+k*s+85*s,cy-270*s+abs(k)*0.35*s],fill=c)
    g=0.5+0.5*math.sin(t*3)
    for ex in (-130,130):
        d.ellipse([cx+ex*s-110*s,cy-90*s,cx+ex*s+110*s,cy+80*s],fill=(int(180+70*g),25,25))
        d.ellipse([cx+ex*s-40*s,cy-60*s,cx+ex*s-5*s,cy-25*s],fill=(255,170,170))
    d.line([(cx-60*s,cy+230*s),(cx+60*s,cy+230*s)],fill=(70,45,30),width=int(10*s))
    sx=cx-250*s+((t*0.3)%1)*500*s; d.arc([sx-80*s,cy-300*s,sx+80*s,cy-100*s],200,250,fill=(180,140,100),width=int(14*s))
def caminhao(d,x,y,s,cab=(60,80,50),lona=(80,100,60)):
    d.rectangle([x,y-230*s,x+360*s,y],fill=lona); d.chord([x,y-300*s,x+360*s,y-160*s],180,360,fill=lona)
    d.rectangle([x+370*s,y-170*s,x+520*s,y],fill=cab); d.rectangle([x+420*s,y-150*s,x+500*s,y-90*s],fill=(170,200,210))
    for wx in (x+70*s,x+280*s,x+450*s): d.ellipse([wx-45*s,y-30*s,wx+45*s,y+60*s],fill=(20,20,20))
def jornal(im,cx,cy,ang,s,txt="ET EM VARGINHA?"):
    tmp=Image.new("RGBA",(600,420),(0,0,0,0)); td=ImageDraw.Draw(tmp)
    td.rectangle([0,0,599,419],fill=(240,235,220)); f=F(56); w=td.textlength(txt,font=f); td.text((300-w/2,25),txt,font=f,fill=(20,20,20))
    td.rectangle([30,110,280,380],fill=(150,150,150))
    for i in range(9): td.line([(310,120+i*30),(570,120+i*30)],fill=(90,90,90),width=6)
    tmp=tmp.resize((int(600*s),int(420*s))).rotate(ang,expand=True,resample=Image.BICUBIC); im.paste(tmp,(int(cx-tmp.width/2),int(cy-tmp.height/2)),tmp)
def interrog(d,t,y,col=(255,210,40),size=200): s=1+0.06*math.sin(t*3); ctext(d,"?",int(size*s),col,y)
# ---------- fundos ----------
def bg_capa():
    im=sky(61,(5,8,25),(35,30,60),180); d=ImageDraw.Draw(im)
    d.polygon([(0,1150),(300,1000),(700,1080),(W,950),(W,1400),(0,1400)],fill=(15,25,22)); casas(d,1400,3,[(30,30,40)],(230,200,120),0.9)
    d.rectangle([0,1400,W,H],fill=(10,14,12))
    random.seed(9)
    for _ in range(25): x=random.randint(0,W); y=random.randint(1500,1900); d.ellipse([x-90,y-50,x+90,y+50],fill=(15,30,20))
    return im
def bg_baldio():
    im=sky(62,(120,125,135),(170,170,170),0); d=ImageDraw.Draw(im); casas(d,1150,4)
    d.rectangle([0,1150,W,H],fill=(110,85,60)); random.seed(2)
    for _ in range(600): x=random.randint(0,W); y=random.randint(1160,H); d.line([(x,y),(x+random.randint(-6,6),y-random.randint(10,28))],fill=(80,110,50),width=3)
    for _ in range(8): x=random.randint(0,W); y=random.randint(1300,1850); d.ellipse([x-90,y-18,x+90,y+18],fill=(130,140,155))
    return im
def bg_muro():
    im=sky(63,(100,105,115),(150,150,155),0); d=ImageDraw.Draw(im)
    d.rectangle([0,700,W,1450],fill=(150,80,60))
    for r,y in enumerate(range(700,1450,50)):
        for x in range(-60+(r%2)*60,W,120): d.rectangle([x,y,x+116,y+46],outline=(120,60,45),width=4)
    d.rectangle([0,1450,W,H],fill=(100,80,60))
    for x in (120,200,280): menina(d,x,1650,0.95,(20,20,28))
    return im
def bg_close(): return bg_escuro((8,5,5),(30,15,12))
def bg_rua():
    im=sky(64,(110,115,125),(160,160,165),0); d=ImageDraw.Draw(im); casas(d,1250,6,escala=1.2)
    d.rectangle([0,1250,W,1330],fill=(150,150,150)); d.rectangle([0,1330,W,H],fill=(80,80,85))
    for x in range(0,W,180): d.rectangle([x,1590,x+100,1610],fill=(220,220,220))
    return im
def bg_mato():
    im=sky(65,(20,15,30),(70,40,50),40); d=ImageDraw.Draw(im)
    trees(d,1300,0,(10,25,15),5,350,600,70); d.rectangle([0,1300,W,H],fill=(12,20,12))
    trees(d,1700,0,(6,15,8),6,300,500,90); return im
def bg_matodia():
    im=sky(66,(130,140,145),(180,180,175),0); d=ImageDraw.Draw(im)
    trees(d,1200,0,(40,70,45),7,300,500,70); d.rectangle([0,1200,W,H],fill=(80,90,55))
    x,y=120,1550; d.rectangle([x,y-250,x+420,y],fill=(190,30,30)); d.rectangle([x+430,y-200,x+580,y],fill=(190,30,30)); d.rectangle([x+470,y-180,x+560,y-110],fill=(170,200,210))
    d.rectangle([x+20,y-230,x+400,y-210],fill=(220,220,220))
    for wx in (x+90,x+330,x+500): d.ellipse([wx-50,y-30,wx+50,y+70],fill=(20,20,20))
    return im
def bg_hospital():
    im=sky(67,(5,8,25),(30,35,60),120); d=ImageDraw.Draw(im)
    d.rectangle([140,700,940,1450],fill=(210,215,220))
    for i in range(4):
        for j in range(5): d.rectangle([190+i*190,760+j*130,280+i*190,840+j*130],fill=(250,230,150) if (i+j)%3 else (60,70,90))
    d.rectangle([500,560,580,760],fill=(220,30,30)); d.rectangle([440,620,640,700],fill=(220,30,30))
    d.rectangle([0,1450,W,H],fill=(60,60,65)); x,y=600,1700
    d.rectangle([x,y-200,x+380,y],fill=(240,240,240)); d.rectangle([x-130,y-150,x,y],fill=(240,240,240)); d.rectangle([x+150,y-170,x+230,y-90],fill=(220,30,30))
    for wx in (x-60,x+300): d.ellipse([wx-45,y-25,wx+45,y+65],fill=(20,20,20))
    return im
def bg_policial():
    im=bg_escuro((5,8,20),(15,20,40)); d=ImageDraw.Draw(im); c=(25,30,45)
    d.ellipse([440,600,640,820],fill=c); d.rectangle([420,580,660,620],fill=c); d.polygon([(450,600),(630,600),(600,500),(480,500)],fill=c)
    d.polygon([(360,830),(720,830),(800,1350),(280,1350)],fill=c); return im
def bg_mesa_et(): return bg_mesa()
def bg_ruachuva():
    im=sky(68,(70,75,85),(110,110,115),0); d=ImageDraw.Draw(im)
    d.rectangle([0,650,W,1450],fill=(140,140,135))
    for y in range(650,1450,90): d.line([(0,y),(W,y)],fill=(120,120,115),width=4)
    d.rectangle([0,1450,W,H],fill=(60,62,68))
    for k in range(6): x=random.randint(0,W); d.ellipse([x-120,1600+k*40,x+120,1630+k*40],fill=(90,95,110))
    c=(55,55,60); x,y=600,1450
    d.ellipse([x-45,y-330,x+45,y-240],fill=c); d.ellipse([x-90,y-260,x+90,y-30],fill=c); d.ellipse([x-110,y-120,x-10,y+10],fill=c); d.ellipse([x+10,y-120,x+110,y+10],fill=c)
    return im
def bg_cidade_tarde():
    im=sky(69,(60,40,80),(240,150,90),0); d=ImageDraw.Draw(im); casas(d,1350,8,[(40,30,40)],(60,50,60),1.0); d.rectangle([0,1350,W,H],fill=(35,25,35))
    return im
def bg_cidadedia():
    im=sky(70,(110,170,230),(210,230,245),0); d=ImageDraw.Draw(im); casas(d,1500,11,escala=1.1)
    d.rectangle([0,1500,W,H],fill=(120,150,90)); d.rectangle([520,780,580,1500],fill=(190,195,200))
    for k in range(4): d.line([(470,1500),(530,780+k*180)],fill=(170,175,180),width=10); d.line([(630,1500),(570,780+k*180)],fill=(170,175,180),width=10)
    return im
# ---------- dinâmicos ----------
def dy_capa(im,p,t,sc):
    d=ImageDraw.Draw(im); on=(int(t*0.7)%4)!=3
    if on:
        for ex in (500,580): d.ellipse([ex-24,1650-14,ex+24,1650+14],fill=(255,30,30))
def dy_tarde(im,p,t,sc):
    d=ImageDraw.Draw(im)
    for k in range(3): menina(d,150+p*420+k*110,1600+(k%2)*30,1.0,ph=t*4+k)
def dy_viu(im,p,t,sc):
    d=ImageDraw.Draw(im); criatura(d,800,1450,1.0,t,0.5+0.5*math.sin(t*3))
def dy_close(im,p,t,sc): d=ImageDraw.Draw(im); cabeca_et(d,540,1050,1.0,t)
def dy_fuga(im,p,t,sc):
    d=ImageDraw.Draw(im)
    for k in range(3): menina(d,900-p*1000+k*130,1600+(k%2)*35,1.1,ph=t*11+k,run=True,flip=True)
def dy_olhos_mato(im,p,t,sc):
    d=ImageDraw.Draw(im); random.seed(4)
    for k in range(6):
        x=random.randint(120,960); y=random.randint(1000,1700); on=(int(t*1.3+k*0.7)%3)!=0
        if on and t-sc["ini"]>k*0.6: d.ellipse([x-18,y-10,x+2,y+6],fill=(255,30,30)); d.ellipse([x+18,y-10,x+38,y+6],fill=(255,30,30))
def dy_bombeiros(im,p,t,sc):
    d=ImageDraw.Draw(im)
    for k,x in enumerate((900-p*250,1060-p*250)):
        y=1650; c=(30,30,35); d.ellipse([x-28,y-250,x+28,y-195],fill=c); d.chord([x-40,y-270,x+40,y-215],180,360,fill=(220,180,40))
        d.polygon([(x-40,y-190),(x+40,y-190),(x+34,y-60),(x-34,y-60)],fill=c); d.rectangle([x-30,y-60,x-6,y],fill=c); d.rectangle([x+6,y-60,x+30,y],fill=c)
    x0=900-p*250; d.rectangle([x0+20,1530,x0+140,1560],fill=(180,170,150))
def dy_caminhoes(im,p,t,sc):
    d=ImageDraw.Draw(im)
    for k in range(2): caminhao(d,-600+p*1900-k*650,1560+k*60,0.9)
    s=wtime(sc,"rotina")
    if s and t>=s: stamp(im,"ROTINA?",540,900,0.9,-10,(255,210,40))
def dy_hospital(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); on=int(t*4)%2
    if on: d.ellipse([720,1440,980,1630],fill=(255,40,40,90))
def dy_policial(im,p,t,sc):
    d=ImageDraw.Draw(im); q=min(1,p*1.3); pts=[]
    for i in range(int(q*100)):
        x=90+i*9; ph=(i%25)
        y=1550-(120 if ph==10 else -60 if ph==12 else 0)*(1 if i<70 else 0)
        pts.append((x,y))
    if len(pts)>1: d.line(pts,fill=(80,220,120),width=6)
def dy_jornais(im,p,t,sc):
    for k in range(4):
        q=min(1,max(0,(t-sc["ini"]-k*0.9)/0.6))
        if q<=0: continue
        jornal(im,300+(k%2)*480,750+k*230,(-14+k*9)*(1-q*0.3)+(1-q)*60,0.75*(0.5+0.5*q))
def dy_imprensa(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA")
    for k,x in enumerate((220,540,860)):
        d.rectangle([x-90,1150,x+90,1270],fill=(40,40,45)); d.ellipse([x+60,1170,x+130,1250],fill=(60,60,70)); d.rectangle([x-20,1270,x+20,1650],fill=(40,40,45))
    for k in range(3):
        d.line([(360+k*180,1900),(420+k*120,1350)],fill=(30,30,30),width=12); d.ellipse([400+k*120,1290,450+k*120,1370],fill=(50,50,55))
    random.seed(int(t*5))
    if random.random()<0.35:
        x,y=random.randint(100,980),random.randint(700,1100)
        for r in range(200,0,-40): d.ellipse([x-r,y-r,x+r,y+r],fill=(255,255,255,40))
def dy_inq(im,p,t,sc):
    d=ImageDraw.Draw(im); folder(d,"INQUÉRITO — EXÉRCITO"); s=wtime(sc,"surpreendente")
    if s and t>=s: stamp(im,"CONCLUÍDO",540,1150,1.0,-12,(40,120,60))
def dy_contra(im,p,t,sc):
    d=ImageDraw.Draw(im)
    for k,x in enumerate((330,540,750)): menina(d,x,1650,1.5,(15,12,20))
def dy_q(im,p,t,sc): d=ImageDraw.Draw(im); interrog(d,t,420,(255,150,40),320)
def dy_caixa(im,p,t,sc):
    d=ImageDraw.Draw(im); x,y=550,700
    d.ellipse([x-260,y-70,x+260,y+70],fill=(200,205,215)); d.ellipse([x-130,y-150,x+130,y-10],fill=(160,190,220))
    for k in range(7):
        on=int(t*3+k)%2; d.ellipse([x-210+k*70-12,y+10,x-210+k*70+12,y+34],fill=(255,230,120) if on else (120,120,130))
    cx,cy=900,1600; d.ellipse([cx-40,cy-210,cx+40,cy-130],fill=(120,170,90)); d.polygon([(cx-35,cy-130),(cx+35,cy-130),(cx+45,cy),(cx-45,cy)],fill=(120,170,90))
    for ex in (-15,15): d.ellipse([cx+ex-10,cy-185,cx+ex+10,cy-170],fill=(20,20,20))
def dy_confidencial(im,p,t,sc):
    d=ImageDraw.Draw(im); folder(d,"CASO VARGINHA — 1996")
    for i in range(5): w=int(min(1,p*2)*(640-(i%2)*180)); d.rectangle([220,800+i*60,220+w,840+i*60],fill=(10,10,10))
    s=wtime(sc,"nunca")
    if s and t>=s: stamp(im,"CONFIDENCIAL",540,1250,0.95,-12)
def dy_baloes(im,p,t,sc):
    d=ImageDraw.Draw(im)
    for w,(x,y),col in (("medo",(300,850),(255,90,90)),("boatos",(760,1100),(255,210,40)),("fama",(360,1400),(120,200,255))):
        s=wtime(sc,w)
        if s and t>=s-0.1:
            yy=y+math.sin(t*2+x)*12; d.rounded_rectangle([x-200,yy-90,x+200,yy+90],radius=60,fill=(245,245,245)); d.polygon([(x-40,yy+85),(x-90,yy+150),(x+10,yy+85)],fill=(245,245,245))
            ctext(d,w.upper(),80,col,yy-48,x)
def dy_meninas(im,p,t,sc):
    d=ImageDraw.Draw(im)
    for k,x in enumerate((380,540,700)): menina(d,x,1350,1.2,(15,10,20))
REG={
 "et1_capa":(bg_capa,dy_capa,1720,(1.0,1.1,540,900)),
 "et1_tarde":(bg_baldio,dy_tarde,330,(1.0,1.08,540,1300)),
 "et1_viu":(bg_muro,dy_viu,330,(1.0,1.25,760,1250)),
 "et1_descricao":(bg_close,dy_close,1650,(1.0,1.12,540,1000)),
 "et1_fuga":(bg_rua,dy_fuga,330,(1.0,1.06,540,1300)),
 "et1_gancho":(bg_mato,dy_olhos_mato,330,(1.0,1.1,540,1300)),
 "et2_recap":(bg_close,dy_close,1650,(1.12,1.0,540,1000)),
 "et2_bombeiros":(bg_matodia,dy_bombeiros,330,(1.0,1.08,540,1350)),
 "et2_caminhoes":(bg_rua,dy_caminhoes,330,(1.0,1.05,540,1300)),
 "et2_hospital":(bg_hospital,dy_hospital,330,(1.0,1.06,540,1100)),
 "et2_policial":(bg_policial,dy_policial,330,(1.0,1.06,540,1000)),
 "et2_gancho":(lambda:bg_escuro((10,10,15),(30,30,40)),dy_jornais,1650,(1.0,1.04,540,1100)),
 "et3_imprensa":(lambda:bg_escuro((10,10,20),(35,30,45)),dy_imprensa,330,(1.0,1.05,540,1200)),
 "et3_inquerito":(bg_mesa_et,dy_inq,1500,(1.0,1.08,540,1000)),
 "et3_mudinho":(bg_ruachuva,None,330,(1.0,1.1,600,1250)),
 "et3_caminhoes":(bg_rua,dy_caminhoes,330,(1.0,1.05,540,1300)),
 "et3_contra":(bg_cidade_tarde,dy_contra,330,(1.0,1.06,540,1200)),
 "et3_gancho":(lambda:bg_escuro((5,5,15),(30,20,40)),dy_q,1650,(1.0,1.06,540,1000)),
 "et4_cidade":(bg_cidadedia,dy_caixa,1720,(1.0,1.08,540,1000)),
 "et4_ufologos":(bg_mesa_et,dy_confidencial,1500,(1.0,1.08,540,1000)),
 "et4_ceticos":(lambda:bg_escuro((10,10,25),(30,25,50)),dy_baloes,330,(1.0,1.04,540,1100)),
 "et4_meninas":(bg_cidade_tarde,dy_meninas,330,(1.0,1.08,540,1150)),
 "et4_cta":(bg_capa,dy_capa,330,(1.0,1.1,540,900)),
}
def efeitos(n,sc,a,d,put,wtime,SR):
    if n=="et1_capa": put(sfx.thunder(0.5),a+0.2)
    if n=="et1_tarde":
        tt=a+0.4
        while tt<a+d-0.4: put(sfx.crunch(0.13),tt); tt+=0.5
    if n=="et1_fuga":
        tt=a+0.3
        while tt<a+d-0.4: put(sfx.crunch(0.2),tt); tt+=0.24
    if n in("et1_viu","et1_gancho","et2_policial","et3_contra"):
        tt=a+0.3
        while tt<a+d-0.5: put(sfx.heartbeat(0.45),tt); tt+=1.0
    if n in("et1_descricao","et2_recap"): put(sfx.hum(d-0.3,0.12),a+0.2)
    if n=="et2_bombeiros": put(sfx.siren(d-0.3,0.07),a+0.2)
    if n in("et2_caminhoes","et3_caminhoes"): put(sfx.engine(d,0.3),a)
    if n=="et2_hospital": put(sfx.siren(d-0.3,0.09),a+0.2)
    if n=="et2_gancho":
        for k in range(4): put(sfx.rustle(0.25),a+k*0.9)
    if n=="et3_imprensa":
        tt=a+0.3
        while tt<a+d-0.3: put(sfx.shutter(0.3),tt); tt+=random.uniform(0.25,0.8)
    if n in("et3_inquerito","et4_ufologos"):
        s=wtime(sc,"surpreendente" if n=="et3_inquerito" else "nunca")
        if s: put(sfx.heartbeat(0.9)[:int(0.25*SR)],s)
    if n=="et3_mudinho": put(sfx.rain(d,0.12),a)
    if n=="et4_cidade": put(sfx.hum(d-0.3,0.08),a+0.2)
    if n=="et4_ceticos":
        for w in("medo","boatos","fama"):
            s=wtime(sc,w)
            if s: put(sfx.whoosh(0.25),s-0.3)
