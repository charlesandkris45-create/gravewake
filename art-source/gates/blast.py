# bursts: turbulent fire, dust, frost, soul-light, void and gore, twelve frames each, in few hard colours.  OUT=<folder> python blast.py
import os,numpy as np,cv2
from PIL import Image
OUT=os.environ.get('OUT','.');N=132;F=12
y,x=np.mgrid[0:N,0:N].astype(np.float32);cx,cy=N/2,N*.60
def fbm(s,seed,o=4):
    r=np.random.default_rng(seed);a=1;t=np.zeros((N*2,N*2),np.float32)
    for i in range(o):k=max(2,int(s/2**i));g=r.standard_normal((N*2//k+3,N*2//k+3)).astype(np.float32);t+=a*cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)[:N*2,:N*2];a*=.55
    return t/t.std()
def at(f,X,Y):return cv2.remap(f,(X%(2*N-1)).astype(np.float32),(Y%(2*N-1)).astype(np.float32),cv2.INTER_LINEAR)
def rgb(*L):return np.array([[int(h[i:i+2],16) for i in(1,3,5)] for h in L],np.float32)
#            smoke dark -> hot
RAMP=dict(fire=rgb('#120d0c','#241815','#4a2415','#8a3a12','#c8641c','#eaa040','#fbe0a0'),dust=rgb('#1c1713','#2e2620','#463a30','#5e5042','#786856','#93826c','#ad9c84'),frost=rgb('#16202c','#26384a','#40586e','#647f94','#8fa9ba','#bccfda','#eaf4f8'),
 soul=rgb('#07130f','#0f261e','#1b4a3a','#2c7a5e','#4fae8a','#93d8ba','#dcf8ea'),void_=rgb('#0e0812','#1d1024','#381a42','#5c2866','#8a3f8e','#b970ae','#ecc6dc'),gore=rgb('#120606','#260a0a','#420f0e','#641714','#86241c','#a63e30','#c87860'),bile=rgb('#0e1207','#1e260c','#364310','#566a16','#7c9220','#a8b83c','#dce29a'))
sheet=np.zeros((N*len(RAMP),N*F,4),np.uint8)
for j,(name,C) in enumerate(RAMP.items()):
    a,b,c=fbm(40,j*3+1,2),fbm(17,j*3+2,2),fbm(8,j*3+3,2);wet=name in('gore','bile');rng=np.random.default_rng(j);dr=[(rng.uniform(0,6.28),rng.uniform(.5,1.25),rng.uniform(1.5,4.5),rng.uniform(.4,1.)) for _ in range(46 if wet else 26)]
    for f in range(F):
        q=(f+.6)/F;rise=0 if wet else q*20;dx,dy=x-cx,(y-cy+rise)/.82;w1=at(a,x+f*1.5,y+f*4+rise);w2=at(b,x-f*2,y+f*5+rise);w3=at(c,x+f,y+f*3+rise);d=np.hypot(dx+w1*2.5+w2*1.5,dy+w2*2.5);ang=np.arctan2(dy,dx);R=N*.40*(1-(1-min(1,q*1.9))**2.6)+4
        puff=1+.10*np.sin(ang*5+j)+.08*np.sin(ang*9+j*2+f*.2)+(.22*np.abs(np.sin(ang*6.5+j)) if wet else 0);u=d/(R*puff);body=1-u**2.2
        # billows: round lumps lit from above, not lace
        lump=np.clip(.5+.30*w2+.16*w3,0,1);gone=np.clip((q-.36)/.62,0,1);den=body*1.0+.16*w2+.10*w3-gone*(1.15-.35*lump)-np.clip(q-.2,0,1)*np.clip(.62-u,0,1)*1.1;core=np.clip(1-u*1.15,0,1)*(1-q)**1.1;shade=np.clip(.5-.45*dy/max(R,1)-.22*dx/max(R,1),0,1)
        v=(core*1.15+lump*.55*(1-q)+shade*.10 if name=='fire' else lump*.42+shade*.42*(1-.45*q)+core*.35)-(.10 if wet else 0);v=np.clip(v,0,.999);m=den>.06;im=C[(v*len(C)).astype(int)];al=np.where(m,255,0).astype(np.uint8)
        for t,sp,r,hgt in dr:
            D=R*(sp*(.55+q*.75));X=cx+np.cos(t)*D;Y=cy+np.sin(t)*D*.7-hgt*N*.42*4*q*(1-q)*(1.2 if wet else .8);rr=r*(1-q*.7)
            if rr>.8 and q<.92:k=np.hypot(x-X,y-Y)<rr;im[k]=C[min(6,int((1-q)*5)+(1 if wet else 2))] if name=='fire' else C[2+int(3*(1-q))];al[k]=255
        e=(al>0)&~cv2.erode((al>0).astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool);im[e]=im[e]*.55
        sheet[j*N:j*N+N,f*N:f*N+N]=np.dstack([im,al]).astype(np.uint8)
Image.fromarray(sheet).save(OUT+'/blast.png');print(sheet.shape)
