# paints the six great boss lairs as finished pictures: carved, wet, burnt or frozen ground lit from the upper left,
# with the sculpted pieces of k.c standing round the edge. K9=path to the built k. python3 lairs.py [name ...]
import os,sys,math
import numpy as np,cv2
from math import sin,cos,pi
from scipy.ndimage import gaussian_filter as gf
here=os.path.dirname(os.path.abspath(__file__));src=open(here+'/r.py').read();src=src[:src.index('from math')].replace('/home/claude/fig/k',os.environ.get('K9','./k'));exec(src)
N=1400;C=N/2;R=640.
yy,xx=np.mgrid[0:N,0:N].astype(np.float32);dx,dy=xx-C,yy-C;ang=np.arctan2(dy,dx);rad=np.hypot(dx,dy);U,V=dx/R,dy/R
rng=np.random.default_rng(5)
def noise(scale,oct=5,seed=0,sy=1.):
    r=np.random.default_rng(seed);o=np.zeros((N,N),np.float32);a=1;t=0
    for i in range(oct):
        s=max(2,scale/2**i);h,w=int(N/s*sy)+4,int(N/s)+4;g=r.standard_normal((h,w)).astype(np.float32)
        o+=a*cv2.resize(g,(int(w*s)+1,int(h*s/sy)+1),interpolation=cv2.INTER_CUBIC)[:N,:N];t+=a*a;a*=.55
    return o/math.sqrt(t)
def cl(v,a=0.,b=1.):return np.clip(v,a,b)
def ss(a,b,v):t=cl((v-a)/(b-a));return t*t*(3-2*t)
def mod1(a,n):q=2*pi/n;return np.mod(a,q)/q
def outline(P):
    P=np.array(P,float);o=[]
    for i in range(720):
        c,s=cos(i*pi/360),sin(i*pi/360);b=.4
        for (X,Y),(A,B) in zip(P,np.roll(P,-1,0)):
            ex,ey=A-X,B-Y;d=ex*s-ey*c
            if abs(d)<1e-9:continue
            t=(ex*Y-ey*X)/d;k=(c*Y-s*X)/d
            if t>0 and 0<=k<=1:b=max(b,t)
        o.append(b)
    return np.array(o)
T=np.arange(720)*pi/360
SK=[[0,-1],[.45,-.95],[.8,-.72],[.97,-.35],[.95,.02],[.8,.22],[.84,.4],[.56,.5],[.52,.92],[.2,.98],[-.2,.98],[-.52,.92],[-.56,.5],[-.84,.4],[-.8,.22],[-.95,.02],[-.97,-.35],[-.8,-.72],[-.45,-.95]]
CO=[[-.44,-.98],[.44,-.98],[.86,-.46],[.8,-.3],[.52,1],[-.52,1],[-.8,-.3],[-.86,-.46]]
def eye():
    o=[]
    for a in T:
        c,s=abs(cos(a)),abs(sin(a));lo,hi=0,1.05
        for _ in range(18):
            m=(lo+hi)/2
            if m*s<=.7*(1-min(1,m*c)**1.8):lo=m
            else:hi=m
        o.append(max(.4,lo))
    return np.array(o)
SH=dict(varkhul=outline(SK),silith=.74+.26*np.abs(mod1(T+.3927+1.5708+.3927,8)*2-1)**1.7,ignar=.84+.09*np.sin(T*3+.8)+.05*np.sin(T*7+2)+.035*np.sin(T*13),
 morveth=.66+.34*(1-np.abs(mod1(T+1.5708+.5236,6)*2-1))**1.15,maw=eye(),sexton=outline(CO),hroth=.86+.06*np.sin(T*2+.5)+.045*np.sin(T*5+1)+.02*np.sin(T*9),bile=.8+.1*np.sin(T*5+.6)+.08*np.sin(T*3+2)+.02*np.sin(T*11))
def rch(k,a):q=np.mod(a,2*pi)/(2*pi)*720;return np.interp(q,np.arange(721),np.append(SH[k],SH[k][0]))*R
def img(n):return cv2.cvtColor(cv2.imread(f'{here}/tiles/{n}.png',-1),cv2.COLOR_BGRA2RGBA)
F=[img('f%d'%i) for i in(1,2,3)]
def flags(seed):
    """the game's own floor stones, laid as before"""
    r=np.random.default_rng(seed);o=np.zeros((N+80,N+80,3),np.float32)
    for i in range(0,N,72):
        for j in range(0,N,56):
            t=F[r.integers(3)][3:-3,3:-3,:3]
            if r.random()<.5:t=t[:,::-1]
            o[j:j+56,i:i+72]=cv2.resize(t,(72,56),interpolation=cv2.INTER_NEAREST)
    o=o[:N,:N]/255;g=o.mean(2);return o,g/g.mean()
def light(h,k=1.):
    """how bright each point is, from a height map"""
    gy,gx=np.gradient(h);gx*=k;gy*=k;n=1/np.sqrt(1+gx*gx+gy*gy);return cl((gx*.5+gy*.62+.62)*n/.62,.12,2.4),n
def cracks(count,seed,r0=0,sq=1.):
    """distance to the nearest crack between plates, and which plate"""
    from scipy.spatial import cKDTree
    r=np.random.default_rng(seed);P=r.random((count,2))*N*1.1-N*.05;wx=xx+noise(60,4,seed+1)*9;wy=yy+noise(60,4,seed+2)*9
    q=N//2;t=cKDTree(P);d,i=t.query(np.stack([wx[::2,::2].ravel(),wy[::2,::2].ravel()],1),k=2);e=(d[:,1]-d[:,0]).reshape(q,q).astype(np.float32);return cv2.resize(e,(N,N),interpolation=cv2.INTER_CUBIC),cv2.resize(i[:,0].reshape(q,q).astype(np.float32),(N,N),interpolation=cv2.INTER_NEAREST).astype(int)
