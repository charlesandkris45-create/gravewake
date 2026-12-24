import subprocess,os
import numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor
K='bob lean twist hipy hl hr kl kr al ar spread srp srr er wp wy slp slr el shy sw fl head root'.split()
IDLE=dict(bob=0,lean=3,twist=-10,hipy=.93,hl=16,hr=-8,kl=10,kr=6,al=-6,ar=14,spread=0,srp=-6,srr=14,er=38,wp=36,wy=22,slp=18,slr=16,el=62,shy=38,sw=.25,fl=0,head=0,root=0)
def pose(**k): d=dict(IDLE);d.update(k);return d
W,H,S,SS=176,176,66,4   # final cell; figure about 163 px tall
def shot(p,yaw,pitch=24,kind=0,W=W,H=H,S=S,SS=SS):
    f=f'/tmp/k{os.getpid()}_{abs(hash((yaw,str(p),kind,W)))}.raw'
    subprocess.run(['/home/claude/fig/k',str(W*SS),str(H*SS),str(S*SS),str(pitch),str(yaw),f]+[str(p[k]) for k in K]+[str(kind)],check=True)
    a=np.fromfile(f,np.uint8).reshape(H*SS,W*SS,4);os.remove(f);return finish(a,W,H)
def finish(a,W=W,H=H):
    al=a[...,3:4].astype(np.float32)/255;rgb=a[...,:3].astype(np.float32)*al
    r=cv2.resize(rgb,(W,H),interpolation=cv2.INTER_AREA);q=cv2.resize(al,(W,H),interpolation=cv2.INTER_AREA)
    c=r/np.maximum(q,1e-3)[...,None];m=q>.42
    bl=cv2.GaussianBlur(c*m[...,None],(0,0),1.1)/np.maximum(cv2.GaussianBlur(m.astype(np.float32),(0,0),1.1),1e-3)[...,None]
    c=np.clip(c+(c-bl)*.75,0,255)
    c=np.round(c/7)*7
    ed=m&~cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool);c[ed]*=.42
    o=np.zeros((H,W,4),np.uint8);o[...,:3]=np.clip(c,0,255);o[...,3]=m*255;o[~m]=0;return o
def many(L):
    with ThreadPoolExecutor(2) as e:return list(e.map(lambda t:shot(*t),L))

from math import sin,cos,pi
def walk(i,n=8):
    a=2*pi*i/n;s,c=sin(a),cos(a)
    return pose(hl=30*s+4,hr=-30*s+4,kl=10+48*max(0,c),kr=10+48*max(0,-c),al=-8+14*max(0,s)+10*min(0,s),ar=-8-14*min(0,s)-10*max(0,s),bob=-.085*s*s-.005,lean=9,twist=-9*s-4,srp=-6-16*s,er=40+6*s,slp=20+9*s,el=62,sw=.75+.2*sin(2*a),fl=a,wp=34)
A={'idle':[pose(bob=-.018,sw=.2,fl=0),pose(bob=-.026,lean=4.5,srp=-4,slp=20,sw=.32,fl=1.1)],
'walk':[walk(i) for i in range(8)],
'atk':[pose(bob=-.03,lean=-4,twist=-38,hl=20,hr=-14,srp=135,srr=24,er=75,wp=6,wy=0,slp=38,el=70,sw=.4),
 pose(bob=-.04,lean=4,twist=-14,hl=26,hr=-16,kl=22,srp=120,srr=14,er=28,wp=14,wy=0,slp=26,el=70,sw=.2,fl=1),
 pose(bob=-.07,lean=15,twist=18,hl=36,hr=-22,kl=34,srp=76,srr=4,er=10,wp=10,wy=0,slp=0,slr=26,el=60,sw=-.1,fl=2),
 pose(bob=-.085,lean=20,twist=34,hl=38,hr=-24,kl=38,srp=44,srr=-14,er=14,wp=4,wy=0,slp=-14,slr=30,el=55,sw=.1,fl=2.6),
 pose(bob=-.05,lean=11,twist=14,hl=28,hr=-14,kl=24,srp=16,srr=4,er=30,wp=22,wy=10,slp=6,el=60,sw=.4,fl=3)],
'cast':[pose(bob=-.03,lean=2,twist=16,srp=128,srr=20,er=30,wp=22,wy=0,slp=58,slr=10,el=58,sw=.5,fl=.5),pose(bob=-.02,lean=-2,twist=10,srp=142,srr=16,er=20,wp=18,wy=0,slp=62,slr=12,el=54,sw=.65,fl=1.6)],
'hurt':[pose(bob=-.05,lean=-16,twist=14,hl=26,hr=-4,kl=30,kr=22,srp=-34,srr=34,er=34,slp=44,slr=30,el=74,sw=-.3,fl=2,head=-14)]}

