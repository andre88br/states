from cenas import *
from registro import wtime, bg_mesa, bg_escuro, stamp
from registro_m import dy_lupa
import sfx
def mar(seed,top,bot,mar1,mar2,hy=1000,stars=0):
    im=sky(seed,top,bot,stars); d=ImageDraw.Draw(im)
    for y in range(hy,H): d.line([(0,y),(W,y)],fill=lerp(mar1,mar2,(y-hy)/(H-hy)))
    return im
def ondas(im,t,hy=1000,col=(255,255,255,40)):
    d=ImageDraw.Draw(im,"RGBA")
    for k in range(14):
        y=hy+20+k*k*5.2; amp=3+k*1.2; ph=t*(0.8+k*0.05)+k
        pts=[(x,y+math.sin(x/(60+k*12)+ph)*amp) for x in range(0,W+20,20)]
        d.line(pts,fill=col,width=2+k//4)
_SH={}
def navio_img(s=1.0,ghost=False,sails=True,cor=(70,45,30)):
    key=(s,ghost,sails,cor)
    if key in _SH: return _SH[key]
    w,h=int(900*s),int(900*s); im=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    a=150 if ghost else 255; hull=(190,200,210,a) if ghost else cor+(255,); sail=(220,225,230,a-40) if ghost else (235,225,200,255)
    cx,by=w/2,h*0.78
    d.polygon([(cx-330*s,by-90*s),(cx+360*s,by-90*s),(cx+290*s,by),(cx-260*s,by)],fill=hull)
    d.line([(cx+360*s,by-90*s),(cx+450*s,by-150*s)],fill=hull,width=int(10*s))
    for mx,mh in ((cx-110*s,560*s),(cx+140*s,600*s)):
        d.rectangle([mx-8*s,by-90*s-mh,mx+8*s,by-90*s],fill=hull)
        if sails:
            for k in range(3):
                y0=by-90*s-mh+30*s+k*165*s; ww=(110+k*25)*s
                d.polygon([(mx-ww,y0),(mx+ww,y0),(mx+ww*1.08,y0+140*s),(mx-ww*1.08,y0+140*s)],fill=sail)
    d.polygon([(cx+150*s,by-560*s),(cx+440*s,by-160*s),(cx+150*s,by-160*s)],fill=sail if sails else (0,0,0,0))
    for k in range(6): d.ellipse([cx-250*s+k*90*s,by-65*s,cx-235*s+k*90*s,by-50*s],fill=(30,20,15,a))
    _SH[key]=im; return im
def colar_navio(im,x,y,s,t,ghost=False,sails=True,amp=2.5,cor=(70,45,30)):
    n=navio_img(s,ghost,sails,cor).rotate(math.sin(t*1.1)*amp,resample=Image.BICUBIC,center=(450*s,700*s))
    im.paste(n,(int(x-450*s),int(y-700*s+math.sin(t*1.3)*6)),n)
def bote(d,x,y,s,pessoas=0,t=0,dash=False,col=(110,75,45)):
    if dash:
        for k in range(0,360,24): d.arc([x-150*s,y-50*s,x+150*s,y+50*s],k,k+12,fill=(230,230,230),width=int(6*s)); 
        return
    d.chord([x-150*s,y-70*s,x+150*s,y+50*s],0,180,fill=col)
    for i in range(pessoas):
        px=x-110*s+i*(220*s/max(1,pessoas-1)) if pessoas>1 else x
        d.ellipse([px-10*s,y-60*s,px+10*s,y-40*s],fill=(20,20,25)); d.rectangle([px-9*s,y-40*s,px+9*s,y-10*s],fill=(20,20,25))
    if pessoas:
        r=math.sin(t*3)*0.5; d.line([(x-150*s,y-15*s),(x-230*s,y+20*s+r*30*s)],fill=(80,55,35),width=int(6*s)); d.line([(x+150*s,y-15*s),(x+230*s,y+20*s+r*30*s)],fill=(80,55,35),width=int(6*s))
def tabuas(d,y0,c1=(110,75,45),c2=(90,60,35)):
    for k,y in enumerate(range(y0,H,70)): d.rectangle([0,y,W,y+66],fill=c1 if k%2 else c2); 
    for k,y in enumerate(range(y0,H,70)):
        for x in range((k*137)%300-300,W,300): d.line([(x,y),(x,y+66)],fill=(60,40,25),width=4)
def silh(d,x,y,s,tipo="h",col=(15,15,20)):
    d.ellipse([x-22*s,y-200*s,x+22*s,y-156*s],fill=col)
    if tipo=="m": d.polygon([(x-25*s,y-150*s),(x+25*s,y-150*s),(x+60*s,y),(x-60*s,y)],fill=col)
    else:
        d.polygon([(x-32*s,y-150*s),(x+32*s,y-150*s),(x+26*s,y-70*s),(x-26*s,y-70*s)],fill=col); d.rectangle([x-24*s,y-70*s,x-4*s,y],fill=col); d.rectangle([x+4*s,y-70*s,x+24*s,y],fill=col)
    if tipo=="c": d.rectangle([x-35*s,y-215*s,x+35*s,y-200*s],fill=col); d.rectangle([x-22*s,y-245*s,x+22*s,y-205*s],fill=col)
def barril(d,x,y,s,col=(130,85,45)):
    d.ellipse([x-70*s,y-95*s,x+70*s,y+95*s],fill=col); d.rectangle([x-60*s,y-90*s,x+60*s,y+90*s],fill=col)
    for yy in (-60,0,60): d.line([(x-66*s,y+yy*s),(x+66*s,y+yy*s)],fill=(60,60,65),width=int(8*s))
def interrog(d,t,y,col=(255,210,40),size=200): s=1+0.06*math.sin(t*3); ctext(d,"?",int(size*s),col,y)
# ---------- fundos ----------
def bg_capa(): 
    im=mar(51,(5,8,25),(40,50,80),(15,25,45),(5,10,20),1150,200); moon(im,800,330,90); return im
def bg_porto():
    im=mar(52,(140,180,225),(235,215,190),(60,110,150),(30,70,110),1050); d=ImageDraw.Draw(im)
    random.seed(3)
    for x in range(0,520,45): h=random.randint(60,220); d.rectangle([x,1050-h,x+40,1050],fill=(120,110,110))
    d.rectangle([0,1500,460,1580],fill=(100,70,45))
    for i in range(4):
        for j in range(3-i%2): barril(d,60+j*120+(i%2)*60,1440-i*0+0,0.55)
    return im
def bg_convesdia():
    im=mar(53,(150,185,220),(230,220,200),(60,110,150),(40,80,120),1000); d=ImageDraw.Draw(im)
    d.rectangle([0,1250,W,1290],fill=(80,50,30)); tabuas(d,1290)
    for x in range(0,W,90): d.rectangle([x,1150,x+12,1260],fill=(80,50,30))
    d.rectangle([0,1140,W,1160],fill=(80,50,30)); return im
def bg_mardia(): return mar(54,(150,185,220),(230,220,200),(60,110,150),(30,70,110),1000)
def bg_convesvazio():
    im=mar(55,(110,120,140),(180,175,170),(50,80,100),(30,50,70),900); d=ImageDraw.Draw(im)
    d.rectangle([0,1150,W,1190],fill=(70,45,28)); tabuas(d,1190)
    for x in range(0,W,90): d.rectangle([x,1050,x+12,1160],fill=(70,45,28))
    d.rectangle([0,1040,W,1060],fill=(70,45,28)); d.rectangle([880,300,920,1200],fill=(70,45,28))
    d.line([(900,320),(0,700)],fill=(60,50,40),width=6); d.line([(900,330),(W,800)],fill=(60,50,40),width=6); return im
def bg_cabine():
    im=Image.new("RGB",(W,H),(90,60,38)); d=ImageDraw.Draw(im)
    for x in range(0,W,80): d.line([(x,0),(x,H)],fill=(75,50,30),width=5)
    d.ellipse([760,500,960,700],fill=(40,60,80),outline=(150,120,60),width=18)
    d.rectangle([140,1250,940,1290],fill=(120,80,45)); d.rectangle([180,1290,220,1650],fill=(100,65,35)); d.rectangle([860,1290,900,1650],fill=(100,65,35))
    for x in (260,440,620): d.ellipse([x-70,1215,x+70,1255],fill=(235,235,225)); 
    d.ellipse([400,1170,500,1225],fill=(190,140,70)); d.rectangle([700,1110,740,1250],fill=(60,110,60)); d.rectangle([780,1140,815,1250],fill=(110,50,40))
    d.rectangle([60,1700,500,1900],fill=(110,75,40)); d.rectangle([90,1660,470,1710],fill=(140,40,40)); d.rectangle([150,1640,420,1670],fill=(60,80,140)); return im
def bg_casco():
    im=mar(56,(60,70,95),(140,140,160),(40,60,80),(20,35,50),1500); d=ImageDraw.Draw(im)
    d.rectangle([0,600,W,1500],fill=(70,45,28))
    for y in range(600,1500,60): d.line([(0,y),(W,y)],fill=(55,35,22),width=5)
    for x in (300,780): d.arc([x-60,380,x+140,800],180,300,fill=(40,40,45),width=26); d.line([(x+120,560),(x+120,640)],fill=(40,40,45),width=8)
    return im
def bg_diario():
    im=bg_mesa(); d=ImageDraw.Draw(im)
    d.polygon([(110,700),(540,740),(540,1500),(110,1460)],fill=(235,225,195)); d.polygon([(540,740),(970,700),(970,1460),(540,1500)],fill=(240,230,200))
    d.line([(540,740),(540,1500)],fill=(150,130,100),width=6); random.seed(4)
    for pg,(x0,x1) in enumerate([(150,500),(580,930)]):
        for i in range(12):
            y=800+i*52; x=x0
            while x<x1-40: w=random.randint(20,70); d.line([(x,y),(x+w,y+random.randint(-3,3))],fill=(60,60,100),width=4); x+=w+14
    d.rectangle([860,1150,900,1300],fill=(230,220,190)); return im
def bg_instr():
    im=bg_mesa(); d=ImageDraw.Draw(im)
    for k in range(0,360,20): d.arc([180,800,540,1160],k,k+10,fill=(230,230,230),width=8)
    for x in range(620,920,40): d.line([(x,820),(x+20,820)],fill=(230,230,230),width=8); d.line([(x,1120),(x+20,1120)],fill=(230,230,230),width=8)
    for y in range(820,1120,40): d.line([(620,y),(620,y+20)],fill=(230,230,230),width=8); d.line([(920,y),(920,y+20)],fill=(230,230,230),width=8)
    ctext(d,"SEXTANTE",44,(255,255,255),1200,360); ctext(d,"CRONÔMETRO",44,(255,255,255),1200,770); return im
def bg_porao():
    im=Image.new("RGB",(W,H),(20,15,12)); d=ImageDraw.Draw(im)
    d.chord([40,300,1040,1800],0,180,fill=(70,45,28)); d.chord([90,350,990,1740],0,180,fill=(35,25,18)); d.rectangle([40,1040,1040,1060],fill=(70,45,28))
    for i in range(5): barril(d,230+i*155,1500-(abs(i-2)*40),0.7)
    return im
def bg_vara():
    im=Image.new("RGB",(W,H),(100,70,42)); d=ImageDraw.Draw(im); tabuas(d,0)
    d.line([(150,1500),(900,900)],fill=(180,150,90),width=22)
    for k in range(10): x=150+k*75; y=1500-k*60; d.line([(x-8,y-12),(x+8,y+12)],fill=(40,30,20),width=6)
    d.rounded_rectangle([600,1350,800,1450],radius=40,fill=(80,80,90)); d.line([(820,1420),(980,1550)],fill=(70,70,80),width=20); d.ellipse([300,1650,380,1730],fill=(80,80,90))
    return im
def bg_noite_conves():
    im=mar(57,(3,5,20),(25,30,55),(10,20,35),(5,10,20),1100,180); moon(im,820,330,70); d=ImageDraw.Draw(im)
    d.rectangle([0,1350,W,1380],fill=(30,20,15)); d.rectangle([0,1380,W,H],fill=(25,18,12))
    for x in range(0,W,90): d.rectangle([x,1250,x+12,1360],fill=(30,20,15))
    d.rectangle([0,1240,W,1260],fill=(30,20,15)); silh(d,540,1380,1.8,"c",(8,8,10)); return im
def bg_tribunal():
    im=Image.new("RGB",(W,H),(80,55,35)); d=ImageDraw.Draw(im)
    for x in range(0,W,120): d.rectangle([x,0,x+100,1100],fill=(95,65,40))
    d.rectangle([0,1100,W,H],fill=(60,40,25)); d.rectangle([150,1050,930,1450],fill=(110,75,45)); d.rectangle([130,1030,950,1070],fill=(130,90,55))
    d.ellipse([480,760,600,880],fill=(235,235,230)); d.ellipse([500,790,580,870],fill=(200,160,130)); d.polygon([(420,1040),(660,1040),(620,880),(460,880)],fill=(20,20,25))
    return im
def bg_suspeita():
    im=mar(58,(20,5,8),(60,20,25),(30,10,15),(10,5,8),1200,60); d=ImageDraw.Draw(im)
    d.rectangle([0,1450,W,H],fill=(25,12,10))
    for i in range(5): silh(d,180+i*180,1460,1.3,"h",(10,5,5))
    return im
def bg_convesluz():
    im=Image.new("RGB",(W,H),(100,70,42)); d=ImageDraw.Draw(im); tabuas(d,0); return im
def bg_cha():
    im=bg_mesa(); d=ImageDraw.Draw(im)
    d.ellipse([290,1250,790,1370],fill=(235,235,230)); d.rounded_rectangle([400,1080,680,1320],radius=50,fill=(240,240,235)); d.arc([640,1130,760,1250],270,90,fill=(240,240,235),width=26)
    d.ellipse([410,1070,670,1120],fill=(150,90,40)); d.rectangle([140,1500,560,1800],fill=(220,210,180)); d.text((170,1520),"1884",font=F(70),fill=(60,40,20)); return im
def bg_doyle():
    im=bg_escuro((10,10,20),(30,25,40)); d=ImageDraw.Draw(im)
    d.polygon([(140,1150),(540,1200),(540,1650),(140,1600)],fill=(235,225,195)); d.polygon([(540,1200),(940,1150),(940,1600),(540,1650)],fill=(240,230,200))
    for i in range(7):
        d.line([(180,1230+i*50),(500,1270+i*50)],fill=(90,90,110),width=5); d.line([(580,1270+i*50),(900,1230+i*50)],fill=(90,90,110),width=5)
    c=(8,8,12); d.ellipse([400,520,640,790],fill=c); d.polygon([(380,560),(660,560),(640,430),(400,430)],fill=c); d.polygon([(380,560),(300,600),(400,590)],fill=c); d.polygon([(660,560),(720,600),(640,590)],fill=c)
    d.polygon([(430,780),(610,780),(700,1050),(340,1050)],fill=c); d.line([(600,700),(700,760)],fill=c,width=16); d.rectangle([690,740,740,800],fill=c)
    return im
def bg_porao_noite():
    im=bg_porao(); d=ImageDraw.Draw(im)
    for i in range(4):
        for j in range(3): barril(d,200+i*230,700+j*260,0.8)
    return im
def bg_mar_noite(): return mar(59,(3,5,20),(20,25,50),(10,20,35),(3,8,15),1000,200)
# ---------- dinâmicos ----------
def dy_capa(im,p,t,sc):
    ondas(im,t,1150); colar_navio(im,540,1500,0.75,t,ghost=True)
    d=ImageDraw.Draw(im,"RGBA")
    for k in range(4): q=(t*0.03+k/4)%1; d.ellipse([-400+q*1900,1250+k*60,-400+q*1900+700,1330+k*60],fill=(200,210,230,35))
def dy_porto(im,p,t,sc): ondas(im,t,1050); colar_navio(im,500+p*500,1450,0.7,t,amp=1.5)
def dy_bordo(im,p,t,sc):
    d=ImageDraw.Draw(im); ondas(im,t,1000)
    tipos=["c","m","k"]+["h"]*7; n=min(10,int(p*1.5*10)+1)
    for i in range(n):
        x=80+i*102; tp=tipos[i]; s=0.6 if tp=="k" else 1.05
        silh(d,x,1560,s,"h" if tp=="k" else tp)
    if n>=10: ctext(d,"10",150,(255,60,60),1620)
def dy_encontro(im,p,t,sc):
    ondas(im,t,1000); colar_navio(im,240+math.sin(t*0.8)*60,1080,0.28,t,amp=8)
    colar_navio(im,760,1560,0.9,t,amp=2)
def dy_leme(im,p,t,sc):
    d=ImageDraw.Draw(im); cx,cy=420,1350; a0=t*0.35+math.sin(t*0.9)*0.6
    d.ellipse([cx-230,cy-230,cx+230,cy+230],outline=(90,60,35),width=34); d.ellipse([cx-50,cy-50,cx+50,cy+50],fill=(90,60,35))
    for k in range(8):
        a=a0+k*math.pi/4; d.line([(cx,cy),(cx+math.cos(a)*300,cy+math.sin(a)*300)],fill=(100,68,40),width=22)
        d.ellipse([cx+math.cos(a)*300-18,cy+math.sin(a)*300-18,cx+math.cos(a)*300+18,cy+math.sin(a)*300+18],fill=(100,68,40))
    d.rectangle([cx-40,cy+230,cx+40,cy+600],fill=(80,55,32))
def dy_lampiao(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); a=math.sin(t*1.4)*0.35; x0,y0=540,0; L=520
    x=x0+math.sin(a)*L; y=y0+math.cos(a)*L; d.line([(x0,y0),(x,y)],fill=(40,30,20),width=6)
    for r in range(260,0,-26): d.ellipse([x-r,y+60-r,x+r,y+60+r],fill=(255,200,100,12))
    d.rectangle([x-40,y,x+40,y+120],fill=(60,45,25)); d.rectangle([x-28,y+15,x+28,y+105],fill=(255,210,120))
def dy_ganchobote(im,p,t,sc):
    d=ImageDraw.Draw(im); ondas(im,t,1500); bote(d,540,1000,1.6,dash=True); interrog(d,t,1040,size=160)
def dy_bote(im,p,t,sc):
    ondas(im,t,1000); colar_navio(im,170,1500,0.75,t,sails=False)
    d=ImageDraw.Draw(im); s=1.1-p*0.75; bote(d,640+p*120,1700-p*620,s,pessoas=10,t=t)
def dy_diario(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); s=wtime(sc,"última")
    if s and t>=s:
        d.rectangle([570,1300,950,1400],fill=(255,230,100,170)); d.text((585,1310),"25 nov. 1872",font=F(36),fill=(40,30,60)); d.text((585,1355),"Ilha de Santa Maria",font=F(30),fill=(40,30,60))
    f=0.5+0.5*math.sin(t*9)
    for r in range(160,0,-20): d.ellipse([880-r,1100-r,880+r,1100+r],fill=(255,200,100,int(8+6*f)))
    d.polygon([(880,1100-35*f),(866,1150),(894,1150)],fill=(255,int(170+60*f),60))
def dy_instr(im,p,t,sc):
    d=ImageDraw.Draw(im); s=wtime(sc,"sumido")
    if s and t>=s: interrog(d,t,1350,(255,60,60),220)
def dy_agua(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); h=min(1,p*1.5); top=1740-260*h
    pts=[(x,top+math.sin(x/50+t*3)*8) for x in range(100,990,15)]
    d.polygon(pts+[(990,1740),(100,1740)],fill=(40,110,170,160))
    d.line([(1000,1740),(1000,top)],fill=(255,210,40),width=8); ctext(d,"1 m" if h>0.95 else f"{int(h*100)} cm",60,(255,210,40),top-80,960)
def dy_ondas(im,p,t,sc): ondas(im,t,1100)
def dy_gancho2(im,p,t,sc): ondas(im,t,1100); d=ImageDraw.Draw(im); interrog(d,t,420)
def dy_martelo(im,p,t,sc):
    d=ImageDraw.Draw(im); s=wtime(sc,"desconfiou"); hits=[sc["ini"]+0.6]+([s] if s else [])
    ang=0.7
    for h in hits:
        if h<=t<h+0.25: ang=0.7*(abs(t-h-0.12)/0.12)
    x0,y0=760,1020; L=220; x1=x0-math.cos(ang)*L; y1=y0-math.sin(ang)*L
    d.line([(x0+80,y0+60),(x1,y1)],fill=(90,55,30),width=18); d.rounded_rectangle([x1-60,y1-35,x1+60,y1+35],radius=12,fill=(110,70,40))
def dy_suspeita(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA"); g=0.5+0.5*math.sin(t*2)
    for r in range(220,0,-22): d.ellipse([540-r,1000-r,540+r,1000+r],fill=(255,210,60,int(10+10*g)))
    d.ellipse([420,900,660,1140],fill=(160,120,60)); d.polygon([(470,910),(610,910),(570,860),(510,860)],fill=(140,100,50)); ctext(d,"£",130,(255,230,120),940)
def dy_provas(im,p,t,sc):
    dy_lupa(im,p,t,sc); s=wtime(sc,"inocentados")
    if s and t>=s: stamp(im,"INOCENTADOS",540,1000,0.9,-10,(40,170,70))
def dy_cha(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA")
    for k in range(6):
        q=(t*0.35+k/6)%1; x=540+math.sin(t*1.5+k)*40*q; y=1060-q*420; r=20+q*45
        d.ellipse([x-r,y-r,x+r,y+r],fill=(240,240,240,int(90*(1-q))))
def dy_q380(im,p,t,sc):
    ondas(im,t,1150); colar_navio(im,540,1500,0.75,t,ghost=True); d=ImageDraw.Draw(im); interrog(d,t,420)
def dy_teorias(im,p,t,sc):
    d=ImageDraw.Draw(im); ondas(im,t,1000)
    s=wtime(sc,"piratas")
    if s and t>=s-0.1:
        d.line([(200,700),(200,1050)],fill=(90,70,50),width=12); d.rectangle([210,700,420,840],fill=(15,15,15)); d.ellipse([280,720,350,790],fill=(235,235,235)); d.rectangle([295,785,335,810],fill=(235,235,235))
        d.line([(260,815),(370,835)],fill=(235,235,235),width=8); d.line([(260,835),(370,815)],fill=(235,235,235),width=8); ctext(d,"PIRATAS",48,(255,255,255),1080,300)
    s=wtime(sc,"motim")
    if s and t>=s-0.1:
        for sg in (1,-1):
            d.line([(780-sg*120,700),(780+sg*120,980)],fill=(210,210,220),width=14); d.line([(780+sg*90,930),(780+sg*150,930)],fill=(150,110,50),width=14)
        ctext(d,"MOTIM",48,(255,255,255),1080,780)
    s=wtime(sc,"monstro")
    if s and t>=s-0.1:
        for k in range(4):
            x0=320+k*130; pts=[(x0+math.sin(y/60+t*2+k)*40,y) for y in range(1700,1300-k*40,-20)]
            d.line(pts,fill=(120,40,90),width=34-k*3)
        ctext(d,"MONSTRO MARINHO",48,(255,255,255),1180)
def dy_barris(im,p,t,sc):
    d=ImageDraw.Draw(im); s=wtime(sc,"vazios")
    if s and t>=s:
        k=0
        for i in range(4):
            for j in range(3):
                if k<9 and (t-s)>k*0.15:
                    x,y=200+i*230,700+j*260; d.line([(x-60,y-60),(x+60,y+60)],fill=(230,40,40),width=16); d.line([(x+60,y-60),(x-60,y+60)],fill=(230,40,40),width=16)
                k+=1
def dy_fumaca(im,p,t,sc):
    d=ImageDraw.Draw(im,"RGBA")
    for k in range(12):
        q=(t*0.25+k/12)%1; x=200+(k%4)*230+math.sin(t+k)*50; y=1500-q*1100; r=40+q*90
        d.ellipse([x-r,y-r,x+r,y+r],fill=(150,220,120,int(60*(1-q))))
    s=wtime(sc,"explosão")
    if s and t>=s and int(t*6)%2: d.rectangle([0,0,W,H],outline=(255,40,40,200),width=40)
def dy_corda(im,p,t,sc):
    ondas(im,t,1000); d=ImageDraw.Draw(im); s=wtime(sc,"arrebentou") or sc["ini"]+sc["dur"]*0.55
    q=0 if t<s else min(1,(t-s)/3)
    sx=330-q*420; colar_navio(im,sx,1450,0.7,t,sails=True)
    bx=820; bote(d,bx,1500,0.9,pessoas=10,t=0)
    if t<s:
        sag=40+math.sin(t*2)*10; d.line([(sx+250,1350),(540,1400+sag),(bx-140,1470)],fill=(200,180,120),width=8)
    else:
        d.line([(bx-140,1470),(bx-220,1560)],fill=(200,180,120),width=8)
def dy_fim(im,p,t,sc): ondas(im,t,1000); d=ImageDraw.Draw(im); bote(d,540,1300,1.4,dash=True); interrog(d,t,1000,size=150)
def dy_cta(im,p,t,sc): ondas(im,t,1150); colar_navio(im,540,1500,0.75,t,ghost=True)
REG={
 "mc1_capa":(bg_capa,dy_capa,1650,(1.0,1.1,540,800)),
 "mc1_partida":(bg_porto,dy_porto,330,(1.0,1.08,540,1200)),
 "mc1_bordo":(bg_convesdia,dy_bordo,330,(1.0,1.06,540,1300)),
 "mc1_encontro":(bg_mardia,dy_encontro,330,(1.0,1.1,500,1200)),
 "mc1_vazio":(bg_convesvazio,dy_leme,330,(1.0,1.1,500,1200)),
 "mc1_comida":(bg_cabine,dy_lampiao,330,(1.0,1.08,540,1100)),
 "mc1_gancho":(bg_casco,dy_ganchobote,1650,(1.0,1.1,540,1000)),
 "mc2_recap":(bg_capa,dy_cta,330,(1.12,1.0,540,800)),
 "mc2_bote":(bg_mardia,dy_bote,330,(1.0,1.08,540,1200)),
 "mc2_diario":(bg_diario,dy_diario,330,(1.0,1.1,600,1150)),
 "mc2_instrumentos":(bg_instr,dy_instr,330,(1.0,1.06,540,1100)),
 "mc2_agua":(bg_porao,dy_agua,330,(1.0,1.06,540,1300)),
 "mc2_sonda":(bg_vara,None,330,(1.0,1.12,540,1300)),
 "mc2_gancho":(bg_noite_conves,dy_gancho2,1700,(1.0,1.08,540,1000)),
 "mc3_tribunal":(bg_tribunal,dy_martelo,330,(1.0,1.08,540,1100)),
 "mc3_suspeita":(bg_suspeita,dy_suspeita,330,(1.0,1.08,540,1200)),
 "mc3_provas":(bg_convesluz,dy_provas,330,(1.0,1.06,540,1100)),
 "mc3_lenda":(bg_cha,dy_cha,330,(1.0,1.1,540,1200)),
 "mc3_doyle":(bg_doyle,None,1720,(1.0,1.08,540,1000)),
 "mc3_gancho":(bg_capa,dy_q380,1650,(1.0,1.1,540,800)),
 "mc4_teorias":(bg_mar_noite,dy_teorias,330,(1.0,1.04,540,1100)),
 "mc4_alcool":(bg_porao_noite,dy_barris,330,(1.0,1.05,540,1000)),
 "mc4_explosao":(bg_porao_noite,dy_fumaca,330,(1.05,1.12,540,1000)),
 "mc4_corda":(bg_mardia,dy_corda,330,(1.0,1.05,540,1300)),
 "mc4_fim":(bg_mar_noite,dy_fim,330,(1.0,1.1,540,1200)),
 "mc4_cta":(bg_capa,dy_cta,330,(1.0,1.1,540,800)),
}
def efeitos(n,sc,a,d,put,wtime,SR):
    if n in("mc1_vazio","mc1_comida","mc1_gancho","mc2_sonda","mc2_gancho","mc2_agua","mc4_alcool"):
        tt=a+0.8
        while tt<a+d-1: put(sfx.creak(0.22),tt); tt+=2.6
    if n=="mc1_partida": put(sfx.creak(0.15),a+1)
    if n in("mc2_diario","mc3_lenda"): put(sfx.rustle(0.3),a+0.3)
    if n=="mc2_bote":
        tt=a+0.5
        while tt<a+d-0.5: put(sfx.whoosh(0.1),tt); tt+=1.05
    if n=="mc3_tribunal":
        put(sfx.gavel(0.5),a+0.7); s=wtime(sc,"desconfiou")
        if s: put(sfx.gavel(0.6),s+0.12)
    if n in("mc3_suspeita","mc4_fim"):
        tt=a+0.3
        while tt<a+d-0.5: put(sfx.heartbeat(0.5),tt); tt+=1.0
    if n=="mc4_teorias":
        for w in("piratas","motim","monstro"):
            s=wtime(sc,w)
            if s: put(sfx.whoosh(0.3),s-0.3)
    if n=="mc4_explosao": put(sfx.rumble(d*0.8,0.4),a+0.5)
    if n=="mc4_corda":
        s=wtime(sc,"arrebentou")
        if s: put(sfx.rip(0.3,0.7),s)
    if n=="mc2_agua": put(sfx.waves(d,0.12),a)
