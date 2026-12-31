"""Item pictures for build 132. Every one is one of the game's own item pictures, re-metalled, never drawn over.
Run: python3 art-source/items/icons.py   (reads app/src/main/assets/index.html, writes art-source/items/pics.json)"""
import re,json,base64,io,os
import numpy as np
from PIL import Image,ImageFilter
R=os.path.abspath(os.path.dirname(__file__)+'/../..')+'/'
s=open(R+'app/src/main/assets/index.html',encoding='utf8').read()
G=json.loads(re.search(r'const GEAR=(\[.*?\])',s).group(1));U=json.loads(re.search(r'const IPIC=(\{.*?\})',s).group(1))
def load(u):
    a=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGBA');a.thumbnail((92,92),Image.NEAREST);o=Image.new('RGBA',(96,96));o.paste(a,((96-a.width)//2,(96-a.height)//2));return np.array(o)
SRC={i:load(g) for i,g in enumerate(G)};SRC.update({k:load(U[k]) for k in('crown','stag')})
RAMP=dict(rust='120806 3a1a10 7a3c20 b87848 ecc8a0',iron='08090c 1c2028 3e4652 7c8696 d4dce6',bone='14100a 4a3c28 8e7a58 ccb88c f6ecd0',grave='070c08 1a2a1c 3c5a3a 7c9a68 d2e4b8',blood='0c0405 340c10 702020 b05040 f0c0a0',night='0a0710 241a38 4c3a6e 8a74b0 dccff0',gold='120a04 4a2c0a 94641c d8a840 fff0b0',frost='060c14 16304a 3a6a90 84b8d4 eafaff',tan='100a06 3a2616 6e4a2a a87e50 e6cda0',ash='0b0a0a 2a2726 544e4a 8c847c d8d0c6',
 emer='04140a 0c5a2a 2ac860 9affb0 f0fff4',ruby='200404 8a0c14 ff3a3a ffa08a fff0e8',sapp='040c20 0c2c8a 2a6aff 9ac8ff f0f8ff',amber='200e04 8a4a08 ffa010 ffe080 fffbe0',pale='101018 505068 a0a8c8 e0e8ff ffffff',void='080410 38107a 9a3aff d8a0ff fff0ff',jet='050507 16161c 34343e 6a6a78 c0c0d0')
def ramp(l,n):
    P=np.float32([[int(k[i:i+2],16) for i in(0,2,4)] for k in RAMP[n].split()]);q=np.clip(l*1.15,0,1)*4;i=np.minimum(q.astype(int),3);t=(q-i)[...,None];return P[i]*(1-t)+P[i+1]*t
def make(src,metal,gem=None,glow=None,mix=.86):
    o=SRC[src].copy();c=o[...,:3].astype(np.float32);l=c@np.float32([.3,.55,.15])/255;m=o[...,3]>40
    if src!='crown' and m.any():l=l*(.62/max(.35,np.percentile(l[m],95)))**.6
    hs=np.array(Image.fromarray(o[...,:3]).convert('HSV')).astype(int);g=(hs[...,0]>125)&(hs[...,0]<235)&(hs[...,1]>60)
    q=ramp(l,metal);c1=c*(1-mix)+q*mix
    if gem:c1=np.where(g[...,None],ramp(np.clip(l*1.35,0,1),gem),c1)
    o[...,:3]=np.clip(c1,0,255)
    if glow:
        a=Image.fromarray(((o[...,3]>120)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5));h=np.zeros((96,96,4),np.uint8);h[...,:3]=[int(glow[i:i+2],16) for i in(0,2,4)];y,x=np.mgrid[0:96,0:96];e=np.clip(np.minimum.reduce([x,y,95-x,95-y])/8,0,1);h[...,3]=np.clip(np.array(a)*.85*e,0,255);im=Image.alpha_composite(Image.fromarray(h),Image.fromarray(o))
    else:im=Image.fromarray(o)
    b=io.BytesIO();im.save(b,'webp',quality=88,alpha_quality=90,method=6);return'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode(),im
