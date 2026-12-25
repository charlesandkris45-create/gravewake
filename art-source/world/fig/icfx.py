# the squares beside his life: seven painted pictures. Build k first (see packhyd.py), K9 points at it
import os
here=os.path.dirname(os.path.abspath(__file__));src=open(here+'/icbtn.py').read();src=src[:src.index('# ---- dodge')].replace('N=144','N=112');exec(src)
rng=np.random.default_rng(7)
def bg(c,k=1.):return np.array([12,10,16],np.float32)+np.array(c,np.float32)*k*(np.clip(1-r/1.35,0,1)**1.3)[...,None]
def fig(kind,yaw=0,pitch=8,S=130,g=1.6,k=100,rot=0,W=260):
    f=gam(crop(shot(pose(),yaw,pitch,kind,W,W,S,4)),g)
    if rot:
        p=60;f=cv2.copyMakeBorder(f,p,p,p,p,cv2.BORDER_CONSTANT);f=crop(cv2.warpAffine(f,cv2.getRotationMatrix2D((f.shape[1]/2,f.shape[0]/2),rot,1),(f.shape[1],f.shape[0]),flags=cv2.INTER_AREA))
    q=k/max(f.shape[:2]);return cv2.resize(f,None,fx=q,fy=q,interpolation=cv2.INTER_AREA)
def put(b,f,dx=0,dy=0,sh=.6):
    x=N//2-f.shape[1]//2+dx;y=N//2-f.shape[0]//2+dy;m=np.zeros((N,N),np.float32);x0,y0=max(0,x),max(0,y);q=f[y0-y:,x0-x:][:N-y0,:N-x0];m[y0:y0+q.shape[0],x0:x0+q.shape[1]]=q[...,3]/255.;b*=(1-sh*cv2.GaussianBlur(m,(0,0),3.5))[...,None];over(b,f,x,y);return m
def split(f,gap,ang,seed):
    # break a picture in two along a jagged line
    h,w=f.shape[:2];p=16;f=cv2.copyMakeBorder(f,p,p,p,p,cv2.BORDER_CONSTANT);h,w=f.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(np.float32);t=np.deg2rad(ang);a=(xx-w/2)*np.cos(t)+(yy-h/2)*np.sin(t);c=-(xx-w/2)*np.sin(t)+(yy-h/2)*np.cos(t)
    e=np.interp(c,np.linspace(-h*.7,h*.7,13),np.random.default_rng(seed).uniform(-1,1,13)*h*.075);L=[]
    for s,sg in((a<e,-1),(a>=e,1)):
        q=f.copy();q[~s]=0;L.append(cv2.warpAffine(q,np.float32([[1,0,sg*gap*np.cos(t)],[0,1,sg*gap*np.sin(t)]])@np.vstack([cv2.getRotationMatrix2D((w/2,h/2),-sg*5,1),[0,0,1]]).astype(np.float32),(w,h),flags=cv2.INTER_LINEAR))
    return L
def dots(b,n,c,z=3):
    for i in range(n):cv2.circle(b,(int(rng.integers(6,N-6)),int(rng.integers(6,N-6))),int(rng.integers(1,z+1)),tuple(float(q) for q in c),-1,cv2.LINE_AA)
P=[]
b=bg((60,190,40));dots(b,14,(120,230,70),4);put(b,fig(66,k=104));P.append(('poison',b))
b=bg((210,110,30));f=split(fig(67,k=98,g=1.8,S=200),5,-14,3);cv2.line(b,(62,4),(48,108),(255,190,90),9,cv2.LINE_AA);b=cv2.GaussianBlur(b,(0,0),3)
for q in f:put(b,q)
P.append(('broken',b))
b=bg((140,70,220));f=split(fig(68,k=134,rot=-45,g=1.7,S=150),6,-45,8)
put(b,f[0]);put(b,f[1],3,-1)
for x,y in((24,20),(40,12)):cv2.polylines(b,[np.array([[x-8,y],[x,y+9],[x+8,y]])],False,(205,150,255),4,cv2.LINE_AA)
P.append(('weak',b))
b=bg((225,50,24),1.2)
for i in range(26):
    x=rng.integers(4,N-4);h=rng.integers(18,60);cv2.ellipse(b,(int(x),N),(int(rng.integers(5,11)),int(h)),0,180,360,(255,int(rng.integers(90,190)),30),-1,cv2.LINE_AA)
b=cv2.GaussianBlur(b,(0,0),1.6);put(b,fig(68,k=132,rot=-45,g=1.8,S=150));P.append(('might',b))
b=bg((90,95,130));C=(56,50)
for i in range(12):
    t=i*np.pi/6+.13;cv2.line(b,C,(int(C[0]+110*np.cos(t)),int(C[1]+110*np.sin(t))),(205,208,226),1,cv2.LINE_AA)
for R in(17,29,42,56,72):
    pts=[]
    for i in range(12):
        for j in range(5):
            t=(i+j/5)*np.pi/6+.13;q=R*(1-.13*np.sin(j/5*np.pi));pts.append([C[0]+q*np.cos(t),C[1]+q*np.sin(t)])
    cv2.polylines(b,[np.array(pts,np.int32)],True,(205,208,226),1,cv2.LINE_AA)
put(b,fig(69,k=92,g=2.4,S=150),0,2,.4);P.append(('web',b))
b=bg((200,150,40));put(b,fig(70,yaw=24,k=78,g=1.8,S=330),0,12)
for i in range(6):
    t=i*np.pi/3+.3;cx,cy=56+44*np.cos(t),27+15*np.sin(t);z=11 if np.sin(t)>0 else 7;s=np.array([[cx+(z if j%2==0 else z*.42)*np.sin(j*np.pi/5+.2*i),cy-(z if j%2==0 else z*.42)*np.cos(j*np.pi/5+.2*i)] for j in range(10)],np.int32);cv2.fillPoly(b,[s],(70,40,5),cv2.LINE_AA);s2=((s-[cx,cy])*.78+[cx,cy]).astype(np.int32);cv2.fillPoly(b,[s2],(255,222,100),cv2.LINE_AA)
P.append(('stun',b))
b=bg((40,120,220));dots(b,16,(215,240,255),2);put(b,fig(71,yaw=62,pitch=12,k=106,g=1.6,S=130));P.append(('slow',b))
for n,b in P:
    b=np.clip(b*np.clip(1.16-.32*r**3,.5,1.1)[...,None],0,255).astype(np.uint8);Image.fromarray(b).save(here+f'/fx_{n}.webp',quality=88,method=6)
