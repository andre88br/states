from cenas import *
def ov_ink(sc,t,word):
    for w,s,e in sc["words"]:
        if w.lower().strip(".,?")==word.lower(): return t>=s
    return False
def wtime(sc,word):
    for w,s,e in sc["words"]:
        if w.lower().strip(".,?")==word.lower(): return s
    return None

# ===== fundos =====
def bg_capa():
    im=sky(1,(8,10,35),(60,40,90)); moon(im,760,520,130)
    mountains(im,[(1150,(45,45,90),420,3,True),(1350,(28,28,60),300,5,True),(1600,(15,15,35),160,7,False)]); return im
def bg_grupo():
    im=sky(2,(20,30,70),(120,130,170)); moon(im,250,380,90)
    mountains(im,[(1050,(70,80,130),380,13,True),(1250,(50,55,100),250,15,True)])
    ImageDraw.Draw(im).polygon([(0,1500),(W,1320),(W,H),(0,H)],fill=(215,222,240)); return im
def bg_yudin():
    im=sky(5,(25,35,75),(130,135,175)); moon(im,850,350,80); mountains(im,[(1000,(70,80,130),400,31,True)])
    d=ImageDraw.Draw(im); d.polygon([(0,1150),(W,950),(W,H),(0,H)],fill=(205,214,236)); trees(d,1180,-0.2,(30,45,60),4,60,110); return im
def bg_resgate():
    im=sky(6,(5,8,25),(35,35,70)); mountains(im,[(1000,(35,35,70),350,41,True)])
    ImageDraw.Draw(im).polygon([(0,1100),(W,1050),(W,H),(0,H)],fill=(150,160,190)); return im
def bg_barraca(cuts=0):
    im=sky(3,(5,5,20),(40,30,60)); moon(im,860,300,70); mountains(im,[(1000,(30,30,60),300,21,True)])
    d=ImageDraw.Draw(im); d.polygon([(0,1150),(W,1080),(W,H),(0,H)],fill=(190,200,225))
    d.ellipse([120,1420,960,1500],fill=(170,180,205)); tent(d,540,1250,1,cuts); return im
def bg_pegadas():
    im=sky(4,(5,8,25),(25,30,60)); d=ImageDraw.Draw(im)
    d.polygon([(0,700),(W,820),(W,H),(0,H)],fill=(200,210,230)); trees(d,760,0.11,(10,20,25),9); return im
def bg_gancho():
    im=sky(7,(2,2,10),(20,15,35)); d=ImageDraw.Draw(im)
    d.polygon([(0,1300),(W,1250),(W,H),(0,H)],fill=(120,125,150)); trees(d,1290,-0.05,(5,10,15),12,250,420)
    cedar(d,540,1320); d.line([(430,760),(380,700)],fill=(8,8,12),width=14); d.line([(650,820),(720,760)],fill=(8,8,12),width=14); return im
def bg_cedro():
    im=sky(8,(5,10,30),(40,45,80)); moon(im,820,330,95); d=ImageDraw.Draw(im)
    d.polygon([(0,1380),(W,1330),(W,H),(0,H)],fill=(185,195,220)); trees(d,1370,-0.05,(12,22,30),14,180,320,70)
    cedar(d,540,1400,1.15); return im
def bg_fogueira():
    im=sky(9,(3,3,12),(25,20,35),120); d=ImageDraw.Draw(im)
    d.polygon([(0,1150),(W,1100),(W,H),(0,H)],fill=(160,168,195)); trees(d,1130,-0.05,(8,14,18),15,300,500,80)
    d.rectangle([800,500,900,1180],fill=(10,10,14))
    lying(d,330,1520,1.2); lying(d,720,1640,1.2,flip=True)
    for i in range(6): d.line([(480+i*20,1600),(560+i*12,1560-i*5)],fill=(40,30,25),width=14)
    return im
