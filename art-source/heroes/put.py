import re,json,base64,io,sys,numpy as np
from PIL import Image
import walk; from sheet import SOR,NEC
f=sys.argv[1]; t=open(f,encoding='utf8',newline='').read(); m=re.search(r'^const HERO=(\{.*?\})(;?)$',t,re.M); H=json.loads(m.group(1))
for n,fr in (('Sorcerer',walk.robe(**SOR)),('Necromancer',walk.robe(**NEC)),('Barbarian',walk.barb()),('Paladin',walk.pala())):
    h=H[n]; bot=max(np.nonzero((q[...,3]>40).any(1))[0].max() for q,_ in fr)+1; new=[]
    for q,cx in fr:   # one shared floor line, so the feet never hop
        a=q[...,3]>40; ys,xs=np.nonzero(a); x0,x1=xs.min(),xs.max()+1; r=q[ys.min():bot,x0:x1]
        z=np.clip((r[...,:3]/255.)**.74*1.13,0,1); r=np.dstack([z*255,r[...,3]]).astype(np.uint8); o=io.BytesIO(); Image.fromarray(r[...,[2,1,0,3]]).save(o,'WEBP',quality=88,alpha_quality=100,method=6); new.append((base64.b64encode(o.getvalue()).decode(),round(float((cx-x0)/(x1-x0)),4)))
    del h['f']['step'],h['f']['walk']; used=sorted({i for v in h['f'].values() for i,_ in v}); mp={o:i for i,o in enumerate(used)}; im=[h['im'][i] for i in used]
    for k in h['f']: h['f'][k]=[[mp[i],a] for i,a in h['f'][k]]
    h['f']['step']=[[len(im)+i,a] for i,(_,a) in enumerate(new)]; h['im']=im+[b for b,_ in new]
t=t[:m.start(1)]+json.dumps(H)+t[m.end(1):]
def sub(a,b):
    global t; assert t.count(a)==1,a; t=t.replace(a,b)
sub("Math.floor((p.stride||0)/(H*.15))%8","Math.floor((p.stride||0)/(H*.1))%12"); sub("const BUILD=14;","const BUILD='14.1';")
open(f,'w',encoding='utf8',newline='').write(t); print(len(t))
