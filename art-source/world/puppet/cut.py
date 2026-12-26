# takes the three paintings of the Gravewaker apart: each part on its own, with a second picture that says how deep it stands (r) and what in it burns (g)
#   SRC=<folder with pw1..3.png> python3 cut.py      ->  app/src/main/assets/pup.js
import os,sys,cv2,json,base64,numpy as np
S=os.environ['SRC']+'/';h=os.path.dirname(os.path.abspath(__file__));Z=.75
mir=lambda P:[(1080-x,y) for x,y in P]
def pm(P,s,f=1.6):m=np.zeros(s,np.uint8);cv2.fillPoly(m,[np.array(P,np.int32)],255);return cv2.GaussianBlur(m,(0,0),f).astype(np.float32)/255
ST=lambda a,b,v:(lambda u:u*u*(3-2*u))(np.clip((v-a)/(b-a),0,1))
def load(k):
    a=cv2.imread(S+f'pw{k}.png').astype(np.float32);a=a[:1070 if k==3 else 1096];a[:24 if k<3 else 2]=0;mx=a.max(2);lum=mx/255
    b,g,r=[a[...,i] for i in range(3)];fire=ST(.32,.62,(r-np.maximum(g,b))/255)*ST(.18,.40,r/255)
    solid=((mx>26)&(fire<.55)).astype(np.uint8);any_=(mx>30).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(solid,8);solid=np.isin(l,[i for i in range(1,n) if s[i,4]>60]).astype(np.uint8)
    c=cv2.morphologyEx(solid,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)));inv=1-c;n,l,s,_=cv2.connectedComponentsWithStats(inv,4)
    for i in range(1,n):
        if s[i,4]<1400:c[l==i]=1
    c=cv2.erode(c,np.ones((2,2),np.uint8));al=np.maximum(cv2.GaussianBlur(c.astype(np.float32),(0,0),.8),np.clip(lum*1.5-.10,0,1)*(any_|(fire>.1)))
    if k==3:Y=np.mgrid[:a.shape[0],:a.shape[1]][0];al=al*(1-ST(1036,1066,Y))
    global A0;A0=al;return a,al,fire
def fill(a,al,m,dx,dy=0):
    """what was behind the part that has been taken away: the cloth beside it, carried over"""
    M=np.float32([[1,0,dx],[0,1,dy]]);b=cv2.warpAffine(a,M,(a.shape[1],a.shape[0]));bl=cv2.warpAffine(al,M,(a.shape[1],a.shape[0]));w=m[...,None];return a*(1-w)+b*w,al*(1-m)+bl*m
OUT={}
def airy(a,al,fire):
    """where there is only fire there is nothing between the tongues of it"""
    l=a.max(2)/255;bone=((l>.17)&(fire<.25)).astype(np.float32);k=ST(.10,.26,cv2.GaussianBlur(bone,(0,0),9));return al*k+(1-k)*np.minimum(al,np.clip(l*1.7-.12,0,1))
