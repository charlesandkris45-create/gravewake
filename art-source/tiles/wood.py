"""Cuts the trees, rocks and ground textures out of grass-forest-water.png into one small atlas (wood.json)."""
from PIL import Image
import numpy as np,io,base64,json,sys
from collections import deque
im=np.array(Image.open('grass-forest-water.png').convert('RGB')).astype(int)
B={'dead0':(893,52,983,170),'dead1':(986,54,1078,170),'pine':(1081,50,1175,170),'oak':(1175,50,1270,170),'elm':(1271,50,1366,170),'snag':(908,175,968,251),'thorn':(985,177,1078,251),'bush':(1084,180,1172,251),'stump':(1181,186,1269,250),'log0':(886,260,981,326),'log1':(983,260,1079,326),'stump1':(888,352,978,416),'log2':(983,350,1078,416),'dead2':(14,316,101,417),'dead3':(110,316,200,417),'rock0':(689,498,782,578),'rock1':(788,480,879,578),'rock2':(886,514,976,578),'rock3':(980,488,1075,575),'moss0':(1078,476,1173,578),'moss1':(1174,478,1269,578),'slab':(1094,662,1174,730),'slab1':(1174,662,1228,700)}
T={'g0':(126,70,186,122),'g1':(30,70,88,122),'cl':(120,166,190,228),'cl1':(216,166,286,236),'dirt':(506,190,562,220),'cob':(700,86,780,142),'wat':(332,650,368,740),'mar':(410,650,486,738)}
out={};W=512;at=Image.new('RGBA',(W,1200));X=Y=H=0
def put(k,q):
    global X,Y,H
    w,h=q.size
    if X+w+2>W: X=0;Y+=H+2;H=0
    at.paste(q,(X,Y));out[k]=[X,Y,w,h];X+=w+2;H=max(H,h)
for k,(x0,y0,x1,y1) in sorted(B.items(),key=lambda q:q[1][1]-q[1][3]):
    t=im[y0:y1,x0:x1];h,w=t.shape[:2];bg=np.array([84,99,101]);sat=np.abs(t-t.mean(2,keepdims=True)).max(2)
    like=(np.abs(t-bg).sum(2)<48)&(t[...,2]>=t[...,0]+4)
    seen=np.zeros((h,w),bool);q=deque([(j,i) for j in range(h) for i in range(w) if (j in(0,h-1) or i in(0,w-1)) and like[j,i]])
    for c in q: seen[c]=1
    while q:
        j,i=q.popleft()
        for a,b in((1,0),(-1,0),(0,1),(0,-1)):
            m,n=j+a,i+b
            if 0<=m<h and 0<=n<w and like[m,n] and not seen[m,n]: seen[m,n]=1;q.append((m,n))
    # pockets of sky between branches
    tight=(np.abs(t-bg).sum(2)<30)&(t[...,2]>=t[...,0]+8)
    if not k.startswith(('rock','slab','moss')): seen|=tight
    a=np.where(seen,0,255)
    # drop specks and the slivers of neighbours
    lab=np.zeros((h,w),int);n=0;keep=[]
    for j in range(h):
        for i in range(w):
            if a[j,i] and not lab[j,i]:
                n+=1;lab[j,i]=n;q=deque([(j,i)]);c=0
                while q:
                    u,v=q.popleft();c+=1
                    for e in(-1,0,1):
                        for f in(-1,0,1):
                            m,o=u+e,v+f
                            if 0<=m<h and 0<=o<w and a[m,o] and not lab[m,o]: lab[m,o]=n;q.append((m,o))
                if c>60: keep.append(n)
    a[~np.isin(lab,keep)]=0
    if not k.startswith(('rock','slab')):  # the painted ground shadow is teal; make it a plain soft shadow
        yy=np.arange(h)[:,None]*np.ones((1,w));lo=yy>np.nonzero(a)[0].max()-(22 if k!='pine' else 13)
        sh=lo&(a>0)&(t[...,2]>t[...,0]+9)&(t[...,1]>t[...,0]+4)&(t.sum(2)<230)
        t[sh]=(8,12,10);a[sh]=120
    ys,xs=np.nonzero(a);t=np.dstack([t,a])[ys.min():ys.max()+1,xs.min():xs.max()+1]
    put(k,Image.fromarray(t.astype(np.uint8)))
for k,(x0,y0,x1,y1) in T.items():
    q=Image.fromarray(im[y0:y1,x0:x1].astype(np.uint8));q=q.resize((q.width//2,q.height//2),Image.BOX).convert('RGBA');put(k,q)
at=at.crop((0,0,W,Y+H));o=io.BytesIO();at.save(o,'WEBP',quality=90,alpha_quality=100,method=6)
json.dump({'u':'data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode(),'m':out},open(sys.argv[1]+'/wood.json','w'))
bg=Image.new('RGB',at.size,(200,60,160));bg.paste(at,(0,0),at);bg.save(sys.argv[1]+'/wood.png');print(at.size,len(o.getvalue()))
