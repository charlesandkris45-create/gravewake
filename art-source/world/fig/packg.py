from r7 import *;import json,os,sys;from PIL import Image
SZ={'varkhul':(95,300,300),'silith':(112,360,300),'ignar':(98,330,330),'morveth':(90,300,310),'maw':(105,350,330),'waker':(92,290,290)}
G={'varkhul':1.25,'silith':1.45,'ignar':1.15,'morveth':1.3,'maw':1.4,'waker':1.5}
for n in (sys.argv[1:] or GREAT):
    k,Q=GREAT[n];S1,W0,H0c=SZ[n];jobs=[];tags=[]
    for a,L in Q.items():
        for i,q in enumerate(L):
            for d in range(8):jobs.append((q,d*45,22,k,W0,H0c,S1,2));tags.append((a,i,d))
    F=many(jobs);ox,oy=W0//2,int(H0c*.9);bb=[cv2.boundingRect(f[...,3]) for f in F]
    cut=sum(x==0 or y==0 or x+w==W0 or y+h==H0c for x,y,w,h in bb)
    SW=2048;X=Y=h=0;pl={}
    for j in sorted(range(len(F)),key=lambda j:-bb[j][3]):
        x,y,w,hh=bb[j]
        if X+w+1>SW:X=0;Y+=h+1;h=0
        pl[j]=(X,Y);X+=w+1;h=max(h,hh)
    S0=np.zeros((Y+h,SW,4),np.uint8);out={}
    for j,(a,i,d) in enumerate(tags):
        x,y,w,hh=bb[j];X,Y=pl[j];c=F[j][y:y+hh,x:x+w].copy();c[...,:3]=255*(1-(1-c[...,:3]/255.)**G[n]);S0[Y:Y+hh,X:X+w]=c;L=out.setdefault(n+'_'+a,[])
        while len(L)<=i:L.append([])
        L[i].append([X,Y,w,hh,ox-x,oy-y])
    Image.fromarray(S0).save(f'g_{n}.webp',quality=82,alpha_quality=100,method=5);json.dump(out,open(f'g_{n}.json','w'),separators=(',',':'));print(n,S0.shape,os.path.getsize(f'g_{n}.webp'),'touching edge',cut,out[n+'_idle'][0][1],flush=True)
