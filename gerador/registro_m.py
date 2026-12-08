from cenas import *
from registro import wtime, ov_ink, bg_mesa, bg_escuro, dy_pasta, stamp, folder
PELE=(150,110,85); TERNO=(35,35,45)
def vegetacao(d,y0,seed,col=(55,80,45),col2=(70,100,55)):
    d.polygon([(0,y0),(W,y0-60),(W,H),(0,H)],fill=col); random.seed(seed)
    for _ in range(1100):
        x=random.randint(0,W); y=random.randint(y0-50,H); d.line([(x,y),(x+random.randint(-8,8),y-random.randint(12,32))],fill=col2,width=3)
def morro(d,col=(10,25,18)):
    d.polygon([(0,1250),(200,1050),(420,820),(560,760),(700,830),(900,1000),(W,1100),(W,1360),(0,1360)],fill=col)
def cidade(d,seed,t=0):
    random.seed(seed); d.rectangle([0,1350,W,H],fill=(8,12,30))
    for k in range(500):
        x=random.randint(0,W); y=random.randint(1360,1900); r=random.choice([2,2,3,4])
        d.ellipse([x-r,y-r,x+r,y+r],fill=random.choice([(255,210,120),(255,230,170),(255,190,90)]))
def homem_deitado(d,x,y,s,mask=True):
    d.rounded_rectangle([x-130*s,y-45*s,x+90*s,y+45*s],radius=int(25*s),fill=TERNO)
    d.polygon([(x-60*s,y-45*s),(x-20*s,y),(x-60*s,y+45*s)],fill=(230,230,230))
    d.line([(x+90*s,y-18*s),(x+300*s,y-10*s)],fill=TERNO,width=int(36*s)); d.line([(x+90*s,y+20*s),(x+300*s,y+28*s)],fill=TERNO,width=int(36*s))
    d.ellipse([x-230*s,y-50*s,x-130*s,y+50*s],fill=PELE)
    if mask:
        d.rounded_rectangle([x-215*s,y-45*s,x-160*s,y+45*s],radius=int(10*s),fill=(140,145,155),outline=(90,95,105),width=int(5*s))
def homem_pe(d,x,y,s=1.0,col=TERNO,gravata=(150,30,30)):
    d.ellipse([x-38*s,y-330*s,x+38*s,y-250*s],fill=PELE); d.pieslice([x-40*s,y-340*s,x+40*s,y-280*s],180,360,fill=(30,20,15))
    d.polygon([(x-70*s,y-245*s),(x+70*s,y-245*s),(x+60*s,y-70*s),(x-60*s,y-70*s)],fill=col)
    d.polygon([(x-20*s,y-245*s),(x+20*s,y-245*s),(x,y-180*s)],fill=(235,235,235)); d.line([(x,y-240*s),(x,y-160*s)],fill=gravata,width=int(10*s))
    d.rectangle([x-55*s,y-70*s,x-8*s,y],fill=col); d.rectangle([x+8*s,y-70*s,x+55*s,y],fill=col)
    d.line([(x-70*s,y-240*s),(x-85*s,y-110*s)],fill=col,width=int(28*s)); d.line([(x+70*s,y-240*s),(x+85*s,y-110*s)],fill=col,width=int(28*s))
def silhueta_pe(d,x,y,s=1.0,col=(10,10,14)):
    d.ellipse([x-30*s,y-260*s,x+30*s,y-200*s],fill=col); d.polygon([(x-55*s,y-195*s),(x+55*s,y-195*s),(x+45*s,y-60*s),(x-45*s,y-60*s)],fill=col)
    d.rectangle([x-42*s,y-60*s,x-6*s,y],fill=col); d.rectangle([x+6*s,y-60*s,x+42*s,y],fill=col)
def ufo(d,x,y,s,tt,beam=True):
    for r in range(380,0,-25): d.ellipse([x-r*s,y-r*0.45*s,x+r*s,y+r*0.45*s],fill=(255,120,20,int(10+6*math.sin(tt*3))))
    if beam: d.polygon([(x-70*s,y+30*s),(x+70*s,y+30*s),(x+220*s,y+420*s),(x-220*s,y+420*s)],fill=(255,150,40,int(35+20*math.sin(tt*4))))
    d.ellipse([x-140*s,y-40*s,x+140*s,y+40*s],fill=(255,170,60,255)); d.ellipse([x-80*s,y-60*s,x+80*s,y],fill=(255,210,120,255))
    for k in range(5): 
        on=int(tt*4+k)%2; d.ellipse([x-100*s+k*50*s-8*s,y+5*s,x-100*s+k*50*s+8*s,y+21*s],fill=(255,255,200) if on else (200,100,30))
