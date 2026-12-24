from r4 import *;import json,os;from PIL import Image
W0,H0c,S1=196,196,68;jobs=[];tags=[]
for n,(k,Q) in MOB.items():
    for a,L in Q.items():
        for i,q in enumerate(L):
            for d in range(8):jobs.append((q,d*45,22,k,W0,H0c,S1,3));tags.append((n+'_'+a,i,d))
F=many(jobs);ox,oy=W0//2,int(H0c*.9);bb=[cv2.boundingRect(f[...,3]) for f in F];SW=2048;X=Y=h=0;pl={}
for j in sorted(range(len(F)),key=lambda j:-bb[j][3]):
    x,y,w,hh=bb[j]
    if X+w+1>SW:X=0;Y+=h+1;h=0
    pl[j]=(X,Y);X+=w+1;h=max(h,hh)
S0=np.zeros((Y+h,SW,4),np.uint8);out={}
G={'walker':1.35,'scrapper':1.12,'cimp':1.2,'crawler':1.2,'stalker':1.5}
for j,(a,i,d) in enumerate(tags):
    x,y,w,hh=bb[j];X,Y=pl[j];c=F[j][y:y+hh,x:x+w].copy();c[...,:3]=255*(1-(1-c[...,:3]/255.)**G[a.split('_')[0]]);S0[Y:Y+hh,X:X+w]=c;L=out.setdefault(a,[])
    while len(L)<=i:L.append([])
    L[i].append([X,Y,w,hh,ox-x,oy-y])
Image.fromarray(S0).save('mob.webp',quality=86,alpha_quality=100,method=6);json.dump(out,open('mob.json','w'),separators=(',',':'));print('mob',S0.shape,os.path.getsize('mob.webp'),{n:out[n+'_idle'][0][1][3] for n in MOB})
