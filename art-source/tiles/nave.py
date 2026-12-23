"""Cuts the cathedral and dungeon props into one small atlas (nave.json)."""
from PIL import Image
import numpy as np,io,base64,json,sys
from collections import deque
C=np.array(Image.open('cathedral.png').convert('RGB')).astype(int);P=np.array(Image.open('dungeon-props.png').convert('RGB')).astype(int)
for y in(64,): C[y-2:y+2,0:384]=C[y-6:y-2,0:384]
# close the sheet's dark guide lines with the pixels beside them
for A in(C,C.transpose(1,0,2)):
    for y in range(64,1024,64):
        for d,e in((-1,-2),(0,-2),(1,2)):
            m=A[y+d].sum(1)<95;A[y+d][m]=A[y+e][m]
K={'col':(262,832,303,1023),'col1':(338,832,381,1023),'pew':(3,514,127,574),'pew1':(131,514,253,574),'altar':(514,512,704,704),'alt1':(768,512,832,640),'lect':(838,615,889,703),'desk':(902,640,954,703),'desk1':(705,703,769,767),'organ':(576,769,705,958),'arch':(385,833,512,1023),'chand':(780,770,820,824),'t0':(918,834,938,892),'t1':(980,834,1002,892),'garg':(899,898,959,957),'garg1':(963,898,1021,957),
 'w0':(515,1,575,126),'w1':(579,1,639,126),'w2':(643,1,703,126),'w3':(707,1,767,126),'w4':(771,1,831,126),'w5':(834,1,894,126),'w6':(898,1,958,126),'w7':(962,1,1022,126),'w8':(515,130,575,254),'w9':(579,130,639,254),'wa':(643,130,703,254),'wb':(834,130,894,254),'rose':(706,130,830,252),'pil':(396,2,438,126)}
T={'wall0':(67,2,125,126),'wall1':(131,2,189,126),'wall2':(195,2,253,126),'wall3':(259,2,317,126),'carp':(555,706,662,764),
 **{'f%d'%n:(3+64*c,771+64*r,61+64*c,829+64*r) for n,(c,r) in enumerate([(0,0),(1,0),(2,0),(0,1),(1,1),(3,1),(0,2),(3,2),(0,3),(1,3),(3,3)])},
 **{'x%d'%n:(3+64*c,771+64*r,61+64*c,829+64*r) for n,(c,r) in enumerate([(3,0),(2,1),(1,2),(2,2),(2,3)])}}
PK={'bar0':(556,398,656,540),'bar1':(722,398,820,532),'bar2':(876,404,996,534),'braz':(1158,206,1226,338),'bone0':(714,592,836,716),'bone1':(884,598,1002,716),'rub':(1212,598,1334,716)}
PT={'crate':(49,405,149,530),'crate1':(219,405,319,530),'grate':(387,235,488,334),'spk':(553,53,655,152)}
def cut(t,bg,tol):
    h,w=t.shape[:2];like=np.abs(t-bg).sum(2)<tol;seen=np.zeros((h,w),bool);q=deque([(j,i) for j in range(h) for i in range(w) if(j in(0,h-1)or i in(0,w-1))and like[j,i]])
    for c in q:seen[c]=1
    while q:
        j,i=q.popleft()
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            m,n=j+a,i+b
            if 0<=m<h and 0<=n<w and like[m,n] and not seen[m,n]:seen[m,n]=1;q.append((m,n))
    return seen
pieces=[]
def trim(t,a,k):
    a=a.copy();a[:, :1]=0;a[:,-1:]=0
    ys,xs=np.nonzero(a);pieces.append((k,Image.fromarray(np.dstack([t,a])[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.uint8))))
for k,(x0,y0,x1,y1) in K.items():
    t=C[y0:y1,x0:x1];d=(np.abs(t-np.array([28,33,42])).sum(2)<26)|(t.sum(2)<26)&False
    # the sheet's own dark guide lines go too, when they touch the background
    line=np.zeros(t.shape[:2],bool)
    for y in range(y0,y1):
        if y%64 in(0,1,63):line[y-y0]=1
    for q in range(x0,x1):
        if q%64 in(0,1,63):line[:,q-x0]=1
    t2=t.copy();t2[line&(t.sum(2)<75)]=(28,33,42)
    s=cut(t2,np.array([28,33,42]),30)
    if k=='arch': s|=False
    trim(t,np.where(s,0,255),k)
for k,(x0,y0,x1,y1) in PK.items():
    t=P[y0:y1,x0:x1];s=cut(t,np.array([15,14,20]),24)
    if k.startswith(('bone','rub')):s=np.abs(t-np.array([15,14,20])).sum(2)<30
    im=Image.fromarray(np.dstack([t,np.where(s,0,255)]).astype(np.uint8)).resize(((x1-x0)//2,(y1-y0)//2),Image.NEAREST);n=np.array(im);trim(n[...,:3],n[...,3],k)
for k,(x0,y0,x1,y1) in T.items():pieces.append((k,Image.fromarray(C[y0:y1,x0:x1].astype(np.uint8)).convert('RGBA')))
for k,(x0,y0,x1,y1) in PT.items():pieces.append((k,Image.fromarray(P[y0:y1,x0:x1].astype(np.uint8)).convert('RGBA').resize(((x1-x0)//2,(y1-y0)//2),Image.NEAREST)))
out={};W=768;at=Image.new('RGBA',(W,1600));X=Y=H=0
for k,q in sorted(pieces,key=lambda q:-q[1].height):
    w,h=q.size
    if X+w+2>W:X=0;Y+=H+2;H=0
    at.paste(q,(X,Y));out[k]=[X,Y,w,h];X+=w+2;H=max(H,h)
at=at.crop((0,0,W,Y+H));o=io.BytesIO();at.save(o,'WEBP',quality=86,alpha_quality=100,method=6)
json.dump({'u':'data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode(),'m':out},open(sys.argv[1]+'/nave.json','w'))
bg=Image.new('RGB',at.size,(200,60,160));bg.paste(at,(0,0),at);bg.save(sys.argv[1]+'/nave.png');print(at.size,len(o.getvalue()))