def mascara_close(d,cx,cy,s=1.0):
    d.ellipse([cx-260*s,cy-330*s,cx+260*s,cy+330*s],fill=PELE)
    d.rounded_rectangle([cx-230*s,cy-150*s,cx+230*s,cy+10*s],radius=int(30*s),fill=(135,140,150),outline=(85,90,100),width=int(10*s))
    for k in range(6): d.line([(cx-200*s+k*80*s,cy-140*s),(cx-180*s+k*80*s,cy)],fill=(120,125,135),width=int(5*s))
    d.line([(cx-240*s,cy-80*s),(cx-270*s,cy-60*s)],fill=(60,60,60),width=int(8*s)); d.line([(cx+240*s,cy-80*s),(cx+270*s,cy-60*s)],fill=(60,60,60),width=int(8*s))
    d.arc([cx-90*s,cy+120*s,cx+90*s,cy+200*s],20,160,fill=(110,70,55),width=int(10*s))
def capsula(d,x,y,s,a=255,dash=False):
    if dash:
        for k in range(0,360,30): d.arc([x-90*s,y-40*s,x+90*s,y+40*s],k,k+15,fill=(200,200,200,a),width=int(6*s))
        return
    d.rounded_rectangle([x-90*s,y-40*s,x,y+40*s],radius=int(40*s),fill=(210,40,40,a)); d.rounded_rectangle([x-10*s,y-40*s,x+90*s,y+40*s],radius=int(40*s),fill=(235,235,235,a))

# ===== fundos =====
def bg_m_capa():
    im=sky(31,(5,8,30),(40,30,70)); moon(im,820,380,90); d=ImageDraw.Draw(im); cidade(d,1); morro(d); return im
def bg_pipa():
    im=sky(34,(120,110,160),(250,180,120),0); d=ImageDraw.Draw(im); vegetacao(d,1100,5)
    for x in (120,900): d.rectangle([x-15,700,x+15,1110],fill=(60,45,30)); d.ellipse([x-150,520,x+150,800],fill=(40,70,35))
    return im
def bg_corpos():
    im=sky(32,(60,70,95),(140,140,150),30); d=ImageDraw.Draw(im); vegetacao(d,900,3)
    homem_deitado(d,560,1250,1.2); homem_deitado(d,600,1560,1.2); return im
def bg_mascara():
    im=Image.new("RGB",(W,H),(45,65,40)); d=ImageDraw.Draw(im); random.seed(8)
    for _ in range(1500): x=random.randint(0,W); y=random.randint(0,H); d.line([(x,y),(x+random.randint(-8,8),y-random.randint(12,32))],fill=(60,85,50),width=3)
    mascara_close(d,540,1050,1.2); return im
def bg_bilhete():
    im=Image.new("RGB",(W,H),(45,60,40)); d=ImageDraw.Draw(im); random.seed(4)
    for _ in range(900): x=random.randint(0,W); y=random.randint(0,H); d.line([(x,y),(x+random.randint(-8,8),y-random.randint(12,30))],fill=(60,85,50),width=3)
    return im
BL=["16:30 — estar no local","determinado.","18:30 — ingerir cápsulas.","Após efeito, proteger","metais.","Aguardar sinal","máscara."]
BLW=["dezesseis","dezesseis","dezoito","após","após","aguardar","aguardar"]
def bg_luz():
    im=sky(33,(5,5,20),(30,20,45)); d=ImageDraw.Draw(im); cidade(d,2); morro(d,(8,18,12)); return im
def bg_m_gancho():
    im=sky(35,(30,20,60),(200,90,60),60); d=ImageDraw.Draw(im); morro(d,(15,20,15)); d.rectangle([0,1350,W,H],fill=(15,20,15))
    silhueta_pe(d,500,780,0.8); silhueta_pe(d,610,800,0.8); return im
