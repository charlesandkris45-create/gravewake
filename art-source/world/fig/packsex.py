# the gravedigger priest (kind 95 in k.c) from 8 sides, and the things the story turns on.  K9=path to k  python3 packsex.py
import os,json
from math import sin,pi
here=os.path.dirname(os.path.abspath(__file__));src=open(here+'/r.py').read();src=src[:src.index('from math')].replace('/home/claude/fig/k',os.environ.get('K9','./k'));exec(src)
from PIL import Image
def sb(**k):
    d=dict(lean=6,hl=0,hr=0,twist=0,srp=26,srr=16,er=80,slp=40,slr=14,el=50,wp=20,wy=0,sw=.4);d.update(k);return pose(**d)
SEX=dict(idle=[sb(bob=-.01*(i%2),fl=1.57*i,head=2*(i==1)) for i in range(4)],
 walk=[sb(lean=11,hl=26*sin(2*pi*i/8),hr=-26*sin(2*pi*i/8),bob=-.03*abs(sin(2*pi*i/8)),twist=7*sin(2*pi*i/8),srp=30+8*sin(2*pi*i/8),slp=38-8*sin(2*pi*i/8),fl=2*pi*i/8,sw=.6) for i in range(8)],
 atk=[sb(lean=-12,twist=-34,srp=165,srr=24,er=30,wp=330,slp=60,fl=.5),sb(lean=26,twist=16,srp=80,srr=2,er=8,wp=300,slp=6,hl=26,hr=-20,bob=-.05,fl=1.4),sb(lean=30,twist=26,srp=52,srr=-6,er=10,wp=300,slp=-4,hl=26,hr=-20,bob=-.07,fl=2.4)],
 call=[sb(lean=-10,twist=10,srp=30,slp=150,slr=20,el=10,fl=1.2,head=-8,bob=.03)],
 die=[sb(lean=-14,bob=-.3,srp=70,slp=80,srr=50,slr=50,fl=.6),sb(lean=34,bob=-.72,srp=60,slp=70,srr=60,slr=60,head=20,fl=1.9)])
def sheet(jobs,tags,W0,H0,SW,gam,name,q=84):
    F=many(jobs);ox,oy=W0//2,int(H0*.9);bb=[cv2.boundingRect(f[...,3]) for f in F];print('cut',sum(x==0 or y==0 or x+w==W0 or y+h==H0 for x,y,w,h in bb))
    X=Y=h=0;pl={}
    for j in sorted(range(len(F)),key=lambda j:-bb[j][3]):
        x,y,w,hh=bb[j]
        if X+w+1>SW:X=0;Y+=h+1;h=0
        pl[j]=(X,Y);X+=w+1;h=max(h,hh)
    o=np.zeros((Y+h,SW,4),np.uint8);out={}
    for j,(a,i,d) in enumerate(tags):
        x,y,w,hh=bb[j];X,Y=pl[j];c=F[j][y:y+hh,x:x+w].copy();c[...,:3]=255*(1-(1-c[...,:3]/255.)**gam);o[Y:Y+hh,X:X+w]=c;L=out.setdefault(a,[])
        while len(L)<=i:L.append([])
        L[i].append([X,Y,w,hh,ox-x,oy-y])
    Image.fromarray(o).save(here+'/'+name+'.webp',quality=q,alpha_quality=100,method=6);json.dump(out,open(here+'/'+name+'.json','w'),separators=(',',':'));print(name,o.shape,os.path.getsize(here+'/'+name+'.webp'),flush=True)
import sys
if 'boss' in sys.argv:
    J=[];T=[]
    for a,L in SEX.items():
        for i,q in enumerate(L):
            for d in range(8):J.append((q,d*45,22,95,400,400,92,2));T.append(('sexton_'+a,i,d))
    sheet(J,T,400,400,2048,1.55,'g_sexton',82)
if 'relics' in sys.argv:
    R=[('ledger',100),('bell',101),('hammer',102),('lantern',103),('shard',104),('slab',105)]
    J=[(pose(fl=v),0,28,k,240,300,92,3) for n,k in R for v in(.1,.7)];T=[(n,i,0) for n,k in R for i in(0,1)];sheet(J,T,240,300,900,1.15,'relics',88)
if 'relics2' in sys.argv:
    R=[('spear',406),('iron',407),('traps',408)]
    J=[(pose(fl=v),0,28,k,240,340,92,3) for n,k in R for v in(.1,.7)];T=[(n,i,0) for n,k in R for i in(0,1)];sheet(J,T,240,340,900,1.15,'relics2',88)
