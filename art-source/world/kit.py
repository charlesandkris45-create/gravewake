import numpy as np, cv2, random, math
from PIL import Image, ImageDraw
def H(s): return [tuple(int(c[i:i+2],16) for i in (1,3,5)) for c in s.split()]
STONE=H('#0e1115 #1b2026 #2a3139 #3d4650 #56616b #75828a #98a4a8')
CRYPT=H('#0c0a0a #181513 #25201d #352e29 #493f37 #62564a #807060')
SAND=H('#14110d #262019 #3a3227 #524838 #6c604b #877a60 #a39577')
BONE=H('#0a0705 #2e2217 #5a4630 #8a7350 #b39d72 #d6c597 #efe5c4')
WOOD=H('#0b0705 #1d120b #321f12 #4a2f1b #654426 #855f38')
IRON=H('#07080a #15181c #262b31 #3c434c #5d6771 #8a949c')
GRASS=H('#10140e #181e13 #212919 #2c3520 #3a4227 #4c5030 #63603c')
DIRT=H('#0c0907 #17110c #241a13 #33261b #453526 #5a4733')
MOSS=H('#141a0e #26301a #3a4824 #526030')
ROOT=H('#080504 #1a110c #2c1e15 #443022 #5e4531')
CLOTH=H('#15120f #2f2922 #4f463a #726753 #968a70 #b5a98c')
RED=H('#1a0507 #3c0c10 #641419 #8c2024')
FIRE=H('#7a2208 #d4540f #f59a24 #ffd766 #fff6c8')
def noise(w,h,s,seed):
    r=np.random.default_rng(seed).random((h,w)).astype(np.float32)
    fy=np.fft.fftfreq(h)[:,None];fx=np.fft.fftfreq(w)[None]
    g=np.real(np.fft.ifft2(np.fft.fft2(r)*np.exp(-2*(np.pi*s)**2*(fx*fx+fy*fy))))
    g-=g.mean();return g/(g.std()+1e-6)
class S:
    def __init__(s,w,h): s.w,s.h=w,h;s.a=np.zeros((h,w,4),np.uint8)
    def mask(s,f):
        i=Image.new('L',(s.w,s.h));f(ImageDraw.Draw(i));return np.array(i)>0
    def poly(s,p): return s.mask(lambda d:d.polygon([tuple(q) for q in p],fill=255))
    def rect(s,x,y,w,h): 
        m=np.zeros((s.h,s.w),bool);m[max(0,y):max(0,y+h),max(0,x):max(0,x+w)]=1;return m
    def ell(s,cx,cy,rx,ry):
        Y,X=np.mgrid[:s.h,:s.w];return ((X-cx)/rx)**2+((Y-cy)/ry)**2<=1
    def line(s,pts,w=1): return s.mask(lambda d:d.line([tuple(p) for p in pts],fill=255,width=w))
    def put(s,m,v,ramp):
        """v: level in ramp units (float array or number)"""
        v=np.clip(np.round(np.broadcast_to(v,(s.h,s.w))),0,len(ramp)-1).astype(int)
        c=np.array(ramp,np.uint8)[v];s.a[m,:3]=c[m];s.a[m,3]=255
    def flat(s,m,c,al=255): s.a[m,:3]=c;s.a[m,3]=al
    def dark(s,m,k): s.a[m,:3]=(s.a[m,:3]*k).astype(np.uint8)
    def blit(s,o,x,y,k=1,flip=False):
        a=o.a[:,::-1] if flip else o.a
        x0,y0=max(0,x),max(0,y);x1,y1=min(s.w,x+o.w),min(s.h,y+o.h)
        if x1<=x0 or y1<=y0:return
        q=a[y0-y:y1-y,x0-x:x1-x];al=q[...,3:]/255.;t=s.a[y0:y1,x0:x1]
        t[...,:3]=(t[...,:3]*(1-al)+q[...,:3]*k*al).astype(np.uint8);t[...,3]=np.maximum(t[...,3],q[...,3])
    def outline(s,c=(5,5,8)):
        m=s.a[...,3]>200;o=cv2.dilate(m.astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))>0
        s.flat(o&~m,c);return s
    def shadow(s,cx,cy,rx,ry,al=95):
        m=s.ell(cx,cy,rx,ry)&(s.a[...,3]==0);s.a[m]=(4,5,8,al);return s
    def img(s): return Image.fromarray(s.a)
def shift(m,dx,dy):
    o=np.zeros_like(m);h,w=m.shape
    o[max(0,dy):h+min(0,dy),max(0,dx):w+min(0,dx)]=m[max(0,-dy):h+min(0,-dy),max(0,-dx):w+min(0,-dx)];return o
def bevel(m,k=1): # light from upper left
    return (m&~shift(m,1,0)).astype(float)*k+(m&~shift(m,0,1))*k-((m&~shift(m,-1,0))|(m&~shift(m,0,-1)))*k*1.2
def solid(s,m,ramp,base,seed=0,rough=.45,bev=1.,grad=0):
    Y=np.mgrid[:s.h,:s.w][0]/s.h
    s.put(m,base+noise(s.w,s.h,1.6,seed)*rough+noise(s.w,s.h,.6,seed+9)*rough*.5+bevel(m,bev)-grad*Y,ramp)
def cyl(s,m,ramp,x0,w,lo,hi,seed=0,rough=.25):
    X=np.mgrid[:s.h,:s.w][1];u=(X-x0)/w
    v=lo+(hi-lo)*np.clip(1-np.abs(u-.32)/np.where(u<.32,.45,.75),0,1);s.put(m,v+noise(s.w,s.h,.9,seed)*rough,ramp)
