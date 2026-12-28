"""Hollowmere painted afresh from his town sheet. Every shop, person, sign and path is where the game expects it (oldtown.png gives the waypoint, the chest and the signs)."""
import numpy as np,cv2,json,math
from pieces import get
from ground import cands,grow,SETS
O=get();W,H=2800,1232;# a fifth bigger than it was, and room to the east for the way into the trees
Z=1.6;r=np.random.RandomState(12)
WK=json.load(open('town_walk.json'))['WALK'];LAMP=[[1538, 782], [1814, 689], [2059, 780], [2117, 528], [2326, 396]];ROAD=[[1356, 924], [1476, 876], [1596, 816], [1728, 768], [1872, 758], [2004, 738], [2118, 672], [2196, 564], [2230, 444], [2239, 300], [2246, 144], [2251, -72]]
def tex(k,s):return cv2.resize(np.clip(grow(cands(O,SETS[k]),int(W/Z)+2,int(H/Z)+2,s),0,255),None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC)[:H,:W].clip(0,255)
def noise(c,seed):return cv2.resize(np.random.RandomState(seed).rand(H//c+3,W//c+3).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
def sm(a,b,v):t=np.clip((v-a)/(b-a),0,1);return t*t*(3-2*t)
gr,mo,di,co,cd=[tex(k,i) for i,k in enumerate(('grass','moss','dirt','cob','cobd'))]
n1=noise(90,1)*.6+noise(28,2)*.3+noise(9,3)*.2;n2=noise(60,5)*.6+noise(14,6)*.4
poly=np.zeros((H,W),np.uint8);cv2.fillPoly(poly,[np.array(WK,np.int32)],255);sq=poly.copy();sq[:,1380:]=0
dq=cv2.distanceTransform(255-sq,cv2.DIST_L2,5)
rd=np.full((H,W),255,np.uint8);cv2.polylines(rd,[np.array(ROAD,np.int32)],False,0,1);cv2.line(rd,(1356,924),(1272,924),0,1);cv2.line(rd,(1488,882),(1764,1020),0,1);dr=cv2.distanceTransform(rd,cv2.DIST_L2,5)
def mix(a,b,m):return a*(1-m[...,None])+b*m[...,None]
G=mix(gr,mo,sm(.50,.62,n2));yy0=np.arange(H,dtype=np.float32)[:,None];wide=34*sm(640,420,yy0);G=mix(G,di,sm(66,50,dr-wide+(n1-.5)*46));sh=sm(74,56,dr-wide+(n1-.5)*46)*sm(50,60,dr-wide+(n1-.5)*46);G*=1-.30*sh[...,None]
C=mix(co,cd,sm(.42,.62,n1));C=mix(C,mix(di,gr,sm(.4,.6,n2)),sm(.80,.90,noise(34,8)*.7+noise(11,9)*.35)*.75)
G=mix(G,C,sm(96,74,dq+(n1-.5)*90))
img=G.astype(np.float32)
def put(k,x,y,s,flip=False,tl=False,shade=1.):
    q=O[k];q=q[:,::-1] if flip else q;h,w=q.shape[:2];w2,h2=round(w*s),round(h*s);a=q[...,3:].astype(np.float32)/255;c=q[...,:3].astype(np.float32)*a
    c=cv2.resize(c,(w2,h2),interpolation=cv2.INTER_CUBIC);a=cv2.resize(a[...,0],(w2,h2),interpolation=cv2.INTER_LINEAR);b=cv2.GaussianBlur(c,(0,0),1.1);c=np.clip(c+.55*(c-b),0,255)*shade
    x0,y0=(int(x),int(y)) if tl else (int(x-w2/2),int(y-h2))
    X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+w2),min(H,y0+h2)
    if X1<=X0 or Y1<=Y0:return
    a=a[Y0-y0:Y1-y0,X0-x0:X1-x0,None];c=c[Y0-y0:Y1-y0,X0-x0:X1-x0];img[Y0:Y1,X0:X1]=img[Y0:Y1,X0:X1]*(1-a)+np.minimum(c,255*a)
def shadow(x,y,w,k=.55):
    m=np.zeros((H//4,W//4),np.float32);cv2.ellipse(m,(int(x/4),int(y/4)),(max(1,int(w/4)),max(1,int(w*.34/4))),0,0,360,1,-1);m=cv2.resize(cv2.GaussianBlur(m,(0,0),max(1,w/22)),(W,H));img[:]*=1-k*m[...,None]
L=[]
def add(k,x,y,s,**o):L.append((y,k,x,s,o))
sizes={k:O[k].shape for k in O}
# ---- the wood round it
big=cv2.dilate(poly,np.ones((41,41),np.uint8))>0;T=['oak0','oak1','pine0','pine1','pine1','pine0','oak0','oak1','red','dead'];base=[]
HO=[(1144,62,1494,464),(1586,-6,1976,404),(649,1,1009,421),(202,51,613,486),(80,486,400,824)]
for z in range(8200):
    x,y=r.uniform(-20,W+20),r.uniform(10,H+230)
    if x<1380 and y>72 and not(x<84 and y>240) and not(x<300 and y>1060):continue
    if x>2016 or y>456 or x<1380:pass
    elif y>144:continue
    if y<640 and dr[int(np.clip(y,0,H-1)),int(np.clip(x,0,W-1))]<185:continue# the road out keeps open ground on both sides
    k=T[r.randint(len(T))];k='pine0' if k=='red' and r.rand()<.55 else k;s=r.uniform(1.25,1.6);h=sizes[k][0]*s;w=sizes[k][1]*s
    yy=np.arange(max(0,int(y-h*.95)),min(H,int(y+8)),8);xx=np.clip(np.array([x-w*.36,x,x+w*.36]).astype(int),0,W-1)
    if len(yy) and big[np.ix_(yy,xx)].any():continue
    if any(x+w*.5>a+6 and x-w*.5<c-6 and y-h<d-50 and y>b+60 for a,b,c,d in HO[:2]):continue
    if any(math.hypot(x-a,(y-b)*1.7)<44 for a,b in base):continue
    base.append((x,y));add(k,x,y,s,flip=r.rand()<.5,sh=30)
for z in range(1400):
    x,y=r.uniform(1380,W),r.uniform(396,H+20)
    k=['bush0','bush1','bush2','bush3','mound','rock0','rock1','rock2','rock4','stump1','log1','tuft','log0'][r.randint(13)];s=r.uniform(1.1,1.45);h=sizes[k][0]*s;w=sizes[k][1]*s;yy=np.clip(np.array([y-h*.8,y-h*.4,y]).astype(int),0,H-1);xx=np.clip(np.array([x-w*.45,x,x+w*.45]).astype(int),0,W-1)
    if y<640 and dr[int(np.clip(y,0,H-1)),int(np.clip(x,0,W-1))]<120:continue
    if poly[np.ix_(yy,xx)].any() or any(math.hypot(x-a,(y-b)*1.7)<58 for a,b in base):continue
    base.append((x,y));add(k,x,y,s,flip=r.rand()<.5,sh=0)
    if len(base)>680:break
# ---- the town
def tl(k,x,y,s,ys):L.append((ys,k,x,s,dict(tl=y)))
tl('inn',1586,-8,1.3,384);tl('church',649,1,1.4,360);tl('smithy',202,51,1.55,394);tl('shop',1144,58,1.5,452);tl('house',80,486,1.2,790)
add('statue',1086,360,1.15,sh=26);add('cross',560,74,1.2);add('flag',1548,504,1.25);add('barrel',690,336,1.25);add('sack',1094,396,1.2);add('crates',1514,486,1.2)
add('well',196,1010,1.35);add('pen',128,1190,1.45);add('cart',1424,1180,1.45);add('bench' if 'bench' in O else 'seat',560,452,1.1) if 0 else None
add('crates',1296,806,1.25);add('rock3',1406,722,1.05);add('bush1',1344,654,1.2);add('stump1',1517,934,1.2);add('log1',1774,967,1.25);add('bush2',1728,924,1.1);add('bush1',1651,910,1.25);add('sign',1402,780,1.2)
add('barrel',470,836,1.25);add('barrel',438,850,1.25);add('sack',488,850,1.2);add('wheel0',90,856,1.1);add('box',236,852,1.2);add('crate',1130,1160,1.2);add('barrel',1172,1166,1.2)
add('fence',60,930,1.3);add('palis',214,1112,1.0)
for x in(300,800,1160):add('wall',x,1404,1.5)
for x,y in LAMP:add('lamp',x+12,y+9,.98)
add('fire',758,948,1.18);add('torch',1866,989,1.15);add('grave',1044,72,1.2)
old0=cv2.imread('oldtown.png').astype(np.float32);LT=[];mv=lambda a,dx,dy:cv2.warpAffine(a,np.float32([[1,0,dx],[0,1,dy]]),(W,H))
wp=np.zeros((1024,2048),np.uint8);cv2.ellipse(wp,(757,568),(172,92),0,0,360,255,-1);cv2.rectangle(wp,(626,436),(682,585),255,-1);cv2.rectangle(wp,(838,424),(884,585),255,-1);wp=cv2.GaussianBlur(wp,(0,0),2).astype(np.float32)[...,None]/255
wp=mv(wp[...,0],151,112)[...,None];img[:]=img*(1-wp)+mv(old0,151,112)*1.35*wp
for y,k,x,s,o in sorted(L,key=lambda t:t[0]):
    if o.get('sh') is not None or 'tl' not in o:shadow(x,y-6*s,sizes[k][1]*s*.42,.5)
    if 'tl' in o:shadow(x+sizes[k][1]*s*.5,o['tl']+sizes[k][0]*s*.80,sizes[k][1]*s*.52,.55);put(k,x,o['tl'],s,tl=True)
    else:put(k,x,y,s,flip=o.get('flip',False))
# the stash chest
cm=np.zeros((1024,2048),np.uint8);cv2.fillPoly(cm,[np.array([(302,566),(304,554),(322,545),(366,539),(384,546),(388,560),(387,600),(314,622),(302,612)])],255);cm=cv2.GaussianBlur(cm,(0,0),.8).astype(np.float32)[...,None]/255;cm=mv(cm[...,0],16,196)[...,None];shadow(362,812,52);img[:]=img*(1-cm)+np.clip(mv(old0,16,196)*1.45,0,255)*cm
# ---- night, and what burns in it
Y,X=np.mgrid[0:H,0:W].astype(np.float32);amb=np.array([.62,.55,.52],np.float32);A=np.ones((H,W,3),np.float32)*amb
def lamp(x,y,R,k,c=(.34,.68,1.)):A[:]+=(np.exp(-(((X-x)**2+((Y-y)*1.35)**2)/(R*R)))*k)[...,None]*np.array(c,np.float32)
lamp(758,918,330,.74);lamp(373,314,210,.62);lamp(501,349,130,.35);lamp(874,360,150,.42);lamp(1319,372,200,.38);lamp(1776,284,210,.55);lamp(230,740,170,.34);lamp(908,672,180,.30,(1.,.62,.30));lamp(1866,895,120,.5)
for x,y in LAMP:lamp(x+18,y-20,150,.62)
vg=1-.52*sm(.62,1.2,np.hypot((X-1240)/1560,(Y-640)/760));img=np.clip(img*A*vg[...,None],0,255)
for x0,y0,x1,y1,dx,dy in((248,126,468,180,68,64),(666,114,843,166,139,60),(1002,158,1193,210,219,72),(241,423,392,476,-8,190)):img[y0+dy:y1+dy,x0+dx:x1+dx]=old0[y0:y1,x0:x1]
cv2.imwrite('/tmp/newtown.png',img.astype(np.uint8))
