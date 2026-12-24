import re,json,os
from r7 import *;from PIL import Image
src=open('packg.py').read();exec('\n'.join(l for l in src.split('\n') if l.startswith(('SZ=','G='))))
for n,(k,Q) in GREAT.items():
    S1,W0,H0=SZ[n];J=json.load(open(f'gold/g_{n}.json'));A=np.array(Image.open(f'gold/g_{n}.webp').convert('RGBA'));ox,oy=W0//2,int(H0*.9);W2,H2=W0+160,H0+160;C=[];bad=[]
    for a in Q:
        for i,q in enumerate(Q[a]):
            for d in range(8):
                r=J[n+'_'+a][i][d];X,Y,w,h,fx,fy=r;x,y=ox-fx,oy-fy
                if x==0 or y==0 or x+w==W0 or y+h==H0:bad.append((len(C),q,d))
                C.append([(n+'_'+a,i,d),A[Y:Y+h,X:X+w].copy(),fx,fy])
    left=0
    for (j,q,d),f in zip(bad,many([(q,d*45,22,k,W2,H2,S1,2) for _,q,d in bad])):
        x,y,w,h=cv2.boundingRect(f[...,3]);left+=x==0 or y==0 or x+w==W2 or y+h==H2;c=f[y:y+h,x:x+w].copy();c[...,:3]=255*(1-(1-c[...,:3]/255.)**G[n]);C[j][1:]=[c,W2//2-x,int(H2*.9)-y]
    SW=2048;X=Y=h=0;pl={}
    for j in sorted(range(len(C)),key=lambda j:-C[j][1].shape[0]):
        hh,w=C[j][1].shape[:2]
        if X+w+1>SW:X=0;Y+=h+1;h=0
        pl[j]=(X,Y);X+=w+1;h=max(h,hh)
    S0=np.zeros((Y+h,SW,4),np.uint8);out={}
    for j,((a,i,d),c,fx,fy) in enumerate(C):
        X,Y=pl[j];hh,w=c.shape[:2];S0[Y:Y+hh,X:X+w]=c;L=out.setdefault(a,[])
        while len(L)<=i:L.append([])
        L[i].append([X,Y,w,hh,int(fx),int(fy)])
    Image.fromarray(S0).save(f'g_{n}.webp',quality=84,alpha_quality=100,method=5);json.dump(out,open(f'g_{n}.json','w'),separators=(',',':'));print(n,S0.shape,os.path.getsize(f'g_{n}.webp'),'fixed',len(bad),'still cut',left,flush=True)
