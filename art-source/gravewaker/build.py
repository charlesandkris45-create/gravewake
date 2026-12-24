# the Gravewaker's three phases: cut from the reference art, then moved a little for every frame. Writes p1..p3.webp
# a sheet is 4 x 2 cells of 440: six frames standing, one drawing back, one striking
import cv2,numpy as np,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));N=440
B=[('phase1.jpg',20,1094),('phase2.jpg',24,1100),('phase3.jpg',0,1078)]
def cut(f,a,b):
    im=cv2.imread(f'{H}/{f}')[a:b].astype(np.float32);L=im.max(2);g=cv2.GaussianBlur(L,(0,0),1.)
    cl=cv2.morphologyEx((g>24).astype(np.uint8),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))
    h,w=cl.shape;fl=np.pad(1-cl,1,constant_values=1).astype(np.uint8);cv2.floodFill(fl,np.zeros((h+4,w+4),np.uint8),(0,0),2)
    body=1-(fl==2)[1:-1,1:-1].astype(np.float32);body=cv2.GaussianBlur(cv2.erode(body,np.ones((3,3))),(0,0),1.2)
    hole=np.clip((cv2.GaussianBlur(L,(0,0),9)-3)/9,0,1);body*=.12+.88*hole            # wide black gaps let the ground through
    al=np.maximum(body,np.clip((g-14)/40,0,1));edge=np.ones_like(al);r=10
    for k in range(r): edge[:,k]*=k/r;edge[:,-1-k]*=k/r
    im=np.clip(im*1.2+5*body[...,None],0,255);s=int(max(h,w)*1.045);o=np.zeros((s,s,4),np.float32);y=s-h-int(s*.006);x=(s-w)//2
    o[y:y+h,x:x+w,:3]=im*(al*edge)[...,None];o[y:y+h,x:x+w,3]=al*edge*255;return cv2.resize(o,(N,N),interpolation=cv2.INTER_AREA)
Y,X=np.mgrid[0:N,0:N].astype(np.float32);u=X/N*2-1;v=Y/N;rng=np.random.default_rng(3)
NZ=[cv2.resize(rng.standard_normal((28,28)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC) for _ in range(4)]
def frame(im,ph,t,k):
    s=np.sin(t);dx=np.zeros((N,N),np.float32);dy=dx.copy();low=np.clip((v-.45)/.55,0,1)
    if ph<3: dx+=(6*np.sin(t+v*7+u*2))*low*np.clip(1.15-abs(u)*.3,0,1)                      # robes
    dy+=(1-v)*3.2*s                                                                         # breath
    if ph>1:
        W=np.clip((abs(u)-.36)/.64,0,1)*np.clip((.95-v)*4,0,1);dy+=W*(15 if ph==2 else 9)*np.sin(t+.5);dx+=np.sign(u)*W*(9 if ph==2 else 5)*np.cos(t)
    red=np.clip((im[...,2]-im[...,1]*1.5-24)/90,0,1);red=cv2.GaussianBlur(red,(0,0),2.5)
    c,q=np.cos(t),np.sin(t);dx+=red*2.6*(NZ[0]*c+NZ[1]*q);dy+=red*3.4*(NZ[2]*c+NZ[3]*q)
    if k==1: dy+=(1-v)*-9;dx+=u*-7*(1-v)
    if k==2: dy+=(1-v)*20;dx+=u*13*(1-v)
    o=cv2.remap(im,X-dx,Y-dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    fl=(1.02+.1*np.sin(t*1+NZ[0]*2))+(.28 if k==1 else .42 if k==2 else 0);g=1+red[...,None]*(fl[...,None]-1)
    o[...,:3]=np.minimum(o[...,:3]*g,255);return o
if __name__=='__main__':
  for i,b in enumerate(B):
    im=cut(*b);S=np.zeros((N*2,N*4,4),np.uint8)
    for j in range(8):
        k=0 if j<6 else j-5;o=frame(im,i+1,2*np.pi*j/6 if j<6 else 1.2,k);a=o[...,3:]/255;c=np.clip(o[...,:3]/np.maximum(a,.02),0,255);y,x=divmod(j,4);S[y*N:y*N+N,x*N:x*N+N]=np.dstack([c[...,::-1],o[...,3]]).astype(np.uint8)
    S[S[...,3]<6]=0;Image.fromarray(S).save(f'{H}/p{i+1}.webp',quality=80,alpha_quality=88,method=6);print(i+1,os.path.getsize(f'{H}/p{i+1}.webp'))
