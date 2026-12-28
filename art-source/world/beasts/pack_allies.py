# puts the Necromancer's hound, mage and mud golem over the old ones in the sheet they share.     OUT=<folder beasts.py wrote to> python3 pack_allies.py
import os,sys,io,base64
import numpy as np
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__));R=here+'/../../../';sys.path.insert(0,R+'tools');sys.argv=['x'];import art
g=art.Game(R+'app/src/main/assets/');u,T,put=g.sheet('sheets.js','sum');im=art.img(u);O=os.environ['OUT'];F={}
#         made from, width, height, feet, how large, how much brighter
W={'gb':('a_mud',290,290,.22,.80,1.25),'sm':('a_mage',320,372,.16,.70,1.45),'hd':('a_hound',290,232,.27,.72,1.45),'sw':('a_skel',300,268,.24,.74,1.55)}
if os.environ.get('ONLY'):W={k:W[k] for k in os.environ['ONLY'].split(',')}# just these, the rest stay as they are
for k,v in T.items():
    if k.split('_')[0] not in W:
        for i,f in enumerate(v):
            for d,r in enumerate(f):F[k,i,d]=(im.crop((r[0],r[1],r[0]+r[2],r[1]+r[3])),r[4],r[5],r[6:])
for p,(n,w,h,ft,z,b) in W.items():
    for a,i0,i1 in(('idle',0,2),('walk',2,10),('atk',10,13)):
        for f in range(i0,i1):
            for d in range(8):
                c=Image.open(f'{O}/{n}_{f:02d}_{d}.png').convert('RGBA');bb=c.getbbox();c=c.crop(bb);v=np.asarray(c).astype(np.float32).copy();v[...,:3]=255*(1-(1-v[...,:3]/255)**b);c=Image.fromarray(v.astype(np.uint8));q=(max(1,round(c.width*z)),max(1,round(c.height*z)));v=np.asarray(c).astype(np.float32);al=v[...,3:]/255
                P=Image.merge('RGBA',[*Image.fromarray((v[...,:3]*al).astype(np.uint8)).split(),c.split()[3]]).resize(q,Image.BOX if z==1 else Image.LANCZOS);v=np.asarray(P).astype(np.float32);A=v[...,3:];v=np.dstack([np.clip(v[...,:3]*255/np.maximum(A,1),0,255),np.where(A>110,255,0)]).astype(np.uint8);F[p+'_'+a,f-i0,d]=(Image.fromarray(v),round((w/2-bb[0])*z),round((h*(1-ft)-bb[1])*z),[])
SW=2048;x=y=r=0;pl={}
for k in sorted(F,key=lambda k:-F[k][0].height):
    m=F[k][0]
    if x+m.width+1>SW:x=0;y+=r+1;r=0
    pl[k]=(x,y);x+=m.width+1;r=max(r,m.height)
S=Image.new('RGBA',(SW,y+r));N={}
for(k,i,d),(X,Y) in pl.items():
    m,ax,ay,e=F[k,i,d];S.paste(m,(X,Y));L=N.setdefault(k,[])
    while len(L)<=i:L.append([0]*8)
    L[i][d]=[X,Y,m.width,m.height,ax,ay,*e]
q=io.BytesIO();S.save(q,'WEBP',quality=84,alpha_quality=100,method=6);put('data:image/webp;base64,'+base64.b64encode(q.getvalue()).decode(),N);g.save();print(S.size,len(q.getvalue()),'was',im.size)