def bg_oficina():
    im=Image.new("RGB",(W,H),(70,60,50)); d=ImageDraw.Draw(im)
    d.rectangle([0,1450,W,H],fill=(45,35,28)); 
    for y in (520,820): d.rectangle([60,y,1020,y+20],fill=(100,75,50))
    for i in range(5): d.rectangle([90+i*190,y-150 if False else 380+0,90+i*190+130,515],fill=(40,40,40)); d.ellipse([110+i*190,420,150+i*190,460],fill=(90,90,90))
    d.rounded_rectangle([700,600,980,815],radius=20,fill=(90,60,40)); d.rounded_rectangle([720,620,900,795],radius=25,fill=(30,40,45))
    homem_pe(d,330,1560,1.25,gravata=(150,30,30)); homem_pe(d,600,1580,1.25,col=(50,45,40),gravata=(30,60,140)); return im
def bg_estrada():
    im=sky(36,(150,170,210),(250,210,160),0); d=ImageDraw.Draw(im)
    d.polygon([(0,1050),(300,900),(600,980),(900,880),(W,950),(W,1200),(0,1200)],fill=(90,120,80))
    d.rectangle([0,1200,W,1500],fill=(70,70,75)); 
    for x in range(0,W,160): d.rectangle([x,1340,x+90,1360],fill=(240,220,120))
    d.rectangle([0,1500,W,H],fill=(80,110,60)); return im
def bg_loja():
    im=Image.new("RGB",(W,H),(180,150,110)); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,380],fill=(60,90,120)); d.rectangle([100,420,980,600],fill=(150,40,40))
    f=F(110); w=d.textlength("LOJA",font=f); d.text((540-w/2,445),"LOJA",font=f,fill=(250,240,200))
    d.rectangle([100,650,980,1600],fill=(90,70,50)); d.rectangle([140,690,940,1560],fill=(200,215,225))
    d.line([(160,760),(920,760)],fill=(80,80,80),width=10); return im
def bg_bar():
    im=Image.new("RGB",(W,H),(60,40,35)); d=ImageDraw.Draw(im)
    for x in range(0,W,90): d.line([(x,0),(x,1300)],fill=(70,48,40),width=6)
    d.rectangle([0,1300,W,1420],fill=(110,70,40)); d.rectangle([0,1420,W,H],fill=(80,50,30))
    for i in range(6): d.rectangle([80+i*160,980,120+i*160,1120],fill=(60,90,60)); d.rectangle([92+i*160,940,108+i*160,980],fill=(60,90,60))
    d.rectangle([60,1130,1020,1150],fill=(100,75,50))
    d.rounded_rectangle([700,1080,780,1300],radius=18,fill=(170,210,230)); d.rectangle([720,1040,760,1080],fill=(170,210,230)); d.rectangle([700,1160,780,1220],fill=(240,240,240))
    d.ellipse([340,420,740,820],fill=(240,235,220),outline=(60,40,30),width=16)
    for k in range(12): a=math.radians(k*30); d.line([(540+math.cos(a)*160,620+math.sin(a)*160),(540+math.cos(a)*180,620+math.sin(a)*180)],fill=(40,30,30),width=8)
    return im
def bg_noite_morro():
    im=sky(37,(5,8,25),(25,25,50)); moon(im,820,360,70); d=ImageDraw.Draw(im)
    d.polygon([(0,1700),(W,700),(W,H),(0,H)],fill=(15,30,20)); return im
def bg_policia():
    im=sky(38,(150,170,200),(220,220,210),0); d=ImageDraw.Draw(im); vegetacao(d,1000,9)
    x,y=300,1450
    d.rounded_rectangle([x-200,y-120,x+200,y+20],radius=60,fill=(30,30,30)); d.pieslice([x-150,y-260,x+130,y-20],180,360,fill=(30,30,30))
    d.rectangle([x-200,y-60,x+200,y-40],fill=(240,240,240)); d.ellipse([x-160,y-20,x-80,y+60],fill=(15,15,15)); d.ellipse([x+80,y-20,x+160,y+60],fill=(15,15,15))
    d.rectangle([x-40,y-280,x+40,y-255],fill=(80,80,80))
    for i,px in enumerate((650,820)):
        homem_pe(d,px,1600,0.95,col=(60,70,90),gravata=(60,70,90)); d.rectangle([px-45,1600-345,px+45,1600-320],fill=(40,45,60)); d.rectangle([px-55,1600-325,px+55,1600-312],fill=(30,30,40))
    return im