A['die']=[pose(root=40,hipy=.72,bob=0,lean=-8,hl=50,hr=30,kl=70,kr=50,srp=60,srr=50,er=40,slp=60,slr=50,el=40,sw=-.4),
 pose(root=84,hipy=.2,bob=0,lean=-4,hl=14,hr=4,kl=26,kr=6,srp=10,srr=62,er=14,wp=20,slp=14,slr=58,el=24,sw=-.3,head=24)]

P0=dict(hl=5,hr=-5,kl=6,kr=6,bob=-.008,lean=2,twist=0,srp=4,srr=9,er=20,slp=4,slr=9,el=20,sw=.1,wp=0)
def fp(**k): d=dict(P0);d.update(k);return pose(**d)
def fidle(k,i):
    b=sin(2*pi*i/4);d=dict(bob=-.012-.006*b,lean=2+1.2*b,srp=4+3*b,slp=4-2*b,sw=.1+.1*b,fl=i*.5,head=5*cos(2*pi*i/4))
    if k==4:d.update(slp=26,el=74)
    if k==6:d.update(srp=34,er=52,lean=9+b)
    if k==3:d.update(srp=22,er=70,slp=22,el=70,srr=4,slr=4)
    if k==2:d.update(srp=26,er=78,slp=26,el=78,srr=0,slr=0)
    if k==7:d.update(twist=0,wp=30,er=30,slp=18,el=62)
    if k>7:d.update(hl=0,hr=0,bob=.02*b,sw=.5*b,head=12*cos(2*pi*i/4))
    return fp(**d)
def fwalk(k,i,n=8):
    a=2*pi*i/n;s,c=sin(a),cos(a);A0=17 if k in(2,4,6) else 25
    d=dict(hl=A0*s+2,hr=-A0*s+2,kl=6+38*max(0,c),kr=6+38*max(0,-c),bob=-.055*s*s,lean=5,twist=-6*s,srp=-20*s,slp=20*s,sw=.4+.15*sin(2*a),fl=a)
    if k==4:d.update(slp=26,el=74)
    if k==6:d.update(srp=34+8*s,er=52,lean=11)
    if k==7:d.update(er=36,wp=34,slp=18,el=62,srp=-14*s)
    if k>7:d.update(hl=30*s,hr=-30*s,bob=.03*abs(c),sw=.7*sin(2*a))
    return fp(**d)
def swing(q):  # 0 raised, 1 on the anvil
    return fp(srp=128-80*q,er=78-50*q,wp=16-8*q,srr=6,lean=-3+17*q,twist=-22+30*q,slp=30,el=48,slr=4,hl=16,hr=-12,kl=14,bob=-.03-.02*q,head=8)

def mirror(): pass
MI=dict(IDLE);MI.update(hl=9,hr=-7,kl=8,kr=6,twist=-6,lean=3,srp=2,srr=12,er=24,slp=34,slr=10,el=58,sw=.2,wp=0,al=0,ar=0)
def mp(**k): d=dict(MI);d.update(k);return d
def mwalk(i,n=8):
    a=2*pi*i/n;s,c=sin(a),cos(a)
    return mp(hl=21*s+3,hr=-21*s+3,kl=7+36*max(0,c),kr=7+36*max(0,-c),bob=-.05*s*s,lean=8,twist=-6*s-3,srp=-18*s,er=26,slp=34+7*s,el=56,wp=6+5*s,sw=.75+.15*sin(2*a),fl=a)
