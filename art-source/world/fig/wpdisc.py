# the waypoint in town: the standing ring goes, flat carved stone comes in its place (run after town.py)
import numpy as np,cv2
from PIL import Image
t=cv2.imread('town1.png');o=t.copy();H,W=t.shape[:2]
# paving behind where the ring stood, taken from the open ground just above, in the same slant
def patch(dst,src,poly,f=3):
    x0,y0,x1,y1=dst;dx,dy=src[0]-x0,src[1]-y0;m=np.zeros((H,W),np.float32);cv2.fillPoly(m,[np.array(poly,np.int32)],1);m=cv2.GaussianBlur(m,(0,0),f)[...,None]
    s=np.roll(o,(-dy,-dx),(0,1)).astype(np.float32);t[y0:y1,x0:x1]=(t[y0:y1,x0:x1]*(1-m[y0:y1,x0:x1])+s[y0:y1,x0:x1]*m[y0:y1,x0:x1]).astype(np.uint8)
patch((660,410,850,530),(660,300),[(690,428),(826,424),(832,440),(832,516),(676,516),(684,440)])
# half size, so the new stone has the same chunky pixels
h,w=H//2,W//2;gy,gx=np.mgrid[0:h,0:w].astype(np.float32);cx,cy=757/2,546/2;rng=np.random.default_rng(11)
s=cv2.resize(t,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32);new=s.copy();mask=np.zeros((h,w),np.float32)
def ring(r0,r1,n,lift,base,ph,yo=0):
    global new,mask
    X=(gx-cx);Y=(gy-cy-yo)/.5;r=np.hypot(X,Y);a=(np.arctan2(Y,X)/(2*np.pi)+ph)%1;inr=(r<r1)&(r>=r0);k=np.floor(a*n).astype(int)%n;f=(a*n)%1
    tone=base*(.8+.42*rng.random(n))[k];nz=cv2.resize(rng.random((h//2,w//2)).astype(np.float32),(w,h),interpolation=cv2.INTER_NEAREST);tone=tone*(.86+.28*nz)
    arc=r*2*np.pi/n;ed=np.minimum(f,1-f)*arc;edge=(ed<.8)&(n>1)|(r-r0<.9)&(r0>0)|(r1-r<.9);hi=((r1-r)>.9)&((r1-r)<2.2)&(Y<0)|((r-r0)>.9)&((r-r0)<2.2)&(Y>0)
    col=np.stack([tone*.80,tone*.88,tone*1.0],-1)*(1+.3*hi[...,None]);col=np.where(edge[...,None],np.array([14,11,13],np.float32),col)
    new=np.where(inr[...,None],col,new);mask=np.maximum(mask,inr.astype(np.float32))
R=43
# the drop of its rim, then the top: an outer course, an inner course and a smooth heart
X=gx-cx
for d in range(5,0,-1):
    r=np.hypot(X,(gy-cy-d)/.5);q=(r<R)&(gy>cy);k=(np.floor((np.arctan2((gy-cy-d)/.5,X)/(2*np.pi)%1)*26)%26).astype(int);v=(52+22*np.random.default_rng(3).random(26))[k]*(1.15 if d<2 else .85);new=np.where(q[...,None],np.stack([v*.78,v*.88,v],-1),new);mask=np.maximum(mask,q.astype(np.float32))
r=np.hypot(X,(gy-cy-6)/.5);q=(r<R+.8)&(mask==0)&(gy>cy);new=np.where(q[...,None],10,new);mask=np.maximum(mask,q.astype(np.float32))
ring(35,R,22,0,84,0);ring(0,35,1,0,58,0)
# light from the symbol lies on the stones round it
gl=np.exp(-(np.hypot(X,(gy-cy)/.5)/40)**2)[...,None];new=np.clip(new*(1+gl*np.array([.75,.3,.0],np.float32)),0,255)
big=cv2.resize(new,(W,H),interpolation=cv2.INTER_NEAREST);mb=cv2.resize(mask,(W,H),interpolation=cv2.INTER_NEAREST)
# the two pillars and the crystals stand in front of it
P=np.zeros((H,W),np.uint8)
for pl in ([(618,470),(664,470),(668,560),(692,575),(692,600),(640,600),(615,560)],[(832,466),(884,466),(886,560),(850,585),(822,585),(822,552),(834,548)]):cv2.fillPoly(P,[np.array(pl,np.int32)],1)
mb=(mb*(1-P))[...,None];t=(t*(1-mb)+big*mb).astype(np.uint8)
cv2.imwrite('town2.png',t);Image.open('town2.png').save('town2.webp',quality=92,method=6)
Image.open('town2.png').crop((560,390,960,690)).resize((1200,900),0).save('/home/claude/z.png')
