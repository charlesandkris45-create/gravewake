# the people of both towns from 8 sides (kinds 1-6, 48 and 120-125 in k.c).  K9=path to k  python3 packtown.py one|two
import os,json,sys
here=os.path.dirname(os.path.abspath(__file__));src=open(here+'/r10.py').read();src=src[:src.index('def mirror')].replace('/home/claude/fig/k10',os.environ.get('K9','./k')).replace('ThreadPoolExecutor(2)','ThreadPoolExecutor(4)');exec(src)
from PIL import Image
from math import sin,cos,pi
N1=[('smith',1),('trainer',2),('merchant',3),('woman',4),('man',5),('elder',6),('alch',48)];N2=[('brynja',120),('sigge',121),('hask',122),('runa',123),('eyvind',124),('inga',125)]
LIKE={48:2,120:1,121:6,122:5,123:2,124:7,125:5}
def fix(q,k,walk,i):
    q=dict(q)
    if k==48:q.update(srp=30,er=70,slp=60,el=60,srr=4,slr=6)
    if k==123:q.update(srp=8,er=20,slp=40,el=70,srr=6,slr=2)
    if k==121 or k==124:q.update(srp=28+(6*sin(2*pi*i/8) if walk else 0),er=58,lean=q['lean']*(1. if k==124 else 1.4))
    if k in(1,120) and not walk:q.update(wp=4)
    return q
def sheet(N,name,SW=2048):
    J=[];T=[]
    for n,k in N:
        L=LIKE.get(k,k)
        for a,n_ in(('idle',4),('walk',8)):
            if k==48 and a=='walk':continue
            for i in range(n_):
                q=fix(fidle(L,i) if a=='idle' else fwalk(L,i),k,a=='walk',i)
                for d in range(8):J.append((q,d*45,24,k,170,170,62,2));T.append((n+'_'+a,i,d))
        if k==1:
            for i in range(8):J.append((swing(i/7),78,24,k,190,190,62,2));T.append((n+'_work',i,0))
    F=many(J);bb=[cv2.boundingRect(f[...,3]) for f in F];X=Y=h=0;pl={}
    for j in sorted(range(len(F)),key=lambda j:-bb[j][3]):
        x,y,w,hh=bb[j]
        if X+w+1>SW:X=0;Y+=h+1;h=0
        pl[j]=(X,Y);X+=w+1;h=max(h,hh)
    o=np.zeros((Y+h,SW,4),np.uint8);out={}
    for j,(a,i,d) in enumerate(T):
        x,y,w,hh=bb[j];X,Y=pl[j];H,W=F[j].shape[:2];c=F[j][y:y+hh,x:x+w].copy();c[...,:3]=255*(1-(1-c[...,:3]/255.)**1.45);o[Y:Y+hh,X:X+w]=c;L=out.setdefault(a,[])
        while len(L)<=i:L.append([])
        L[i].append([X,Y,w,hh,W//2-x,int(H*.9)-y])
    Image.fromarray(o).save(here+f'/{name}.webp',quality=86,alpha_quality=100,method=6);json.dump(out,open(here+f'/{name}.json','w'),separators=(',',':'));print(name,o.shape,os.path.getsize(here+f'/{name}.webp'),flush=True)
if 'one' in sys.argv:sheet(N1,'town1')
if 'two' in sys.argv:sheet(N2,'norse')
