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
# One man, one take, for each shout: only played a little slower, cut before it falls away, and given a room. Every attempt
# to layer or bend the voices sounded wrong.
def one(n,semi,start,dur,fade):return eq(load(n,semi,start,dur,fade),75,10000,.3)
finish(one('warcry',-3,0,1.3,.3),'roar',.2,.1)
finish(mix((one(V+'37',-4,0,.55,.15),0,1),(thump(.2,66),0,.35)),'iron',.2,.09)
finish(one(V+'34',-3,.25,1.1,.2),'howl',.19,.14)
finish(one(V+'42',-2,0,.95,.15),'blood',.2,.1)
finish(eq(load('warhorn',-7,.35,1.9,.5,.03),70,6000,.8),'horn',.19,.24)