M_A={'idle':[mp(bob=-.01),mp(bob=-.02,lean=4.5,slp=36,srp=5,sw=.32,fl=1.1)],'walk':[mwalk(i) for i in range(8)],
'atk':[mp(lean=-3,twist=-20,slp=52,el=74,wp=-14,srp=20,er=60,hl=14,hr=-14,bob=-.02),mp(lean=4,twist=-4,slp=66,el=46,wp=22,srp=40,er=60,hl=20,hr=-16,kl=16,bob=-.03,fl=.6),
 mp(lean=13,twist=16,slp=86,el=8,wp=66,srp=52,er=44,hl=30,hr=-22,kl=30,bob=-.06,sw=.7,fl=1.2),mp(lean=14,twist=18,slp=84,el=10,wp=70,srp=48,er=46,hl=31,hr=-22,kl=31,bob=-.062,sw=.6,fl=2),mp(lean=7,twist=4,slp=56,el=40,wp=30,srp=20,er=36,hl=20,hr=-12,kl=16,bob=-.03,sw=.4,fl=2.6)],
'cast':[mp(lean=-4,slp=126,slr=16,el=22,wp=-4,srp=112,srr=34,er=34,sw=.5,fl=.5,head=0,bob=-.01),mp(lean=-7,slp=136,slr=18,el=16,wp=-8,srp=124,srr=38,er=26,sw=.7,fl=1.7,bob=0)],
'hurt':[mp(lean=-16,twist=14,hl=22,hr=-4,kl=26,kr=20,srp=-24,srr=36,er=40,slp=50,el=60,wp=-18,sw=-.3,bob=-.05,head=-14)],
'die':[mp(root=40,hipy=.68,lean=-6,hl=46,hr=28,kl=66,kr=48,srp=50,srr=48,er=40,slp=50,slr=40,el=40,wp=-20),mp(root=84,hipy=.17,bob=0,lean=-3,hl=12,hr=4,kl=22,kr=6,srp=8,srr=58,er=14,slp=12,slr=52,el=20,wp=-84,head=22)]}
BI=dict(IDLE);BI.update(hl=14,hr=-8,kl=12,kr=8,al=0,ar=0,twist=-14,lean=5,srp=2,srr=16,er=52,slp=30,slr=-6,el=46,wp=0,sw=.15,bob=-.02)
def bp(**k): d=dict(BI);d.update(k);return d
def bwalk(i,n=8):
    a=2*pi*i/n;s,c=sin(a),cos(a)
    return bp(hl=31*s+4,hr=-31*s+4,kl=10+50*max(0,c),kr=10+50*max(0,-c),bob=-.09*s*s-.005,lean=12,twist=-10*s-10,srp=2-7*s,slp=32+5*s,sw=.6+.2*sin(2*a),fl=a)
B_A={'idle':[bp(),bp(bob=-.03,lean=6.5,srp=4,slp=32,sw=.25,fl=1.1)],'walk':[bwalk(i) for i in range(8)],
'atk':[bp(lean=-6,twist=-44,srp=58,srr=8,er=104,slp=128,slr=-16,el=62,hl=20,hr=-16,kl=14,sw=.3,bob=-.03),bp(lean=3,twist=-16,srp=62,srr=6,er=76,slp=126,slr=-14,el=30,hl=26,hr=-18,kl=22,sw=.2,fl=.8,bob=-.04),
 bp(lean=17,twist=16,srp=46,srr=2,er=50,slp=80,slr=-16,el=12,hl=38,hr=-24,kl=36,bob=-.08,sw=-.1,fl=1.6),bp(lean=24,twist=34,srp=36,srr=0,er=52,slp=42,slr=-14,el=8,hl=40,hr=-26,kl=40,bob=-.095,sw=.1,fl=2.4),bp(lean=13,twist=8,srp=16,srr=10,er=52,slp=32,slr=-10,el=34,hl=28,hr=-14,kl=26,bob=-.05,sw=.4,fl=3)],
'cast':[bp(lean=-9,twist=0,srp=30,srr=62,er=52,slp=34,slr=64,el=56,wp=62,hl=12,hr=-10,head=0,sw=.4,fl=.6),bp(lean=-13,twist=0,srp=36,srr=72,er=62,slp=40,slr=74,el=66,wp=66,hl=13,hr=-11,sw=.55,fl=1.9)],
'hurt':[bp(lean=-16,twist=12,hl=26,hr=-4,kl=30,kr=22,srp=-20,srr=36,er=40,slp=46,slr=34,el=70,wp=40,sw=-.3,head=-14,bob=-.05)],
'die':[bp(root=40,hipy=.72,lean=-8,hl=50,hr=30,kl=70,kr=50,srp=50,srr=50,er=40,slp=60,slr=50,el=40,wp=30),bp(root=84,hipy=.2,bob=0,lean=-4,hl=14,hr=4,kl=26,kr=6,srp=10,srr=56,er=14,slp=14,slr=58,el=24,wp=20,head=24)]}
HERO={'pal':(0,A),'sor':(10,M_A),'nec':(11,M_A),'bar':(12,B_A)}

