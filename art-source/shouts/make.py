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
def finish(y,name,rms,wet=.16,drive=1.7):
    y=y/abs(y).max();y=np.tanh(drive*y)/np.tanh(drive)
    m=int(FS*.7);ir=rng.standard_normal(m)*np.exp(-np.arange(m)/FS/.16);ir=sosfilt(butter(1,2400,'lp',fs=FS,output='sos'),ir);ir[:int(.018*FS)]=0;ir/=np.sqrt((ir**2).sum());w=fftconvolve(y,ir);r=np.concatenate([y,np.zeros(len(w)-len(y))])+w*wet
    e=np.flatnonzero(abs(r)>.012*abs(r).max())[-1];r=r[:e];k=int(.1*FS);r[-k:]*=np.linspace(1,0,k)
    L=np.sqrt(np.mean(r**2));r*=rms/L;p=abs(r).max()
    if p>.95:r=np.tanh(r/p*1.35)/np.tanh(1.35)*.93
    sf.write('/tmp/'+name+'.wav',r,FS);subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/'+name+'.wav','-ac','1','-b:a','56k',name+'.mp3'],check=True);print(name,round(len(r)/FS,2),'s rms',round(float(np.sqrt(np.mean(r**2))),3),os.path.getsize(name+'.mp3'))
# Charles picked this one out of eight ("yell 1"): the war cry just as it was recorded. All four shouts are that same man;
# only the length and a hair of pitch differ, so they do not sound like a machine repeating itself.
# Later he asked for the same tone, a little calmer and more of a man: a touch higher, hardly driven, no growl laid under it,
# the hiss off the top, quieter, and falling away sooner.
def man(y,hold):
    y=sosfilt(butter(2,[150,6200],'bp',fs=FS,output='sos'),y);y=y+.45*sosfilt(butter(1,[600,1700],'bp',fs=FS,output='sos'),y);n=len(y);k=int(hold*n);e=np.ones(n);e[k:]=np.linspace(1,.28,n-k)**1.2;return y*e
def cry(name,semi,dur,fade,rms=.145,hold=.45):finish(man(load('warcry',semi,0,dur,fade,.02),hold),name,rms,.05,.75)
cry('roar',1.4,1.25,.45)
cry('howl',.7,1.3,.5)
cry('blood',2.0,1.05,.4)
cry('iron',1.0,.75,.3)
finish(eq(load('warhorn',-7,.35,1.9,.5,.03),70,6000,.8),'horn',.19,.24)
