import sys;sys.path.insert(0,'.')
from gen import *
from scipy.signal import butter,sosfilt,lfilter,fftconvolve
from scipy.ndimage import gaussian_filter1d
rng=np.random.default_rng(5)
def env(P,n): xs,ys=zip(*P);return np.interp(np.linspace(0,1,n),xs,ys)
def yell(ph,spk,dur,pit,warp=1.0,grit=.35,air=.04,ls=1.6):
    # say it, take the voice apart, and put it back together at a shouting pitch and effort
    best=None
    for _ in range(4):
        y=say(ph,spk,ls,.6,.5);f0,t=pw.harvest(y,FS,f0_floor=60,f0_ceil=420);v=np.flatnonzero(f0>0)
        if len(v)>20 and (best is None or len(v)>best[0]):best=(len(v),y,f0,t)
    _,y,f0,t=best;sp=pw.cheaptrick(y,f0,t,FS);ap=pw.d4c(y,f0,t,FS)
    e=np.sqrt(sp.mean(1));a=np.flatnonzero(e>e.max()*.06);i0,i1=max(0,a[0]-4),a[-1]+1
    n=int(dur/.005);src=np.linspace(0,1,n);k=(i1-i0-1)
    q=i0+k*np.interp(src,[0,.12,.8,1],[0,.22,.74,1])                      # hold the open vowel
    lo=np.floor(q).astype(int);fr=(q-lo)[:,None];hi=np.minimum(lo+1,len(sp)-1);SP=np.exp((1-fr)*np.log(sp[lo]+1e-12)+fr*np.log(sp[hi]+1e-12));AP=(1-fr)*ap[lo]+fr*ap[hi]
    F=np.linspace(0,FS/2,SP.shape[1])
    SP=np.stack([np.interp(F/warp,F,s) for s in SP])                       # a bigger chest is warp below 1
    tilt=np.interp(F,[0,250,700,1200,2600,4200,7000,11025],[-7,-4,2,7,10,6,-4,-14]);SP*=10**(tilt/10)   # effort: the upper voice opens up
    SP/=SP.mean(1,keepdims=True)
    f=env(pit,n);jit=gaussian_filter1d(rng.standard_normal(n),1.2)*.022+gaussian_filter1d(rng.standard_normal(n),6)*.045;f=f*(1+jit)
    AP=np.clip(AP*.8+air*np.interp(F,[0,1500,5000],[0,.5,1]),0,1)
    o=pw.synthesize(f.copy(order='C'),SP.copy(order='C'),AP.copy(order='C'),FS);n2=len(o);tt=np.arange(n2)/FS
    phs=2*np.pi*np.cumsum(np.interp(tt,np.arange(n)*.005,f))/FS;rough=gaussian_filter1d(rng.standard_normal(n2),FS//90);rough/=abs(rough).max()
    o*=1-grit*.5*(1+np.sin(phs/2+rough*2.5))*(.6+.4*rough)                 # the growl: every second beat of the cords drops
    return o/abs(o).max()
def shape(o,P):return o*env(P,len(o))
def mix(*L):
    n=max(len(o)+int(d*FS) for o,d,g in L);r=np.zeros(n)
    for o,d,g in L:i=int(d*FS);r[i:i+len(o)]+=o*g
    return r
def finish(o,name,out=.34):
    o=np.tanh(1.9*o/abs(o).max());o=sosfilt(butter(2,95,'hp',fs=FS,output='sos'),o);o=sosfilt(butter(2,7200,'lp',fs=FS,output='sos'),o)
    m=int(FS*.55);ir=rng.standard_normal(m)*np.exp(-np.arange(m)/FS/.13);ir=sosfilt(butter(1,2600,'lp',fs=FS,output='sos'),ir);ir[:int(.022*FS)]=0;ir/=np.sqrt((ir**2).sum())
    w=fftconvolve(o,ir);d=np.concatenate([o,np.zeros(len(w)-len(o))])
    for dl,g in((.09,.16),(.17,.09)):i=int(dl*FS);d[i:]+=np.concatenate([o,np.zeros(len(w)-len(o))])[:len(d)-i]*g
    r=d+w*.2;k=int(FS*.12);r[-k:]*=np.linspace(1,0,k);r/=abs(r).max();r*=.89;sf.write(name+'.wav',r.astype(np.float32),FS);print(name,round(len(r)/FS,2),'rms',round(float(np.sqrt((r**2).mean())),3))
A,B,C,D=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
E1=[(0,0),(.03,1),(.6,.95),(1,0)]
# Battle Roar: RAAAAH, low and rasping
r=[yell('ɹˈɑːː!' if 0 else 'hɹˈɑːɑː!',s,1.15*k,[(0,170*p),(.18,265*p),(.6,240*p),(1,140*p)],w,g) for s,p,w,g,k in((A,1,.94,.5,1),(B,.93,.88,.6,.97))]
finish(mix((shape(r[0],E1),0,1),(shape(r[1],E1),.015,.6)),'roar')
# Iron Shout: HUH! short and hard
r=[yell('hˈʌː!',s,.5*k,[(0,150*p),(.2,235*p),(.55,205*p),(1,120*p)],w,.32) for s,p,w,k in((C,1,.95,1),(A,.9,.88,1.06))]
finish(mix((shape(r[0],[(0,0),(.04,1),(.5,.9),(1,0)]),0,1),(shape(r[1],[(0,0),(.04,1),(.5,.9),(1,0)]),.012,.65)),'iron')
# Howl: a long high cry that rises, breaks and falls
r=[yell('ˈaʊːuː!',s,1.6*k,[(0,190*p),(.25,330*p),(.62,350*p),(1,205*p)],w,.18,.06) for s,p,w,k in((D,1,.98,1),(C,.75,.9,.96))]
finish(mix((shape(r[0],[(0,0),(.08,.9),(.6,1),(1,0)]),0,1),(shape(r[1],[(0,0),(.1,.8),(.6,1),(1,0)]),.03,.5)),'howl')
# Bloodcall: two savage shouts, the second longer
a=yell('hˈɑː!',B,.34,[(0,180),(.3,250),(1,170)],.9,.55);b=yell('jˈɑːɑː!',A,.95,[(0,185),(.2,300),(.6,275),(1,150)],.93,.5);c=yell('jˈɑːɑː!',C,.92,[(0,140),(.2,225),(.6,205),(1,115)],.88,.5)
finish(mix((shape(a,E1),0,.8),(shape(b,E1),.36,1),(shape(c,E1),.375,.55)),'blood')
# War Horn: the horn, and men answering it
n=int(FS*1.75);t=np.arange(n)/FS;f=np.interp(t,[0,.1,1.4,1.75],[108,146.8,146.8,138]);ph=2*np.pi*np.cumsum(f*(1+.004*np.sin(2*np.pi*5.2*t)))/FS;br=np.interp(t,[0,.12,.5,1.3,1.75],[0,.75,1,.95,0]);h=sum(np.sin(ph*k+.3*k)*(br**(1+.28*k))/k**.75 for k in range(1,15));h/=abs(h).max()
r=[yell('hˈɑːɑː!',s,1.0*k,[(0,150*p),(.2,235*p),(.7,215*p),(1,130*p)],w,.35) for s,p,w,k in((A,1,.93,1),(B,.86,.9,1.05),(C,1.13,.97,.95),(D,1.05,1.02,1.02))]
finish(mix((h,0,.8),*[(shape(q,E1),.42+.028*i,.34) for i,q in enumerate(r)]),'horn')
