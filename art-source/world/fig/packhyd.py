# the three hydras: renders every pose from 8 sides and lays them on their own sheet, hyd.webp + hyd.json
# build first:  gcc -O3 -ffast-math -w -o k k.c -lm   (K9 points at it)
import os,json,sys
here=os.path.dirname(os.path.abspath(__file__));src=open(here+'/r.py').read();src=src[:src.index('from math')].replace('/home/claude/fig/k',os.environ.get('K9','./k'));exec(src)
from math import pi,cos
from PIL import Image
IDL=[pose(bob=0,lean=0,spread=5+1.5*(1-cos(2*pi*i/9)),fl=2*pi*i/9,head=0) for i in range(9)];ATK=[pose(lean=-14,spread=16,fl=.4),pose(lean=30,spread=34,fl=1.0)]
W0,H0c,S1=210,220,62;jobs=[];tags=[]
for n,k in(('hf',61),('hi',62),('hl',63)):
    for a,L in(('idle',IDL),('atk',ATK)):
        for i,q in enumerate(L):
            for d in range(8):jobs.append((q,d*45,22,k,W0,H0c,S1,3));tags.append((n+'_'+a,i,d))
F=many(jobs);ox,oy=W0//2,int(H0c*.9);bb=[cv2.boundingRect(f[...,3]) for f in F];SW=1536;X=Y=h=0;pl={}
for j in sorted(range(len(F)),key=lambda j:-bb[j][3]):
    x,y,w,hh=bb[j]
    if X+w+1>SW:X=0;Y+=h+1;h=0
    pl[j]=(X,Y);X+=w+1;h=max(h,hh)
S0=np.zeros((Y+h,SW,4),np.uint8);out={};G={'hf':1.35,'hi':1.25,'hl':1.6}
for j,(a,i,d) in enumerate(tags):
    x,y,w,hh=bb[j];X,Y=pl[j];c=F[j][y:y+hh,x:x+w].copy();c[...,:3]=255*(1-(1-c[...,:3]/255.)**G[a.split('_')[0]]);S0[Y:Y+hh,X:X+w]=c;L=out.setdefault(a,[])
    while len(L)<=i:L.append([])
    L[i].append([X,Y,w,hh,ox-x,oy-y])
Image.fromarray(S0).save(here+'/hyd.webp',quality=86,alpha_quality=100,method=6);json.dump(out,open(here+'/hyd.json','w'),separators=(',',':'));print(S0.shape,os.path.getsize(here+'/hyd.webp'))
