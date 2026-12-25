# portraits of the people who have something to say, from the same figures that walk about
import os
here=os.path.dirname(os.path.abspath(__file__));src=open(here+'/r.py').read();src=src[:src.index('from math')].replace('/home/claude/fig/k',os.environ.get('K9','./k'));exec(src)
from PIL import Image
Z=int(os.environ.get('PX','112'))
for n,k,c in (('woman',4,(38,46,34)),('man',5,(48,40,28)),('elder',6,(50,38,28)),('guard',7,(28,36,52))):
    f=many([(pose(srp=5,srr=10,er=14,slp=5 if k!=4 else 20,el=14 if k!=4 else 60,wp=0,head=-4 if k!=6 else 6),334,13,k,300,560,232,4)])[0];y0=np.where(f[...,3].any(1))[0][0]-8;xs=np.where(f[y0+10:y0+60,:,3].any(0))[0];x0=int(xs.mean())-Z//2;g0=f[y0:y0+Z,x0:x0+Z]
    y,x=np.mgrid[0:Z,0:Z];r=np.random.default_rng(k);b=np.kron(r.random((Z//8,Z//8)),np.ones((8,8)))*.14;g=(np.clip(1.15-np.hypot(x-Z*.3,y-Z*.28)/(Z*.8),.14,1)+b)[...,None]*np.array(c)*1.35;m=g0[...,3:]/255.;o=g*(1-m)+255*(1-(1-g0[...,:3]/255.)**1.3)*m;o=np.round(o/9)*9
    Image.fromarray(o.clip(0,255).astype(np.uint8)).resize((Z*2,Z*2),Image.NEAREST).save(here+f'/face_{n}.webp',lossless=True);print(n,os.path.getsize(here+f'/face_{n}.webp'),flush=True)
