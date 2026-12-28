"""Every piece on his two sheets, cut out with its own name. pieces.get() -> {name: BGRA}"""
import numpy as np,cv2
from scipy import ndimage as N
from cut import load
# name: sheet, a point inside it, and the box it lies in (pieces that touch are parted by the box)
P=dict(
 oak0=('forest',8,42,136,235),oak1=('forest',134,42,244,222),dead=('forest',246,46,347,222),pine0=('forest',337,40,424,250),pine1=('forest',424,32,507,220),red=('forest',502,30,607,218),oak2=('forest',616,30,710,146),
 rock0=('forest',720,62,797,128),rock1=('forest',677,130,769,188),rock2=('forest',630,196,745,262),rock3=('forest',657,242,811,320),rock4=('forest',16,240,122,310),stump0=('forest',782,212,845,256),stump1=('forest',562,256,648,315),
 log0=('forest',442,243,530,316),log1=('forest',498,218,615,290),slab=('forest',570,140,676,216),bush0=('forest',133,252,195,306),bush1=('forest',362,252,432,312),bush2=('forest',744,180,797,222),bush3=('forest',768,122,834,182),mound=('forest',198,222,355,326),tuft=('forest',203,210,254,246),
 cliff=('forest',1380,24,1535,194),arch0=('forest',1104,34,1230,166),arch1=('forest',1222,60,1377,205),ruin=('forest',977,118,1250,236),pond=('forest',1256,160,1530,332),
 g_grass0=('forest',790,42,934,144),g_dirt0=('forest',898,34,1064,160),g_grass1=('forest',998,32,1108,102),g_mix=('forest',812,130,980,226),g_dirt1=('forest',820,206,1002,332),g_grass2=('forest',1054,204,1192,284),g_dirt2=('forest',1128,234,1293,332),
 house=('town',4,50,265,332),church=('town',244,34,505,342),smithy=('town',494,48,764,336),shop=('town',760,44,994,326),inn=('town',984,20,1284,334),gate=('town',1282,24,1535,332),
 well=('town',2,322,156,478),notice=('town',156,330,309,480),stall=('town',311,328,477,484),cart=('town',472,330,630,482),pen=('town',622,328,812,484),arch=('town',806,304,984,500),wall=('town',984,330,1326,488),irong=('town',1324,322,1530,488),
 crate=('town',16,512,73,580),barrel=('town',78,512,124,580),sack=('town',130,516,179,576),box=('town',184,514,232,568),crates=('town',234,496,333,574),wheel0=('town',338,500,410,570),sign=('town',428,494,484,585),lamp=('town',504,488,569,594),torch=('town',586,480,626,590),
 cross=('town',642,492,700,602),seat=('town',714,500,762,590),statue=('town',764,464,840,608),grave=('town',848,510,904,596),fence=('town',926,492,1043,590),wheel1=('town',1058,506,1144,582),boxes=('town',1152,504,1252,590),fire=('town',1264,488,1394,590),flag=('town',1406,482,1472,610),
 rubble=('town',15,578,200,682),tree=('town',216,580,290,684),palis=('town',280,580,533,684),stand=('town',532,580,660,692),
 g_cob0=('town',660,600,798,690),g_cob1=('town',796,606,920,678),g_gr0=('town',922,586,1049,656),g_st0=('town',1046,592,1160,660),g_st1=('town',1156,592,1291,664),g_gr1=('town',1291,592,1414,662),g_st2=('town',1411,592,1530,660),g_st3=('town',1018,640,1115,698),g_st4=('town',1117,640,1217,698),g_st5=('town',1233,640,1335,698))
# holes one can see through, by a point in each (sheet pixels)
HOLES=dict(town=[(888,385),(74,392)],forest=[(1163,95),(1300,130),(1175,150)])
# bits of a neighbour that touch a piece: boxes to leave out (sheet pixels)
OUT=dict(oak0=[(8,204,49,235),(97,194,136,235)],pine0=[(337,215,424,250)],arch0=[(1104,131,1178,166)],cliff=[(1380,168,1452,194)],log0=[(498,240,530,264)],shop=[(983,165,994,326)],pen=[(798,424,812,484),(622,420,634,484)],cart=[(619,330,630,440)],arch=[(806,356,815,500)],log1=[(498,272,520,290)],g_gr0=[(980,646,1010,656)])
KEEP=dict(pond=[(1256,240),(1278,226),(1372,168),(1402,163),(1440,180),(1526,238),(1530,252),(1480,302),(1430,332),(1256,332)],arch1=[(1222,60),(1377,60),(1377,164),(1338,182),(1290,205),(1222,205)],ruin=[(977,118),(1106,118),(1112,144),(1165,164),(1250,194),(1250,236),(977,236)])
def get():
    O={};S={f:load(f) for f in('forest','town')};A={}
    for f,(a,o,l,s) in S.items():
        al=~o;n=set()
        for x,y in HOLES[f]:
            w=l[max(0,y-6):y+7,max(0,x-6):x+7];v=w[w>0]
            if len(v):n.add(int(np.bincount(v).argmax()))
        al&=~N.binary_dilation(np.isin(l,list(n)),iterations=1) if n else True;A[f]=(a,al)
    for k,(f,x0,y0,x1,y1) in P.items():
        a,al=A[f];c=a[y0:y1,x0:x1];m=al[y0:y1,x0:x1];m=m.copy()
        for u0,v0,u1,v1 in OUT.get(k,[]):m[max(0,v0-y0):max(0,v1-y0),max(0,u0-x0):max(0,u1-x0)]=0
        if k in KEEP:z=np.zeros(m.shape,np.uint8);cv2.fillPoly(z,[np.array(KEEP[k])-(x0,y0)],1);m&=z>0
        l,n=N.label(m);s=N.sum(m,l,range(1,n+1));b=int(np.argmax(s))+1
        H,W=m.shape;keep=np.zeros_like(m)
        for i,ob in enumerate(N.find_objects(l)):   # the piece itself, and loose bits wholly inside its box
            t=ob[0].start==0 or ob[1].start==0 or ob[0].stop==H or ob[1].stop==W
            if i+1==b or (not t and s[i]>5):keep|=l==i+1
        ys,xs=np.nonzero(keep);A2=keep*255.
        if k in('torch','fire','lamp'):g=c.max(-1);yy=np.arange(H)[:,None]/H;f2=(yy<(.62 if k!='lamp' else .75))&(np.arange(W)[None]>(0 if k!='lamp' else W*.45));A2=np.where(f2,A2*np.clip((g-14)/60.,0,1),A2)
        q=np.dstack([c,A2.astype(np.uint8)])[ys.min():ys.max()+1,xs.min():xs.max()+1];O[k]=q
    return O
if __name__=='__main__':
    O=get();W=np.full((1500,1900,3),(110,60,110),np.uint8);x=y=r=0
    for k,q in sorted(O.items(),key=lambda t:-t[1].shape[0]):
        h,w=q.shape[:2]
        if x+w>1900:x=0;y+=r+4;r=0
        a=q[...,3:]/255.;W[y:y+h,x:x+w]=W[y:y+h,x:x+w]*(1-a)+q[...,:3]*a;cv2.putText(W,k,(x+2,y+10),0,.38,(255,255,255),1);x+=w+5;r=max(r,h)
    cv2.imwrite('/tmp/a.png',W[:y+r])
