# a whirl of dust round somebody who spins: the top row is what is behind him, the lower one what is before him.   python3 dust.py out.webp
import cv2,numpy as np,sys
from PIL import Image
W,H,N=264,190,12;g=np.random.default_rng(7);cx,y1,y0=W/2,H-22,46;TW,TH=512,96
def tex(sx,sy,s):# goes round without a seam
    n=np.random.default_rng(s).random((TH,TW)).astype(np.float32);n=np.concatenate([n,n,n],1);n=cv2.GaussianBlur(n,(0,0),sigmaX=sx,sigmaY=sy)[:,TW:2*TW];return (n-n.mean())/n.std()
D=.7*tex(24,4,1)+.8*tex(12,2.0,2)+.8*tex(5,1.3,3);D/=D.std();F_=tex(14,1.2,4)
def at(T,u,v):
    a=np.floor(u).astype(int);q=(u-a);b=int(v);return T[b][a%TW]*(1-q)+T[b][(a+1)%TW]*q
Y,X=np.mgrid[0:H,0:W].astype(np.float32);S=np.zeros((H*2,W*N,4),np.uint8);K=54
pal=np.array([(38,24,14),(84,52,27),(142,90,46),(196,134,72),(232,182,118)],np.float32)
for f in range(N):
    A=[np.zeros((H,W),np.float32) for _ in(0,1)];C=[np.zeros((H,W,3),np.float32) for _ in(0,1)]
    for j in range(K):
        h=j/(K-1);wob=5*np.sin(h*5+2*np.pi*f/N)*h;r=22+84*h**1.35;yy=y1-(y1-y0)*h;dx,dy=X-cx-wob,(Y-yy)/.36;R=np.hypot(dx,dy);th=np.arctan2(dy,dx);sig=5.5+8*h
        rot=(2 if h<.4 else 1)*f/N;u=((th/(2*np.pi)-rot+h*.55)%1)*TW;d=at(D,u,h*(TH-1));l=at(F_,u,h*(TH-1))
        a=np.exp(-((R-r-d*3.4)/sig)**2)*np.clip(.42+.36*d,0,1.2)*(1-.72*h**2.5)*min(1,h*9+.35)*.17;t=np.clip(1.5+.75*l+.8*h+.35*d,0,3.99);k=t.astype(int);c=pal[k]*(1-t+k)[...,None]+pal[np.minimum(k+1,4)]*(t-k)[...,None]
        for s in(0,1):
            m=a*np.clip((dy if s else -dy)/6+.5,0,1);A[s]=A[s]+m*(1-A[s]);C[s]=C[s]*(1-m[...,None])+c*(1.08 if s else .74)*m[...,None]
    for s in(0,1):S[s*H:s*H+H,f*W:f*W+W]=np.dstack([np.clip(C[s]/np.maximum(A[s],.01)[...,None],0,255),np.clip(A[s]*(1.1 if s else 1.6),0,.94)*255]).astype(np.uint8)
Image.fromarray(S).save(sys.argv[1],quality=62,alpha_quality=60,method=6);v=Image.new('RGB',(W*4,H*2),(48,52,60));im=Image.fromarray(S)
for k in range(4):
    for l in(0,1):t=im.crop((k*3*W,l*H,k*3*W+W,l*H+H));v.paste(t,(k*W,0),t);v.paste(t,(k*W,H),t) if l else None
v.save('/tmp/dust.png')
