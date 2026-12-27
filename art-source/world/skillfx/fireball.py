# a ball of flame that flies to the right, 14 pictures that go round.   python3 fireball.py out.webp
import numpy as np,cv2,sys
from PIL import Image
W,H,N=200,116,14;TW,TH=512,128;cx,cy,r0,L=146,58,29,134
def tex(sx,sy,s):n=np.random.default_rng(s).random((TH,TW));n=np.tile(n,(3,3));n=cv2.GaussianBlur(n,(0,0),sigmaX=sx,sigmaY=sy)[TH:2*TH,TW:2*TW];return (n-n.mean())/n.std()
A=.9*tex(15,8,1)+.8*tex(7.5,4,2)+.55*tex(3.4,2.1,3);A/=A.std();B=tex(22,7,4)
def at(T,u,v):
    a,b=np.floor(u).astype(int),np.floor(v).astype(int);p,q=u-a,v-b;return (T[b%TH,a%TW]*(1-p)+T[b%TH,(a+1)%TW]*p)*(1-q)+(T[(b+1)%TH,a%TW]*(1-p)+T[(b+1)%TH,(a+1)%TW]*p)*q
Y,X=np.mgrid[0:H,0:W].astype(float);S=np.zeros((H,W*N,4),np.uint8)
P=[(0,(0,0,0)),(.16,(58,8,2)),(.34,(166,30,4)),(.54,(240,96,12)),(.74,(255,178,46)),(.90,(255,234,140)),(1.05,(255,252,232))]
for f in range(N):
    k=f/N;sh=k*TW;n=at(A,X*1.5+sh*1,Y*1.5+31*np.sin(2*np.pi*k)*.12);n2=at(B,X*1.2+sh*1,Y*1.1+40);wob=n2*7*np.clip((cx-X)/L,0,1)**.8;y=Y-cy-wob
    u=np.clip((cx-X)/L,0,1.2);R=r0*np.where(X<cx,np.clip(1-u,0,1)**.62*(1+.20*np.sin(u*3.1))*(1+.13*n),1);d=np.where(X<cx,np.abs(y)/np.maximum(R,.6),np.hypot(X-cx,y)/(r0*(1+.07*n)))
    h=.96-.62*d**2.1-.50*u**.9+n*(.115+.12*np.clip(u*2.2,0,1)+.05*np.clip(d-.6,0,1))
    core=np.exp(-((X-cx)**2+(Y-cy)**2)/(r0*.50)**2);h=np.clip(h+.16*core,0,1.05)
    c=np.stack([np.interp(h,[p[0] for p in P],[p[1][j] for p in P]) for j in range(3)],-1);a=np.clip((h-.10)/.26,0,1);S[:,f*W:f*W+W]=np.dstack([c,a*255]).astype(np.uint8)
Image.fromarray(S).save(sys.argv[1],quality=76,alpha_quality=80,method=6);v=Image.new('RGB',(W*4,H),(48,52,60));im=Image.fromarray(S)
for j in range(4):t=im.crop((j*3*W,0,j*3*W+W,H));v.paste(t,(j*W,0),t)
v.save('/tmp/fb.png')
