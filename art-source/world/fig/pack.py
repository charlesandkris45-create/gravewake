from r import *;import json;from PIL import Image
N=16;jobs=[];tags=[]
for a,L in A.items():
    for i,q in enumerate(L):
        for d in range(N):jobs.append((q,d*360/N));tags.append((a,i,d))
F=many(jobs)
ox,oy=W//2,int(H*.9);rects=[];X=Y=h=0;SW=2048;order=sorted(range(len(F)),key=lambda k:0);place={}
bb=[cv2.boundingRect(f[...,3]) for f in F]
for k in sorted(range(len(F)),key=lambda k:-bb[k][3]):
    x,y,w,hh=bb[k]
    if X+w+1>SW:X=0;Y+=h+1;h=0
    place[k]=(X,Y);X+=w+1;h=max(h,hh)
S0=np.zeros((Y+h,SW,4),np.uint8)
out={a:[[None]*N for _ in L] for a,L in A.items()}
for k,(a,i,d) in enumerate(tags):
    x,y,w,hh=bb[k];X,Y=place[k];S0[Y:Y+hh,X:X+w]=F[k][y:y+hh,x:x+w];out[a][i][d]=[X,Y,w,hh,ox-x,oy-y]
im=Image.fromarray(S0);im.save('pal.webp',quality=88,alpha_quality=100,method=6,exact=False);json.dump(out,open('pal.json','w'),separators=(',',':'))
import os;print(S0.shape,os.path.getsize('pal.webp'),len(F))
c=Image.new('RGB',(W*8,H*4),'#46505a')
for j,k in enumerate([i for i,t in enumerate(tags) if t[0]=='idle' and t[1]==0]+[i for i,t in enumerate(tags) if t[0]=='die' and t[2]%4==2]+[i for i,t in enumerate(tags) if t[0]=='atk' and t[2]==9]):
    f=Image.fromarray(F[k]);c.paste(f,((j%8)*W,(j//8)*H),f)
c.save('/home/claude/z.png')
