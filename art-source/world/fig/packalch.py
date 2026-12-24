import sys;sys.path.insert(0,'/tmp')
from r10 import *;from look import al,Z;import json;from PIL import Image
J=[(al(i),d*45,24,48,118,118,46,3) for i in range(4) for d in range(8)]+[(Z(),0,30,49,160,130,49,3)]
F=many(J);X=Y=h=0;pl=[];SW=1024
for f in F:
    x,y,w,hh=cv2.boundingRect(f[...,3])
    if X+w+1>SW:X=0;Y+=h+1;h=0
    pl.append((X,Y,x,y,w,hh));X+=w+1;h=max(h,hh)
S=np.zeros((Y+h,SW,4),np.uint8);L=[]
for k,(f,(X,Y,x,y,w,hh)) in enumerate(zip(F,pl)):
    c=f[y:y+hh,x:x+w].copy();c[...,:3]=255*(1-(1-c[...,:3]/255.)**(1.5 if k<32 else 1.4));S[Y:Y+hh,X:X+w]=c;W,H=(118,118) if k<32 else (160,130);L.append([X,Y,w,hh,W//2-x,int(H*.9)-y])
Image.fromarray(S).save('alch.webp',quality=90,alpha_quality=100,method=6);json.dump({'idle':[L[i*8:i*8+8] for i in range(4)],'stall':L[32]},open('alch.json','w'),separators=(',',':'));print(S.shape,os.path.getsize('alch.webp'),L[32])
