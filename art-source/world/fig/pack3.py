from r2 import *;import json,os;from PIL import Image
jobs=[];tags=[]
def add(n,i,d,p,y,k,pt,w,h,S):jobs.append((p,y,pt,k,w,h,S,3));tags.append((n,i,d,w//2,int(h*.9)))
for a,L in SK.items():
    for i,q in enumerate(L):
        for d in range(8):add('sk_'+a,i,d,q,d*45,14,24,170,150,50)
for a,L in RP.items():
    for i,q in enumerate(L):
        for d in range(16):add('rp_'+a,i,d,q,d*22.5,15,20,240,236,66)
T=lambda **q:pose(**dict(dict(twist=0,lean=0,root=0),**q))
Z=dict(w=150,h=170)
for i in range(16):add('hammer',i,0,T(twist=25,lean=i*22.5),0,40,30,150,170,70)
for i in range(16):add('spear',i,0,T(twist=0,lean=90-i*22.5+180),0,41,20,190,210,62)
for i in range(8):add('skull',i,0,T(twist=i*45),0,42,20,110,130,70)
for i in range(8):add('sword',i,0,T(twist=i*45),0,43,14,110,190,78)
for i in range(8):add('meteor',i,0,T(twist=i*45,lean=i*45),0,44,20,110,130,84)
for i in range(16):add('axe',i,0,T(twist=90,lean=0,root=i*22.5) if 0 else T(twist=90,root=i*22.5),0,45,24,190,210,72)
for i in range(8):add('bone',i,0,T(twist=20,lean=i*45),0,46,24,90,110,70)
F=many(jobs);bb=[cv2.boundingRect(f[...,3]) for f in F];SW=2048;X=Y=H0=0;pl={}
for j in sorted(range(len(F)),key=lambda j:-bb[j][3]):
    x,y,ww,hh=bb[j]
    if X+ww+1>SW:X=0;Y+=H0+1;H0=0
    pl[j]=(X,Y);X+=ww+1;H0=max(H0,hh)
S0=np.zeros((Y+H0,SW,4),np.uint8);out={}
for j,(a,i,d,ox,oy) in enumerate(tags):
    x,y,ww,hh=bb[j];X,Y=pl[j];c=F[j][y:y+hh,x:x+ww].copy();c[...,:3]=255*(1-(1-c[...,:3]/255.)**1.2);S0[Y:Y+hh,X:X+ww]=c;L=out.setdefault(a,[])
    while len(L)<=i:L.append([])
    L[i].append([X,Y,ww,hh,ox-x,oy-y])
Image.fromarray(S0).save('fx.webp',quality=86,alpha_quality=100,method=6);json.dump(out,open('fx.json','w'),separators=(',',':'));print('fx',S0.shape,os.path.getsize('fx.webp'))
