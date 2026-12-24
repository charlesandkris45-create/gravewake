from r5 import *;import json,os;from PIL import Image
w,h=400,372;N=16;jobs=[];tags=[]
for a,L in ANG.items():
    for i,q in enumerate(L):
        for d in range(N):jobs.append((q,d*360/N,20,13,w,h,62,3));tags.append((a,i,d))
F=many(jobs);ox,oy=w//2,int(h*.9);bb=[cv2.boundingRect(f[...,3]) for f in F];SW=2048;X=Y=H0=0;pl={}
for j in sorted(range(len(F)),key=lambda j:-bb[j][3]):
    x,y,ww,hh=bb[j]
    if X+ww+1>SW:X=0;Y+=H0+1;H0=0
    pl[j]=(X,Y);X+=ww+1;H0=max(H0,hh)
S0=np.zeros((Y+H0,SW,4),np.uint8);out={a:[[None]*N for _ in L] for a,L in ANG.items()}
for j,(a,i,d) in enumerate(tags):
    x,y,ww,hh=bb[j];X,Y=pl[j];c=F[j][y:y+hh,x:x+ww].copy();c[...,:3]=255*(1-(1-c[...,:3]/255.)**1.12);S0[Y:Y+hh,X:X+ww]=c;out[a][i][d]=[X,Y,ww,hh,ox-x,oy-y]
Image.fromarray(S0).save('ang2.webp',quality=84,alpha_quality=100,method=6);json.dump(out,open('ang2.json','w'),separators=(',',':'));print('ang2',S0.shape,os.path.getsize('ang2.webp'),out['idle'][0][0])