def bg_laudo():
    im=bg_mesa(); d=ImageDraw.Draw(im)
    d.rounded_rectangle([170,520,910,1560],radius=20,fill=(120,80,40)); d.rectangle([220,600,860,1520],fill=(245,242,232))
    d.rounded_rectangle([420,490,660,560],radius=14,fill=(160,160,170))
    ctext(d,"LAUDO",80,(30,30,30),650)
    fo=F(38)
    for i,l in enumerate(["Nome: M. P. da Cruz","Nome: M. J. Viana","Ferimentos: nenhum","Sinais de luta: não"]): d.text((270,800+i*80),l,font=fo,fill=(30,30,60))
    d.text((270,1180),"CAUSA DA MORTE:",font=F(50),fill=(30,30,30)); return im
def bg_ritual():
    im=bg_escuro((8,5,5),(30,12,10)); d=ImageDraw.Draw(im); d.rectangle([0,1400,W,H],fill=(25,15,12)); return im
def bg_crime():
    im=sky(39,(3,5,15),(20,20,40)); d=ImageDraw.Draw(im); d.polygon([(0,1650),(W,900),(W,H),(0,H)],fill=(12,25,16))
    d.rectangle([780,500,860,1100],fill=(8,10,8)); d.ellipse([600,300,1060,700],fill=(10,20,12))
    silhueta_pe(d,330,1500,0.7); silhueta_pe(d,430,1440,0.7); return im

# ===== dinâmicos =====
def dy_pipa(im,p,t,sc):
    d=ImageDraw.Draw(im); kx,ky=900+math.sin(t*1.5)*15,560+math.cos(t*2)*8
    d.polygon([(kx,ky-60),(kx+45,ky),(kx,ky+70),(kx-45,ky)],fill=(230,60,60)); d.line([(kx-45,ky),(kx+45,ky)],fill=(250,220,80),width=4)
    for k in range(6): d.line([(kx+math.sin(t*3+k)*12,ky+70+k*25),(kx+math.sin(t*3+k+1)*12,ky+95+k*25)],fill=(250,220,80),width=4)
    person(d,250+p*300,1380,1.1,ph=t*4)
def dy_mascara_brilho(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); x=540-276+((t*0.6)%1)*552
    d.polygon([(x-30,1050-180),(x+10,1050-180),(x-20,1062),(x-60,1062)],fill=(255,255,255,70))
def dy_bilhete(im,p,t,sc):
    pap=Image.new("RGBA",(820,900),(240,232,205,255)); pd=ImageDraw.Draw(pap)
    for i in range(14): pd.line([(30,110+i*56),(790,110+i*56)],fill=(170,190,215),width=2)
    fo=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",44)
    ativo=-1
    for i,w in enumerate(BLW):
        s=wtime(sc,w)
        if s is not None and t>=s: ativo=i if BLW.count(w)==1 or BLW.index(w)==i else ativo
    # destaque por grupo de linhas
    grupos=[(0,1),(2,2),(3,4),(5,6)]
    gat=None
    for gi,(a,b) in enumerate(grupos):
        s=wtime(sc,BLW[a])
        if s is not None and t>=s: gat=(a,b)
    for i,l in enumerate(BL):
        if gat and gat[0]<=i<=gat[1]: pd.rectangle([50,62+i*112,780,128+i*112],fill=(255,235,120,255))
        pd.text((60,70+i*112),l,font=fo,fill=(30,40,90))
    pap=pap.rotate(-6,expand=True,resample=Image.BICUBIC); im.paste(pap,(90,640),pap)
def dy_luz(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); ufo(d,540,560+math.sin(t*1.5)*25,1.0,t)
def dy_m_gancho(im,p,t,sc):
    d=ImageDraw.Draw(im); s=1+0.06*math.sin(t*3); ctext(d,"?",int(200*s),(255,210,40),240)
def dy_tv(im,p,t,sc):
    d=ImageDraw.Draw(im); random.seed(int(t*20))
    for _ in range(250): x=random.randint(722,898); y=random.randint(622,793); g=random.randint(80,230); d.point((x,y),fill=(g,g,g)); d.rectangle([x,y,x+3,y+3],fill=(g,g,g))
def dy_onibus(im,p,t,sc):
    d=ImageDraw.Draw(im); x=-450+p*1700; y=1180
    d.rounded_rectangle([x,y-230,x+460,y+20],radius=30,fill=(40,110,170)); d.rectangle([x,y-130,x+460,y-110],fill=(240,240,240))
    for k in range(5): d.rectangle([x+30+k*85,y-205,x+95+k*85,y-145],fill=(200,230,250))
    for wx in (x+80,x+360): d.ellipse([wx-45,y-20,wx+45,y+70],fill=(20,20,20)); d.ellipse([wx-18,y+7,wx+18,y+43],fill=(120,120,120))
