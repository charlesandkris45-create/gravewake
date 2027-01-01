"""Morveth out of Grok's drawings: python3 morveth.py <out.js>. Poses are cut off the magenta, robe and cloak are moved by code for
the glide, and in-between pictures are blended between the poses of a blow, a spell and her fall."""
import numpy as np,sys,os
from PIL import Image
from scipy import ndimage as N
from rife_ncnn_vulkan_python import Rife
D=os.path.dirname(os.path.abspath(__file__))+'/act2_sheets/';S=448;FY=404;C={}
rife=Rife(gpuid=-1,model=os.environ.get('RIFE','/home/claude/in/rife-v4.6'),num_threads=4,width=S,height=S)
def sheet(f):
    if f not in C:
        a=np.asarray(Image.open(D+f).convert('RGB'),float);b=np.median(np.concatenate([a[:14].reshape(-1,3),a[-14:].reshape(-1,3)]),0);h=(b[0]-max(b[1],b[2]*.72)*1.05)/b[0];C[f]=(a,h)
    return C[f]
def cell(f,cols,rows,c,r):
    a,h0=sheet(f);H,W=a.shape[:2];x0,x1=int(c*W/cols),int((c+1)*W/cols);y0,y1=int(r*H/rows),int((r+1)*H/rows);X0,X1=max(0,x0-60),min(W,x1+60);Y0,Y1=max(0,y0-60),min(H,y1+60);a=a[Y0:Y1,X0:X1];R,G,B=a[...,0],a[...,1],a[...,2]
    ex=np.clip(R-np.maximum(G,B*.72)*1.05,0,None);al=1-np.clip((ex/np.maximum(R,1)/h0-.42)/.5,0,1);al[(R>G*1.9)&(R<70)]=0
    c3=a.copy();c3[...,0]=np.minimum(R,G*1.06+5);c3[...,2]=np.minimum(B,G*1.45+14);L,n=N.label(al>.5);cx,cy=(x0+x1)/2-X0,(y0+y1)/2-Y0;best=0;bi=0
    for i,s in enumerate(N.find_objects(L),1):
        m=(L[s]==i).sum();mx=(s[1].start+s[1].stop)/2;my=(s[0].start+s[0].stop)/2
        if abs(mx-cx)<(x1-x0)*.45 and abs(my-cy)<(y1-y0)*.45 and m>best:best=m;bi=i
    al=al*N.binary_dilation(L==bi,iterations=1);return np.dstack([c3*al[...,None],al*255])
def pose(f,cols,rows,c,r,z=1,dx=0,dy=0,flat=0,gain=None):
    s=cell(f,cols,rows,c,r)
    if gain is not None:s[...,:3]=np.minimum(s[...,:3]*gain,s[...,3:])
    if z!=1:s=np.dstack([np.asarray(Image.fromarray(s[...,j].astype('float32')).resize((int(s.shape[1]*z),int(s.shape[0]*z)),Image.LANCZOS)) for j in range(4)]).clip(0,255)
    m=s[...,3]>128;ys=np.nonzero(m.sum(1)>(46 if not flat else 20))[0];low=ys.max();top=ys.min();h=m[int(top+(low-top)*.45):low+1];cx=np.median(np.nonzero(h)[1]);o=np.zeros((S,S,4),np.float32);oy=int(round(FY-low))+dy;ox=int(round(S/2-cx))+dx
    for y in range(s.shape[0]):
        Y=y+oy
        if 0<=Y<S:
            a=max(0,-ox);b=min(s.shape[1],S-ox);o[Y,a+ox:b+ox]=s[y,a:b]
    return o
def step(a,b,t):
    o=[]
    for bg in(0,255):q=[Image.fromarray(np.clip(f[...,:3]+bg*(1-f[...,3:]/255),0,255).astype(np.uint8)) for f in(a,b)];o.append(np.asarray(rife.process(q[0],q[1],timestep=t)).astype(np.float32))
    return np.dstack([np.clip(o[0],0,255),np.clip(255-(o[1]-o[0]).mean(-1),0,255)])
