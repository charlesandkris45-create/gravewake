import numpy as np,cv2
from PIL import Image
W,H,N=96,132,12;rng=np.random.default_rng(3);T=np.zeros((H,W*N,4),np.uint8)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);cx,cy=W/2,62;X=(xx-cx)/27;Y=(yy-cy)/46;r=np.hypot(X,Y);a=np.arctan2(Y,X)
pal=np.array([[3,4,14],[8,12,38],[16,28,78],[26,58,140],[44,104,204],[92,168,240],[176,222,255],[240,250,255]],np.float32)
def loopn(ang,ph,seed):
    s=0
    for k,(f,w) in enumerate([(3,1),(5,-1),(8,2),(13,-2),(21,3)]):s=s+np.sin(ang*f+2*np.pi*w*ph+seed*1.7+k*2.1)/(1+k*.6)
    return s/2.4
for n in range(N):
    p=n/N;edge=1+.06*loopn(a,p,1)+.1*np.clip(-Y,0,1)*np.maximum(0,loopn(a*1.0,p,4))
    q=r/edge;sp=np.sin(a*3+q*7.5-2*np.pi*p)*.5+np.sin(a*5-q*11+2*np.pi*p+1)*.3+.25*loopn(a+q*3,p,7)
    v=.6+1.9*q**2+sp*(.35+1.1*q)            # dark heart, bright swirls toward the rim
    rim=np.exp(-((q-1)/.075)**2);v=v+rim*4.6
    out=np.clip((q-1)/.42,0,1);fl=(1-out)**2.2*(1.0+loopn(a+q*1.2,p,9)*1.1)*3.4;v=np.where(q>1.03,fl,v)
    al=np.where(q<=1.06,1,np.clip(fl-.75,0,1)>.35).astype(np.float32)
    i=np.clip(v+((xx+yy)%2-.5)*.45,0,7).astype(int);c=pal[i]
    im=np.dstack([c,al*255]).astype(np.uint8);T[:,n*W:(n+1)*W]=im
