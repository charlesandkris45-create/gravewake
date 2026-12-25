# Hollowmere's east side: the gate and its rocks go, and a road runs out of town and up into the trees. town.webp, 2048 x 1024
import os,json,math,re
import numpy as np,cv2
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__));OUT=os.environ.get('OUT','/tmp');rng=np.random.default_rng(12)
W,H=2048,1024;old=np.array(Image.open(here+'/tiles/town_old.png').convert('RGB')).astype(np.float32);A=np.zeros((H,W,3),np.float32);A[:,:1536]=old
wood=np.array(Image.open(here+'/tiles/wood.png').convert('RGBA'))
WD={"pine":[0,0,90,115],"oak":[92,0,92,115],"elm":[186,0,93,115],"dead0":[281,0,83,115],"dead1":[366,0,86,109],"moss0":[0,117,89,99],"dead2":[91,117,85,99],"dead3":[178,117,84,100],"moss1":[264,117,92,95],"rock1":[358,117,86,96],"rock3":[0,219,90,82],"rock0":[92,219,89,69],"snag":[183,219,60,73],"thorn":[245,219,89,71],"bush":[336,219,84,66],"log0":[0,303,90,61],"stump":[277,303,83,61],"rock2":[0,366,87,61],"g0":[144,366,30,26],"g1":[176,366,29,26],"cl":[207,366,35,31],"dirt":[281,366,28,15],"cob":[311,366,40,28]}
def cut(k):a,b,w,h=WD[k];return wood[b:b+h,a:a+w]
def noise(s,o=4,seed=0):
    r=np.random.default_rng(seed);n=np.zeros((H,W),np.float32);a=1
    for i in range(o):
        q=max(2,s/2**i);g=r.standard_normal((int(H/q)+3,int(W/q)+3)).astype(np.float32);n+=a*cv2.resize(g,(int(q*g.shape[1]),int(q*g.shape[0])),interpolation=cv2.INTER_CUBIC)[:H,:W];a*=.55
    return n/n.std()
