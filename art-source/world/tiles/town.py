"""Hollowmere painted afresh from his town sheet. Every shop, person, sign and path is where the game expects it (oldtown.png gives the waypoint, the chest and the signs)."""
import numpy as np,cv2,json,math
from pieces import get
from ground import cands,grow,SETS
O=get();W,H=2048,1024;Z=1.6;r=np.random.RandomState(12)
WK=json.load(open('town_walk.json'))['WALK'];LAMP=[[1282,652],[1512,574],[1716,650],[1764,440],[1938,330]];ROAD=[[1130,770],[1230,730],[1330,680],[1440,640],[1560,632],[1670,615],[1765,560],[1830,470],[1858,370],[1866,250],[1872,120],[1876,-60]]
def tex(k,s):return cv2.resize(np.clip(grow(cands(O,SETS[k]),int(W/Z)+2,int(H/Z)+2,s),0,255),None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC)[:H,:W].clip(0,255)
def noise(c,seed):return cv2.resize(np.random.RandomState(seed).rand(H//c+3,W//c+3).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
def sm(a,b,v):t=np.clip((v-a)/(b-a),0,1);return t*t*(3-2*t)
gr,mo,di,co,cd=[tex(k,i) for i,k in enumerate(('grass','moss','dirt','cob','cobd'))]
n1=noise(90,1)*.6+noise(28,2)*.3+noise(9,3)*.2;n2=noise(60,5)*.6+noise(14,6)*.4
poly=np.zeros((H,W),np.uint8);cv2.fillPoly(poly,[np.array(WK,np.int32)],255);sq=poly.copy();sq[:,1150:]=0
dq=cv2.distanceTransform(255-sq,cv2.DIST_L2,5)
rd=np.full((H,W),255,np.uint8);cv2.polylines(rd,[np.array(ROAD,np.int32)],False,0,1);cv2.line(rd,(1130,770),(1060,770),0,1);cv2.line(rd,(1240,735),(1470,850),0,1);dr=cv2.distanceTransform(rd,cv2.DIST_L2,5)
def mix(a,b,m):return a*(1-m[...,None])+b*m[...,None]
G=mix(gr,mo,sm(.50,.62,n2));G=mix(G,di,sm(66,50,dr+(n1-.5)*46));sh=sm(74,56,dr+(n1-.5)*46)*sm(50,60,dr+(n1-.5)*46);G*=1-.30*sh[...,None]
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
HO=[(925,-10,1275,392),(1290,-60,1680,350),(510,-59,870,361),(134,-13,545,422),(95,300,400,626)]
for z in range(5200):
    x,y=r.uniform(-20,W+20),r.uniform(10,H+230)
    if x<1150 and y>60 and not(x<70 and y>200) and not(x<250 and y>880):continue
    if x>1680 or y>380 or x<1150:pass
    elif y>120:continue
    k=T[r.randint(len(T))];k='pine0' if k=='red' and r.rand()<.55 else k;s=r.uniform(1.25,1.6);h=sizes[k][0]*s;w=sizes[k][1]*s
    yy=np.arange(max(0,int(y-h*.95)),min(H,int(y+8)),8);xx=np.clip(np.array([x-w*.36,x,x+w*.36]).astype(int),0,W-1)
    if len(yy) and big[np.ix_(yy,xx)].any():continue
    if any(x+w*.5>a+6 and x-w*.5<c-6 and y-h<d-50 and y>b+60 for a,b,c,d in HO[:2]):continue
    if any(math.hypot(x-a,(y-b)*1.7)<44 for a,b in base):continue
    base.append((x,y));add(k,x,y,s,flip=r.rand()<.5,sh=30)
for z in range(900):
    x,y=r.uniform(1150,W),r.uniform(330,H+20)
    k=['bush0','bush1','bush2','bush3','mound','rock0','rock1','rock2','rock4','stump1','log1','tuft','log0'][r.randint(13)];s=r.uniform(1.1,1.45);h=sizes[k][0]*s;w=sizes[k][1]*s;yy=np.clip(np.array([y-h*.8,y-h*.4,y]).astype(int),0,H-1);xx=np.clip(np.array([x-w*.45,x,x+w*.45]).astype(int),0,W-1)
    if poly[np.ix_(yy,xx)].any() or any(math.hypot(x-a,(y-b)*1.7)<58 for a,b in base):continue
    base.append((x,y));add(k,x,y,s,flip=r.rand()<.5,sh=0)
    if len(base)>420:break
# ---- the town
def tl(k,x,y,s,ys):L.append((ys,k,x,s,dict(tl=y)))
tl('inn',1290,-62,1.3,330);tl('church',510,-59,1.4,300);tl('smithy',134,-13,1.55,330);tl('shop',925,-14,1.5,380);tl('house',90,296,1.2,600)
add('statue',905,287,1.15,sh=26);add('cross',470,60,1.2);add('flag',1290,420,1.25);add('barrel',585,262,1.25);add('sack',912,322,1.2);add('crates',1262,405,1.2)
add('well',172,826,1.35);add('pen',118,1010,1.45);add('cart',1186,985,1.45);add('stall',978,1040,1.45) if 0 else None
add('crates',1080,676,1.25);add('rock3',1172,602,1.05);add('bush1',1120,545,1.2);add('stump1',1264,778,1.2);add('bush1',1376,758,1.25);add('sign',1168,650,1.2)
add('barrel',455,640,1.25);add('barrel',425,652,1.25);add('sack',470,652,1.2);add('wheel0',118,650,1.1);add('box',250,656,1.2)
for x,y in((40,592),(100,634),(262,745)):pass
add('fence',60,640,1.3);add('fence',190,730,1.3);add('palis',214,905,1.0)
for x in(430,925):add('wall',x,1196,1.5)
add('irong',1395,1100,1.2) if 0 else None
for x,y in LAMP:add('lamp',x+12,y+9,.98)
add('fire',632,790,1.18);add('torch',1555,824,1.15);add('grave',870,60,1.2)
old=cv2.imread('oldtown.png').astype(np.float32);LT=[]
wp=np.zeros((H,W),np.uint8);cv2.ellipse(wp,(757,568),(172,92),0,0,360,255,-1);cv2.rectangle(wp,(626,436),(682,585),255,-1);cv2.rectangle(wp,(838,424),(884,585),255,-1);wp=cv2.GaussianBlur(wp,(0,0),2).astype(np.float32)[...,None]/255
img[:]=img*(1-wp)+old*1.35*wp
for y,k,x,s,o in sorted(L,key=lambda t:t[0]):
    if o.get('sh') is not None or 'tl' not in o:shadow(x,y-6*s,sizes[k][1]*s*.42,.5)
    if 'tl' in o:shadow(x+sizes[k][1]*s*.5,o['tl']+sizes[k][0]*s*.80,sizes[k][1]*s*.52,.55);put(k,x,o['tl'],s,tl=True)
    else:put(k,x,y,s,flip=o.get('flip',False))
# the arch down to the test gate, with the dark in it
h=round(sizes['arch1'][0]*1.2);cv2.fillPoly(img,[np.array([(1449,800),(1449,722),(1462,700),(1480,694),(1497,704),(1505,726),(1505,786)])],(5,4,6));put('arch1',1482,822,1.2)
# the stash chest
cm=np.zeros((H,W),np.uint8);cv2.fillPoly(cm,[np.array([(302,566),(304,554),(322,545),(366,539),(384,546),(388,560),(387,600),(314,622),(302,612)])],255);cm=cv2.GaussianBlur(cm,(0,0),.8).astype(np.float32)[...,None]/255;shadow(346,616,52);img[:]=img*(1-cm)+np.clip(old*1.45,0,255)*cm
# ---- night, and what burns in it
Y,X=np.mgrid[0:H,0:W].astype(np.float32);amb=np.array([.62,.55,.52],np.float32);A=np.ones((H,W,3),np.float32)*amb
def lamp(x,y,R,k,c=(.34,.68,1.)):A[:]+=(np.exp(-(((X-x)**2+((Y-y)*1.35)**2)/(R*R)))*k)[...,None]*np.array(c,np.float32)
lamp(632,760,300,.72);lamp(305,250,200,.62);lamp(433,285,120,.35);lamp(735,300,130,.40);lamp(1100,300,190,.36);lamp(1480,230,210,.55);lamp(230,560,160,.32);lamp(757,560,170,.30,(1.,.62,.30));lamp(1555,730,120,.5)
for x,y in LAMP:lamp(x+18,y-20,150,.62)
vg=1-.52*sm(.62,1.2,np.hypot((X-1000)/1150,(Y-540)/640));img=np.clip(img*A*vg[...,None],0,255)
for x0,y0,x1,y1 in((248,126,468,180),(666,114,843,166),(1002,158,1193,210),(241,423,392,476)):img[y0:y1,x0:x1]=old[y0:y1,x0:x1]
cv2.imwrite('/tmp/newtown.png',img.astype(np.uint8))