def bg_galhos():
    im=sky(10,(5,8,25),(30,35,65),150); d=ImageDraw.Draw(im)
    d.rectangle([400,0,700,H],fill=(25,20,18))
    for y in range(0,H,90): d.line([(420,y),(440,y+60)],fill=(35,28,24),width=6)
    for i,y in enumerate(range(1000,1700,140)):
        side=-1 if i%2 else 1; x0=700 if side>0 else 400
        d.polygon([(x0,y),(x0+side*130,y-30),(x0+side*110,y+10),(x0+side*140,y+25),(x0,y+30)],fill=(25,20,18))
        d.polygon([(x0+side*110,y-30),(x0+side*140,y-45),(x0+side*150,y+30),(x0+side*120,y+35)],fill=(200,180,140))
    d.polygon([(0,1780),(W,1760),(W,H),(0,H)],fill=(185,195,220)); return im
def bg_volta():
    im=sky(11,(5,8,25),(40,40,75)); moon(im,850,300,60); d=ImageDraw.Draw(im)
    d.polygon([(0,1000),(W,620),(W,H),(0,H)],fill=(195,205,228))
    tent(d,880,760,0.25,3); cedar(d,140,1800,0.55); return im
def bg_neve():
    im=sky(12,(70,85,120),(170,175,195),40); d=ImageDraw.Draw(im)
    mountains(im,[(900,(110,120,150),300,51,True)]); trees(d,1100,0,(30,50,45),16,250,400,60)
    d.polygon([(0,1100),(W,1100),(W,H),(0,H)],fill=(225,230,240))
    for i in range(14): d.ellipse([random.randint(0,W),random.randint(1200,1900),0,0] if False else [i*80,1300+i*40%400,i*80+120,1320+i*40%400],fill=(120,130,120))
    return im
def bg_ravina():
    im=sky(13,(5,8,25),(30,35,60),150); d=ImageDraw.Draw(im)
    trees(d,880,0,(10,18,22),17,200,320,60)
    d.polygon([(0,880),(W,880),(W,H),(0,H)],fill=(30,32,45))
    d.polygon([(80,880),(1000,880),(640,1750),(440,1750)],fill=(12,12,18))
    for k in range(4): lying(d,470+k*45,1720-k*10,0.45,(60,40,40),flip=k%2==1)
    return im
def bg_escuro(c1=(5,8,20),c2=(20,25,45)): return sky(20,c1,c2,0)
def bg_roupas():
    im=sky(21,(20,15,15),(45,35,30),0); d=ImageDraw.Draw(im)
    for x in range(0,W,120): d.line([(x,0),(x,H)],fill=(55,42,36),width=4)
    return im
def bg_mesa():
    im=Image.new("RGB",(W,H),(70,45,30)); d=ImageDraw.Draw(im)
    for y in range(0,H,40): d.line([(0,y),(W,y+random.randint(-10,10))],fill=(60,38,25),width=3)
    return im
def bg_aval():
    im=sky(22,(5,8,25),(35,35,70)); moon(im,200,300,70); d=ImageDraw.Draw(im)
    d.polygon([(0,500),(W,1500),(W,H),(0,H)],fill=(195,205,228)); tent(d,820,1420,0.35,0); return im
def bg_fuga():
    im=sky(23,(3,5,15),(25,25,50)); d=ImageDraw.Draw(im)
    d.polygon([(0,1500),(W,750),(W,H),(0,H)],fill=(175,185,210)); tent(d,900,800,0.3,3); trees(d,1600,-0.02,(8,14,18),24,150,260,60); return im

# ===== dinâmicos =====
def dy_grupo(im,p,t,sc):
    d=ImageDraw.Draw(im); off=p*140
    for i in range(9): x=60+i*95+off; person(d,x,1505-x*0.177,0.85,ph=t*5+i)
def dy_yudin(im,p,t,sc):
    d=ImageDraw.Draw(im)
    for i in range(8): x=470+i*55+p*60; person(d,x,1145-x*0.185,0.42,ph=t*5+i)
    person(d,560-p*260,1700,1.3,flip=True,ph=t*4)
def dy_resgate(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); tx,ty=860,1110
    d.polygon([(tx-60,ty+30),(tx,ty-50),(tx+60,ty+30)],fill=(110,80,45))
    for i,(x,y) in enumerate([(200,1600),(420,1680),(650,1620)]):
        a=math.sin(t*1.3+i*1.7)*0.35-0.55+(0.2 if i==2 else 0); L=900; w=0.13
        d.polygon([(x,y-90),(x+math.cos(a-w)*L,y+math.sin(a-w)*L-90),(x+math.cos(a+w)*L,y+math.sin(a+w)*L-90)],fill=(255,245,190,55))
        person(d,x,y,1.0,ph=t*3+i)