def dy_dinheiro(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); s=wtime(sc,"nunca"); q=0 if (s is None or t<s) else min(1,(t-s)/1.2)
    random.seed(5)
    for k in range(14):
        bx=300+random.randint(-60,300); by=1000+k*-25+random.randint(-10,10)
        vx=random.uniform(-900,900); vy=random.uniform(-1200,-300)
        x=bx+vx*q; y=by+vy*q+600*q*q; a=int(255*(1-q))
        if a<=0: continue
        d.rectangle([x,y,x+360,y+170],fill=(70,140,90,a),outline=(30,80,40,a),width=6); d.ellipse([x+140,y+45,x+220,y+125],outline=(30,80,40,a),width=6)
        d.text((x+20,y+15),"Cr$",font=F(40),fill=(230,250,230,a))
def dy_capas(im,p,t,sc):
    d=ImageDraw.Draw(im)
    for k,x in enumerate((360,720)): sw=math.sin(t*1.5+k)*4; jacket(d,x+sw,1150,(200,180,120)); d.line([(x,760),(x+sw,950)],fill=(80,80,80),width=6)
def dy_relogio(im,p,t,sc):
    d=ImageDraw.Draw(im); a=math.radians(-90+(int(t*2)%60)*6); d.line([(540,620),(540+math.cos(a)*170,620+math.sin(a)*170)],fill=(200,30,30),width=6)
    d.line([(540,620),(540+math.cos(math.radians(-90+t*3))*100,620+math.sin(math.radians(-90+t*3))*100)],fill=(30,30,30),width=14)
    d.line([(540,620),(540,500)],fill=(30,30,30),width=10); d.ellipse([525,605,555,635],fill=(30,30,30))
def dy_subindo(im,p,t,sc):
    d=ImageDraw.Draw(im)
    for k in range(2): x=200+p*500+k*90; silhueta_pe(d,x,1700-(x)*0.93+k*10,0.55)
def dy_sirene(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); on=int(t*4)%2; c=(255,40,40,255) if on else (40,80,255,255)
    d.rectangle([260,1170,340,1195],fill=c); d.ellipse([200,1080,400,1280],fill=c[:3]+(50,))
def dy_lupa(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); x=400+math.sin(t*0.8)*250; y=1350+math.cos(t*0.6)*180
    d.ellipse([x-150,y-150,x+150,y+150],fill=(200,230,255,50),outline=(60,40,20,255),width=22); d.line([(x+105,y+105),(x+260,y+260)],fill=(60,40,20),width=40)
def dy_laudo(im,p,t,sc):
    d=ImageDraw.Draw(im); s=wtime(sc,"causa")
    if s and t>=s: ctext(d,"???",130,(220,30,30),1270)
def dy_capsulas(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); a=int(255*(1-min(1,p*1.6)))
    for k,(x,y) in enumerate([(340,950),(740,1000),(400,1250),(720,1300)]):
        capsula(d,x,y,1.4,dash=True)
        if a>0: capsula(d,x,y,1.4,a=a)
    if p>0.5: ctext(d,"?",260,(255,210,40),1450)