def crack(s,x,y,n,seed,m=None,dy=1):
    r=random.Random(seed);p=[(x,y)]
    for _ in range(n): x+=r.choice([-2,-1,1,2]);y+=r.choice([1,2,3])*dy;p.append((x,y))
    k=s.line(p)&(s.a[...,3]==255)
    if m is not None:k&=m
    s.dark(k,.35);e=shift(k,1,0)&~k&(s.a[...,3]==255);s.a[e,:3]=np.minimum(255,s.a[e,:3]*1.25).astype(np.uint8)
def moss(s,m,seed,th=1.0,bias=None):
    n=noise(s.w,s.h,2.2,seed)+(0 if bias is None else bias);q=m&(n>th)
    s.put(q,1.3+noise(s.w,s.h,.8,seed+1)*.9,MOSS)
def bricks(s,x,y,w,h,ramp,base,seed,ch=10,bw=(14,22),wrap=True):
    r=random.Random(seed);n=noise(s.w,s.h,1.3,seed);j=y;row=0
    s.put(s.rect(x,y,w,h),.6+n*.2,ramp)
    while j<y+h:
        hh=min(ch,y+h-j);cuts=[];p=r.randint(0,bw[0])
        while p<w-(8 if wrap else 0) :cuts.append(p);p+=r.randint(*bw)
        if not wrap:cuts=[-4]+cuts
        for i,c in enumerate(cuts):
            e=(cuts[i+1] if i+1<len(cuts) else (cuts[0]+w if wrap else w+4));b=base+r.uniform(-.65,.6)
            for off in ((0,-w) if wrap else (0,)):
                X0,X1=max(c+off,0),min(e+off-1,w)
                if X1<=X0:continue
                m=s.rect(x+X0,j,X1-X0,hh-1);v=np.full((s.h,s.w),b)+n*.45
                v[j]+=.9
                if hh>2:v[j+hh-2]-=.8
                if c+off>=0:v[:,x+X0]+=.5
                s.put(m,v,ramp)
        j+=ch;row+=1
def flags(w,h,n,ramp,base,seed,gap=1.5):
    s=S(w,h);r=np.random.default_rng(seed);g=max(1,int(n**.5));P=[]
    for a in range(g):
        for b in range(g):P.append(((b+r.uniform(.12,.88)+(a%2)*.4)*w/g%w,(a+r.uniform(.2,.8))*h/g))
    P=np.array(P);Y,X=np.mgrid[:h,:w];D=[];VX=[];VY=[]
    for px,py in P:
        dx=(X-px+w/2)%w-w/2;dy=(Y-py+h/2)%h-h/2;D.append(np.maximum(abs(dx),abs(dy))*.6+np.hypot(dx,dy)*.5);VX.append(dx);VY.append(dy)
    D=np.array(D);o=np.argsort(D,0);d1=np.take_along_axis(D,o[:1],0)[0];d2=np.take_along_axis(D,o[1:2],0)[0];k=o[0]
    e=d2-d1;tone=r.uniform(-.55,.55,len(P))[k];dx=np.take_along_axis(np.array(VX),o[:1],0)[0];dy=np.take_along_axis(np.array(VY),o[:1],0)[0]
    v=base+tone+noise(w,h,1.1,seed)*.4;rim=(e<gap+1.8);v=v+np.where(rim,np.where(dx+dy<0,.9,-.7),0);v=np.where(e<gap,.5,v)
    s.put(np.ones((h,w),bool),v,ramp);s.k=k;s.e=e;return s
def art(rows,ramp,dim=0):
    s=S(len(rows[0]),len(rows))
    for y,l in enumerate(rows):
        for x,c in enumerate(l):
            if c!='.':s.a[y,x]=(*ramp[max(0,int(c)-(dim if c!='0' else 0))],255)
    return s
SK=["...55555...","..5666654..",".566666554.",".566666554.",".500565004.",".500464003.",".450404043.","..4560443..","...55443...","...50504...","...40403..."]
SKB=["....555555.....","..5566666554...",".556666666554..",".566666666554..","5666666666554..","5666666666553..","5500066500054..","4500055500043..","4500045400043..",".45004040044...",".445544045543..","..3455044433...","...45555443....","...40505043....","...40504043....","....33433......"]
SKB=[l[:14] for l in SKB]
skull=lambda d=0:art(SK,BONE,d)
bigskull=lambda d=0:art(SKB,BONE,d)
def bone(s,x0,y0,x1,y1,d=0,w=2):
    L=math.hypot(x1-x0,y1-y0);nx,ny=-(y1-y0)/L,(x1-x0)/L
    b=s.line([(x0,y0),(x1,y1)],w+1)
    for (x,y) in((x0,y0),(x1,y1)):
        for q in(-1,1):b|=s.ell(x+nx*1.7*q,y+ny*1.7*q,1.9,1.9)
    o=cv2.dilate(b.astype(np.uint8),np.ones((3,3),np.uint8))>0
    s.flat(o,BONE[0]);s.put(b,4.6-d+bevel(b,.9),BONE)
def flame(s,x,y,k=1):
    h=int(9*k);w=3.1*k
    for i,(f,c) in enumerate(((1,1),(.75,2),(.5,3),(.28,4))):
        m=s.poly([(x-w*f,y-2*k*f),(x-w*f*.7,y),(x+w*f*.7,y),(x+w*f,y-2.5*k*f),(x+w*f*.35,y-h*f*.6),(x+.3,y-h*f)]);s.flat(m,FIRE[c])