# standing stones it tore through: cracked slabs round the foot
for n in range(N):
    for (sx,sy,w,h,s) in [(20,112,16,11,.8),(34,118,14,9,1),(50,119,17,10,.9),(66,115,15,11,.75),(12,106,9,8,.6),(80,107,9,9,.6)]:
        for y in range(h):
            for x in range(w):
                if (x in(0,w-1) and y in(0,h-1)):continue
                e=x==0 or y==0 or x==w-1 or y==h-1;b=.22 if e else s*(1.15 if y<3 else .62)*(.8+.35*rng.random() if n==0 else .95)
                T[sy-h+y+8,n*W+sx+x-w//2]=[min(255,int(86*b)),min(255,int(98*b)),min(255,int(126*b)),255]
Image.fromarray(T).save('tp.webp',lossless=True,quality=100,method=6)
t=cv2.imread('/home/claude/town0.png')
def clone(dst,src,feather=9):
    x0,y0,x1,y1=dst;w,h=x1-x0,y1-y0;m=np.zeros((h+2*feather,w+2*feather),np.float32);m[feather:-feather,feather:-feather]=1;m=cv2.GaussianBlur(m,(0,0),feather/2.2)[...,None]
    a=t[y0-feather:y1+feather,x0-feather:x1+feather];s=t[src[1]-feather:src[1]+h+feather,src[0]-feather:src[0]+w+feather];t[y0-feather:y1+feather,x0-feather:x1+feather]=(a*(1-m)+s*m).astype(np.uint8)
clone((668,368,842,430),(560,300))           # the word Portal
# open the south west corner up: paving where the broken fences and heaps were
free0=(905,690,1090,830)
def pave(poly):
    global t
    m=np.zeros(t.shape[:2],np.float32);cv2.fillPoly(m,[np.array(poly,np.int32)],1)
    n=cv2.resize(rng.random((64,96)).astype(np.float32),(1536,1024),interpolation=cv2.INTER_CUBIC);m=((cv2.GaussianBlur(m,(0,0),14)+(n-.5)*.35)>.5).astype(np.float32);m=cv2.GaussianBlur(m,(0,0),1.2)[...,None]
    x0,y0,x1,y1=free0;b=t[y0:y1,x0:x1];tile=np.zeros_like(t);bh,bw=b.shape[:2];row=0
    for y in range(0,1024,bh-24):
        for x in range(-(row%2)*90,1536,bw-24):
            f=np.ones((bh,bw),np.float32);f[:12]*=np.linspace(0,1,12)[:,None];f[:,:12]*=np.linspace(0,1,12)[None]
            q=b[:,::-1] if (row+x//100)%2 else b
            X0=max(0,x);ex,ey=min(1536,x+bw),min(1024,y+bh)
            if ex<=X0:continue
            f2=f[:ey-y,X0-x:ex-x,None];tile[y:ey,X0:ex]=(tile[y:ey,X0:ex]*(1-f2)+q[:ey-y,X0-x:ex-x]*f2).astype(np.uint8)
        row+=1
    d=1-np.clip((np.mgrid[0:1024,0:1536][0]-780)/420,0,.45)[...,None];t=(t*(1-m)+tile*d*m).astype(np.uint8)
pave([(300,690),(430,640),(552,668),(572,690),(566,800),(560,900),(860,905),(900,840),(1130,820),(1130,890),(880,985),(560,1012),(420,1005),(330,940),(290,820)])
keep=t.copy();pave([(530,650),(700,640),(800,680),(900,730),(900,860),(860,925),(700,930),(560,935),(530,900)])
e=np.zeros(t.shape[:2],np.float32);cv2.ellipse(e,(632,734),(66,47),0,0,360,1,-1);cv2.rectangle(e,(600,660),(668,735),1,-1);e=cv2.GaussianBlur(e,(0,0),2.2)[...,None]
t=(t*(1-e)+keep*e).astype(np.uint8)
gy,gx=np.mgrid[0:1024,0:1536].astype(np.float32);w=np.exp(-(((gx-632)/150)**2+((gy-745)/95)**2))[...,None]*(1-e);t=np.clip(t*(1+w*np.array([.35,.75,1.25],np.float32)),0,255).astype(np.uint8)

# ---- the great arch becomes the way out to the woods; a small gate beside it leads to the test areas
arch0=t[486:762,1232:1452].copy()
clone((1222,434,1462,500),(1222,366),7)
free0=(905,690,1090,830);pave([(1300,800),(1345,776),(1420,770),(1536,760),(1536,960),(1345,960),(1250,900)])
def nz(s,seed,W=1536,H=1024):
    r=np.random.default_rng(seed);return cv2.resize(r.random((H//s+2,W//s+2)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
N1=nz(26,1)*.6+nz(9,2)*.4;N2=nz(4,3);gy,gx=np.mgrid[0:1024,0:1536].astype(np.float32)
# moss creeps over the stone round the arch, thick on top edges
lum=t.mean(2);sat=t.max(2).astype(np.float32)-t.min(2);top=np.clip((cv2.GaussianBlur(lum,(0,0),1)-np.roll(cv2.GaussianBlur(lum,(0,0),1),4,0))/16,0,1)
reg=np.clip(1.45-np.hypot((gx-1343)/178,(gy-628)/158),0,1);stone=(lum>13)&(lum<150)&(sat<62)&(gy<716)
m=np.clip(((N1-.5)*3.4+reg*1.5-1.0+top*.75),0,1)*stone*(reg>0);m=np.where(m>.55,.9,np.where(m>.28,.6,0))[...,None]
g=np.clip(lum/120+.18+.25*(N2-.5),0,1)[...,None];moss=np.array([22,48,28],np.float32)*.5*(1-g)+np.array([46,106,80],np.float32)*g   # b g r
t=(t*(1-m)+moss*m).astype(np.uint8)
# banners turn from red to forest green
b=t[500:760,1170:1520].astype(np.float32);rd=(b[...,2]>b[...,1]*1.75)&(b[...,2]>38)&(b[...,1]<70)&(b[...,2]<200);yy=np.mgrid[500:760,1170:1520]
bn=((yy[1]<1232)|(yy[1]>1420))&rd;v=b[...,2].copy();b[bn]=np.stack([v*.32,v*.62,v*.24],-1)[bn];t[500:760,1170:1520]=b.astype(np.uint8)
# through the arch: moonlit wood instead of black
ins=np.zeros((1024,1536),np.uint8);cv2.ellipse(ins,(1343,612),(34,54),0,180,360,1,-1);cv2.rectangle(ins,(1309,612),(1377,668),1,-1);ins=(ins>0)&(lum<26)
sky=np.dstack([58+30*(1-(gy-560)/110),62+34*(1-(gy-560)/110),22+14*(1-(gy-560)/110)]).astype(np.float32)
tr=np.zeros((1024,1536),np.float32)
for X,w,s in[(1316,5,.5),(1328,3,.8),(1341,6,.35),(1356,4,.7),(1368,6,.45)]:tr=np.maximum(tr,(np.abs(gx-X-3*np.sin(gy/19+X))<w*(.7+.004*(gy-560)))*(1.25-s))
lv=(nz(6,7)*.6+nz(3,8)*.4>.52)&(gy<606);sky=sky*(1-np.clip(tr,0,1)[...,None]*.85)*np.where(lv,.38,1)[...,None]*np.clip((gy-546)/16,0,1)[...,None]
t=np.where(ins[...,None],sky,t).astype(np.uint8)
# grass and a dirt track spilling out of it
tp=np.clip(1-np.abs(gx-(1343-(gy-664)*.42))/(30+(gy-664)*.22),0,1)*((gy>656)&(gy<792));k=np.clip(tp*2+(N1-.5)*1.2,0,1)*((tp>0));k=(k>.5)*np.clip((792-gy)/50,0,1)
dirt=np.array([34,58,84],np.float32)*(.62+.6*N2[...,None]);t=(t*(1-k[...,None]*.7)+dirt*k[...,None]*.7).astype(np.uint8)
gr=((N1>.6)&(tp>0)&(tp<.6)&(N2>.4));t[gr]=(t[gr]*.35+np.array([34,86,58])*.65).astype(np.uint8)
# ivy hanging from the arch
r=np.random.default_rng(5)
for i in range(46):
    X=int(r.uniform(1258,1430));Y=int(500+((X-1343)/92)**2*70+r.uniform(-8,16));L=int(r.uniform(12,52))
    for y in range(L):
        xx=X+int(2*np.sin(y/5+i));c=(20,52,34) if (y//3+i)%3 else (40,96,70)
        if 0<=Y+y<1024:
            t[Y+y,xx]=c
            if (y+i)%4==0:t[Y+y,xx-2:xx+3]=(24,72,50)
# the small gate
sm=cv2.resize(arch0,(int(220*.56),int(276*.56)),interpolation=cv2.INTER_AREA);h,w=sm.shape[:2];y0,x0=694,1410
my,mx=np.mgrid[0:h,0:w].astype(np.float32);ma=np.maximum(np.clip(1.06-np.hypot((mx-w*.5)/(w*.42),(my-h*.47)/(h*.50)),0,1)*9,0)
ma=np.maximum(ma,((np.abs(mx-w*.5)<w*.36)&(my>h*.45)&(my<h*.80))*1.0);ma=np.clip(cv2.GaussianBlur(np.clip(ma,0,1),(0,0),1),0,1)[...,None]
a=t[y0:y0+h,x0:x0+w];t[y0:y0+h,x0:x0+w]=(a*(1-ma)+np.clip(sm*1.12,0,255)*ma).astype(np.uint8)
cv2.imwrite('town1.png',t);Image.open('town1.png').save('town1.webp',quality=92,method=6)
Image.open('town1.png').crop((1080,360,1536,960)).resize((1368,1800),0).save('/home/claude/z.png')