def strands(L,wob=0):
    """lines of uneven thickness: [(pts,width,strength)] -> height"""
    o=np.zeros((N,N),np.float32)
    for P,w,s in L:
        m=np.zeros((N,N),np.float32);P=np.array(P,float);n=len(P)
        for i in range(n-1):cv2.line(m,tuple(int(v*8) for v in P[i]),tuple(int(v*8) for v in P[i+1]),1.,max(1,int(round(w*(1+.35*sin(i*2.3+n))))),cv2.LINE_AA,3)
        o=np.maximum(o,m*s)
    return o
def rgb(h):return np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32)/255
def mix(a,b,t):return a*(1-t[...,None])+b*t[...,None]
def lairbits(k,specs):
    """sculpted pieces, kind -> list of pictures"""
    J=[];key=[]
    for kind,n,sz in specs:
        for v in range(n):
            for m in(0,):J.append((pose(fl=v*.9+.3),0,28,kind,int(sz*2.1),int(sz*2.5),sz,3));key.append(kind)
    o={}
    for kk,f in zip(key,many(J)):o.setdefault(kk,[]).append(f);o[kk].append(f[:,::-1].copy())
    return o
def put_(O,s,X,Y,z=1.,dark=1.):
    """stand a picture on the ground with its foot at X,Y, with a shadow"""
    if z!=1:s=cv2.resize(s,None,fx=z,fy=z,interpolation=cv2.INTER_AREA)
    h,w=s.shape[:2];ys,xs=np.where(s[...,3]>0)
    if not len(ys):return
    foot=int(h*.9);X0,Y0=int(X-w/2),int(Y-foot)
    sw=(xs.max()-xs.min())/2;sx=(xs.max()+xs.min())/2;d=((xx-(X0+sx)-sw*.25)/(sw*1.15+4))**2+((yy-Y+2)/(sw*.42+4))**2;y0,y1=max(0,int(Y-sw)),min(N,int(Y+sw));O[y0:y1]*=(1-.62*np.exp(-d[y0:y1]*1.3))[...,None]
    a0,b0,a1,b1=max(0,X0),max(0,Y0),min(N,X0+w),min(N,Y0+h)
    if a1<=a0 or b1<=b0:return
    c=s[b0-Y0:b1-Y0,a0-X0:a1-X0];m=c[...,3]>0;O[b0:b1,a0:a1][m]=c[m][:,:3]/255.*dark
HALL=True;ALPHA=None
def door(a,lim=.975):return HALL and -sin(a)>lim
def ring(k,n,fn,off=(18,44),seed=1):
    r=np.random.default_rng(seed);L=[]
    for i in range(n):
        a=2*pi*(i+r.uniform(-.3,.3))/n
        if door(a,.978):continue
        d=float(rch(k,np.array(a)))+r.uniform(*off);L.append((C+cos(a)*d,C+sin(a)*d,a,r))
    for q in sorted(L,key=lambda q:q[1]):fn(*q)
def base(k,void,wall,wallk=1.):
    r=rch(k,ang);e=rad-r;hall=(np.abs(dx)<58)&(dy<0)&(e>-6)&HALL;ins=(e<0)|hall
    return r,e,hall,ins
def finish_(k,O,e,hall,void,rockc,seed,lip=12):
    """rough broken rock from the edge outwards, falling into the dark; the floor sinks into shade beside it"""
    n1,n2=noise(70,6,seed),noise(22,5,seed+1);ce,_=cracks(420,seed+3);h=n1*16+n2*6+cl(ce,0,18)*1.1;hh=h+ss(0,30,e)*26;L,nn=light(hh,.55)
    rk=rgb(rockc)*(.62+.2*n2[...,None]*.6)*L[...,None]*(.5+.5*ss(0,10,ce))[...,None];fall=np.exp(-cl(e-26+n1*9,0,999)/26.);rk=rgb(void)+(rk-rgb(void))*fall[...,None]
    edge=e+n2*5;w=ss(-3,5,edge);w[hall]=0;O=mix(O,rk,w)
    ao=1-.62*np.exp(-cl(-e,0,999)/34.)*(e<0);ao[hall]=.55+.45*ss(0,40,58-np.abs(dx))[hall]
    ao2=np.where(e<0,ao,1);O=O*(np.where(hall,ao,ao2))[...,None]
    side=HALL&(np.abs(dx)>=58)&(np.abs(dx)<84)&(dy<0)&(e>0);O=np.where(side[...,None],O*.8,O);return O
