# Stillbone: the trapper town in the ribs of a dead giant. stillbone.webp 2048x1024 + stillbone.json, from the hut pieces (kinds 140-154 in k.c)
# K9=path to k  python3 stillbone.py pieces|town
import os,json,sys,math
here=os.path.dirname(os.path.abspath(__file__));src=open(here+'/r.py').read();src=src[:src.index('from math')].replace('/home/claude/fig/k',os.environ.get('K9','./k'));exec(src)
from PIL import Image
OUT=os.environ.get('OUT','/tmp');PC=OUT+'/hut/';os.makedirs(PC,exist_ok=True)
#      name: kind, yaw, scale, cell w, cell h, var
PIE=dict(hall=(440,0,140,700,620,.3),hall2=(440,24,120,700,620,1.4),forge=(441,-14,138,700,560,.3),tent=(442,16,134,520,520,.3),tent2=(442,-28,128,460,460,1.4),stall=(443,10,128,680,460,.3),skull=(444,0,138,760,900,.3),
 rib0=(445,0,226,700,900,.3),rib1=(445,180,226,700,900,1.2),rib2=(445,0,200,700,800,2.1),rib3=(445,180,204,700,800,.7),fire=(446,0,120,360,320,.3),wall=(447,0,130,360,360,.3),wall2=(447,14,130,360,360,1.3),gate=(448,0,190,1000,640,.3),sled=(449,30,124,460,340,.3),stones=(450,0,110,460,300,.3),skins=(451,-14,120,360,340,.3),barr=(452,10,120,260,260,.3),pine0=(453,0,140,460,560,.3),pine1=(453,70,168,520,660,1.7),pine2=(453,200,120,460,560,2.9),bone=(454,14,140,520,560,.3))
