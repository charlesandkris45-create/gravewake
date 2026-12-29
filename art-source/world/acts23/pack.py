import json,base64,io,glob,numpy as np
from PIL import Image
D='/home/claude/work/a23/'
# name: (sheet, row, col, height in the world, half width and depth of its foot, hard, light[radius, lift, sideways, colour])
R={
'winter':dict(tex=dict(gr=(0,0),mo=(0,1),di=(1,0),st=(1,1)),sp=dict(
 pineW1=('B',0,0,330),deadW1=('B',0,1,290),deadW2=('B',0,2,215,60,30),houseW=('B',1,0,330,140,110,1,[230,70,30,'#ff8a3a']),denW=('B',1,1,270,140,90,1),archW=('B',1,2,350),pineW2=('C',0,0,250),bushW1=('C',0,1,80),logW=('C',0,2,92,52,22),rockW1=('C',0,3,130,52,30,1),rockW2=('C',1,0,92,46,24),trapW=('C',1,1,42),peltW=('C',1,2,150,56,18),sledW=('C',1,3,108,62,26),lampW=('C',2,0,200,8,8,0,[180,132,34,'#ffb04a']),fireW=('C',2,1,92,30,20,0,[220,34,0,'#ff8a3a']),boneW=('C',2,2,46),xsW=('C',2,3,118,24,12))),
'waste':dict(tex=dict(gr=(0,0),mo=(1,0),di=(0,1),st=(1,1)),sp=dict(
 ribsX=('B',0,0,290,120,50),skullX=('B',0,1,220,110,60,1),spireX=('B',0,2,330,60,40,1),rockX4=('B',1,0,300,105,60,1),towerX=('B',1,1,440,130,90,1),runeX=('B',1,2,215,46,36,1,[90,110,0,'#6ac8ff']),spearX=('C',0,0,150,40,16),shieldX=('C',0,1,86,48,20),deadX=('C',0,2,104,54,24),flagX=('C',0,3,190,14,10),swordX=('C',1,0,130,40,20),boneX=('C',1,1,80,46,20),rockX3=('C',1,2,110,48,22),bushX1=('C',1,3,78),rockX2=('C',2,0,140,58,32,1),wagonX=('C',2,1,150,80,36),horseX=('C',2,2,86,64,26),cairnX=('C',2,3,150,38,22))),
'ruins':dict(tex=dict(gr=(0,0),mo=(0,1),di=(1,0),st=(1,1)),sp=dict(
 houseR=('B',0,0,400,165,120,1,[250,90,0,'#ff6a2a']),wallR=('B',0,1,150,110,30,1),archR=('B',0,2,350),stepR=('B',1,0,230,120,80,1),deadR1=('B',1,1,290),rockR4=('B',1,2,280,105,60,1),stallR=('C',0,0,205,92,44),cartR=('C',0,1,125,60,28),barrelR=('C',0,2,100,42,22),wellR=('C',0,3,165,60,36,1),lampR=('C',1,0,215,10,8,0,[190,140,34,'#ff9a3a']),statR=('C',1,1,205,62,36,1),ashR=('C',1,2,118,66,28),fireR=('C',1,3,84,36,22,0,[220,30,0,'#ff6a2a']),rockR1=('C',2,0,112,54,28,1),rockR2=('C',2,1,104,46,26,1,[120,40,0,'#ff5a1a']),boneR=('C',2,2,50),beamR=('C',2,3,72,44,18))),
'crystal':dict(tex=dict(cf=(0,0),kf=(1,1),xf=(1,0),ff=(0,1)),sp=dict(
 wall=('B',0,0,264),win=('B',0,1,264),arch=('B',0,2,400),big=('B',1,0,235,100,56,1,[300,90,0,'#4aa0d8']),miner=('B',1,1,215,96,52,1,[200,80,0,'#4a90c8']),lift=('B',1,2,330,122,70,1),cl1=('C',0,0,112,44,24,0,[190,50,0,'#4aa0d8']),shard=('C',0,1,150,24,20,0,[150,70,0,'#4aa0d8']),cart=('C',0,2,118,58,34),rail=('C',0,3,72),tool=('C',1,0,74,34,16),beam=('C',1,1,235,14,12),crate=('C',1,2,116,56,32),lamp=('C',1,3,70,12,10,0,[250,34,0,'#ffb45a']),eggs=('C',2,0,104,60,34),web=('C',2,1,150),skel=('C',2,2,86,42,22),stal=('C',2,3,175,54,30,1))),
'abbey':dict(tex=dict(cf=(0,0),kf=(0,1),xf=(1,0),rug=(1,1)),sp=dict(
 wall=('B',0,0,264),win=('B',0,1,264),arch=('B',0,2,430),gate=('B',1,0,210,120,24,1),pil=('B',1,1,290,36,34,1),door=('B',1,2,330),altar=('C',0,0,265,100,52,1,[260,110,0,'#ffc880']),bench=('C',0,1,128,64,34),shelf=('C',0,2,185,60,32,1),desk=('C',0,3,128,60,36,0,[170,90,20,'#ffc880']),table=('C',1,0,122,82,44,0,[200,90,0,'#ffc880']),chair=('C',1,1,195,52,40,1),monk=('C',1,2,150,46,30,1),bell=('C',1,3,172,72,44,1),cand=('C',2,0,150,14,10,0,[250,130,0,'#ffc880']),tomb=('C',2,1,130,78,46),ban=('C',2,2,176),ice=('C',2,3,110))),
'forge':dict(tex=dict(cf=(0,0),kf=(1,0),xf=(1,1),rug=(0,1)),sp=dict(
 wall=('B',0,0,264),win=('B',0,1,264),arch=('B',0,2,380),furn=('B',1,0,370,140,80,1,[420,110,0,'#ff7a2a']),gate=('B',1,1,210),pil=('B',1,2,220,44,40,1),anvil=('C',0,0,98,46,28),cauld=('C',0,1,190,76,40,0,[320,90,0,'#ff8a2a']),rack=('C',0,2,160,60,26,1),ingot=('C',0,3,66,44,24),spade=('C',1,0,104,42,22),gear=('C',1,1,150,56,20,1),bell=('C',1,2,118,64,32),hook=('C',1,3,170),coal=('C',2,0,72,54,26,0,[110,20,0,'#c84a1a']),bench=('C',2,1,112,68,36),trough=('C',2,2,92,50,34),braz=('C',2,3,140,30,22,0,[290,110,0,'#ff8a2a'])))}
