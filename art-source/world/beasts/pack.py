# lays one monster's pictures on a sheet: ../fig/bst_<name>.webp + .json     OUT=<folder beasts.py wrote to> python3 pack.py golem imp ...
import os,sys,json
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__));src=open(here+'/bodies.py').read()
import re
A=[('idle',0,4),('walk',4,10),('atk',10,13),('die',13,15)]
for w in sys.argv[1:]:
    W,H,foot=[float(v) for v in re.search(r"LIGHT\['%s'\]=.*?,(\d+),(\d+),(\.\d+)\)\n"%w,src).groups()];F=[]
    for a,i0,i1 in A:
        for f in range(i0,i1):
            for d in range(8):im=Image.open(f"{os.environ['OUT']}/{w}_{f:02d}_{d}.png");b=im.getbbox();F.append((a,f-i0,d,im.crop(b),b))
    SW=1600;x=y=r=0;pl=[]
    for q in sorted(F,key=lambda q:-q[3].height):
        if x+q[3].width+1>SW:x=0;y+=r+1;r=0
        pl.append((q,x,y));x+=q[3].width+1;r=max(r,q[3].height)
    S=Image.new('RGBA',(SW,y+r));O={}
    for(a,f,d,im,b),X,Y in pl:
        S.paste(im,(X,Y));L=O.setdefault(w+'_'+a,[]);
        while len(L)<=f:L.append([0]*8)
        L[f][d]=[X,Y,im.width,im.height,round(W/2)-b[0],round(H*(1-foot))-b[1]]
    if w in('ash','hound'):# they walk on black ground
        import numpy as np;a=np.asarray(S).astype(np.float32);a[...,:3]=255*(1-(1-a[...,:3]/255)**1.7);S=Image.fromarray(a.astype(np.uint8))
    S.save(here+f'/../fig/bst_{w}.webp',quality=82,alpha_quality=95,method=6);json.dump(O,open(here+f'/../fig/bst_{w}.json','w'),separators=(',',':'));print(w,S.size,os.path.getsize(here+f'/../fig/bst_{w}.webp'))