# slot: the six kinds, in the order of BASE in gear.js
B={1:[(1,'tan'),(1,'iron'),(1,'bone'),(1,'night'),(1,'blood'),(1,'gold')],2:[(2,'rust'),(2,'night'),('stag','rust'),(2,'bone'),(2,'iron'),(2,'gold')],
3:[(3,'rust','jet'),(3,'bone','ruby'),(3,'iron','ruby'),(3,'gold','sapp'),(3,'gold','emer'),(3,'jet','void')],4:[(4,'tan','amber'),(4,'bone','pale'),(4,'pale','sapp'),(4,'jet','ruby'),(4,'iron','emer'),(4,'gold','amber')],
5:[(5,'ash'),(5,'tan'),(5,'iron'),(5,'bone'),(5,'gold'),(5,'grave')],6:[(6,'tan'),(6,'rust'),(6,'iron'),(6,'bone'),(6,'gold'),(6,'night')],7:[(7,'ash'),(7,'tan'),(7,'iron'),(7,'bone'),(7,'gold'),(7,'night')]}
Q=dict(saint=(1,'gold',None,'ffd880'),mirror=(1,'pale',None,'c8dcff'),plague=(1,'grave',None,'7ae03a'),veil=(2,'pale',None,'9ab0ff'),last=('stag','blood',None,'ff4a2a'),seer=('crown','ash','sapp','5aa0ff'),
blood=(3,'blood','ruby','ff2a2a'),winter=(3,'frost','pale','9adcff'),miser=(3,'gold','amber','ffc83a'),pack=(3,'ash','emer','6aff8a'),heart=(4,'blood','ruby','ff3a3a'),sand=(4,'gold','amber','ffb84a'),choir=(4,'grave','emer','5affa0'),
quick=(5,'pale',None,'e0e8ff'),static=(5,'frost',None,'5ab8ff'),giant=(5,'rust',None,'ff8a3a'),flask=(6,'frost',None,'4ad0ff'),chain=(6,'ash',None,'b0a0ff'),nine=(6,'blood',None,'ff6a6a'),ghost=(7,'frost',None,'a0e8ff'),root=(7,'grave',None,'8ae05a'))
# build 134: Grok's list
Q.update(wplate=(1,'frost',None,'9ab8ff'),tabard=(1,'blood',None,'ff5a4a'),forge=(1,'rust',None,'ff7a2a'),cryptw=(1,'bone',None,'c8e08a'),harness=(1,'night',None,'ff3a5a'),chapel=(1,'gold',None,'fff0b0'),shroud=(1,'ash',None,'8a5aff'),
halo=('crown','gold','pale','ffe8a0'),cowl=(2,'grave',None,'7ae05a'),acrown=('crown','rust','ruby','ff7a2a'),bell=(2,'ash',None,'c0d0e8'),bargain=(2,'blood',None,'ff2a2a'),howl=(2,'frost',None,'a0dcff'),hcrown=('stag','jet',None,'ff5a1a'),
price=(3,'rust','ruby','ff4a3a'),twing=(3,'ash','pale','b0c8e0'),cloop=(3,'rust','amber','ff8a2a'),vsig=(3,'jet','void','a04aff'),tithe=(3,'gold','emer','ffd86a'),sign=(3,'bone','emer','a0e05a'),ipact=(3,'blood','amber','ff5a1a'),bloop=(3,'iron','amber','ff9a3a'),
hward=(4,'gold','ruby','ffd0a0'),pitw=(4,'rust','amber','ff6a1a'),relic=(4,'bone','sapp','8ab8ff'),brim=(4,'blood','amber','ff8a2a'),cage=(4,'ash','emer','6affa0'),wlock=(4,'frost','sapp','8ad8ff'),pitb=(4,'jet','ruby','ff2a3a'),
claws=(5,'bone',None,'b8e07a'),fists=(5,'night',None,'7ab0ff'),touch=(5,'blood',None,'ff3a3a'),agrip=(5,'rust',None,'ff6a1a'),phant=(5,'frost',None,'c0d8ff'),
eflask=(6,'gold',None,'5ab8ff'),noose=(6,'tan',None,'c8b080'),wsash=(6,'rust',None,'ff7a2a'),nine9=(6,'iron',None,'ffe07a'),abyss=(6,'night',None,'9a4aff'),magma=(6,'blood',None,'ff8a1a'),
gwalk=(7,'bone',None,'a8d86a'),cstride=(7,'rust',None,'ff7a2a'),silent=(7,'jet',None,'9aa8c0'),hellm=(7,'blood',None,'ff4a2a'),wmarch=(7,'pale',None,'b0c0ff'),emberw=(7,'gold',None,'ff9a3a'),
hcr=('crown','jet','ruby','ff1a3a'),bpact=(4,'gold','ruby','ff3a1a'),gking=(1,'jet',None,'5aff8a'),abarg=(3,'jet','ruby','ff2a2a'),wrel=(7,'night',None,'ff3a6a'),pcage=(5,'jet',None,'ff2a4a'),secho=(6,'jet',None,'4affc0'))
O={};S=Image.new('RGBA',(96*12,96*11),(34,34,46,255));n=0
for k,a in[(f'{s}.{i}',a) for s in B for i,a in enumerate(B[s])]+list(Q.items()):
    O[k],im=make(*a);S.alpha_composite(im,(n%12*96,n//12*96));n+=1
json.dump(O,open(R+'art-source/items/pics.json','w'));S.save('/tmp/pics.png');print(n,sum(map(len,O.values())))
