# the Barbarian's shouts, cut and layered from real recordings in src/ (see README). A voice is made bigger the way tape
# does it, by playing it slower, so nothing is synthesised.  python3 make.py  (needs numpy, scipy, soundfile, ffmpeg)
import numpy as np,soundfile as sf,subprocess,os
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from fractions import Fraction
FS=32000;rng=np.random.default_rng(4);os.chdir(os.path.dirname(os.path.abspath(__file__)))
def load(n,semi=0,start=0,dur=9,fade=.12,att=.006):
    y,fs=sf.read('src/'+n+'.ogg');y=y.mean(1) if y.ndim>1 else y;w=fs//50;e=np.sqrt(np.convolve(y*y,np.ones(w)/w,'same'));on=np.flatnonzero(e>e.max()*.1)
    a=on[0]+int(start*fs);y=y[a:min(on[-1]+int(.05*fs),a+int(dur*fs))];k=2**(-semi/12)*FS/fs;q=Fraction(k).limit_denominator(400);y=resample_poly(y,q.numerator,q.denominator)
    m=min(int(fade*FS),len(y));y[-m:]*=np.cos(np.linspace(0,np.pi/2,m))**2;m=int(att*FS);y[:m]*=np.linspace(0,1,m);return y/abs(y).max()
def eq(y,lo=85,hi=9000,body=.5):
    y=sosfilt(butter(2,[lo,hi],'bp',fs=FS,output='sos'),y);return y+body*sosfilt(butter(1,[150,420],'bp',fs=FS,output='sos'),y)
def mix(*L):
    r=np.zeros(max(len(o)+int(d*FS) for o,d,g in L))
    for o,d,g in L:i=int(d*FS);r[i:i+len(o)]+=o*g
    return r
def thump(d=.22,f=62):t=np.arange(int(d*FS))/FS;return np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*30))/30))*np.exp(-t*15)
def finish(y,name,rms,wet=.16):
    y=y/abs(y).max();y=np.tanh(1.7*y)/np.tanh(1.7)
    m=int(FS*.7);ir=rng.standard_normal(m)*np.exp(-np.arange(m)/FS/.16);ir=sosfilt(butter(1,2400,'lp',fs=FS,output='sos'),ir);ir[:int(.018*FS)]=0;ir/=np.sqrt((ir**2).sum());w=fftconvolve(y,ir);r=np.concatenate([y,np.zeros(len(w)-len(y))])+w*wet
    e=np.flatnonzero(abs(r)>.012*abs(r).max())[-1];r=r[:e];k=int(.1*FS);r[-k:]*=np.linspace(1,0,k)
    L=np.sqrt(np.mean(r**2));r*=rms/L;p=abs(r).max()
    if p>.95:r=np.tanh(r/p*1.35)/np.tanh(1.35)*.93
    sf.write('/tmp/'+name+'.wav',r,FS);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/'+name+'.wav','-ac','1','-b:a','56k',name+'.mp3'],check=True);print(name,round(len(r)/FS,2),'s rms',round(float(np.sqrt(np.mean(r**2))),3),os.path.getsize(name+'.mp3'))
V='male_death_'
import pyworld as pw
def order(n,pitch,start=0,end=1.,cut=.07,slow=.5,fast=1.05):
    """a voice held to a pitch line, so it climbs and stops like an order given, instead of falling away like a man struck down.
    pitch: [(time 0..1, Hz)]. The tape is sped up and slowed down along the way; nothing is synthesised. Only the strong middle of the take is used"""
    y,fs=sf.read('src/'+n+'.ogg');y=(y.mean(1) if y.ndim>1 else y).astype(float);w=fs//50;e=np.sqrt(np.convolve(y*y,np.ones(w)/w,'same'));on=np.flatnonzero(e>e.max()*.12);a,b=on[0],on[-1];a,b=a+int((b-a)*start),a+int((b-a)*end)
    f0,t=pw.harvest(y,fs,f0_floor=180,f0_ceil=600);k=np.arange(len(f0));g=f0>0;f0=np.interp(k,k[g],f0[g]);seg=f0[int(a/fs/.005):int(b/fs/.005)];m=np.median(seg);f0=np.where(f0>m*1.5,f0/2,f0);f0=np.where(f0<m*.66,f0*2,f0)
    f0=np.convolve(np.pad(f0,12,'edge'),np.ones(25)/25,'valid');xs,ys=zip(*pitch);pos=a;P=[]
    while pos<b:
        u=(pos-a)/(b-a);r=np.clip(np.interp(u,xs,ys)/np.interp(pos/fs/.005,k,f0),slow,fast);P.append(pos);pos+=r*fs/FS
    P=np.array(P);o=np.interp(P,np.arange(len(y)),sosfilt(butter(6,min(.45*fs,FS*.45),'lp',fs=fs,output='sos'),y))
    v=np.sqrt(np.convolve(o*o,np.ones(FS//25)/(FS//25),'same'))+1e-4;o=o/np.maximum(v,v.max()*.25)**.7                 # full voice right to the end
    h=np.ones(len(o));c=int(cut*FS);h[-c:]=np.cos(np.linspace(0,np.pi/2,c))**1.5;c=int(.012*FS);h[:c]=np.linspace(0,1,c);h[:int(.13*FS)]*=np.linspace(1.35,1,int(.13*FS));o*=h;return o/abs(o).max()
def grit(o,amt=.5):return (np.tanh(4*o)*amt+o*(1-amt))
UP=lambda f:[(0,f*.8),(.15,f),(.7,f*1.05),(1,f*1.1)]
# Battle Roar: the hoarse war cry leads, two bigger men lift it
W=grit(eq(load('warcry',-1,0,1.02,.09)),.35);L=len(W)/FS
finish(mix((W,0,1),(grit(eq(order(V+'57',UP(225),0,.72))),.02,.7),(grit(eq(order(V+'42',UP(170),0,.7))),.04,.45),(thump(),0,.6)),'roar',.2)
# Iron Shout: one bark, HAH
finish(mix((grit(eq(order(V+'37',[(0,215),(.4,250),(1,240)],.08,.42,.05))),0,1),(grit(eq(order(V+'47',[(0,165),(.4,190),(1,185)],.1,.4,.05))),.008,.6),(thump(.22,66),0,.85)),'iron',.2,.12)
# Howl: long, climbing all the way, a deep voice under it
finish(mix((eq(order(V+'34',[(0,215),(.2,265),(.75,300),(1,318)],.12,.93,.12)),0,1),(grit(eq(order(V+'49',[(0,160),(.2,198),(.75,225),(1,238)],.25,.95,.12))),.05,.7)),'howl',.19,.26)
# Bloodcall: HAH... HAAAA, the second higher than the first
finish(mix((grit(eq(order(V+'36',[(0,210),(.5,240),(1,235)],.12,.46,.05))),0,.9),(grit(eq(order(V+'42',UP(262),.05,.8))),.4,1),(grit(eq(order(V+'57',UP(196),0,.72))),.42,.7),(thump(),0,.5),(thump(),.4,.7)),'blood',.2)
# War Horn: a real horn, then the men answer it with one short shout
finish(mix((eq(load('warhorn',-7,.35,1.5,.3,.03),70,6000,.8),0,1),*[(grit(eq(order(V+n,UP(f),0,.6,.06)),.4),.95+d,g) for n,f,d,g in(('57',215,0,.62),('42',180,.02,.5),('36',240,.03,.42),('34',160,.015,.45))],(thump(),.95,.6)),'horn',.19,.24)
