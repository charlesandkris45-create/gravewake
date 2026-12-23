import sys;from r import *;import json,os;from PIL import Image
n=sys.argv[1];N=16
if n=='ang':k=13;Q={'idle':[pose(fl=f*6.2832/6) for f in range(6)]};w,h=264,250;N=8
else:k,Q=HERO[n];w,h=216,200
jobs=[];tags=[]
for a,L in Q.items():
    for i,q in enumerate(L):
        for d in range(N):jobs.append((q,d*360/N,20 if n=='ang' else 24,k,w,h,66,3));tags.append((a,i,d))
F=many(jobs);ox,oy=w//2,int(h*.9);bb=[cv2.boundingRect(f[...,3]) for f in F];SW=2048;X=Y=H0=0;pl={}
for j in sorted(range(len(F)),key=lambda j:-bb[j][3]):
    x,y,ww,hh=bb[j]
    if X+ww+1>SW:X=0;Y+=H0+1;H0=0
    pl[j]=(X,Y);X+=ww+1;H0=max(H0,hh)
S0=np.zeros((Y+H0,SW,4),np.uint8);out={a:[[None]*N for _ in L] for a,L in Q.items()}
g=1.22 if n in('sor','nec') else 1.12
for j,(a,i,d) in enumerate(tags):
    x,y,ww,hh=bb[j];X,Y=pl[j];c=F[j][y:y+hh,x:x+ww].copy();c[...,:3]=255*(1-(1-c[...,:3]/255.)**g);S0[Y:Y+hh,X:X+ww]=c;out[a][i][d]=[X,Y,ww,hh,ox-x,oy-y]
Image.fromarray(S0).save(n+'.webp',quality=86,alpha_quality=100,method=6);json.dump(out,open(n+'.json','w'),separators=(',',':'));print(n,S0.shape,os.path.getsize(n+'.webp'))