if 'pieces' in sys.argv:
    L=[n for n in PIE if not sys.argv[2:] or n in sys.argv[2:]];F=many([(pose(fl=PIE[n][5]),PIE[n][1],30,PIE[n][0],PIE[n][3],PIE[n][4],PIE[n][2],2) for n in L])
    for n,f in zip(L,F):
        c=f.copy();h,w=c.shape[:2];r=np.random.default_rng(PIE[n][0]);q=lambda s_:cv2.resize(r.standard_normal((int(h/s_)+2,int(w/s_)+2)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
        g=c[...,:3].astype(np.float32);g=255*(1-(1-g/255.)**1.12);v=q(26)*.5+q(9)*.4+q(3)*.3;sn=g.mean(2)>168
        # snow is blue in its hollows and never flat
        t=np.clip(.82+.1*v-(g.mean(2)-168)/900.,.5,1.02);sc=np.stack([g[...,0]*t*.9,g[...,1]*t*.95,g[...,2]*np.clip(t+.06,0,1.04)],-1);g=np.where(sn[...,None],sc,g*np.clip(1+.09*v,.75,1.25)[...,None])
        c[...,:3]=(np.round(g/6)*6).clip(0,255);x,y,ww,hh=cv2.boundingRect(c[...,3]);Image.fromarray(c[y:y+hh,x:x+ww]).save(PC+n+'.png');json.dump([PIE[n][3]//2-x,int(PIE[n][4]*.9)-y],open(PC+n+'.json','w'));print(n,ww,hh,'cut' if x==0 or y==0 or x+ww==w or y+hh==h else '',flush=True)
if 'town' in sys.argv:
    W,H=2048,1024;rng=np.random.default_rng(5);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    def noise(s,o=4,seed=0):
        r=np.random.default_rng(seed);n=np.zeros((H,W),np.float32);a=1
        for i in range(o):
            q=max(2,s/2**i);g=r.standard_normal((int(H/q)+3,int(W/q)+3)).astype(np.float32);n+=a*cv2.resize(g,(int(q*g.shape[1]),int(q*g.shape[0])),interpolation=cv2.INTER_CUBIC)[:H,:W];a*=.55
        return n/n.std()
    ss=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
    n1,n2,n3=noise(150,5,1),noise(34,4,2),noise(6,3,3)
    # the drifts: a height map lit from the upper left, quantised like everything else
    hgt=n1*7+n2*2.4+n3*.5
    P=[[(980,1080),(960,900),(900,760),(860,640),(1000,560),(1180,560),(1320,470),(1370,360),(1384,200),(1390,-40)],[(860,640),(700,600),(560,640),(430,660)],[(700,600),(560,520),(470,500)],[(1180,560),(1330,640),(1480,700)],[(1330,640),(1480,560),(1580,520)],[(900,760),(1100,800),(1330,830),(1540,880)],[(700,620),(700,760),(560,860)]]
    m=np.full((H,W),255,np.uint8)
    for q in P:cv2.polylines(m,[np.array(q,np.int32)],False,0,1)
    cv2.ellipse(m,(985,660),(165,94),0,0,360,0,-1);cv2.ellipse(m,(757,548),(96,56),0,0,360,0,-1)
    rd=cv2.distanceTransform(m,cv2.DIST_L2,5);tr=1-ss(16,52,rd+n2*9+n3*4);hgt-=tr*9;hgt+=np.exp(-((rd-58-n2*9)/12)**2)*3.2
    gx=cv2.Sobel(hgt,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(hgt,cv2.CV_32F,0,1,ksize=3)/8;lit=np.clip(.62+(gx*.55+gy*.75)*.55+n3*.018+n1*.05,.2,1.05)
    SN=np.array([148,166,204],np.float32);DT=np.array([112,104,112],np.float32);A=(SN*(1-tr[...,None])+(DT+n3[...,None]*7)*tr[...,None])*lit[...,None]
    st=(tr>.6)&(n3>1.5);A[st]=A[st]*.6;sp=(rng.random((H,W))>.9975)&(tr<.3);A[sp]=[214,226,246]
    pc={n:(np.array(Image.open(PC+n+'.png')),json.load(open(PC+n+'.json'))) for n in PIE}
    def put(n,X,Y,dark=1.,sh=1,f=False,A=A):
        s,(ox,oy)=pc[n];s=s[:,::-1] if f else s;ox=s.shape[1]-ox if f else ox;h,w=s.shape[:2];x0,y0=int(X-ox),int(Y-oy)
        if sh:
            a,b=max(0,int(Y-w*.5)),min(H,int(Y+w*.4))
            if b>a:q=((xx[a:b]-X-w*.12)/(w*.52))**2+((yy[a:b]-Y+h*.02)/(w*.2))**2;A[a:b]*=(1-.5*np.exp(-q*q*1.2))[...,None]
        a0,b0,a1,b1=max(0,x0),max(0,y0),min(W,x0+w),min(H,y0+h)
        if a1<=a0 or b1<=b0:return
        c=s[b0-y0:b1-y0,a0-x0:a1-x0];k=c[...,3]>110;A[b0:b1,a0:a1][k]=(c[...,:3]*np.array([.84,.9,1.])*dark)[k]
    T=[('skull',860,392),('hall',396,372),('tent2',160,560),('forge',330,690),('barr',500,628),('bone',1640,470),('stall',1560,690),('skins',1770,640),('tent',1790,860),('tent2',250,900),('sled',820,985),('stones',985,668),('gate',1392,330),('skins',1150,446),('barr',1700,730),('fire',757,556),('barr',118,700),('hall2',1880,470)]
    for X in range(1120,1300,86):T.append(('wall',X-20,316))
    for X in range(1500,1580,80):T.append(('wall2',X+20,318))
    for X in(600,664,1040,1100):T.append(('wall',X,300))
    def busy(X,Y):return any(abs(X-a)<150 and -60<Y-b<130 for n,a,b in T if n not in('barr','stones')) or rd[min(H-1,max(0,int(Y))),min(W-1,max(0,int(X)))]<84
    # the forest closes in all round
    for Y in range(110,H+330,44):
        for X in range(-20,W+60,92):
            a,b=X+rng.uniform(-34,34),Y+rng.uniform(-18,18);e=min(a-40,W-40-a,b-250 if not 1300<a<1480 else 999,(H+60)-b);
            if a>1300 and a<1480 and b<330:continue
            if b>H-60 and 640<a<1130:continue
            edge=e<20+30*rng.random()
            if b<300:edge=True
            if edge and not(busy(a,b) and b>300 and b<H-20):T.append((['pine0','pine1','pine2'][rng.integers(3)],a,b))
    for n,X,Y in sorted(T,key=lambda t:t[2]):
        k=1-.45*float(ss(330,120,np.float32(Y)))-.2*float(ss(1760,2048,np.float32(X)))-.2*float(ss(230,0,np.float32(X))) if n.startswith('pine') else 1.
        put(n,X,Y,k*(rng.uniform(.82,1.) if n.startswith('pine') else 1),n not in('stones',),rng.random()<.5 if n.startswith('pine') else False)
    # dusk, and the fires holding it off
    F=[(757,532,1.3,250),(985,656,.4,180),(330,672,.8,150),(812,330,.6,110),(908,330,.6,110),(1640,452,.45,110),(1560,640,.5,130),(396,360,.5,130),(1392,300,.5,150),(262,540,.4,90),(1880,430,.5,120),(1790,850,.4,90),(250,890,.4,90),(820,960,.4,110)]
    g=np.zeros((H,W),np.float32)
    for X,Y,k,r in F:g+=k*np.exp(-(((xx-X)/r)**2+((yy-Y)/(r*.68))**2))
    g=np.minimum(g,1.25);d=.74-.16*ss(300,0,yy)-.14*ss(1500,2048,xx)-.14*ss(420,0,xx)-.12*ss(860,1024,yy);A=A*(d[...,None]*np.array([.8,.92,1.16],np.float32)+g[...,None]*np.array([.78,.52,.26],np.float32))
    im=Image.fromarray(A.clip(0,255).astype(np.uint8));im.save(OUT+'/still.png');im.save(here+'/stillbone.webp',quality=80,method=6)
    # the ribs stand on their own, so people can walk behind them
    R=['rib0','rib1','rib2','rib3'];w=sum(pc[n][0].shape[1]+2 for n in R);h=max(pc[n][0].shape[0] for n in R);o=np.zeros((h,w,4),np.uint8);x=0;J={}
    for n in R:
        s,(ox,oy)=pc[n];s=s.copy();s[...,:3]=(s[...,:3]*np.array([.62,.68,.84])).clip(0,255);o[:s.shape[0],x:x+s.shape[1]]=s;J[n]=[x,0,s.shape[1],s.shape[0],ox,oy];x+=s.shape[1]+2
    Image.fromarray(o).save(here+'/ribs.webp',quality=86,alpha_quality=100,method=6);json.dump({'ribs':J,'fires':F},open(here+'/stillbone.json','w'));print(os.path.getsize(here+'/stillbone.webp'),os.path.getsize(here+'/ribs.webp'))
