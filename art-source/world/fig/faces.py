# portraits of the people who have something to say, from the same figures that walk about
import os
here=os.path.dirname(os.path.abspath(__file__));src=open(here+'/r.py').read();src=src[:src.index('from math')].replace('/home/claude/fig/k',os.environ.get('K9','./k'));exec(src)
from PIL import Image
for n,k,c in(('woman',4,(40,52,34)),('man',5,(48,42,28)),('elder',6,(52,40,28)),('guard',7,(30,38,56)),('sexton',95,(28,60,44))):
    z=k==95;f=many([(pose(srp=5,srr=10,er=14,slp=5,el=14,wp=0),336,10,k,440,1240 if z else 1200,430 if z else 590,2)])[0];y0=max(0,np.where(f[...,3].any(1))[0][0]-(0 if z else 34));f=f[y0:y0+440];H=f.shape[0]
    y,x=np.mgrid[0:H,0:440];g=np.clip(1.15-np.hypot(x-150,y-130)/330,.12,1)[...,None]*np.array(c)*1.5;m=f[...,3:]/255.;o=g*(1-m)+255*(1-(1-f[...,:3]/255.)**1.25)*m;Image.fromarray(o.clip(0,255).astype(np.uint8)).resize((220,220),Image.LANCZOS).save(here+f'/face_{n}.webp',quality=80,method=6);print(n,os.path.getsize(here+f'/face_{n}.webp'))
