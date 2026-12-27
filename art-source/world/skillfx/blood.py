# blood: 14 pictures of a body bursting (one row), and under them three pools of it lying on the ground.   python3 blood.py out.webp
import cv2,numpy as np,sys
from PIL import Image
W,H,N=240,200,14;S=2;g=np.random.default_rng(11)
def shade(F,A0=1.):# a field of drops run together: what is over the edge is wet, thick and lit from the upper left
    h=np.sqrt(np.clip(F-.5,0,3.2));h=cv2.GaussianBlur(h,(0,0),1.5);gy,gx=np.gradient(h*7);n=1/np.sqrt(gx*gx+gy*gy+1);nx,ny=-gx*n,-gy*n
    d=np.clip(nx*-.48+ny*-.62+n*.62,0,1);hv=np.clip(nx*-.30+ny*-.42+n*.86,0,1);sp=hv**42;t=np.clip(h/1.25,0,1)[...,None]
    c=(np.array([128,12,10.])*(1-t)+np.array([74,5,6.])*t)*(.34+.95*d[...,None])+np.array([255,196,180.])*sp[...,None]*.62;a=np.clip((F-.42)/.16,0,1)*A0
    return np.dstack([np.clip(c,0,255),a*255])
def spot(F,x,y,r,q=1.,an=0.):
    R=int(r*3*max(q,1))+2;x0,y0=int(x)-R,int(y)-R;xa,ya,xb,yb=max(x0,0),max(y0,0),min(x0+2*R,F.shape[1]),min(y0+2*R,F.shape[0])
    if xa>=xb or ya>=yb:return
    Y,X=np.mgrid[ya:yb,xa:xb].astype(np.float32);X-=x;Y-=y;u=(X*np.cos(an)+Y*np.sin(an))/q;v=-X*np.sin(an)+Y*np.cos(an);F[ya:yb,xa:xb]+=np.exp(-(u*u+v*v)/(r*r*.72))
J=[]
for j in range(46):
    b=g.uniform(0,6.283);v=g.uniform(45,205);J.append((b,v,g.uniform(60,270),g.uniform(3.4,8.0),g.uniform(.25,.8)))
out=np.zeros((H+130,W*N,4),np.uint8);small=lambda P,w,h:cv2.resize(P.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)
def premul(P):P=P.copy();P[...,:3]*=P[...,3:]/255;return P
def un(P):a=np.maximum(P[...,3:],1);P=P.copy();P[...,:3]=np.clip(P[...,:3]*255/a,0,255);return np.clip(P,0,255).astype(np.uint8)
for f in range(N):
    t=.035+.62*(f/(N-1))**1.12;F=np.zeros((H*S,W*S),np.float32);cx,cy=W*S/2,H*S*.66
    k=max(0,1-t/.34)**.7
    for i in range(16):b=i*2.4;l=(10+t*190)*np.sqrt(i/16);spot(F,cx+np.cos(b)*l*S,cy+(np.sin(b)*l*.7-22*np.sin(min(1,t*3.5)*2.6))*S,(17*k*(.6+.4*((i*.37)%1))+.1)*S*.9)
    for b,v,vz,r,L in J:
        for m in range(12):
            u=m/11;w=1-L*.55*u;tt=t*(1-.06*u);z=vz*w*tt-430*tt*tt
            if z<-6:continue
            rr=r*(1-.55*u)*(1-.30*t/.66)*(1+.35*np.sin(m*2.1+b*3+t*9))
            if t>.30 and (m+int(b*7))%3:rr*=max(0,1-(t-.34)*2.6)
            if rr<.8:continue
            sp=v*w*tt*1.0;X=cx+np.cos(b)*sp*S;Y=cy+(np.sin(b)*sp*.62-z)*S;an=np.arctan2(np.sin(b)*v*.62-(vz-860*tt),np.cos(b)*v);spot(F,X,Y,rr*S,1.7,an)
    P=premul(shade(F,1 if f<N-3 else (N-f)/4.));out[:H,f*W:f*W+W]=un(small(P,W,H))
for i in range(3):
    q=np.random.default_rng(40+i);w,h=210,126;F=np.zeros((h*S,w*S),np.float32)
    for m in range(34):b=q.uniform(0,6.283);l=46*np.sqrt(q.random());spot(F,w*S/2+np.cos(b)*l*S,h*S/2+np.sin(b)*l*.6*S,q.uniform(5,13)*S,1.25)
    for m in range(24):
        b=q.uniform(0,6.283);l0=q.uniform(48,62);n=q.integers(2,6)
        for e in range(n):l=l0+e*q.uniform(4,8);spot(F,w*S/2+np.cos(b)*l*S*1.12,h*S/2+np.sin(b)*l*.6*S,max(1.1,q.uniform(2.2,4.6)*(1-e/n))*S,1.8,np.arctan2(np.sin(b)*.6,np.cos(b)))
    F=np.minimum(F,.78+.10*F);P=shade(F);P[...,:3]*=.74;out[H+2:H+2+h,i*w:i*w+w]=un(small(premul(P),w,h))
im=Image.fromarray(out);im.save(sys.argv[1],quality=78,alpha_quality=90,method=6);v=Image.new('RGB',(W*5,H+130),(52,56,62))
for k in range(5):c=im.crop((k*3*W,0,k*3*W+W,H));v.paste(c,(k*W,0),c)
c=im.crop((0,H,W*5,H+130));v.paste(c,(0,H),c);v.save('/tmp/blood.png')