def seq(K):
    F=[]
    for (a,n),(b,_) in zip(K,K[1:]):
        F.append(a);F+=[step(a,b,i/n) for i in range(1,n)]
    return F+[K[-1][0]]
yy,xx=np.mgrid[0:S,0:S].astype(float)
def glide(g,amp=1):
    m=g[...,3]>128;ys=np.nonzero(m.any(1))[0];xs=np.nonzero(m.any(0))[0];u=np.clip((yy-ys.min())/(FY-ys.min()),0,1);v=(xx-xs.min())/(xs.max()-xs.min());hang=np.clip((u-.28)/.72,0,1)**1.6;cl=np.clip((.82-.10*u-v)/.16,0,1);F=[]
    for i in range(16):
        t=i/16*2*np.pi;dx=amp*hang*cl*(9*np.sin(t-u*4.2)+5*np.sin(t*2-u*7-v*5));dy=amp*hang*cl*4*np.sin(t-v*6-1);F.append(np.dstack([N.map_coordinates(g[...,j],[yy-dy,xx-dx],order=1) for j in range(4)]))
    return F
A,B,AC,CA,CB,DD='05_AttackA.jpg','06_AttackB.jpg','07_AttackC.jpg','09_CastA.jpg','10_CastB.jpg','08_Dying.jpg';NW_='morveth.jpg'
Z=.70;G=np.array([1.02,1.12,1.16])
n=lambda c,r,**k:pose(NW_,4,2,c,r,z=Z,gain=G,**k);p=lambda f,c,r,**k:pose(f,4,4,c,r,**k)
def sets():
    se=p(B,0,0);s=p(CA,0,1);e=n(0,0);ne=p(DD,0,2)
    W={'S':glide(s),'SE':glide(p(DD,0,0)),'E':glide(e),'NE':glide(ne)}
    AT={'SE':[(se,5),(p(A,2,0),1),(p(B,1,0),4),(p(B,2,0),2),(p(B,3,0),2),(p(B,3,2),3),(p(A,3,0),3),(se,1)],
        'S':[(s,5),(p(A,2,0),1),(p(B,1,1),4),(p(B,2,1),2),(p(A,1,1),2),(p(A,2,1),3),(p(A,3,0),3),(s,1)],
        'E':[(e,5),(n(1,0),1),(n(1,0),6),(n(2,0),2),(n(2,0),3),(n(1,0),3),(e,1)],
        'NE':[(ne,5),(p(DD,1,2),1),(n(3,1),6),(n(2,1),2),(n(2,1),3),(p(DD,2,2),3),(ne,1)]}
    CT={'SE':[(se,2),(p(CB,1,0),3),(p(CB,2,0),3),(p(CB,3,0),4),(p(CB,1,1),2),(p(CA,2,2),2),(p(CA,3,2),2),(se,1)],
        'S':[(s,2),(p(CA,1,1),3),(p(CA,2,1),3),(p(CA,2,0),4),(p(CA,3,0),2),(p(CA,1,2),2),(p(CA,3,2),2),(s,1)],
        'E':[(e,2),(p(CB,1,0),3),(p(CB,3,0),4),(p(CB,1,1),3),(p(CB,3,1),2),(n(3,0),2),(n(3,0),2),(e,1)],
        'NE':[(ne,3),(p(CB,1,2),3),(p(CB,0,2),4),(p(CB,1,3),4),(n(3,1),2),(n(3,1),2),(ne,1)]}
    d=lambda r:[(p(DD,0,r),4),(p(DD,0,1) if r==0 else p(DD,1,2),2),(p(DD,2,1,dy=6) if r==0 else p(DD,2,2),1),(p(DD,0,3,dx=20,flat=1),4),(p(DD,1,3,dx=26,flat=1),4),(p(DD,2,3,dx=20,flat=1),1)]
    return W,AT,CT,{'SE':d(0),'NE':d(2)}

