"""tiles.js: his trees, rocks, ruins and ground for the open Gloomwood. town.b64: the painting of Hollowmere"""
import numpy as np,cv2,base64,json,os
from pieces import get
from ground import cands,grow,SETS
O=get();h=os.path.dirname(os.path.abspath(__file__));A=h+'/../../../app/src/main/assets/'
enc=lambda i,q:'data:image/webp;base64,'+base64.b64encode(cv2.imencode('.webp',i,[cv2.IMWRITE_WEBP_QUALITY,q])[1]).decode()
N='oak0 oak1 oak2 pine0 pine1 red dead tree rock0 rock1 rock2 rock3 rock4 stump0 stump1 log0 log1 slab bush0 bush1 bush2 bush3 mound tuft arch0 arch1 ruin rubble cliff well sign cross grave seat statue fence fire wheel1 crates palis barn hay bridge lamp'.split()
# the barn: his timber house, long empty, every light in it out. The hay is mine, brought down to his grain
def dark(i):
    i=i.copy();c=i[...,:3].astype(np.float32);b,g,r=c[...,0],c[...,1],c[...,2];lit=((r>118)&(r>b*1.75)&(r-b>62)).astype(np.uint8);lit=cv2.dilate(lit,np.ones((3,3),np.uint8))>0
    l=c.mean(-1);c[lit]=np.dstack([l*.20+7,l*.17+6,l*.16+6])[lit];m=c.mean(-1,keepdims=True);i[...,:3]=np.clip(m*.35+c*.65,0,255);return i
def grain(p,box):
    s=open(A+p).read();d=json.loads(s[s.index('(')+1:s.rindex(')')]);im=cv2.imdecode(np.frombuffer(base64.b64decode(d['p'].split(',')[1]),np.uint8),-1);x,y,w,h=d['m'][box];q=im[y:y+h,x:x+w].astype(np.float32);q[...,:3]*=q[...,3:]/255
    q=cv2.resize(q,(round(w/2),round(h/2)),interpolation=cv2.INTER_AREA);a=q[...,3:];c=np.where(a>8,q[...,:3]*255/np.maximum(a,1),0);c=c+(c-cv2.GaussianBlur(c,(0,0),1.2))*1.3;c=np.clip((c.mean(-1,keepdims=True)*.7+c*.3)*np.array([1.05,1.95,2.35])-8,0,235);c=np.round(c/12)*12;m=(a[...,0]>120).astype(np.uint8);o=m-cv2.erode(m,np.ones((3,3),np.uint8));c[o>0]*=.35
    return np.dstack([np.clip(c,0,255),m*255]).astype(np.uint8)
O['barn']=dark(O['house']);O['hay']=grain('gloomwood.js','gw_hay')
from bridge import bridge
O['bridge']=bridge(O)
K=np.array([.74,.70,.70]);SW=1100;x=y=r=0;pl={}
for n in sorted(N,key=lambda n:-O[n].shape[0]):
    i=O[n]
    if x+i.shape[1]+2>SW:x=0;y+=r+2;r=0
    pl[n]=[x,y,i.shape[1],i.shape[0]];x+=i.shape[1]+2;r=max(r,i.shape[0])
S=np.zeros((y+r,SW,4),np.float32)
for n,(a,b,w,j) in pl.items():q=O[n].astype(np.float32);q[...,:3]*=(K if n not in('fire','lamp') else 1);S[b:b+j,a:a+w]=q
G={}
for k,s in(('grass',3),('moss',5),('dirt',7),('cobd',9)):G[k]=enc(np.clip(grow(cands(O,SETS[k]),256,200,s),0,255).astype(np.uint8),86)
if os.path.exists('/tmp/newtown.png'):open(h+'/town.b64','w').write(enc(cv2.imread('/tmp/newtown.png'),86))
open(A+'tiles.js','w').write('HISTILES('+json.dumps(dict(p=enc(S.astype(np.uint8),88),m={'t_'+k:v for k,v in pl.items()},g=G),separators=(',',':'))+')');print(S.shape,os.path.getsize(A+'tiles.js')//1024,{k:v[2:] for k,v in pl.items()})