EL=lambda x,y,rx,ry:[(x+rx*np.cos(t),y+ry*np.sin(t)) for t in np.linspace(0,6.283,24)]
def put(k,n,a,al,fire,amp=1.,extra=None):
    if n in('body','arml','armr','wingl','wingr','fore','pad','head'):# only what hangs together
        c,l,s,_=cv2.connectedComponentsWithStats((al>.12).astype(np.uint8),8);b=1+int(np.argmax(s[1:,4]));keep=cv2.dilate((l==b).astype(np.uint8),np.ones((5,5),np.uint8));al=al*keep
    ys,xs=np.where(al>.02);x0,x1,y0,y1=max(0,xs.min()-6),min(a.shape[1],xs.max()+7),max(0,ys.min()-6),min(a.shape[0],ys.max()+7);A=al[y0:y1,x0:x1];w_=np.clip((A+.004)/(np.minimum(A0,1)[y0:y1,x0:x1]+.004),0,1) if n!='halo' else np.clip(A*3,0,1);c=a[y0:y1,x0:x1]*w_[...,None]
    sol=(A*(1-.8*fire[y0:y1,x0:x1])>.45).astype(np.uint8);d=cv2.distanceTransform(cv2.copyMakeBorder(sol,1,1,1,1,cv2.BORDER_CONSTANT,value=0),cv2.DIST_L2,5)[1:-1,1:-1];D=np.sqrt(np.clip(d/70,0,1));D=cv2.GaussianBlur(D,(0,0),9)*.8+cv2.GaussianBlur(c.max(2)/255,(0,0),2.2)*.28;D=np.clip(D*amp,0,1)
    if extra is not None:D=np.clip(D+extra[y0:y1,x0:x1],0,1)
    aux=np.dstack([np.zeros_like(D),cv2.GaussianBlur(fire[y0:y1,x0:x1],(0,0),2.)*255,D*255]);w,H=round((x1-x0)*Z),round((y1-y0)*Z);im=cv2.resize(np.dstack([c,A*255]),(w,H),interpolation=cv2.INTER_AREA);ax=cv2.resize(aux,(w//2,H//2),interpolation=cv2.INTER_AREA)
    # colour is kept as it is over black, so it is written out as such
    e=lambda i,q:base64.b64encode(cv2.imencode('.webp',i,[cv2.IMWRITE_WEBP_QUALITY,q])[1].tobytes()).decode()
    al_=np.dstack([im[...,3]]*3).astype(np.uint8);OUT.setdefault(k,{})[n]=dict(b=[int(x0),int(y0),int(x1),int(y1)],c=e(np.clip(im[...,:3],0,255).astype(np.uint8),88),a=e(al_,80),d=e(ax.astype(np.uint8),82));cv2.imwrite(S+f'pc_{k}_{n}.png',np.clip(np.dstack([im[...,:3]/np.maximum(.05,im[...,3:]/255),im[...,3]]),0,255).astype(np.uint8))
def bump(s,x,y,rx,ry,v):Y,X=np.mgrid[:s[0],:s[1]];return v*np.exp(-((X-x)/rx)**2-((Y-y)/ry)**2).astype(np.float32)
# ---- the crowned king
a,al,fr=load(1);s=al.shape
SW=pm([(0,500),(200,520),(258,490),(300,500),(330,535),(345,525),(372,545),(382,585),(398,612),(392,640),(366,662),(362,690),(345,770),(296,812),(268,868),(222,960),(120,1010),(0,1060)],s);FA=pm([(330,540),(325,470),(362,392),(382,398),(420,408),(426,440),(410,505),(398,560),(372,590),(340,575)],s);PA=pm([(376,300),(398,250),(400,205),(436,170),(470,180),(468,300),(440,322),(400,318)],s)
HD=pm([(478,15),(604,15),(604,120),(588,150),(584,196),(560,222),(526,222),(505,196),(500,150),(478,120)],s);HA=pm([(690,24),(1050,24),(1050,540),(845,520),(850,372),(806,372),(790,392),(742,392),(726,330),(735,300),(690,240)],s)
ai=airy(a,al,fr);put(1,'sword',a,ai*SW,fr);put(1,'fore',a,al*FA*(1-SW*.0),fr*0);put(1,'pad',a,al*PA,fr*0,.9);put(1,'head',a,al*HD,fr,1.1);put(1,'hand',a,ai*HA,fr)
b,bl=fill(a,al,np.clip(FA+SW*pm([(330,400),(440,400),(440,760),(330,760)],s),0,1),-78,-10);m=HD*pm(EL(543,176,36,50),s,3);b=b*(1-m[...,None])+np.float32([22,16,16])*m[...,None];bl=np.maximum(bl,m*al);bl=bl*(1-SW*(1-pm([(330,400),(440,400),(440,700),(330,700)],s)))*(1-HA)*(1-HD*(1-m));put(1,'body',b,bl,fr*.6,.8,bump(s,510,320,120,120,.22)+bump(s,665,230,80,60,.18))
# ---- what flew out of him
a,al,fr=load(2);s=al.shape
WG=[(0,40),(372,40),(372,170),(340,240),(368,292),(336,318),(332,360),(362,392),(318,408),(296,440),(278,492),(232,430),(168,520),(158,620),(160,700),(178,780),(182,902),(0,902)];AR=[(392,366),(412,420),(408,476),(340,528),(316,560),(316,606),(276,664),(248,700),(246,800),(186,800),(190,690),(168,612),(128,500),(208,402),(252,420),(262,490),(292,486),(296,404),(336,404),(360,372)]
HD=pm([(470,98),(610,98),(612,180),(586,214),(584,258),(556,290),(524,290),(498,258),(494,214),(468,180)],s);Y,X=np.mgrid[:s[0],:s[1]];rr=np.hypot(X-540,Y-158);HL=((rr>84)&(rr<168)).astype(np.float32)
# the wheel behind his head, made whole: its hidden half is its other half, turned over
top=(Y<196)&(HL>0)&(pm([(470,98),(610,98),(612,196),(468,196)],s)<.5);ra=np.where(top[...,None],a,0);rl=np.where(top,al,0);M2=cv2.getRotationMatrix2D((540,158),180,1);r2=cv2.warpAffine(ra,M2,(s[1],s[0]));l2=cv2.warpAffine(rl,M2,(s[1],s[0]));w=(Y>=190)[...,None];ha=np.where(w,r2,ra);hl=np.where(Y>=190,l2,rl);put(2,'halo',ha,hl,fr*0,.3)
AL=pm(AR,s);AM=pm(mir(AR),s)
for n,P,A in(('wingl',WG,AL),('wingr',mir(WG),AM)):
    b,bl=fill(a,al,A,-46 if n=='wingl' else 46,-70);q=pm(P,s);put(2,n,b,al*q*(1-A),fr,.55)
ai=airy(a,al,fr);put(2,'arml',a,ai*AL,fr);put(2,'armr',a,ai*AM,fr);put(2,'head',a,al*HD,fr,1.1)
rest=(1-np.maximum(np.maximum(pm(WG,s),pm(mir(WG),s)),np.maximum(AL,AM)))*(1-top.astype(np.float32));m=HD*pm(EL(540,250,34,48),s,3);b=a*(1-m[...,None])+np.float32([10,8,16])*m[...,None];keep=np.where(Y<246,pm([(372,300),(376,225),(450,225),(470,250),(610,250),(630,225),(704,225),(708,300)],s),1);put(2,'body',b,np.maximum(al*rest*keep*(1-HD),m*al),fr,.8,bump(s,540,360,130,110,.25))
# ---- what was under the graves
a,al,fr=load(3);s=al.shape
Y,X=np.mgrid[:s[0],:s[1]]
WG=[(0,0),(352,0),(350,180),(318,226),(352,300),(372,338),(322,356),(282,376),(310,418),(252,466),(290,492),(228,556),(196,592),(184,684),(150,690),(60,664),(0,640)];AR=[(300,530),(352,546),(330,610),(296,640),(258,700),(212,722),(196,742),(108,742),(92,716),(150,684),(196,664),(186,590),(228,560)]
HD=pm([(366,150),(420,90),(446,50),(500,0),(586,0),(634,50),(660,90),(714,150),(706,226),(640,276),(606,330),(584,376),(540,388),(496,376),(474,330),(440,276),(374,226)],s)
BS=pm([(0,600),(62,640),(100,740),(112,736),(150,724),(196,752),(222,806),(250,880),(296,916),(304,712),(330,740),(352,800),(392,790),(420,850),(446,812),(480,868),(540,884),(600,868),(640,830),(690,800),(716,840),(752,770),(774,734),(792,800),(800,910),(838,900),(866,770),(906,742),(950,760),(975,800),(1000,740),(980,640),(1072,600),(1072,1070),(0,1070)],s)
AL=pm(AR,s);AM=pm(mir(AR),s)
for n,P,A in(('wingl',WG,AL),('wingr',mir(WG),AM)):put(3,n,a,al*pm(P,s)*(1-A),fr,.6)
put(3,'arml',a,al*AL*(1-BS*.6),fr*.7);put(3,'armr',a,al*AM*(1-BS*.6),fr*.7);put(3,'head',a,airy(a,al,fr)*HD,fr,1.1);put(3,'base',a,al*BS,fr,.7)
rest=(1-np.maximum(pm(WG,s),pm(mir(WG),s)))*(1-HD*(1-pm([(470,300),(610,300),(620,400),(460,400)],s)));b,bl=fill(a,al,np.clip(BS*(Y>740),0,1),0,150);bl=bl*np.clip((980-Y)/90,0,1)*np.where(Y>640,np.clip((345-np.abs(X-540))/50,0,1),1)
b,bl=fill(b,bl,np.maximum(AL,AM)*(np.abs(X-540)<350),0,-40);bl=bl*np.where(np.abs(X-540)<350,1,1-np.maximum(AL,AM));m=pm(EL(540,336,38,52),s,3);b=b*(1-m[...,None])+np.float32([8,8,46])*m[...,None];put(3,'body',b,bl*rest,fr,.9,bump(s,540,500,140,130,.22))
o=h+'/../../../app/src/main/assets/pup.js';open(o,'w').write('PUPSET('+json.dumps(OUT,separators=(',',':'))+')');print(os.path.getsize(o)//1024,'KB',{k:list(v) for k,v in OUT.items()})
