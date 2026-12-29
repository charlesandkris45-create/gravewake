# 3. twice the size, same size of body and same standing point in every picture
import sys;sys.path.insert(0,'.')
from up import *
from PIL import Image
import json
D='/home/claude/work/mg/';N=net('realesr-animevideov3-x2');K={}
def big(a):
    al=a[...,3];f=al>0
    # colour under the edge comes from the figure itself, so nothing pale is drawn round it
    from scipy import ndimage as nd
    i=nd.distance_transform_edt(al<120,return_distances=False,return_indices=True);rgb=a[...,:3][i[0],i[1]] if (al>=120).any() else a[...,:3]
    rgb=np.where((al>=120)[...,None],a[...,:3],(rgb*.5+a[...,:3]*.5).astype(np.uint8) if f.any() else rgb).astype(np.uint8)
    H,W=al.shape;u=run(N,rgb.copy(),2,T=max(H,W));l=cv2.resize(rgb,(W*2,H*2),interpolation=cv2.INTER_CUBIC);c=np.clip(u*.5+l*.5,0,255)
    A=np.clip((cv2.resize(al,(W*2,H*2),interpolation=cv2.INTER_CUBIC).astype(np.float32)-26)*1.13,0,255)
    return np.dstack([c,A]).astype(np.uint8)
gray=lambda b:(b[...,:3].max(2)*(b[...,3]/255.)).astype(np.uint8)
REF={}
def torso(b,p,v):
    ys,xs=np.where(b[...,3]>120);y0,y1=ys.min(),ys.max();h=y1-y0
    cx={('1','F'):None}.get((p,v));cols=(b[int(y0+h*.18):int(y0+h*.5),:,3]>120).sum(0);cx=int((np.arange(len(cols))*cols).sum()/cols.sum())
    return int(cx-h*.24),int(y0),int(h*.48),int(h*.52),y1
out={}
for p in'123':
    for s,v,R in(('0','F',range(6)),('1','S',range(3)),('1','R',range(3,6))):
        r0=[*R][0];base=(0,3) if (s=='0' and p!='1') else (r0,0)
        if p=='3' and v=='S':base=(0,5)
        B={(r,c):big(np.load(D+f'w/k{p}{s}{r}{c}.npy')) for r in R for c in range(6)}
        x0,y0,w,h,foot=torso(B[base],p,v);T=gray(B[base])[y0:y0+h,x0:x0+w];bx=x0+w/2;by=foot-y0
        for k,b in B.items():
            g=gray(b);best=(-1,)
            for sc in np.arange(.84,1.17,.02):
                t=cv2.resize(T,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA);q=cv2.matchTemplate(g,t,cv2.TM_CCOEFF_NORMED);_,m,_,l=cv2.minMaxLoc(q)
                if m>best[0]:best=(m,sc,l[0]+t.shape[1]/2,l[1])
            ys,xs=np.where(b[...,3]>140);low=int(ys.max()) if len(ys) else 0
            out[p+v+str(k[0])+str(k[1])]=dict(m=round(float(best[0]),2),sc=round(float(best[1]),2),x=best[2],top=best[3],low=low,by=int(by))
            np.save(D+f'w/b{p}{v}{k[0]}{k[1]}.npy',b)
json.dump(out,open(D+'w/al.json','w'))
for p in'123':
    for v in'FSR':print(p,v,' '.join(f"{k[2:]}:{o['m']}/{o['sc']}/{o['x']:.0f}/{o['top']}/{o['low']}" for k,o in out.items() if k[:2]==p+v))
