import numpy as np
SR=44100
rng=np.random.default_rng(7)
def T(d): return np.arange(int(d*SR))/SR
def bp(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X[(f<lo)|(f>hi)]=0; return np.fft.irfft(X,len(x))
def norm(x,a): m=np.abs(x).max() or 1; return x/m*a
def crunch(a=0.35):
    t=T(0.26); n=rng.standard_normal(len(t))
    grains=(rng.random(len(t))<0.02)*rng.standard_normal(len(t))*4
    x=bp(n*0.6+grains,900,7000)*np.exp(-t*14)*(1-np.exp(-t*300))
    return norm(x,a*rng.uniform(0.7,1))
def rip(d=0.8,a=0.6):
    t=T(d); x=np.zeros(len(t)); dens=np.clip(t/d*1.5,0.2,1)
    imp=np.where(rng.random(len(t))<0.012*dens)[0]
    burst=rng.standard_normal(90)*np.exp(-np.arange(90)/18)
    for i in imp:
        e=min(len(x),i+90); x[i:e]+=burst[:e-i]*rng.uniform(0.3,1)
    x+=rng.standard_normal(len(t))*0.25*(0.5+0.5*np.sin(2*np.pi*55*t+rng.random()))
    x=bp(x,700,7500)*np.minimum(1,t*12)*np.minimum(1,(d-t)*20)
    return norm(x,a)
def braam(a=0.75):
    t=T(3.2)
    saw=lambda f:2*((t*f)%1)-1
    x=np.tanh(2.2*(0.6*saw(48)+0.5*saw(48.6)+0.8*np.sin(2*np.pi*36*t)))
    x=bp(x,25,900)*np.exp(-t/1.1)*np.minimum(1,t*60)
    rise=T(0.7); r=bp(rng.standard_normal(len(rise)),400,5000)*(rise/0.7)**3
    out=np.concatenate([norm(r,a*0.35),norm(x,a)])
    return out, len(rise)/SR   # offset do impacto
def heartbeat(a=0.6):
    t=T(0.9); x=np.zeros(len(t))
    for off,amp in [(0,1),(0.28,0.7)]:
        tt=np.clip(t-off,0,None); x+=amp*np.sin(2*np.pi*55*tt)*np.exp(-tt*18)*(t>=off)
    return norm(x,a)
def crackle(d,a=0.25):
    x=np.zeros(int(d*SR)); idx=np.where(rng.random(len(x))<0.0006)[0]
    for i in idx:
        L=rng.integers(40,300); e=min(len(x),i+L); x[i:e]+=rng.standard_normal(e-i)*np.exp(-np.arange(e-i)/(L/4))*rng.uniform(0.2,1)
    return norm(bp(x,600,9000),a)
def geiger(d,a=0.4):
    x=np.zeros(int(d*SR)); t=np.arange(len(x))/SR; rate=4+30*(t/d)**2
    idx=np.where(rng.random(len(x))<rate/SR)[0]
    for i in idx:
        e=min(len(x),i+60); x[i:e]+=rng.standard_normal(e-i)*np.exp(-np.arange(e-i)/8)
    return norm(bp(x,1500,9000),a)
def rumble(d,a=0.6):
    t=T(d); n=np.cumsum(rng.standard_normal(len(t))); n-=np.convolve(n,np.ones(4000)/4000,"same")
    x=bp(n,20,220)*np.sin(np.pi*np.clip(t/d,0,1))**1.5
    return norm(x,a)
def whoosh(a=0.15):
    t=T(0.6); x=bp(rng.standard_normal(len(t)),300,3000)*np.sin(np.pi*t/0.6)**2
    return norm(x,a)
def crickets(d,a=0.05):
    t=T(d); x=np.zeros(len(t))
    for f0,ph,rate in [(4300,0.0,2.1),(4700,0.4,1.7),(3900,0.8,2.6)]:
        chirp=(np.sin(2*np.pi*rate*t+ph*6)>0.6)*(0.5+0.5*np.sin(2*np.pi*30*t))
        x+=np.sin(2*np.pi*f0*t)*chirp
    return norm(x,a)
def hum(d,a=0.35):
    t=T(d); x=np.sin(2*np.pi*(110+3*np.sin(2*np.pi*0.7*t))*t)+0.5*np.sin(2*np.pi*(221+5*np.sin(2*np.pi*0.5*t))*t)+0.2*np.sin(2*np.pi*660*t)
    return norm(x*np.minimum(1,t*1.5)*np.minimum(1,(d-t)*1.5),a)
def tick(a=0.35):
    t=T(0.04); return norm(bp(rng.standard_normal(len(t)),2000,8000)*np.exp(-t*300),a)
def siren(d,a=0.12):
    t=T(d); f=700+250*(np.sign(np.sin(2*np.pi*0.8*t))+1)/2; ph=2*np.pi*np.cumsum(f)/SR
    return norm(np.sin(ph)*np.minimum(1,t*2)*np.minimum(1,(d-t)*2),a)
def static(d,a=0.18):
    t=T(d); x=bp(rng.standard_normal(len(t)),800,6000)*(0.6+0.4*np.sin(2*np.pi*3*t))
    return norm(x*np.minimum(1,t*3)*np.minimum(1,(d-t)*3),a)
def engine(d,a=0.3):
    t=T(d); x=np.tanh(1.5*(np.sin(2*np.pi*42*t)+0.5*np.sin(2*np.pi*84*t+1)))+0.3*bp(rng.standard_normal(len(t)),60,400)
    return norm(x*np.sin(np.pi*np.clip(t/d,0,1)),a)
def rustle(a=0.3):
    t=T(0.7); return norm(bp(rng.standard_normal(len(t)),1500,9000)*(np.abs(np.sin(2*np.pi*6*t)))*np.minimum(1,(0.7-t)*8),a)
def brown(n):
    x=np.cumsum(rng.standard_normal(n)); x-=np.convolve(x,np.ones(2000)/2000,"same"); return x
def waves(d,a=0.22):
    t=T(d); x=bp(brown(len(t))+0.3*rng.standard_normal(len(t)),80,1800)
    env=0.45+0.55*np.clip(np.sin(2*np.pi*t/7.0)*0.5+np.sin(2*np.pi*t/4.3+1)*0.5,0,1)
    return norm(x*env,a)
def creak(a=0.25):
    t=T(1.1); f=180+120*np.sin(np.pi*t/1.1)
    x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(rng.random(len(t))<0.5)
    x=bp(x,300,2500)*np.sin(np.pi*t/1.1)
    return norm(x,a)
def gavel(a=0.6):
    t=T(0.35); x=np.sin(2*np.pi*220*t)*np.exp(-t*25)+bp(rng.standard_normal(len(t)),500,4000)*np.exp(-t*60)
    return norm(x,a)
def thunder(a=0.6):
    t=T(4.0); x=bp(brown(len(t)),20,400)*np.exp(-t*0.9)*np.minimum(1,t*8)
    crack=bp(rng.standard_normal(len(t)),800,6000)*np.exp(-t*12)*0.5
    return norm(x+crack,a)
def rain(d,a=0.1):
    t=T(d); x=bp(rng.standard_normal(len(t)),1500,9000)*0.6
    gotas=np.zeros(len(t)); idx=np.where(rng.random(len(t))<0.002)[0]
    for i in idx:
        e=min(len(t),i+50); gotas[i:e]+=np.exp(-np.arange(e-i)/6)*rng.uniform(0.3,1)
    return norm(x+bp(gotas,2000,8000)*3,a)
def shutter(a=0.4):
    t=T(0.12); x=bp(rng.standard_normal(len(t)),1500,8000)*(np.exp(-t*80)+np.exp(-np.clip(t-0.06,0,None)*80)*(t>0.06))
    return norm(x,a)