def dy_contato(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA")
    silhueta_pe(d,380,1600,1.2); silhueta_pe(d,700,1620,1.2)
    d.line([(540,1600),(540,1100)],fill=(30,30,40),width=14)
    for k in range(4): d.line([(540-60+k*10,1150+k*60),(540+60-k*10,1150+k*60)],fill=(30,30,40),width=10)
    for k in range(4):
        r=((t*180+k*120)%480)+40; d.arc([540-r,1100-r,540+r,1100+r],220,320,fill=(120,220,255,int(255*(1-r/520))),width=10)
def dy_mascara_q(im,p,t,sc):
    d=ImageDraw.Draw(im); s=1+0.06*math.sin(t*3); ctext(d,"?",int(200*s),(255,210,40),380)
def dy_ufo_morro(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); ufo(d,540,520+math.sin(t*1.3)*20,1.1,t); silhueta_pe(d,500,1010,0.35); silhueta_pe(d,580,1000,0.35)
def dy_ritual(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA")
    for k,x in enumerate((200,880)):
        d.rectangle([x-30,1150,x+30,1400],fill=(230,220,190)); f=0.5+0.5*math.sin(t*10+k*3)
        d.ellipse([x-120,1000-60,x+120,1140+30],fill=(255,170,60,int(30+30*f))); d.polygon([(x,1060-25*f),(x-22,1140),(x+22,1140)],fill=(255,int(170+60*f),60))
    capsula(d,470,1300,1.1); capsula(d,640,1330,1.1)
    d.polygon([(540,700),(330,1060),(750,1060)],fill=(255,210,40)); d.polygon([(540,760),(380,1030),(700,1030)],fill=(30,25,20)); ctext(d,"!",200,(255,210,40),800)
def dy_crime(im,p,t,sc):
    d=ImageDraw.Draw(im); x=860-min(1,p*2)*70
    d.ellipse([x-30,780,x+30,840],fill=(5,5,5)); d.rectangle([x-35,840,x+20,1000],fill=(5,5,5))
    on=int(t*1.5)%3!=0
    if on: d.ellipse([x-18,800,x-8,810],fill=(255,220,120)); d.ellipse([x+2,800,x+12,810],fill=(255,220,120))
def dy_duvida_l(im,p,t,sc):
    d=ImageDraw.Draw(im); s=1+0.06*math.sin(t*3); ctext(d,"?",int(620*s),(255,150,40),1250-int(380*s))
REG={
 "m1_capa":(bg_m_capa,None,1600,(1.0,1.12,540,700)),
 "m1_pipa":(bg_pipa,dy_pipa,330,(1.0,1.1,540,1100)),
 "m1_corpos":(bg_corpos,None,330,(1.0,1.15,560,1400)),
 "m1_mascaras":(bg_mascara,dy_mascara_brilho,1600,(1.0,1.15,540,1000)),
 "m1_bilhete":(bg_bilhete,dy_bilhete,300,(1.0,1.06,540,1100)),
 "m1_luz":(bg_luz,dy_luz,1500,(1.0,1.12,540,800)),
 "m1_gancho":(bg_m_gancho,dy_m_gancho,1500,(1.0,1.15,540,800)),
 "m2_recap":(bg_corpos,None,330,(1.15,1.0,560,1400)),
 "m2_quem":(bg_oficina,dy_tv,1650,(1.0,1.08,540,1100)),
 "m2_viagem":(bg_estrada,dy_onibus,330,(1.0,1.08,540,1100)),
 "m2_dinheiro":(lambda:bg_escuro((10,20,12),(30,45,30)),dy_dinheiro,330,(1.0,1.05,540,1100)),
 "m2_compras":(bg_loja,dy_capas,1650,(1.0,1.08,540,1100)),
 "m2_bar":(bg_bar,dy_relogio,1550,(1.0,1.08,540,900)),
 "m2_gancho":(bg_noite_morro,dy_subindo,330,(1.0,1.1,540,1200)),
 "m3_policia":(bg_policia,dy_sirene,330,(1.0,1.08,540,1300)),
 "m3_marcas":(bg_corpos,dy_lupa,330,(1.0,1.08,560,1400)),
 "m3_laudo":(bg_laudo,dy_laudo,330,(1.0,1.08,540,1100)),
 "m3_capsulas":(lambda:bg_escuro((5,5,15),(25,20,35)),dy_capsulas,330,(1.0,1.08,540,1100)),
 "m3_grupo":(lambda:sky(40,(3,5,20),(20,20,50)),dy_contato,330,(1.0,1.1,540,1200)),
 "m3_gancho":(bg_mascara,dy_mascara_q,1600,(1.0,1.15,540,1000)),
 "m4_pasta":(bg_mesa,dy_pasta("CASO MÁSCARAS DE CHUMBO","SEM SOLUÇÃO","solução"),1500,(1.0,1.1,540,1000)),
 "m4_ufo":(bg_luz,dy_ufo_morro,1500,(1.0,1.12,540,800)),
 "m4_ritual":(bg_ritual,dy_ritual,330,(1.0,1.08,540,1100)),
 "m4_crime":(bg_crime,dy_crime,1650,(1.0,1.12,600,1100)),
 "m4_duvida":(lambda:bg_escuro((5,5,15),(30,20,40)),dy_duvida_l,1550,(1.0,1.1,540,900)),
 "m4_cta":(bg_m_capa,dy_luz,330,(1.0,1.12,540,700)),
}