CUTS=[[(-180,-40),(-150,20),(-175,80),(-140,150)],[(-60,-60),(-30,0),(-55,70),(-20,160)],[(90,-20),(120,40),(95,110)]]
def cut_window(k): return 0.08+k*0.12, 0.12
def dy_barraca(im,p,t,sc):
    d=ImageDraw.Draw(im); tx,ty=540,1250
    for k,c in enumerate(CUTS):
        s0,ds=cut_window(k); q=min(1,max(0,(p-s0)/ds))
        if q<=0: continue
        n=1+q*(len(c)-1); pts=[(tx+a,ty+b) for a,b in c[:int(n)]]; fr=n-int(n)
        if fr>0 and int(n)<len(c): a,b=c[int(n)-1],c[int(n)]; pts.append((tx+a[0]+(b[0]-a[0])*fr,ty+a[1]+(b[1]-a[1])*fr))
        if len(pts)>1: d.line(pts,fill=(10,10,15),width=24,joint="curve")
def foot_p(i): return (i/16)/1.4
def dy_pegadas(im,p,t,sc):
    d=ImageDraw.Draw(im); n=int(min(1,p*1.4)*16)
    for i in range(n):
        q=i/15; x=540+math.sin(i*0.6)*120*(1-q)+(-60 if i%2 else 60)*(1-q*0.7); foot(d,x,1850-q*1000,1-q*0.75,(120,130,160))