def sp(**k): d=dict(IDLE);d.update(hl=8,hr=-8,kl=8,kr=6,twist=-6,lean=6,srp=10,srr=12,er=46,wp=34,slp=8,slr=14,el=30,al=0,ar=0,sw=.1,bob=-.012);d.update(k);return d
def swalk(i,n=8):
    a=2*pi*i/n;s,c=sin(a),cos(a);return sp(hl=27*s+3,hr=-27*s+3,kl=8+46*max(0,c),kr=8+46*max(0,-c),bob=-.07*s*s,lean=11,twist=-9*s,srp=10-14*s,slp=8+20*s,sw=.4,fl=a,head=5*s)
SK={'idle':[sp(),sp(bob=-.022,lean=8,srp=13,head=4)],'walk':[swalk(i) for i in range(8)],'atk':[sp(lean=-2,twist=-30,srp=130,er=70,wp=10,hl=16,hr=-12),sp(lean=14,twist=14,srp=74,er=12,wp=10,hl=30,hr=-18,kl=26,bob=-.05),sp(lean=18,twist=28,srp=40,srr=-8,er=14,wp=6,hl=32,hr=-20,kl=30,bob=-.06)]}
def rp(**k): d=dict(BI);d.update(bob=.12,lean=6,twist=-20,srp=14,srr=20,er=58,slp=62,slr=-4,el=52,sw=.4,wp=0,head=0);d.update(k);return d
RP={'idle':[rp(fl=2*pi*i/4,bob=.12+.03*sin(2*pi*i/4),lean=6+1.5*sin(2*pi*i/4)) for i in range(4)],'atk':[rp(lean=-4,twist=-62,srp=46,er=70,slp=92,el=40,fl=.5),rp(lean=12,twist=-8,srp=50,er=40,slp=84,el=16,fl=1.4,sw=.2),rp(lean=16,twist=46,srp=46,er=36,slp=66,el=10,slr=-18,fl=2.3,sw=0),rp(lean=12,twist=70,srp=36,er=48,slp=46,slr=-22,el=24,fl=3.2,sw=.2)]}

def gp(**k): d=dict(IDLE);d.update(hl=6,hr=-6,kl=8,kr=6,twist=-4,lean=4,srp=16,srr=12,er=26,slp=22,slr=12,el=22,al=0,ar=0,sw=.1,wp=0,bob=0,head=0);d.update(k);return d
def gwalk(i,A0=22,ks=34,sw=14,n=8,**k):
    a=2*pi*i/n;s,c=sin(a),cos(a);d=dict(hl=A0*s+2,hr=-A0*s+2,kl=6+ks*max(0,c),kr=6+ks*max(0,-c),bob=-.045*s*s,lean=7+2*c,twist=-9*s,srp=16-sw*s,slp=22+sw*s,sw=.4,fl=a,head=5*s);d.update(k);return gp(**d)
