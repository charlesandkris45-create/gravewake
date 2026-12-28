"""tiles.js: his trees, rocks, ruins and ground for the open Gloomwood. town.b64: the painting of Hollowmere"""
import numpy as np,cv2,base64,json,os
from pieces import get
from ground import cands,grow,SETS
O=get();h=os.path.dirname(os.path.abspath(__file__));A=h+'/../../../app/src/main/assets/'
enc=lambda i,q:'data:image/webp;base64,'+base64.b64encode(cv2.imencode('.webp',i,[cv2.IMWRITE_WEBP_QUALITY,q])[1]).decode()
N='oak0 oak1 oak2 pine0 pine1 red dead tree rock0 rock1 rock2 rock3 rock4 stump0 stump1 log0 log1 slab bush0 bush1 bush2 bush3 mound tuft arch0 arch1 ruin rubble cliff well sign cross grave seat statue fence fire wheel1 crates palis'.split()
K=np.array([.74,.70,.70]);SW=1100;x=y=r=0;pl={}
for n in sorted(N,key=lambda n:-O[n].shape[0]):
    i=O[n]
    if x+i.shape[1]+2>SW:x=0;y+=r+2;r=0
    pl[n]=[x,y,i.shape[1],i.shape[0]];x+=i.shape[1]+2;r=max(r,i.shape[0])
S=np.zeros((y+r,SW,4),np.float32)
for n,(a,b,w,j) in pl.items():q=O[n].astype(np.float32);q[...,:3]*=(K if n!='fire' else 1);S[b:b+j,a:a+w]=q
G={}
for k,s in(('grass',3),('moss',5),('dirt',7),('cobd',9)):G[k]=enc(np.clip(grow(cands(O,SETS[k]),256,200,s),0,255).astype(np.uint8),86)
t=enc(cv2.imread('/tmp/newtown.png'),86);open(h+'/town.b64','w').write(t)
open(A+'tiles.js','w').write('HISTILES('+json.dumps(dict(p=enc(S.astype(np.uint8),88),m={'t_'+k:v for k,v in pl.items()},g=G),separators=(',',':'))+')');print(S.shape,os.path.getsize(A+'tiles.js')//1024,len(t)//1024,{k:v[2:] for k,v in pl.items()})
