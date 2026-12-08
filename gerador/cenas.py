import math, random
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
_f={}
def F(s):
    s=max(8,int(s))
    if s not in _f: _f[s]=ImageFont.truetype(B,s)
    return _f[s]
def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
def sky(seed,top,bot,stars=220):
    random.seed(seed); im=Image.new("RGB",(W,H)); d=ImageDraw.Draw(im)
    for y in range(H): d.line([(0,y),(W,y)],fill=lerp(top,bot,min(1,y/(H*0.75))))
    for _ in range(stars):
        x,y=random.randint(0,W),random.randint(0,int(H*0.55)); r=random.choice([1,1,2,3])
        d.ellipse([x-r,y-r,x+r,y+r],fill=(255,255,240))
    return im
def moon(im,x,y,r):
    g=Image.new("RGBA",(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g)
    for i in range(12,0,-1):
        rr=r+i*18; gd.ellipse([x-rr,y-rr,x+rr,y+rr],fill=(200,210,255,10))
    gd.ellipse([x-r,y-r,x+r,y+r],fill=(235,235,215,255))
    for cx,cy,cr in [(-.3,-.15,.22),(.27,.23,.15),(.08,-.42,.11)]:
        gd.ellipse([x+cx*r-cr*r,y+cy*r-cr*r,x+cx*r+cr*r,y+cy*r+cr*r],fill=(210,210,190,255))
    im.paste(g,(0,0),g)
def mountains(im,layers):
    d=ImageDraw.Draw(im)
    for base,col,amp,seed,snow in layers:
        random.seed(seed); pts=[(0,H)]; x=0; peaks=[]
        while x<=W+100:
            y=base-random.randint(0,amp); pts.append((x,y)); peaks.append((x,y)); x+=random.randint(120,260)
        pts.append((W+100,H)); d.polygon(pts,fill=col)
        if snow:
            for i in range(1,len(peaks)-1):
                (x0,y0),(x1,y1),(x2,y2)=peaks[i-1],peaks[i],peaks[i+1]
                if y1<y0 and y1<y2:
                    d.polygon([(x1,y1),(x1-(x1-x0)*0.3,y1+(y0-y1)*0.3),(x1-10,y1+(y0-y1)*0.22),(x1+15,y1+(y2-y1)*0.3),(x1+(x2-x1)*0.3,y1+(y2-y1)*0.3)],fill=(225,230,245))
def trees(d,y0,slope,col,seed,hmin=150,hmax=260,step=55):
    random.seed(seed)
    for x in range(-20,W+40,step):
        h=random.randint(hmin,hmax); y=y0+x*slope
        d.polygon([(x,y-h),(x-45,y+10),(x+45,y+10)],fill=col)
def cedar(d,x,base,s=1.0,col=(6,12,14),trunk=(8,8,12)):
    d.rectangle([x-40*s,base-620*s,x+40*s,base],fill=trunk)
    for i in range(8):
        yy=base-800*s+i*90*s; ww=(120+i*45)*s
        d.polygon([(x,yy-60*s),(x-ww,yy+80*s),(x+ww,yy+80*s)],fill=col)
def tent(d,tx,ty,s=1.0,cuts=0):
    d.polygon([(tx-380*s,ty+200*s),(tx,ty-230*s),(tx+380*s,ty+200*s)],fill=(150,110,60))
    d.polygon([(tx,ty-230*s),(tx+380*s,ty+200*s),(tx+120*s,ty+200*s)],fill=(120,85,45))
    C=[[(-180,-40),(-150,20),(-175,80),(-140,150)],[(-60,-60),(-30,0),(-55,70),(-20,160)],[(90,-20),(120,40),(95,110)]]
    for c in C[:cuts]: d.line([(tx+a*s,ty+b*s) for a,b in c],fill=(10,10,15),width=max(2,int(24*s)),joint="curve")
def person(d,x,y,s=1.0,col=(15,15,25),flip=False,ph=0.0,run=False):
    f=-1 if flip else 1; sw=math.sin(ph)*(30 if run else 18)*s
    d.ellipse([x-22*s,y-150*s,x+22*s,y-106*s],fill=col)
    d.polygon([(x-30*s,y-100*s),(x+30*s,y-100*s),(x+24*s,y-20*s),(x-24*s,y-20*s)],fill=col)
    if not run: d.rounded_rectangle([min(x+18*s*f,x+52*s*f),y-100*s,max(x+18*s*f,x+52*s*f),y-35*s],radius=max(1,int(8*s)),fill=col)
    w=max(1,int(16*s))
    d.line([(x-12*s,y-25*s),(x-26*s*f+sw*f,y+40*s)],fill=col,width=w)
    d.line([(x+12*s,y-25*s),(x+20*s*f-sw*f,y+40*s)],fill=col,width=w)
    if run:
        d.line([(x-25*s,y-90*s),(x-50*s+sw,y-40*s)],fill=col,width=max(1,int(12*s))); d.line([(x+25*s,y-90*s),(x+50*s-sw,y-40*s)],fill=col,width=max(1,int(12*s)))
    else:
        d.line([(x-28*s*f,y-90*s),(x-50*s*f-sw*f,y-20*s)],fill=col,width=max(1,int(12*s)))
        d.line([(x-50*s*f-sw*f,y-60*s),(x-60*s*f-sw*f,y+45*s)],fill=(90,70,50),width=max(1,int(6*s)))
def lying(d,x,y,s=1.0,col=(15,15,25),flip=False):
    f=-1 if flip else 1
    d.ellipse([x-95*s*f-20*s,y-22*s,x-95*s*f+20*s,y+18*s],fill=col)
    d.rounded_rectangle([min(x-70*s*f,x+40*s*f),y-20*s,max(x-70*s*f,x+40*s*f),y+18*s],radius=int(12*s),fill=col)
    d.line([(x+40*s*f,y-5*s),(x+130*s*f,y+5*s)],fill=col,width=int(16*s)); d.line([(x+40*s*f,y+8*s),(x+125*s*f,y+20*s)],fill=col,width=int(16*s))
def foot(d,x,y,s,col):
    d.ellipse([x-30*s,y-60*s,x+30*s,y+40*s],fill=col)
    for k in range(5):
        tx=x-24*s+k*12*s; d.ellipse([tx-7*s,y-85*s,tx+7*s,y-68*s],fill=col)
def ctext(d,txt,size,col,y,x=None):
    f=F(size); w=d.textlength(txt,font=f)
    d.text(((W-w)/2 if x is None else x-w/2,y),txt,font=f,fill=col,stroke_width=max(3,size//10),stroke_fill=(0,0,0))
def stamp(im,txt,cx,cy,scale=1.0,ang=-12,col=(210,30,40)):
    f=F(110*scale); tmp=Image.new("RGBA",(1400,400),(0,0,0,0)); td=ImageDraw.Draw(tmp)
    w=td.textlength(txt,font=f); td.rectangle([700-w/2-30,200-80*scale,700+w/2+30,200+80*scale],outline=col+(230,),width=int(12*scale))
    td.text((700-w/2,200-65*scale),txt,font=f,fill=col+(230,))
    tmp=tmp.rotate(ang,resample=Image.BICUBIC); im.paste(tmp,(int(cx-700),int(cy-200)),tmp)
def folder(d,label):
    d.rounded_rectangle([170,560,560,680],radius=20,fill=(200,160,90))
    d.rounded_rectangle([140,620,940,1420],radius=24,fill=(214,175,105))
    d.rectangle([220,700,860,760],fill=(240,230,205)); 
    f=F(40); w=d.textlength(label,font=f); d.text((540-w/2,708),label,font=f,fill=(40,30,20))
    for i in range(5): d.line([(220,820+i*60),(860-(i%2)*180,820+i*60)],fill=(150,120,70),width=8)
def rocket(d,x,y,s):
    d.polygon([(x,y-120*s),(x-35*s,y-50*s),(x-35*s,y+70*s),(x+35*s,y+70*s),(x+35*s,y-50*s)],fill=(200,200,210))
    d.polygon([(x-35*s,y+20*s),(x-70*s,y+90*s),(x-35*s,y+70*s)],fill=(200,40,40)); d.polygon([(x+35*s,y+20*s),(x+70*s,y+90*s),(x+35*s,y+70*s)],fill=(200,40,40))
    d.polygon([(x-25*s,y+70*s),(x,y+150*s),(x+25*s,y+70*s)],fill=(255,170,40)); d.ellipse([x-15*s,y-40*s,x+15*s,y-10*s],fill=(60,120,200))
def bow(d,x,y,s):
    d.arc([x-90*s,y-120*s,x+30*s,y+120*s],-75,75,fill=(150,100,50),width=int(14*s)); d.line([(x+0*s,y-115*s),(x+0*s,y+115*s)],fill=(230,230,230),width=int(3*s))
    d.line([(x-60*s,y),(x+90*s,y)],fill=(200,200,200),width=int(8*s)); d.polygon([(x+90*s,y-15*s),(x+120*s,y),(x+90*s,y+15*s)],fill=(200,200,200))
def waves(d,x,y,s,tt):
    d.polygon([(x-90*s,y-30*s),(x-50*s,y-30*s),(x-10*s,y-70*s),(x-10*s,y+70*s),(x-50*s,y+30*s),(x-90*s,y+30*s)],fill=(220,220,230))
    for k in range(3):
        r=(40+k*35+(tt*60)%35)*s; d.arc([x-r,y-r,x+r,y+r],-45,45,fill=(120,200,255),width=int(9*s))
def bigfoot(d,x,y,s):
    d.ellipse([x-45*s,y-60*s,x+45*s,y+100*s],fill=(220,225,240))
    for k in range(5): d.ellipse([x-50*s+k*25*s-10*s,y-100*s+abs(k-2)*8*s,x-50*s+k*25*s+12*s,y-75*s+abs(k-2)*8*s],fill=(220,225,240))
def trefoil(d,x,y,r,col=(255,210,40)):
    d.ellipse([x-r*1.1,y-r*1.1,x+r*1.1,y+r*1.1],fill=col)
    for a in (90,210,330): d.pieslice([x-r,y-r,x+r,y+r],a-30,a+30,fill=(20,20,20))
    d.ellipse([x-r*0.22,y-r*0.22,x+r*0.22,y+r*0.22],fill=col); d.ellipse([x-r*0.15,y-r*0.15,x+r*0.15,y+r*0.15],fill=(20,20,20))
def jacket(d,x,y,col):
    d.polygon([(x-110,y-170),(x-40,y-200),(x,y-160),(x+40,y-200),(x+110,y-170),(x+190,y+20),(x+130,y+50),(x+100,y-40),(x+100,y+200),(x-100,y+200),(x-100,y-40),(x-130,y+50),(x-190,y+20)],fill=col)
    d.line([(x,y-160),(x,y+200)],fill=(30,30,30),width=6)