Q=1.3;WZ=1.5;META={}
for r,d in R.items():
    S={k:Image.open(glob.glob(D+f'Act_*/act*_{dict(winter='winterwood').get(r,r)}_{k}.png')[0]) for k in 'ABC'};P={};M={'m':{},'z':{},'f':{},'l':{}}
    for n,v in d['sp'].items():
        s,row,col,H=v[:4];im=S[s].crop((col*512,row*512,col*512+512,row*512+512)).convert('RGBA');a=np.array(im)[...,3];ys,xs=np.where(a>24);im=im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
        if n in('wall','win'):# the frayed ends off, so that pieces meet clean
            w=im.width;im=im.crop((int(w*.035),0,int(w*.965),im.height))
        k=min(1,H*Q/im.height);im=im.resize((max(1,round(im.width*k)),max(1,round(im.height*k))),Image.LANCZOS);P[n]=np.array(im);M['z'][n]=round(H/im.height/WZ,4)
        if len(v)>4:M['f'][n]=[v[4],v[5]]+([1] if len(v)>6 and v[6] else [])
        if len(v)>7:M['l'][n]=v[7]
    W=1536;x=y=rh=0
    for k in sorted(P,key=lambda k:-P[k].shape[0]):
        h,w=P[k].shape[:2]
        if x+w>W:x=0;y+=rh+2;rh=0
        M['m'][k]=[x,y,w,h];x+=w+2;rh=max(rh,h)
    A=np.zeros((y+rh,W,4),np.uint8)
    for k,(x,y,w,h) in M['m'].items():A[y:y+h,x:x+w]=P[k]
    enc=lambda im,q:(lambda b:(im.save(b,'WEBP',quality=q,method=6),'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode())[1])(io.BytesIO())
    T={k:enc(S['A'].convert('RGB').crop((c*512,rw*512,c*512+512,rw*512+512)),80) for k,(rw,c) in d['tex'].items()}
    j='RKIT('+json.dumps(r)+','+json.dumps({'p':enc(Image.fromarray(A),86),'t':T},separators=(',',':'))+');';open(D+f'out/kit_{r}.js','w').write(j);META[r]=M;print(r,A.shape,round(len(j)/1e6,2),'MB')
open(D+'out/meta.json','w').write(json.dumps(META,separators=(',',':')));print(len(json.dumps(META)))