def gset(A0=22,ks=34,sw=14,**b):
    q=lambda **k:gp(**dict(b,**k))
    return {'idle':[q(),q(bob=-.015,lean=6,srp=20,slp=18,fl=1.5,head=4)],'walk':[gwalk(i,A0,ks,sw,**{k:v for k,v in b.items() if k in('srr','slr','er','el')}) for i in range(8)],
    'atk':[q(lean=-8,twist=-26,srp=120,er=60,slp=60,el=50,hl=14,hr=-12,fl=.7),q(lean=16,twist=14,srp=72,er=14,slp=74,el=20,hl=26,hr=-18,kl=22,bob=-.04,fl=1.6),q(lean=20,twist=26,srp=36,er=20,slp=46,el=26,hl=28,hr=-20,kl=26,bob=-.05,fl=2.4)],
    'die':[q(root=42,hipy=.74,lean=-10,hl=40,hr=22,kl=50,kr=36,srp=50,srr=46,slp=60,slr=46,fl=1),q(root=88,hipy=.34,lean=-24,hl=8,hr=2,kl=14,kr=4,srp=6,srr=52,er=12,slp=12,slr=48,el=18,fl=2)]}
SPD={'idle':[gp(sw=0,fl=0,lean=0,spread=0),gp(sw=0,fl=0,lean=1.5,bob=-.02,spread=4)],'walk':[gp(sw=1,fl=2*pi*i/8,lean=0,bob=.012*sin(4*pi*i/8),spread=2) for i in range(8)],'atk':[gp(sw=0,lean=-16,bob=.05,spread=26,fl=0),gp(sw=0,lean=10,bob=-.03,spread=10,fl=0),gp(sw=0,lean=5,bob=-.02,spread=2,fl=0)],'die':[gp(sw=0,lean=8,bob=-.16,spread=10,fl=0),gp(sw=0,root=100,lean=0,bob=-.06,spread=12,fl=0)]}
def wr(**k): return gp(**dict(dict(srp=18,er=30,slp=26,el=26,srr=16,slr=16,bob=.02),**k))
WRA={'idle':[wr(fl=0),wr(fl=pi,bob=.045)],'walk':[wr(fl=2*pi*i/8,bob=.03+.025*sin(2*pi*i/8),lean=14,srp=40+8*sin(2*pi*i/8),slp=44-8*sin(2*pi*i/8)) for i in range(8)],'atk':[wr(lean=-8,twist=-24,srp=124,er=40,slp=80,el=40,fl=.6),wr(lean=20,twist=12,srp=80,er=6,slp=84,el=10,fl=1.6),wr(lean=22,twist=22,srp=44,er=14,slp=54,el=14,fl=2.6)],'die':[wr(lean=-20,bob=-.25,srp=70,slp=76,srr=50,slr=50,fl=1),wr(lean=-34,bob=-.55,srp=90,slp=95,srr=70,slr=70,fl=2.2)]}
MOB={'walker':(20,gset()),'scrapper':(21,gset(28,46,20,srp=26,slp=30,er=34,el=30,srr=18,slr=18)),'cimp':(22,gset(30,30,18,srp=30,slp=34,er=46,el=42,srr=20,slr=20)),'crawler':(23,SPD),'stalker':(24,WRA)}

def ag(**k): d=dict(IDLE);d.update(bob=0,lean=2,twist=0,srp=112,srr=22,er=24,wp=26,fl=0);d.update(k);return d
def lerp(a,b,q): return {k:a[k]+(b[k]-a[k])*q for k in a}
_w=ag(twist=58,srp=86,srr=62,er=16,wp=12,lean=-2);_x=ag(twist=-58,srp=84,srr=-24,er=10,wp=8,lean=10)
_u=ag(twist=16,srp=166,srr=12,er=42,wp=20,lean=-10);_d=ag(twist=-10,srp=62,srr=2,er=6,wp=4,lean=20)
ANG={'idle':[ag(fl=2*pi*i/6,srp=112+3*sin(2*pi*i/6)) for i in range(6)],
 'sweep':[dict(lerp(_w,_x,q),fl=1+q*3) for q in (0,.22,.45,.68,1)],'slam':[dict(_u,fl=.6),dict(lerp(_u,_d,.4),fl=1.2),dict(lerp(_u,_d,.75),fl=1.8),dict(_d,fl=2.4)]}