def ss(a,b,v):t=np.clip((v-a)/(b-a),0,1);return t*t*(3-2*t)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);n1,n2,n3=noise(120,5,1),noise(28,4,2),noise(7,3,3)
def tile(k,z=2):
    t=cut(k)[...,:3];t=np.concatenate([t,t[:,::-1]],1);t=np.concatenate([t,t[::-1]],0);t=cv2.resize(t,None,fx=z,fy=z,interpolation=cv2.INTER_NEAREST);return np.tile(t,(H//t.shape[0]+1,W//t.shape[1]+1,1))[:H,:W].astype(np.float32)
ROAD=np.array([(1130,770),(1230,730),(1330,680),(1440,640),(1560,632),(1670,615),(1765,560),(1830,470),(1858,370),(1866,250),(1872,120),(1876,-60)],float)
def curve(P,n=26):
    o=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for t in np.linspace(0,1,n,endpoint=False):o.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    return np.array(o)
RC=curve(ROAD);m=np.full((H,W),255,np.uint8);cv2.polylines(m,[RC.astype(np.int32)],False,0,1);rd=cv2.distanceTransform(m,cv2.DIST_L2,5)
# the land: grass, worn earth, broken paving, as in the wood itself but in the town's light
G=tile('g0')*(.95+.12*n1+.1*n3)[...,None];G=np.where((n1*.65+n2*.4>.8)[...,None],tile('g1')*.85,G);G=np.where(((n2>.9)&(n1<.5))[...,None],tile('cl')*.8,G)
D=tile('dirt')*(1.+.12*n2+.1*n3)[...,None];C=tile('cob')*1.05;w_=46+n2*9+n1*6
R=np.where(((n1*.5+n2*.6>.1)|(xx<1330)&(n2>-1.))[...,None],C,D);L=np.where((rd<w_)[...,None],R,G);L=np.where(((rd>=w_)&(rd<w_+7+n3*2))[...,None],G*.5+D*.2,L)
L=L*np.array([.74,.66,.6],np.float32)*.92
# where it takes over from the old picture
poly=np.array([(1140,520),(1190,440),(1250,470),(1330,452),(1536,430),(2060,-20),(2060,1040),(1300,1040),(1296,985),(1310,930),(1420,900),(1540,868),(1430,845),(1300,800),(1190,790),(1130,740)]);pm=np.zeros((H,W),np.uint8);cv2.fillPoly(pm,[poly],255);sd=cv2.distanceTransform(pm,cv2.DIST_L2,5)-cv2.distanceTransform(255-pm,cv2.DIST_L2,5)
k=sd+n2*13+n3*5;k=np.where(xx>1524,99,k)
port=np.hypot((xx-1477)/80,(yy-768)/86)+n3*.05;k=np.where((port<1.)&(xx<1533),-99,k);take=k>0
A=np.where(take[...,None],L,A);edge=np.exp(-(k/7)**2);A*=(1-.25*edge*(np.abs(k)<20))[...,None]
def put(kd,X,Y,z,f=False,dark=1.,sh=1):
    s=cut(kd);s=s[:,::-1] if f else s;s=cv2.resize(s,None,fx=z,fy=z,interpolation=cv2.INTER_NEAREST);h,w=s.shape[:2];x0,y0=int(X-w/2),int(Y-h+6)
    if sh:q=((xx-X-w*.1)/(w*.46))**2+((yy-Y+4)/(w*.16))**2;a,b=max(0,int(Y-w*.4)),min(H,int(Y+w*.4));A[a:b]*=(1-.5*np.exp(-q[a:b]*1.4))[...,None]
    a0,b0,a1,b1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
    if a1<=a0 or b1<=b0:return
    c=s[b0-y0:b1-y0,a0-x0:a1-x0];m=c[...,3]>110;g=c[...,:3].astype(np.float32);grey=g.mean(2,keepdims=True);lum=grey>210
    A[b0:b1,a0:a1][m]=(np.where((g.max(2)-g.min(2)<14)[...,None]&(grey>70)&(grey<190)&(np.arange(b0,b1)[:,None,None]>Y-16),A[b0:b1,a0:a1]*.72,g*np.array([.86,.8,.76])*dark))[m]
T=[];big=['pine','pine','oak','oak','elm','dead0','dead1','pine'];low=['bush','bush','thorn','stump','rock0','rock1','snag','log0','moss0','moss1','rock2']
def near(X,Y):return rd[min(H-1,max(0,int(Y))),min(W-1,max(0,int(X)))]
for Y in range(60,H+190,46):
    for X in range(1150,W+60,74):
        a,b=X+rng.uniform(-30,30),Y+rng.uniform(-18,18);iy,ix=min(H-1,int(b)),min(W-1,max(0,int(a)))
        if not take[iy,ix] and not(b<470 and a>1540):continue
        d=near(a,min(b,H-1))
        if 1290<a<1585 and 780<b<1010:continue
        if 1290<a<1600 and b>=1010:
            T.append((rng.choice(low),a,b+20,rng.uniform(1.3,1.7)));continue
        if math.hypot((a-1477)/150,(b-790)/150)<1 or (a<1330 and b>790 and b<930) or (a<1560 and 795<b<905):continue
        # open ground on the town side; the trees close in as the road goes on
        far=ss(1250,1650,np.float32(a));need=132-34*far
        if d<62:continue
        if d<need:
            if rng.random()<.3+.2*far:T.append((rng.choice(low),a,b,rng.uniform(1.25,1.6)))
        elif rng.random()<.35+.62*far or b>930:
            # nothing tall right in front of the road
            below=[near(a+q,b-r_) for q in(-40,0,40) for r_ in(60,120,170)]
            T.append((rng.choice(big),a,b,rng.uniform(1.7,2.15)) if min(below)>56 else (rng.choice(low),a,b,rng.uniform(1.2,1.6)))
T+=[('moss1',1168,640,1.5),('moss0',1185,560,1.7),('rock1',1262,560,1.7),('oak',1225,520,1.9),('stump',1262,775,1.2),('bush',1190,690,1.3),('bush',1372,755,1.25)]
for kd,X,Y,z in sorted(T,key=lambda t:t[2]):put(kd,X,Y,z,rng.random()<.5,1-.22*float(ss(1500,1950,np.float32(X))))
# lantern posts beside the road
LM=[(1282,652),(1512,574),(1716,650),(1764,440),(1938,330)]
for X,Y in LM:
    for a,b,c,d,col in((-3,-62,3,4,(20,13,9)),(-1,-60,1,2,(96,68,44)),(-3,-64,20,-59,(20,13,9)),(-1,-63,18,-61,(110,80,52)),(12,-58,24,-40,(20,13,9)),(14,-56,22,-42,(255,196,96)),(16,-53,20,-45,(255,240,200))):A[Y+b:Y+d,X+a:X+c]=col
# night: warm by the lanterns, deep under the trees and at the edges
g=np.zeros((H,W),np.float32)
for X,Y in LM:g+=np.exp(-(((xx-X-18)/120)**2+((yy-Y+6)/84)**2))
new=ss(1500,1600,xx)*1.;sh=ss(1540,1980,xx)*.18+ss(420,60,yy)*.45*new+ss(840,1024,yy)*.45*np.maximum(new,take*1.)+ss(1930,2048,xx)*.4
A*=np.clip(1-sh,.12,1)[...,None];A=A*(1+.7*g[...,None]*np.array([1.,.72,.42],np.float32)*(xx>1140)[...,None])
im=Image.fromarray(A.clip(0,255).astype(np.uint8));im.save(OUT+'/town_new.png');im.save(here+'/town.webp',quality=82,method=6);json.dump({'lamps':LM,'road':[[int(a),int(b)] for a,b in ROAD]},open(here+'/town.json','w'));print(os.path.getsize(here+'/town.webp'))
