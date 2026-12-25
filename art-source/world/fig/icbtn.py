# the pictures on the dodge and town portal buttons. Build k first (see packhyd.py), K9 points at it
import os
here=os.path.dirname(os.path.abspath(__file__));src=open(here+'/r.py').read();src=src[:src.index('from math')].replace('/home/claude/fig/k',os.environ.get('K9','./k'));exec(src)
from PIL import Image
N=144;Y,X=np.mgrid[0:N,0:N].astype(np.float32);u=(X-N/2+.5)/(N/2);v=(Y-N/2+.5)/(N/2);r=np.hypot(u,v)
def over(b,f,x,y,al=1.,tint=None):
    h,w=f.shape[:2];x0,y0=max(0,x),max(0,y);x1,y1=min(N,x+w),min(N,y+h);q=f[y0-y:y1-y,x0-x:x1-x].astype(np.float32);a=q[...,3:]/255*al;c=q[...,:3] if tint is None else np.array(tint,np.float32)*(.35+.65*q[...,:3].mean(2,keepdims=True)/150)
    b[y0:y1,x0:x1]=b[y0:y1,x0:x1]*(1-a)+np.minimum(c,255)*a
def gam(f,g,m=1.):
    o=f.copy();o[...,:3]=np.clip(255*(1-(1-f[...,:3]/255.)**g)*m,0,255);return o
def crop(f):
    x,y,w,h=cv2.boundingRect(f[...,3]);return f[y:y+h,x:x+w]
def save(b,n):
    b=np.clip(b*np.clip(1.25-.55*r**3,0,1)[...,None],0,255).astype(np.uint8);Image.fromarray(b).save(here+f'/{n}.webp',quality=90,method=6);return b
# ---- dodge: a winged boot in full stride, wind behind it
b=np.array([14,20,34],np.float32)+np.array([44,92,128],np.float32)*(np.clip(1-np.hypot(u-.1,v+.05)/1.15,0,1)**1.5)[...,None]
for i,(cy,x0,x1,w,al) in enumerate([(-.42,-1,.0,.030,.6),(-.2,-1,-.25,.05,.95),(.02,-1,-.12,.035,.7),(.22,-1,-.3,.055,1),(.45,-1,.05,.04,.8),(.66,-.8,.35,.028,.6)]):
    t=np.clip((u-x0)/(x1-x0),0,1);c=cy+.05*np.sin(t*3.6+i)-.08*t;m=np.clip(1-abs(v-c)/(w*(.25+.75*t)),0,1)*(u<x1)*t**.7*al;b+=m[...,None]*np.array([165,225,255],np.float32)
f=shot(pose(),72,12,64,240,240,112,4);f=gam(crop(f),1.6);M=cv2.getRotationMatrix2D((f.shape[1]/2,f.shape[0]/2),-17,1.);p=30;f=cv2.copyMakeBorder(f,p,p,p,p,cv2.BORDER_CONSTANT);M=cv2.getRotationMatrix2D((f.shape[1]/2,f.shape[0]/2),-16,1.);f=cv2.warpAffine(f,M,(f.shape[1],f.shape[0]),flags=cv2.INTER_AREA);f=crop(f);k=124/max(f.shape[:2]);f=cv2.resize(f,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
x=N//2-f.shape[1]//2+6;y=N//2-f.shape[0]//2
for d,a in((-30,.16),(-19,.27),(-9,.4)):over(b,f,x+d,y+2,a,(120,200,255))
sh=np.zeros((N,N),np.float32);sh[y:y+f.shape[0],x:x+f.shape[1]]=f[...,3]/255.;b*=(1-.55*cv2.GaussianBlur(sh,(0,0),4))[...,None];over(b,f,x,y);A=save(b,'ic_dodge')
# ---- town portal: a stone arch with golden light turning in it
b=np.array([20,13,10],np.float32)+np.array([150,86,26],np.float32)*(np.clip(1-r/1.1,0,1)**1.6)[...,None]
f=gam(crop(shot(pose(),0,7,65,220,220,122,4)),1.5);k=126/f.shape[0];f=cv2.resize(f,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);x=N//2-f.shape[1]//2;y=N//2-f.shape[0]//2-1
cx,cy=N/2-.5,N*.53;U=(X-cx)/33;V=(Y-cy)/47;q=np.hypot(U,V);an=np.arctan2(V,U);arms=.5+.5*np.sin(3*an+9*np.sqrt(q+.02)+.6);fine=.5+.5*np.sin(7*an+17*np.sqrt(q+.02));m=np.clip((1.12-q)*7,0,1)
core=np.exp(-(q*2.3)**2);g=np.clip(.2+.62*arms**1.5+.22*fine*arms,0,1)*(1-.25*q)
c=np.stack([95+165*g+150*core,40+150*g**1.35+190*core,8+70*g**2.4+190*core],2);b=b*(1-m[...,None])+c*m[...,None]
over(b,f,x,y);gl=cv2.GaussianBlur(m*(.35+.65*g),(0,0),9);b+=gl[...,None]*np.array([95,56,14],np.float32)*.75
rng=np.random.default_rng(4)
for i in range(16):
    a=rng.uniform(0,6.28);d=rng.uniform(.25,1.15);sx,sy=int(cx+np.cos(a)*33*d),int(cy+np.sin(a)*47*d);z=rng.integers(1,3);b[sy:sy+z,sx:sx+z]=(255,240,190)
B=save(b,'ic_portal')