import json,base64,io
def seq2(K):
    F=[]
    for (a,n),(b,_) in zip(K,K[1:]):
        F.append(a);F+=[a if a is b or np.array_equal(a,b) else step(a,b,i/n) for i in range(1,n)]
    return F+[K[-1][0]]
if __name__=='__main__':
    OUT=sys.argv[1];W,AT,CT,DI=sets();Q=.70;DR=['S','SE','E','NE','N','NW','W','SW'];SRC={'SW':('SE',1),'W':('E',1),'NW':('NE',1),'N':('NE',0)}
    M={'walk':W,'atk':{k:seq2(v) for k,v in AT.items()},'call':{k:seq2(v) for k,v in CT.items()},'die':{k:seq2(v) for k,v in DI.items()}};print({a:{k:len(v) for k,v in m.items()} for a,m in M.items()})
    im={};uniq={};small={}
    def ready(f,mir,box=None):
        key=(hash(f.tobytes()),mir,box)
        if key in uniq:return key
        b=box
        if b is None:y=np.nonzero((f[...,3]>24).any(1))[0];x=np.nonzero((f[...,3]>24).any(0))[0];b=(x[0]-2,y[0]-2,x[-1]+3,y[-1]+3)
        w,h=int(round((b[2]-b[0])*Q)),int(round((b[3]-b[1])*Q));g=np.dstack([np.asarray(Image.fromarray(f[...,j]).crop(b).resize((w,h),Image.LANCZOS)) for j in range(4)]).clip(0,255);al=g[...,3:];rgb=np.where(al>4,g[...,:3]/np.maximum(al,1)*255,0).clip(0,255);o=Image.fromarray(np.dstack([rgb,al]).astype('uint8'),'RGBA');px=(S/2-b[0])*Q;py=(FY-b[1])*Q
        if mir:o=o.transpose(Image.FLIP_LEFT_RIGHT);px=w-px
        uniq[key]=(o,round(px),round(py)-3);return key
    R={}
    for a,m in M.items():
        nF=len(next(iter(m.values())));R[a]=[[None]*8 for _ in range(nF)]
        for d,k in enumerate(DR):
            s0,mir=SRC.get(k,(k,0))
            if a=='die':s0='NE' if k in('N','NE','NW') else 'SE';mir=k in('SW','W','NW')
            F=m[s0];box=None
            if a=='walk':U=np.max([f[...,3] for f in F],0)>24;y=np.nonzero(U.any(1))[0];x=np.nonzero(U.any(0))[0];box=(int(x[0]-2),int(y[0]-2),int(x[-1]+3),int(y[-1]+3))
            for i,f in enumerate(F):R[a][i][d]=ready(f,mir,box)
    order=sorted(uniq,key=lambda k:-uniq[k][0].height);P=[];pos={};x=y=rowh=0;page=Image.new('RGBA',(2048,2048))
    for k in order:
        o=uniq[k][0]
        if x+o.width+1>2048:x=0;y+=rowh+1;rowh=0
        if y+o.height+1>2048:P.append(page);page=Image.new('RGBA',(2048,2048));x=y=rowh=0
        page.paste(o,(x,y));pos[k]=(x,y,len(P));x+=o.width+1;rowh=max(rowh,o.height)
    P.append(page.crop((0,0,2048,min(2048,y+rowh+1))));B64=[]
    for p_ in P:b=io.BytesIO();p_.save(b,'WEBP',quality=80,method=6,alpha_quality=85);B64.append('data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode())
    rec=lambda k:[pos[k][0],pos[k][1],uniq[k][0].width,uniq[k][0].height,uniq[k][1],uniq[k][2],pos[k][2]]
    J={'morveth_'+a:[[rec(k) for k in f] for f in v] for a,v in R.items()}
    js=open(os.path.dirname(os.path.abspath(__file__))+'/morveth.tpl.js').read().replace('/*MAP*/',json.dumps(J,separators=(',',':'))).replace('/*PAGES*/',json.dumps(B64))
    open(OUT,'w').write(js);print(len(uniq),'pictures',len(P),'pages',len(js)/1e6,'MB')