def grit(O,seed,a=.05):return O*(1+a*np.random.default_rng(seed).standard_normal((N//2,N//2)).astype(np.float32).repeat(2,0).repeat(2,1))[...,None]
def blood(O,k,n,seed,col='#3a0a08'):
    r=np.random.default_rng(seed);n2=noise(16,4,seed);n3=noise(50,4,seed+1);m=np.zeros((N,N),np.float32)
    for _ in range(n):
        a=r.random()*2*pi;d=float(rch(k,np.array(a)))*math.sqrt(r.random())*.85;s=r.uniform(26,64);q=np.hypot((xx-C-cos(a)*d),(yy-C-sin(a)*d)*1.3)/s+n2*.16+n3*.22;m=np.maximum(m,1-ss(.72,1.,q))
    return mix(O,O*.5+rgb(col)*.42,m*.8)
def bones(O,k,n,seed,lo=.3,hi=.9,dark=.62):
    r=np.random.default_rng(seed)
    for _ in range(n):
        a=r.random()*2*pi;d=float(rch(k,np.array(a)))*r.uniform(lo,hi);t=img('skull' if r.random()<.45 else 'ribs').astype(np.float32);w=int(r.uniform(24,38));t=cv2.resize(t,(w,int(w*t.shape[0]/t.shape[1])),interpolation=cv2.INTER_NEAREST)
        M=cv2.getRotationMatrix2D((w/2,t.shape[0]/2),r.uniform(-70,70),1);t=cv2.warpAffine(t,M,(w,t.shape[0]),flags=cv2.INTER_NEAREST).clip(0,255).astype(np.uint8);b=np.zeros((int(t.shape[0]/.9)+2,w,4),np.uint8);b[:t.shape[0]]=t;b[...,3]=(b[...,3]>128)*255;put_(O,b,C+cos(a)*d,C+sin(a)*d,1,dark)

def varkhul():
    k='varkhul';r,e,hall,ins=base(k,0,0);A,g=flags(3);n1,n2,n3=noise(120,6,1),noise(28,5,2),noise(9,3,3)
    # height of the giant skull lying in the floor
    h=np.zeros((N,N),np.float32);W=n1*.02;ax=np.abs(U)
    def ell(cx,cy,a,b,rot=0):X=ax-cx;Y=V-cy;c,s=cos(rot),sin(rot);return np.sqrt(((X*c+Y*s)/a)**2+((-X*s+Y*c)/b)**2)+W
    sock=ell(.41,-.13,.29,.25,-.3);h+=ss(.93,1.25,sock)*70-(1-ss(.2,1.,sock))*46
    h+=np.exp(-((ell(.42,-.46,.34,.085,.12))**2)*1.2)*34 # brow
    h+=np.exp(-(ell(.62,.2,.2,.1,-.35)**2)*1.2)*30 # cheek
    nose=np.maximum(ax/(.022+.33*cl(V-.08)),np.abs(V-.22)/.15)+W*2;nose=np.where(ax<.014+.03*(V-.1),nose+.35,nose);h+=ss(.85,1.2,nose)*46
    # teeth: two rows with a dark bite between them
    tooth=np.zeros((N,N),np.float32);gap=np.ones((N,N),np.float32)
    for row,(y0,y1) in enumerate(((.445,.62),(.64,.8))):
        w=.082 if row==0 else .077;i=np.floor(U/w);f=(U/w-i)*2-1;jit=np.sin(i*7.3+row*3)*.012;yc=(y0+y1)/2+jit-.05*(U/.44)**2*(1 if row==0 else 1.);fw=np.abs(f)*(1.12-.2*cl((V-yc)/(y1-y0)*(1 if row==0 else -1),-.5,.5));hy=np.abs(V-yc)/((y1-y0)/2*(1+.12*np.sin(i*5.1+row)));t=(fw**3.2+hy**3.2)**(1/3.2)+n2*.05;ok=(np.abs(i+.5)<5.1)&~((i==2)&(row==0))&~((i==-4)&(row==1));d=np.where(ok,1-ss(.7,1.,t),0);tooth=np.maximum(tooth,d)
    mouth=ss(1.12,.86,np.maximum(ax/.45,np.abs(V-.63+.05*(U/.44)**2)/.2)+W);h-=mouth*34;h+=tooth*44
    ce,ci=cracks(150,11);hc=np.exp(-ce/2.2)*(ss(.1,1.1,noise(170,3,17)));h-=hc*18
    hh=gf(h,2.2)+n1*7+n2*2.4+n3*.7;L,nn=light(hh,.36)
    bone=mix(rgb('#6d604b')*np.ones((N,N,3),np.float32),rgb('#8f8063')*np.ones((N,N,3),np.float32),cl(.5+n1*.35));bone*=(.93+.1*n2+.05*n3)[...,None];bone=mix(bone,rgb('#33271c')*np.ones(3,np.float32),cl(ss(.2,1.5,n1+n2*.5)*.55+hc*.8))
    stone=A*rgb('#8d8069')*1.2;bw=ss(.98,.88,rad/r+n2*.02)*.72;O=mix(stone,bone*(.62+.38*g[...,None]),bw)*L[...,None]
    O*=(.7+.3*ss(-30,10,gf(h,8)))[...,None];pit=1-ss(.62,1.02,sock);O*=(1-.93*pit)[...,None];np_=1-ss(.6,1.,nose);O*=(1-.88*np_)[...,None];O*=(1-.72*mouth*(1-tooth))[...,None]
    O=mix(O,O*np.array([1.12,1.04,.9],np.float32)*(.72+.3*ss(-.1,1.2,n1+n2))[...,None],tooth);root=tooth*ss(.02,-.06,np.minimum(np.abs(V-.63+.05*(U/.44)**2),9)-.12)
    ember=np.exp(-((ell(.42,-.09,.13,.09))**2)*1.6)*ss(-.3,.9,n2+n3*.6);O+=ember[...,None]*rgb('#b83208')*.95
    O=blood(O*.95,k,9,4);O=blood(O,k,3,9,'#4a0d08');O=finish_(k,O,e,hall,'#070504','#5c5140',21);B=lairbits(k,[(82,4,58),(83,2,120),(80,2,72)])
    ring(k,40,lambda X,Y,a,q:put_(O,B[80][q.integers(4)],X,Y+20,q.uniform(.7,1.),.62),(58,84),3)
    def f(X,Y,a,q):
        i=int(q.integers(1000))
        if i%3==0:s=B[83][2 if cos(a)<0 else 3] if 0 else B[83][0 if cos(a)<0 else 1];put_(O,s,X-cos(a)*4,Y+16,q.uniform(.75,1.1),.86)
        else:put_(O,B[82][i%8],X,Y+18,q.uniform(.8,1.15),.8)
    ring(k,46,f,(14,40),7);bones(O,k,14,6,.62,.93);return O
def silith():
    k='silith';r,e,hall,ins=base(k,0,0);A,g=flags(7);n1,n2,n3=noise(120,6,31),noise(30,5,32),noise(9,3,33);rr=np.random.default_rng(8)
    AA=[i*pi/4-pi/2 for i in range(8)];L=[]
    def at(a,f):d=float(rch(k,np.array(a)))*f;return np.array([C+cos(a)*d,C+sin(a)*d])
    def sag(P,Q,s,n=16,w=3,st=1.,j=1.6):
        P,Q=np.array(P),np.array(Q);t=np.linspace(0,1,n)[:,None];M=P+(Q-P)*t;mid=(P+Q)/2;to=np.array([C,C])-mid;to=to/(np.hypot(*to)+1e-6)*s;L.append((M+to*(4*t*(1-t))+rr.normal(0,j,(n,2)),w,st))
    for i in range(8):
        for q in range(3):sag(at(AA[i]+rr.normal(0,.012),1.04),(C+rr.normal(0,9),C+rr.normal(0,9)),rr.normal(0,7),24,rr.uniform(2,5),1,1.2)
        sag(at(AA[i]+pi/8+rr.normal(0,.05),1.03),(C+rr.normal(0,8),C+rr.normal(0,8)),rr.normal(0,8),24,2,.75)
    for q in range(1,15):
        for i in range(8):
            if rr.random()<.16:continue
            f=.055+q/15*.93+rr.normal(0,.008);a0,a1=AA[i],AA[i]+pi/4;P,Q=at(a0,f*.99),at(a1,f*.99+rr.normal(0,.006));m=at(a0+pi/8,f);ln=np.hypot(*(P-Q));sag(P,Q,ln*.17+rr.normal(0,3),14,rr.choice([1,2,2,3]),rr.uniform(.5,.95),1.0)
    for _ in range(60):
        a=rr.random()*2*pi;f=rr.uniform(.55,1.02);sag(at(a,f),at(a+rr.normal(0,.22),f+rr.normal(0,.1)),rr.normal(8,10),10,1,.5)
    st=strands(L);w=gf(st,.7);near=ss(.0,.5,gf(st,14));h=gf(w,1.1)*11;Ls,nn=light(h+n1*7+n2*2.5,.42)
    O=A*rgb('#6a6078')*1.0*(.8+.2*n1+.1*n2)[...,None]*Ls[...,None];sh=np.roll(np.roll(gf(w,2),7,0),5,1);O*=(1-.6*cl(sh*1.3))[...,None]
    dust=cl(ss(.3,1.4,noise(80,5,35)+ss(.55,1.,rad/r)*1.3)*.5+near*.14);O=mix(O,rgb('#77717a')*(.55+.16*n2+.1*n3)[...,None]*Ls[...,None],dust)
    core=np.exp(-(rad/52)**2);O=mix(O,rgb('#8d8790')*(.75+.14*n3+.12*n2)[...,None]*Ls[...,None],cl(core*1.1+w*.0))
    O=mix(O,rgb('#a9a3a8')*(.72+.16*n2+.08*n3)[...,None]*(Ls[...,None]*.6+.4),cl(w*.86));O=blood(O,k,6,33,'#260a10');bones(O,k,16,34,.35,.92,.55)
    O=finish_(k,O,e,hall,'#050408','#463f52',41);B=lairbits(k,[(85,4,60),(86,3,74),(80,2,72)])
    ring(k,38,lambda X,Y,a,q:put_(O,B[80][q.integers(4)],X,Y+20,q.uniform(.7,1.1),.5),(56,84),3);ring(k,40,lambda X,Y,a,q:put_(O,B[85][q.integers(8)],X,Y+16,q.uniform(.55,1.05),.74),(8,40),5)
    for i in range(7):p_=at(i*.9+.42,.8 if not door(i*.9+.42) else .7);put_(O,B[86][i%6],p_[0],p_[1]+30,rr.uniform(.85,1.05),.8)
    ov=strands([(np.array([at(a,1.12)+[0,-30],at(a+rr.normal(0,.1),.93)+rr.normal(0,9,2),at(a+rr.normal(0,.1),.84)]),rr.choice([1,1,2]),.55) for a in np.linspace(0,2*pi,90) if not door(a,.97)]);return mix(O,rgb('#8f8a94')*np.ones((N,N,3),np.float32),gf(ov,.6)*.8)
def ignar():
    k='ignar';r,e,hall,ins=base(k,0,0);n1,n2,n3=noise(130,6,51),noise(30,5,52),noise(8,3,53);A,g=flags(9)
    ce,ci=cracks(210,54);pr=np.random.default_rng(6).random(400);tilt=pr[ci%400];h=cl(ce,0,16)*1.5+tilt*14;L,nn=light(gf(h,1.2)+n1*8+n2*4+n3*1.,.4)
    col=mix(rgb('#352b28')*np.ones((N,N,3),np.float32),rgb('#4c3d36')*np.ones((N,N,3),np.float32),tilt);col*=(.88+.13*n2+.08*n3)[...,None]*(.72+.28*g[...,None]);O=col*L[...,None]*1.12
    heat=cl(1.25-rad/r*1.35+n1*.33);heat=np.maximum(heat,ss(.45,1.15,noise(210,3,57))*.75);wd=1.2+5.5*heat;lav=1-ss(wd*.45,wd,ce+n3*.5);lav*=ss(.08,.3,heat)
    dark=1-ss(1,5,ce);O*=(1-.75*dark*(1-lav))[...,None]
    # the pit in the middle: a sunken pool with a crust
    pit=np.hypot(dx/104,dy/86)+n2*.07+n1*.05;pool=1-ss(.8,.9,pit);rim_=np.exp(-((pit-1.02)/.1)**2);O=O*(1+.35*rim_*(dy<0)-.3*rim_*(dy>0))[...,None];O*=(1-.6*np.exp(-((pit-.93)/.05)**2))[...,None]
    pc,pi_=cracks(900,58);crust=ss(2.,6,pc+n3)*ss(.15,.75,pit+n2*.12);pl=mix(mix(rgb('#ffb640')*np.ones((N,N,3),np.float32),rgb('#e25a10')*np.ones((N,N,3),np.float32),cl(pit*1.2+n2*.2)),rgb('#38110a')*np.ones((N,N,3),np.float32),crust*.93);O=mix(O,pl,pool)
    lc=mix(rgb('#9a2606')*np.ones((N,N,3),np.float32),rgb('#ff9a30')*np.ones((N,N,3),np.float32),cl(heat*1.1)*ss(.2,.9,lav));O=mix(O,lc,lav*(1-pool)*ss(-8,-26,e))
    glow=gf(lav*heat*(1-pool),12)*1.1+gf(pool,34)*.6;O+=glow[...,None]*rgb('#8a2806')*(.5+.5*L[...,None])*.85
    ash=ss(.5,1.6,noise(90,5,59))*(1-lav)*(1-pool);O=mix(O,rgb('#5b5350')*(.7+.14*n3)[...,None]*L[...,None],ash*.45)
    # outside: the lake of fire, crusted over
    O2=finish_(k,O,e,hall,'#0a0302','#3a2620',61);lc2,li=cracks(300,62);cr=ss(2.5,9,lc2+n2*2);lake=mix(mix(rgb('#ff9226')*np.ones((N,N,3),np.float32),rgb('#c23a08')*np.ones((N,N,3),np.float32),cl(.5+n1*.5)),rgb('#2a100b')*(.8+.2*n2)[...,None],cr*.96);far=ss(46,64,e+n2*8);far[hall|(HALL&(np.abs(dx)<90)&(dy<0))]=0;O=mix(O2,lake,far)
    bones(O,k,10,63,.35,.9,.38);B=lairbits(k,[(80,3,78),(84,3,80)]);global ALPHA;Z=np.zeros_like(O)
    for o_ in(O,Z):ring(k,54,lambda X,Y,a,q:put_(o_,(B[84] if q.random()<.36 else B[80])[q.integers(6)],X,Y+18,q.uniform(.6,1.15),.5),(12,52),7)
    ALPHA=np.maximum(1-far,(Z.max(2)>0)*1.);return O
def morveth():
    k='morveth';r,e,hall,ins=base(k,0,0);n1,n2,n3=noise(150,6,71),noise(34,5,72),noise(8,3,73);A,g=flags(12);rr=np.random.default_rng(4);S_=[];th=[]
    def at(a,f):d=float(rch(k,np.array(a)))*f;return np.array([C+cos(a)*d,C+sin(a)*d])
    def ln(P,Q,w,s,j=2.2,n=None):P,Q=np.array(P),np.array(Q);n=n or max(3,int(np.hypot(*(P-Q))/16));t=np.linspace(0,1,n)[:,None];return(P+(Q-P)*t+rr.normal(0,j,(n,2)),w,s)
    for i in range(6):
        a=i*pi/3-pi/2;S_.append(ln((C,C),at(a,.95),9,1,2.4))
        for f in(.26,.4,.53,.66,.78,.88):
            p_=at(a,f);l=R*.2*(1.12-f*.7)
            for s in(-1,1):
                q=p_+np.array([cos(a+s*.86),sin(a+s*.86)])*l*rr.uniform(.75,1.1);S_.append(ln(p_,q,6,.9,1.8))
                for z in(.4,.7):m=p_+(q-p_)*z;S_.append(ln(m,m+np.array([cos(a),sin(a)])*l*.3,3,.7,1.2))
    hexs=[]
    for rad_ in(112,70):
        for i in range(6):b=i*pi/3;hexs.append(ln((C+cos(b)*rad_,C+sin(b)*rad_),(C+cos(b+pi/3)*rad_,C+sin(b+pi/3)*rad_),7,.9,1.6))
    ice=gf(strands(S_+hexs),1.3);ice*=cl(.72+.35*n2+.2*n1);fr=cl(ice*1.0+gf(ice,7)*.55)
    ce,ci=cracks(60,74);cf,_=cracks(300,75);cr=np.exp(-ce/1.7);cr2=np.exp(-cf/1.1)*ss(.3,1.2,noise(120,4,76));L,nn=light(n1*9+n2*2.2+n3*.5-ice*13-cr*7,.42)
    deep=mix(rgb('#0c1c2a')*np.ones((N,N,3),np.float32),rgb('#26485e')*np.ones((N,N,3),np.float32),cl(.42+n1*.3+.16*n2));under=A*rgb('#5f86a0')*.55;O=deep*.75+under*.55;O*=(L*.75+.25)[...,None]
    wh=cl(cr*.75+cr2*.45);O=mix(O,rgb('#7ea0b0')*np.ones((N,N,3),np.float32),wh*.6);off=np.roll(np.roll(gf(cr,3),9,0),4,1);O*=(1-.35*off)[...,None]
    O=mix(O,rgb('#a3bcc6')*(.74+.13*n2+.1*n3)[...,None]*(L*.6+.4)[...,None],cl(fr*.72))
    snow=cl(ss(.35,1.5,noise(100,6,77)+ss(.62,1.02,rad/r)*1.9)*.95);O=mix(O,rgb('#8fa3ad')*(.72+.12*n1+.08*n2+.05*n3)[...,None]*(L*.7+.3)[...,None],snow*.85)
    sp=ss(1.02,1.6,L)*(1-snow);O+=sp[...,None]*rgb('#5a86a0')*.4;O=blood(O,k,4,78,'#2a0d12')
    # frozen dead under the ice
    bones(O,k,14,79,.3,.92,.5);O=finish_(k,O,e,hall,'#04080d','#3f5563',81);B=lairbits(k,[(81,5,84),(80,2,74)]);ring(k,46,lambda X,Y,a,q:put_(O,B[80][q.integers(4)],X,Y+22,q.uniform(.7,1.2),.6),(50,84),3)
    ring(k,58,lambda X,Y,a,q:put_(O,B[81][q.integers(10)],X,Y+16,q.uniform(.6,1.15),.72),(8,46),8);return O
def maw():
    k='maw';r,e,hall,ins=base(k,0,0);n1,n2,n3=noise(130,6,91),noise(28,5,92),noise(8,3,93);rr=np.random.default_rng(3)
    # wet muscle running out from the slit
    fr=np.random.default_rng(94);NA=720;f1=gf(fr.standard_normal(NA),1.6,mode='wrap');f2=gf(fr.standard_normal(NA),4.5,mode='wrap');f1/=f1.std();f2/=f2.std();aw=ang+n1*.035+n2*.012;ix=np.mod(aw,2*pi)/(2*pi)*NA
    fa=np.interp(ix,np.arange(NA+1),np.append(f1,f1[0])).astype(np.float32);fb=np.interp(ix+rad*.02,np.arange(NA+1),np.append(f2,f2[0]),period=NA).astype(np.float32)
    ir=rad/R+n2*.012;iris=1-ss(.56,.62,ir);h=(fa*5+fb*5)*iris*ss(.05,.25,ir);h+=np.exp(-((ir-.63)/.045)**2)*34;h+=np.exp(-((ir-.3+n1*.02)/.035)**2)*10
    # outside the iris, folds of skin
    w=np.sin(rad*.085+n1*3.2+n2*.7)*(1-iris);h+=w*6*(1-iris)+n1*14*(1-iris)
    V_=[]
    for i in range(54):
        a=rr.random()*2*pi;f=1.;P=[]
        while f>.62:d=float(rch(k,np.array(a)))*f;P.append([C+cos(a)*d,C+sin(a)*d]);f-=.03;a+=rr.normal(0,.035)
        V_.append((np.array(P),rr.choice([2,3,5]),1))
    ve=gf(strands(V_),1.6)*(1-iris);h+=ve*13;L,nn=light(gf(h,1.)+n2*2.2+n3*.5,.42)
    c1=mix(rgb('#33182c')*np.ones((N,N,3),np.float32),rgb('#6b3350')*np.ones((N,N,3),np.float32),cl(.45+fa*.2+fb*.16));c1=mix(c1,rgb('#7d5a3a')*np.ones((N,N,3),np.float32),np.exp(-((ir-.27)/.09)**2)*.5*cl(.6+fa*.3))
    c2=mix(rgb('#2b1a28')*np.ones((N,N,3),np.float32),rgb('#4c2c3d')*np.ones((N,N,3),np.float32),cl(.5+n1*.35+w*.15));O=mix(c2,c1,iris);O=mix(O,rgb('#5c1220')*np.ones((N,N,3),np.float32),cl(ve*.75))
    O*=(.9+.1*n2+.07*n3)[...,None]*L[...,None];O*=(1-.5*np.exp(-((ir-.575)/.03)**2))[...,None]
    pu=np.hypot(dx/(R*.115*(1-.0*V)),dy/(R*.4))+0*V;pu=np.maximum(0,(np.abs(U)/.115)**1.35+(np.abs(V)/.4)**1.7)+n2*.05+fa*.03;O*=(1-.93*(1-ss(.55,1.08,pu)))[...,None];O=O*(1+.45*np.exp(-((pu-1.2)/.12)**2))[...,None]
    dd=1-ss(.1,.75,pu);O+=(dd*ss(.4,1.6,n2+n3*.4))[...,None]*rgb('#3a1030')*.35
    wet=ss(1.25,1.9,L)*(iris*.7+.4);O+=wet[...,None]*rgb('#b89aa8')*.28;O=blood(O,k,8,95,'#30060c');bones(O,k,10,96,.66,.93,.55);O=finish_(k,O,e,hall,'#060307','#4a2c3e',97)
    B=lairbits(k,[(87,4,66),(88,4,78),(80,2,70)]);ring(k,40,lambda X,Y,a,q:put_(O,B[80][q.integers(4)],X,Y+20,q.uniform(.7,1.1),.42),(56,84),3)
    ring(k,46,lambda X,Y,a,q:put_(O,(B[88] if q.random()<.3 else B[87])[q.integers(8)],X,Y+16,q.uniform(.65,1.05),.8),(8,38),5);return O
def bile():
    k='bile';r,e,hall,ins=base(k,0,0);A,g=flags(15);n1,n2,n3=noise(150,6,111),noise(34,5,112),noise(8,3,113);lv=noise(190,4,114)+n2*.13+n3*.02
    dep=ss(.28,.62,lv);bank=np.exp(-((lv-.27)/.07)**2);L,nn=light(n1*6+n2*2.4-dep*13+g*3,.42);O=A*rgb('#787560')*1.05*(.85+.16*n1+.1*n2)[...,None]*L[...,None]
    moss=ss(-.1,1.1,noise(80,5,116)+lv*.6);O=mix(O,rgb('#343a1c')*(.8+.2*n2+.14*n3)[...,None]*L[...,None],moss*.62);O*=(1-.45*bank)[...,None]
    # the bile itself: thick, dark, skinned over, with a dull shine
    fl=noise(60,5,117,2.2);h2=fl*5+n2*2+np.sin(lv*26+fl*1.4)*1.6;L2,_=light(gf(h2,1.4),.5);sl=mix(rgb('#1d2210')*np.ones((N,N,3),np.float32),rgb('#3d4420')*np.ones((N,N,3),np.float32),cl(.45+fl*.28));sl=mix(sl,rgb('#625f30')*np.ones((N,N,3),np.float32),ss(.7,1.7,fl+n2*.5)*.55);sl=sl*(L2*.8+.2)[...,None];sl+=(ss(1.28,1.75,L2))[...,None]*rgb('#b9bd84')*.36;O=mix(O,sl,dep*.95)
    fo=np.exp(-((lv-.42)/.035)**2)*ss(.0,.8,n3+n2*.4);O=mix(O,rgb('#85854a')*np.ones((N,N,3),np.float32),fo*.4);r2=np.random.default_rng(8)
    for _ in range(420):
        X,Y=r2.random(2)*N;x0,y0=int(X),int(Y)
        if x0>=N or y0>=N or dep[y0,x0]<.7:continue
        s=r2.uniform(2,7);q=np.hypot(xx[max(0,y0-9):y0+9,max(0,x0-9):x0+9]-X,yy[max(0,y0-9):y0+9,max(0,x0-9):x0+9]-Y)/s;P=O[max(0,y0-9):y0+9,max(0,x0-9):x0+9];b=np.exp(-((q-.85)/.2)**2);P*=(1-.5*b)[...,None];P+=(np.exp(-(((xx[max(0,y0-9):y0+9,max(0,x0-9):x0+9]-X+s*.3)**2+(yy[max(0,y0-9):y0+9,max(0,x0-9):x0+9]-Y+s*.35)**2)/(s*.3)**2)))[...,None]*rgb('#c4c890')*.45
    O=blood(O,k,6,118,'#2a0f08');bones(O,k,30,119,.15,.92,.55);O=finish_(k,O,e,hall,'#050603','#474a30',121);B=lairbits(k,[(89,5,64),(80,3,74),(82,2,52)]);ring(k,44,lambda X,Y,a,q:put_(O,B[80][q.integers(6)],X,Y+20,q.uniform(.7,1.2),.5),(46,84),3)
    ring(k,46,lambda X,Y,a,q:put_(O,B[82][q.integers(4)] if q.random()<.22 else B[89][q.integers(10)],X,Y+14,q.uniform(.55,1.1),.72),(8,42),5);return O
def sexton():
    # the bottom of the last grave: a coffin lid as big as a chapel, half dug out of black earth
    k='sexton';r,e,hall,ins=base(k,0,0);n1,n2,n3=noise(130,6,131),noise(30,5,132),noise(8,3,133);rr=np.random.default_rng(6);W=n1*2.2
    pw=78.;pi_=np.floor((dx+W+pw/2)/pw);fx_=((dx+W+pw/2)/pw-pi_)*2-1;jr=np.random.default_rng(3).random(40);ton=jr[(pi_.astype(int)+20)%40]
    # planks run the length of the lid; each is split somewhere
    cut=((dy+jr[(pi_.astype(int)+7)%40]*620+900)%620);jo=np.exp(-((cut-310)/2.6)**2);gapx=np.exp(-((1-np.abs(fx_))*pw/2/2.4)**2)
    gr=noise(26,5,134,.09);gr2=noise(7,3,135,.07);h=np.zeros((N,N),np.float32)-gapx*16-jo*12+(1-fx_**2)*5+gr*2.6+gr2*1.0+n1*4
    band=np.zeros((N,N),np.float32)
    for y0 in(-.72,-.3,.18,.7):band=np.maximum(band,1-ss(.036,.044,np.abs(V-y0+n1*.003)))
    crx=np.maximum(np.abs(U)/.055,np.abs(V-.02)/.6);cry=np.maximum(np.abs(U)/.34,np.abs(V+.27)/.05);cross=np.maximum(1-ss(.93,1.05,crx+n2*.02),1-ss(.93,1.05,cry+n2*.02));rivet=np.zeros((N,N),np.float32)
    for y0 in(-.72,-.3,.18,.7):
        for i in range(-7,8):
            q=np.hypot(dx-i*78,dy-y0*R)/8;rivet=np.maximum(rivet,np.sqrt(cl(1-q*q)))
    iron=np.maximum(band,cross*(1-band)*1.);h+=gf(band,1.2)*15+gf(cross,1.4)*22+rivet*9*band+iron*n3*1.6
    soil=ss(-.05,.75,noise(120,6,136)*.55+ss(.62,1.02,rad/r)*1.5-.45+n2*.14);h+=soil*(12+n2*6+n3*2);L,nn=light(gf(h,.9),.42)
    wood=mix(rgb('#3a2717')*np.ones((N,N,3),np.float32),rgb('#5e4128')*np.ones((N,N,3),np.float32),cl(ton*.7+.18*gr+.15));wood*=(.9+.12*gr+.1*gr2+.05*n3)[...,None];O=wood*L[...,None]
    O=mix(O,rgb('#3b3936')*(.85+.16*n2+.14*n3)[...,None]*L[...,None],band);rust=ss(.2,1.3,n2+n1*.5);O=mix(O,rgb('#4d2c18')*L[...,None],band*rust*.6)
    O=mix(O,rgb('#6d5a34')*(.8+.18*n2+.1*n3)[...,None]*L[...,None],cross);O*=(1-.75*np.maximum(gapx,jo)*(1-iron))[...,None]
    # light under the lid, between the boards near the middle
    seep=np.maximum(gapx,jo)*(1-iron)*(1-soil)*ss(.95,.1,rad/R+n1*.12)*(.6+.4*ss(-.5,.8,n2));O+=seep[...,None]*rgb('#3fae86')*.9;O+=(gf(seep,9)*.8)[...,None]*rgb('#1c6a4e')*(.4+.6*L[...,None])
    O=mix(O,rgb('#2d2219')*(.8+.24*n2+.16*n3)[...,None]*L[...,None],soil);O=blood(O,k,5,137);bones(O,k,12,138,.4,.93,.6);O=finish_(k,O,e,hall,'#050403','#33271c',141)
    B=lairbits(k,[(82,3,54),(80,2,66)]);T_=[cv2.resize(img('tomb'),None,fx=z,fy=z,interpolation=cv2.INTER_NEAREST) for z in(1.,)]
    def tomb_(X,Y,a,q):
        t=T_[0];h_,w_=t.shape[:2];b=np.zeros((int(h_/.9)+2,w_,4),np.uint8);b[:h_]=t;b[...,3]=(b[...,3]>128)*255
        if q.random()<.5:b=b[:,::-1]
        put_(O,b,X,Y+20,q.uniform(.62,.95)*96/w_,.62)
    ring(k,34,tomb_,(16,64),4);ring(k,30,lambda X,Y,a,q:put_(O,(B[82] if q.random()<.6 else B[80])[q.integers(4)],X,Y+16,q.uniform(.6,1.),.7),(8,30),9);return O
def hroth():
    # a trampled hollow in deep snow, inside what is left of her ribs. Something hot has walked in from the north
    k='hroth';r,e,hall,ins=base(k,0,0);n1,n2,n3=noise(150,6,151),noise(32,5,152),noise(7,3,153);rr=np.random.default_rng(8);q=rad/r
    # the ground he has paced: a worn ring, ice showing through in the middle
    ringm=np.exp(-((q-.62+n2*.03+n1*.05)/.13)**2);ice=ss(.34,.2,q+n2*.045+n1*.06);h=n1*11+n2*4+n3*.8-ringm*9-ice*7+ss(.86,1.05,q)*26
    # claws
    G=[]
    for _ in range(15):
        a=rr.random()*6.28;d=float(rch(k,np.array(a)))*rr.uniform(.2,.84);X,Y=C+cos(a)*d,C+sin(a)*d;b=rr.random()*6.28;L_=rr.uniform(46,104)
        for j in range(4):
            o=(j-1.5)*13;t=np.linspace(-1,1,11);G.append((np.stack([X+cos(b)*t*L_/2-sin(b)*(o+t*t*7),Y+(sin(b)*t*L_/2+cos(b)*(o+t*t*7))*.8],1),5,1))
    cg=gf(strands(G),1.);h-=cg*13
    # his tracks round the ring
    P=np.zeros((N,N),np.float32)
    for i in range(54):
        a=i*2*pi/54*1.0+.05*(i%2);d=float(rch(k,np.array(a)))*(.62+.05*(i%2*2-1))+rr.normal(0,9);X,Y=C+cos(a)*d,C+sin(a)*d;P=np.maximum(P,1-ss(.7,1.1,np.hypot((xx-X)/21,(yy-Y)/16)+n3*.05))
        for j in(-1,0,1):P=np.maximum(P,1-ss(.7,1.2,np.hypot((xx-X+sin(a)*20-cos(a)*j*10)/7,(yy-Y-cos(a)*20-sin(a)*j*10)/6)))
    h-=P*7;L,nn=light(gf(h,.8),.44);one=np.ones((N,N,3),np.float32)
    O=mix(rgb('#7f8fae')*one,rgb('#a9b8d2')*one,cl(.5+.28*n1+.16*n2))*(.95+.05*n3)[...,None];O=mix(O,rgb('#62697f')*one,cl(ringm*.75+P*.5+n2*.1));ce,_=cracks(150,154);cr=np.exp(-ce/1.4)
    O=mix(O,(rgb('#1d3d58')*(1.+.25*n1+.2*n2)[...,None]+rgb('#9fc4d8')*(cr*.55)[...,None]),ice*.92);O=mix(O,rgb('#33455c')*one,cl(cg*.75));O*=(L*.82+.16)[...,None]
    O=blood(O,k,7,155,'#4a1016');bones(O,k,16,156,.35,.92,.66)
    # the footprints that melted the snow, and stop where he stood
    M=np.zeros((N,N),np.float32)
    for i in range(6):
        Y=C-R*(.74-.105*i);X=C+(26 if i%2 else -26)+rr.normal(0,4);M=np.maximum(M,1-ss(.6,1.25,np.minimum(np.hypot((xx-X)/17,(yy-Y)/25),np.hypot((xx-X)/11,(yy-Y+20)/12))+n2*.07+n3*.05))
    O=mix(O,rgb('#100c0c')*(1+.2*n2+.2*n3)[...,None],cl(M*1.2));em=np.exp(-((M-.42)/.13)**2)*(.6+.4*n2);O+=cl(em)[...,None]*rgb('#c8501a')*.5
    O=finish_(k,O,e,hall,'#060a12','#6d7f9c',157);B=lairbits(k,[(445,3,112),(453,3,96),(406,2,82)])
    ring(k,44,lambda X,Y,a,q:put_(O,B[453][q.integers(6)],X,Y+20,q.uniform(.75,1.15),.5),(56,92),3)
    def rib_(X,Y,a,q):
        s=B[445][2*q.integers(3)]
        # each one leans in over the hollow
        if cos(a)>0:s=s[:,::-1]
        put_(O,s,X,Y+16,q.uniform(.95,1.3)*(.8 if sin(a)>.5 else 1),.68)
    ring(k,17,rib_,(6,26),11);ring(k,9,lambda X,Y,a,q:put_(O,B[406][q.integers(2)],X-cos(a)*70,Y-sin(a)*62,.72,.8),(0,10),6);return O
if __name__=='__main__':
    # the room is painted twice: closed all round, and with the passage. The passage is kept as a strip that is laid
    # over the closed room (turned to face any side), so one picture serves every doorway.
    from PIL import Image
    for k in sys.argv[1:] or SH:
        for HALL in(False,True):
            O=cl(grit(globals()[k](),3,.045));o=(O*255).astype(np.uint8)
            if ALPHA is not None:o=np.dstack([o,(ALPHA*255).astype(np.uint8)])
            im=Image.fromarray(o)
            if HALL:
                Image.fromarray(o[...,:3]).save(f'{os.environ.get("OUT","/tmp")}/lair_{k}.png');h=int(C-SH[k][540]*R)+70;q=o[:h,int(C)-110:int(C)+110,:3];Y,X=np.mgrid[0:h,0:220];X=np.abs(X-109.5);a=(1-ss(72 if k!='ignar' else 80,100,X.astype(np.float32)))*(1-ss(h-46,h-6,Y.astype(np.float32)));Image.fromarray(np.dstack([q,(a*255).astype(np.uint8)])).save(here+f'/lairhall_{k}.webp',quality=64,method=6)
            else:im.save(here+f'/lair_{k}.webp',quality=62,method=6)
        ALPHA=None;print(k,os.path.getsize(here+f'/lair_{k}.webp'),os.path.getsize(here+f'/lairhall_{k}.webp'),flush=True)
