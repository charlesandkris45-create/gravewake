import sys;sys.path.insert(0,'/tmp')
import numpy as np,cv2;from PIL import Image
from icons3 import R3,Z,shot,pix
im=np.array(Image.open('town2.webp').convert('RGB'));X0,Y0,X1,Y1=248,125,468,180
s=im[Y0:Y1,X0:X1].copy();dark=np.array([12,10,14],np.uint8)
def blank(x0,y0,x1,y1):
    r=np.random.default_rng(1).integers(-2,3,(y1-y0,x1-x0,1));s[y0-Y0:y1-Y0,x0-X0:x1-X0]=np.clip(dark+r,0,255)
blank(321,141,455,164);blank(266,136,316,171)
G={'L':(337,347,144),'A':(349,360,144),'C':(363,372,144),'S':(388,397,144),'M':(400,413,144),'I':(416,422,144),'T':(425,435,144),'H':(438,449,144),'E':(1088,1097,175)}
x=324
for ch in'ALCHEMIST':
    a,b,y=G[ch];c=im[y:y+17,a-1:b+1];s[y*0+144-Y0:144-Y0+17,x-1-X0:x-1-X0+c.shape[1]]=np.maximum(c,dark);x+=b-a+3.6;x=int(round(x))
# the flask, in the same bronze as the others
f=cv2.resize(shot(Z(),0,10,71+14,200,240,300,2),(1,1)) if 0 else None
ic=Image.new('L',(34*4,34*4),0)
from PIL import ImageDraw
d=ImageDraw.Draw(ic);q=lambda *v:[k*4 for k in v]
d.rectangle(q(14,3,20,14),fill=200);d.rectangle(q(12,2,22,4.5),fill=255);d.polygon([(56,52),(80,52),(116,116),(112,126),(24,126),(20,116)],fill=170);d.polygon([(44,84),(92,84),(112,117),(108,121),(28,121),(24,117)],fill=90)
for u,v,r in((13,25,2.2),(20,27,1.6),(17,22.5,1.3)):d.ellipse(q(u-r,v-r,u+r,v+r),fill=60)
d.line(q(15.5,14,9,26),fill=250,width=5);ic=np.array(ic.resize((34,34),Image.BOX)).astype(np.float32)/255
col=lambda v:np.stack([np.interp(v,[0,.2,.38,.66,.8,1],k) for k in([12,40,96,176,214,250],[10,120,168,136,176,232],[14,40,60,92,120,190])],-1)
m=ic>.12;h=s[137-Y0:171-Y0,274-X0:308-X0];h[m]=col(ic)[m].astype(np.uint8)
o=np.dstack([s,np.full(s.shape[:2],255,np.uint8)])
# cut corners as the frame does: drop what lies outside the frame line
g=s.max(-1);H,W=g.shape;lines=np.zeros((H,W),np.uint8)
mask=np.zeros((H,W),np.uint8);cv2.fillPoly(mask,[np.array([(1,8),(14,1),(68,1),(71,7),(212,7),(218,12),(218,43),(212,47),(71,47),(68,54),(14,54),(1,47)],np.int32)],1);o[mask==0]=0
Image.fromarray(o).save('sign.webp',lossless=True,method=6);Image.fromarray(o).resize((W*4,H*4),0).save('/tmp/sg2.png')
