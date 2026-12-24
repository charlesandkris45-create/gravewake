import sys;sys.path.insert(0,'/home/claude/fig')
from r10 import *
Z=lambda **q:pose(**dict(dict(twist=0,lean=0,root=0,hipy=0,bob=0),**q))
def put(W,f,x,y):
    a=f[...,3:]/255.;h,w=f.shape[:2];W[y:y+h,x:x+w]=(W[y:y+h,x:x+w]*(1-a)+f[...,:3]*a).astype(np.uint8)
def al(i):
    b=sin(2*pi*i/4);return fp(bob=-.012-.006*b,lean=3+1.5*b,srp=26+4*b,er=66,srr=4,slp=46+5*b,el=78+4*b,slr=6,sw=.1+.1*b,fl=i*.5,head=7*cos(2*pi*i/4))
if __name__=='__main__':
    W=np.full((900,1500,3),(44,38,34),np.uint8)
    J=[(al(0),d*45,24,48,118,118,46,3) for d in range(8)]
    for n,f in enumerate(many(J)):put(W,f,n*120,0)
    put(W,shot(al(0),20,14,48,280,330,150,3),0,130)
    put(W,shot(Z(),0,30,49,420,330,150,3),290,130)
    put(W,shot(Z(),0,30,49,160,130,49,3),730,140)
    ks=[70,71,72,73,74,75,76,80,81,82,83,84]
    F=many([(Z(twist=18,lean=-14 if k in(70,72) else -42 if k in(80,81,82) else 0,root=8),0,14,k,300,300,150 if k>=80 and k<83 else 200,2) for k in ks])
    for n,f in enumerate(F):
        x,y,w,h=cv2.boundingRect(f[...,3]);c=f[y:y+h,x:x+w];s=200/max(w,h);c=cv2.resize(c,(int(w*s),int(h*s)),interpolation=cv2.INTER_AREA);put(W,c,(n%7)*212+5,470+(n//7)*212)
    cv2.imwrite('/tmp/look.png',W[...,::-1])