def dy_gancho(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); a=int(40+30*math.sin(t*2))
    for r in range(160,0,-20): d.ellipse([540-r,1150-r*0.6,540+r,1150+r*0.6],fill=(150,20,30,max(0,a//4)))
def dy_cedro(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA")
    for k in range(3):
        q=(t*0.08+k/3)%1; d.ellipse([-200+q*1500,1250-20,-200+q*1500+500,1250+60],fill=(220,225,240,40))
def dy_fogueira(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA")
    for k in range(8):
        q=(t*0.3+k/8)%1; x=525+math.sin(t+k)*30*q; y=1560-q*500; r=20+q*60
        d.ellipse([x-r,y-r,x+r,y+r],fill=(150,150,160,int(70*(1-q))))
    for k in range(5):
        f=0.5+0.5*math.sin(t*9+k*2); d.ellipse([500+k*12,1570,512+k*12,1582],fill=(255,int(80+100*f),30,int(120+120*f)))
def dy_galhos(im,p,t,sc):
    d=ImageDraw.Draw(im); top=1760-p*1.3*700; top=max(top,1060)
    d.line([(860,1760),(860,top)],fill=(255,210,40),width=8)
    for y in range(1760,int(top),-140): d.line([(840,y),(880,y)],fill=(255,210,40),width=6)
    m=int(min(5,(1760-top)/140)); ctext(d,f"{m} m",64,(255,210,40),top-90,940)
def dy_volta(im,p,t,sc):
    d=ImageDraw.Draw(im); pts=[(180+i*35,1500-i*37) for i in range(20)]
    n=int(min(1,p*1.6)*len(pts))
    for i in range(0,n-1,2): d.line([pts[i],pts[i+1]],fill=(90,100,140),width=8)
    for k,(i,s) in enumerate([(5,0.75),(10,0.6),(15,0.5)]):
        if n>i: x,y=pts[i]; lying(d,x+40,y+60,s,flip=True)
def dy_neve(im,p,t,sc):
    d=ImageDraw.Draw(im)
    for i in range(4): person(d,150+i*230+p*90,1500+(i%2)*120,0.9,ph=t*4+i)
def dy_ravina(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); h=min(1,p*1.6); top=1750-720*h
    L=lambda y:440-(1750-y)*0.414; R=lambda y:640+(1750-y)*0.414
    d.polygon([(L(top),top),(R(top),top),(640,1750),(440,1750)],fill=(230,235,248,215))
    y=1750
    while y>top: d.line([(L(y),y),(R(y),y)],fill=(170,180,205,255),width=3); y-=60
    d.line([(900,1750),(900,top)],fill=(255,210,40),width=8)
    ctext(d,f"{int(round(4*h))} m",72,(255,210,40),top-100,860)
def dy_raiox(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); g=(150,200,255,220)
    for i in range(12): d.rounded_rectangle([515,600+i*70,565,655+i*70],radius=12,fill=g)
    for i in range(9):
        y=700+i*85; w=330-abs(i-3)*18
        d.arc([540-w,y-60,540+w,y+150],195,270,fill=g,width=26); d.arc([540-w,y-60,540+w,y+150],270,345,fill=g,width=26)
    if ov_ink(sc,t,"esmagadas"):
        for (x,y) in [(330,880),(320,980),(760,900),(750,1010)]:
            d.line([(x,y-40),(x+20,y-10),(x-10,y+15),(x+15,y+45)],fill=(255,50,50,255),width=10)
def dy_rosto(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); a=int(60+40*math.sin(t*3))
    for r in range(500,0,-50): d.ellipse([540-r,1000-r,540+r,1000+r],fill=(120,10,20,a//6))
    d.ellipse([380,700,700,1100],fill=(8,8,10)); d.polygon([(250,1500),(830,1500),(760,1180),(320,1180)],fill=(8,8,10)); d.rectangle([480,1080,600,1200],fill=(8,8,10))
    ctext(d,"?",320,(255,40,40),1450)
def dy_radiacao(im,p,t,sc):
    d=ImageDraw.Draw(im)
    d.rounded_rectangle([240,800,840,1500],radius=40,fill=(200,170,40)); d.rounded_rectangle([300,860,780,1160],radius=20,fill=(235,235,220))
    d.arc([340,920,740,1320],200,340,fill=(40,40,40),width=8)
    for k in range(7): a=math.radians(200+k*23.3); d.line([(540+math.cos(a)*180,1120+math.sin(a)*180),(540+math.cos(a)*200,1120+math.sin(a)*200)],fill=(40,40,40),width=6)
    d.arc([340,920,740,1320],310,340,fill=(220,40,40),width=14)
    v=min(1,p*1.3)*0.9+0.08*math.sin(t*23); a=math.radians(200+140*v)
    d.line([(540,1120),(540+math.cos(a)*190,1120+math.sin(a)*190)],fill=(200,30,30),width=10); d.ellipse([525,1105,555,1135],fill=(40,40,40))
    trefoil(d,540,1330,110)
def dy_roupas(im,p,t,sc):
    d=ImageDraw.Draw(im); jacket(d,300,1150,(60,90,140)); jacket(d,780,1150,(140,60,50))
    q=min(1,p*1.5)
    for k in range(int(q*20)):
        x=690+k*9; d.line([(x,1240+((k%2)*14)),(x+5,1254-((k%2)*14))],fill=(240,240,240),width=5)
    if q>0.3:
        d.arc([300,700,780,1000],200,340,fill=(255,210,40),width=14); d.polygon([(330,860),(300,900),(360,905)],fill=(255,210,40))
def dy_pasta(lbl,stp,word):
    def f(im,p,t,sc):
        d=ImageDraw.Draw(im); folder(d,lbl)
        s=wtime(sc,word) if word else None
        if (s is not None and t>=s) or (s is None and p>0.4):
            k=min(1,(t-(s if s else t))/0.15) if s else 1; stamp(im,stp,540,1150,1.25-0.25*k)
    return f
def dy_teorias(im,p,t,sc):
    d=ImageDraw.Draw(im)
    items=[("míssil",lambda x,y:rocket(d,x,y,1.3),"MÍSSIL"),("caçadores",lambda x,y:bow(d,x,y,1.2),"CAÇADORES"),("som",lambda x,y:waves(d,x,y,1.3,t),"INFRASSOM"),("yeti",lambda x,y:bigfoot(d,x,y,1.4),"YETI")]
    for i,(w,fn,lb) in enumerate(items):
        s=wtime(sc,w)
        if s is None or t<s-0.1: continue
        x=290+(i%2)*500; y=850+(i//2)*520; fn(x,y); ctext(d,lb,52,(255,255,255),y+170,x)
def dy_aval(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); s=wtime(sc,"avalanche") or sc["ini"]+2
    q=min(1,max(0,(t-s+0.3)/3.0)); x=-150+q*820; y=500+(x+150)*0.926-150
    d.polygon([(x,y),(x+330,y+300),(x+330,y+360),(x,y+60)],fill=(240,244,255,255))
    random.seed(int(t*30))
    for _ in range(int(60*q*(1-q)*4)): rx=x+random.uniform(-80,250); ry=y+random.uniform(-120,200); r=random.uniform(4,16); d.ellipse([rx-r,ry-r,rx+r,ry+r],fill=(255,255,255,160))
def dy_fuga(im,p,t,sc):
    d=ImageDraw.Draw(im)
    for i in range(9):
        q=min(1,max(0,p*1.25-i*0.04)); x=860-q*700-i*25; y=870+(860-x)*0.69+ (i%3)*25
        if q>0: person(d,x,y,0.55,ph=t*9+i,run=True)
def dy_duvida(im,p,t,sc):
    d=ImageDraw.Draw(im); s=1+0.06*math.sin(t*3); ctext(d,"?",int(620*s),(255,210,40),1250-int(380*s))
REG={
 "capa":(bg_capa,None,1580,(1.0,1.12,540,700)),
 "grupo":(bg_grupo,dy_grupo,1450,(1.05,1.15,600,1250)),
 "yudin":(bg_yudin,dy_yudin,380,(1.0,1.1,500,1400)),
 "resgate":(bg_resgate,dy_resgate,380,(1.0,1.1,540,1300)),
 "barraca":(bg_barraca,dy_barraca,330,(1.0,1.18,540,1250)),
 "pegadas":(bg_pegadas,dy_pegadas,330,(1.15,1.0,540,1300)),
 "gancho":(bg_gancho,dy_gancho,330,(1.0,1.2,540,1000)),
 "p2_recap":(lambda:bg_barraca(3),None,330,(1.15,1.0,540,1250)),
 "p2_descida":(bg_pegadas,dy_pegadas,330,(1.0,1.15,540,1000)),
 "p2_cedro":(bg_cedro,dy_cedro,1550,(1.0,1.15,540,900)),
 "p2_fogueira":(bg_fogueira,dy_fogueira,330,(1.0,1.12,540,1500)),
 "p2_galhos":(bg_galhos,dy_galhos,330,(1.0,1.1,540,1300)),
 "p2_volta":(bg_volta,dy_volta,1580,(1.0,1.1,540,1100)),
 "p2_gancho":(bg_gancho,dy_gancho,330,(1.0,1.2,540,1000)),
 "p3_neve":(bg_neve,dy_neve,330,(1.0,1.1,540,1300)),
 "p3_ravina":(bg_ravina,dy_ravina,330,(1.0,1.1,540,1300)),
 "p3_raiox":(lambda:bg_escuro((5,15,35),(10,30,60)),dy_raiox,1600,(1.0,1.08,540,1000)),
 "p3_rosto":(lambda:bg_escuro((3,3,5),(15,5,8)),dy_rosto,300,(1.0,1.15,540,1000)),
 "p3_radiacao":(lambda:bg_escuro((10,15,10),(25,35,20)),dy_radiacao,330,(1.0,1.1,540,1150)),
 "p3_roupas":(bg_roupas,dy_roupas,330,(1.0,1.08,540,1150)),
 "p3_gancho":(bg_mesa,dy_pasta("CASO Nº 1959 — DYATLOV","ENCERRADO","frase"),1500,(1.0,1.1,540,1000)),
 "p4_pasta":(bg_mesa,dy_pasta("CASO Nº 1959 — DYATLOV","SECRETO","segredo"),1500,(1.0,1.1,540,1000)),
 "p4_teorias":(lambda:bg_escuro((5,5,20),(25,15,40)),dy_teorias,330,(1.0,1.05,540,1100)),
 "p4_avalanche":(bg_aval,dy_aval,330,(1.0,1.1,600,1100)),
 "p4_fuga":(bg_fuga,dy_fuga,330,(1.0,1.1,540,1200)),
 "p4_duvida":(lambda:bg_escuro((5,5,15),(30,20,40)),dy_duvida,1550,(1.0,1.1,540,900)),
 "p4_cta":(bg_capa,None,330,(1.0,1.12,540,700)),
}
