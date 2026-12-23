from r import *;import json,os;from PIL import Image
jobs=[];tags=[]
NM={1:'smith',2:'trainer',3:'merchant',4:'woman',5:'man',6:'elder',7:'guard',8:'dog',9:'cat'}
C=118;ox,oy=C//2,int(C*.9)
for k,n in NM.items():
    for i in range(4):
        for d in range(8):jobs.append((fidle(k,i),d*45,24,k,C,C,46,3));tags.append((n+'_idle',i,d))
    for i in range(8):
        for d in range(8):jobs.append((fwalk(k,i),d*45,24,k,C,C,46,3));tags.append((n+'_walk',i,d))
for i in range(8):jobs.append((swing(i/7),78,24,1,C,C,46,3));tags.append(('smith_work',i,0))
for j,n in enumerate(['barrel','chest','rubble','crate','sack']):
    for o in(0,1):jobs.append((pose(root=o),0,34,30+j,C,C,66,4));tags.append((n,o,0))
F=many(jobs);bb=[cv2.boundingRect(f[...,3]) for f in F];SW=1536;X=Y=h=0;pl={}
for k in sorted(range(len(F)),key=lambda k:-bb[k][3]):
    x,y,w,hh=bb[k]
    if X+w+1>SW:X=0;Y+=h+1;h=0
    pl[k]=(X,Y);X+=w+1;h=max(h,hh)
S0=np.zeros((Y+h,SW,4),np.uint8);out={}
for k,(a,i,d) in enumerate(tags):
    x,y,w,hh=bb[k];X,Y=pl[k];S0[Y:Y+hh,X:X+w]=F[k][y:y+hh,x:x+w];L=out.setdefault(a,[])
    while len(L)<=i:L.append([])
    L[i].append([X,Y,w,hh,ox-x,oy-y])
Image.fromarray(S0).save('folk.webp',quality=88,alpha_quality=100,method=6);json.dump(out,open('folk.json','w'),separators=(',',':'));print(S0.shape,os.path.getsize('folk.webp'))
