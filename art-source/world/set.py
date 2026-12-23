from kit import *
A={}
def reg(k,s,name,grp,light=None): A[k]=dict(s=s,name=name,g=grp,light=light)
T=48
# ---------- graveyard ground
def grass(seed,tuft=9,leaf=0,bias=0):
    s=S(T,T);r=random.Random(seed);s.put(np.ones((T,T),bool),2.4+bias+noise(T,T,2.4,seed)*.45+noise(T,T,.7,seed+3)*.4,GRASS)
    for _ in range(tuft):
        x,y=r.randint(3,44),r.randint(7,45);c=r.choice([4,5,5,6])
        for dx,h in((-2,3),(0,5),(2,4),(3,2)):
            h+=r.randint(-1,1)
            for q in range(max(1,h)):
                X=x+dx+(q>2)*(1 if dx>0 else -1 if dx<0 else 0)
                if 0<=X<T:s.a[y-q,X,:3]=GRASS[min(6,max(1,c-(q==0)*2))]
        s.a[y+1,max(0,x-2):x+4,:3]=GRASS[1]
    for _ in range(leaf):
        x,y=r.randint(2,44),r.randint(2,45);s.a[y,x:x+2,:3]=r.choice([(92,58,28),(110,72,30),(70,40,24)]);s.a[y+1,x,:3]=GRASS[0]
    return s
for i in range(4):reg(f'gr{i}',grass(20+i,[5,9,3,7][i],[0,2,7,3][i]),['Dead grass','Tufts','Fallen leaves','Dead grass 2'][i],'g0')
def dirt(seed,peb=5):
    s=S(T,T);r=random.Random(seed);s.put(np.ones((T,T),bool),2.7+noise(T,T,2.2,seed)*.6+noise(T,T,.7,seed+4)*.45,DIRT)
    for _ in range(peb):
        x,y=r.randint(3,43),r.randint(3,43);m=s.ell(x,y,r.uniform(1.5,3),r.uniform(1.2,2));s.flat(shift(m,1,1),DIRT[0]);s.put(m,3.4+bevel(m,1),STONE)
    return s
reg('di0',dirt(41),'Grave dirt','g0');reg('di1',dirt(42,9),'Stony dirt','g0')
for i in range(2):
    s=grass(60+i,2);f=flags(T,T,9,STONE,3.1,70+i,2.2);r=np.random.default_rng(i+5);gone=set(r.choice(9,2,False));m=(f.e>=2.2)&~np.isin(f.k,list(gone))
    d=dirt(43,0);edge=cv2.dilate(m.astype(np.uint8),np.ones((4,4),np.uint8))>0;s.a[edge]=d.a[edge];s.a[m]=f.a[m];moss(s,m,80+i,1.5);reg(f'pa{i}',s,['Sunken path','Sunken path 2'][i],'g0')
# ---------- headstones
def stonebody(w,h,shape,seed,ramp=STONE,base=3.9,dep=(4,-2)):
    s=S(w,h);m=shape(s);b=np.zeros_like(m)
    for i in range(1,dep[0]+1):b|=shift(m,i,round(dep[1]*i/dep[0]))
    s.put(b,1.9+noise(w,h,.9,seed)*.35,ramp);t=b&~shift(b,0,1);s.put(t,3.2,ramp)
    solid(s,m,ramp,base,seed,.55,1.1,1.2);s.m=m;return s
def base(s,cx,y,w,h,seed):
    m=s.rect(cx-w//2,y,w,h);solid(s,m,STONE,3,seed,.4,1);return m
def engr(s,m):
    m&=s.a[...,3]==255;e=shift(m,1,1)&~m;s.a[e,:3]=np.minimum(255,s.a[e,:3]*1.35).astype(np.uint8);s.dark(m,.42)
def finish(s,seed,cx,y,rx,mo=1.0):
    Y=np.mgrid[:s.h,:s.w][0];moss(s,s.a[...,3]==255,seed,1.35/mo,(Y/s.h-.6)*1.8);s.outline();s.shadow(cx+3,y,rx,4)
    r=random.Random(seed)
    for _ in range(int(rx*.55)):
        x=int(cx+r.uniform(-rx*.9,rx*.9));h=r.randint(2,5);c=GRASS[r.choice([3,4,5])]
        for q in range(h):
            yy=y+2-q
            if 0<=x<s.w and 0<=yy<s.h:s.a[yy,x]=(*c,255)
    return s
def hs1():
    s=stonebody(42,50,lambda s:s.rect(6,16,25,28)|s.ell(18,16,12.6,12.5),1)
    engr(s,s.rect(17,11,3,14)|s.rect(13,15,11,3))
    for y,a,b in((29,11,26),(32,12,24),(35,11,25)):engr(s,s.line([(a,y),(b,y)]))
    base(s,20,42,34,5,2);crack(s,27,8,6,4);return finish(s,3,20,46,19)
def hs2():
    s=stonebody(42,54,lambda s:s.poly([(6,48),(6,18),(9,18),(9,13),(14,13),(18,6),(22,13),(27,13),(27,18),(30,18),(30,48)]),11,base=3.5)
    s.blit(skull(1),13,17);
    for y in(32,35,38):engr(s,s.line([(11,y),(25,y)]))
    base(s,19,46,34,5,12);return finish(s,14,20,50,19)
def cross(sd,ring=False,tilt=0,ramp=STONE,w=44,h=62):
    def f(s):
        m=s.rect(17,4,8,50)|s.rect(7,15,28,8)
        for x,y in((21,4),(7,19),(34,19)):m|=s.ell(x,y+ (2 if y==4 else 0),4.6,4.6)
        if ring:m|=s.ell(21,19,12.5,12.5)&~s.ell(21,19,8.5,8.5)
        return m
    s=stonebody(w,h,f,sd,ramp,4,(3,-1))
    engr(s,s.line([(21,9),(21,46)])|s.line([(12,19),(30,19)]))
    if tilt:
        s.a=np.array(Image.fromarray(s.a).rotate(tilt,0,center=(21,54)))
    base(s,21,50,26,8,sd+1);crack(s,19,26,6,sd);return finish(s,sd+2,22,57,18)
def hsbroken():
    s=stonebody(46,38,lambda s:s.poly([(6,33),(6,14),(9,11),(13,15),(17,9),(21,13),(26,7),(31,10),(31,33)]),31)
    for y in(19,23,27):engr(s,s.line([(10,y),(24,y)]))
    m=s.poly([(33,34),(36,27),(43,29),(42,35)]);solid(s,m,STONE,3.8,33,.4,1);base(s,19,30,33,4,32);return finish(s,34,22,34,20,1.4)
def hstilt():
    s=stonebody(48,48,lambda s:s.rect(10,13,20,30)|s.ell(19.5,13,10,8),51);
    engr(s,s.ell(19,16,4,4)&~s.ell(19,16,2.4,2.4))
    for y in(25,28,31):engr(s,s.line([(14,y),(25,y)]))
    s.a=np.array(Image.fromarray(s.a).rotate(-13,0,center=(20,42),translate=(3,0)));k=s.rect(0,42,48,6);s.a[k]=0;return finish(s,54,23,42,17,1.3)
def woodcross():
    s=S(34,46);m=s.poly([(14,4),(19,3),(20,42),(15,42)]);solid(s,m,WOOD,3.4,7,.6,1);m=s.poly([(5,14),(29,11),(29,16),(5,19)]);solid(s,m,WOOD,3.7,8,.6,1)
    k=s.line([(13,12),(21,18)],1)|s.line([(13,18),(21,12)],1);s.flat(k,CLOTH[4]);return finish(s,9,17,41,10)
def obelisk():
    s=stonebody(44,98,lambda s:s.poly([(12,78),(15,16),(20,7),(25,16),(28,78)]),61,base=3.8,dep=(5,-2))
    m=s.poly([(15,16),(20,7),(25,16)]);solid(s,m,STONE,4.9,62,.3,.8)
    engr(s,s.ell(20,30,4,4)&~s.ell(20,30,2.5,2.5));engr(s,s.rect(19,36,2,14)|s.rect(16,39,8,2))
    for y,w,h in((76,28,6),(82,34,9)):base(s,21,y,w,h,y)
    crack(s,24,48,10,6);return finish(s,64,22,92,20,1.2)
def angel():
    s=S(76,108)
    for q in(-1,1):
        X=lambda x:38+q*x
        w=s.poly([(X(5),32),(X(13),20),(X(23),13),(X(29),18),(X(30),36),(X(25),55),(X(17),68),(X(10),60)])
        solid(s,w,STONE,3.5 if q<0 else 2.8,70+q,.35,1)
        for i in range(5):engr(s,s.line([(X(9+i*3),34+i*1),(X(12+i*3.6),64-i*7)])&w)
        engr(s,s.line([(X(9),30),(X(27),24)])&w)
    m=s.poly([(31,34),(45,34),(49,54),(53,82),(23,82),(27,54)]);X=np.mgrid[:108,:76][1]
    s.put(m,3.9+np.sin(X*1.05)*.9-(X-30)*.035+noise(76,108,1,72)*.3+bevel(m,.6),STONE)
    m=s.poly([(28,38),(38,35),(48,38),(49,46),(40,53),(36,53),(27,46)]);solid(s,m,STONE,4.4,73,.3,1);
    m=s.poly([(35,40),(38,36),(41,40),(40,50),(36,50)]);solid(s,m,STONE,5.2,74,.2,.8)
    m=s.ell(38,25,8.5,10);solid(s,m,STONE,4.4,75,.25,1.1);m=s.ell(37.5,27.5,5,6.5);s.put(m,1.2,STONE);m=s.ell(37,28.5,3.8,4.6);s.put(m,3.2,STONE);engr(s,s.rect(35,28,2,1)|s.rect(39,28,2,1))
    s.dark(s.line([(35,30),(35,34)])|s.line([(39,30),(39,33)]),.5)
    for y,w,h in((82,38,5),(87,34,10),(97,44,6)):
        base(s,38,y,w,h,y)
    engr(s,s.line([(27,91),(49,91)])|s.line([(30,94),(46,94)]));crack(s,46,40,9,5);return finish(s,76,39,102,26,1.1)
reg('hs1',hs1(),'Headstone','g1');reg('hs2',hs2(),'Skull stone','g1');reg('hs3',cross(21),'Stone cross','g1');reg('hs4',cross(25,True,6),'Leaning ring cross','g1')
reg('hs5',hsbroken(),'Broken stone','g1');reg('hs6',hstilt(),'Sinking stone','g1');reg('hs7',woodcross(),"Pauper's cross",'g1');reg('obe',obelisk(),'Obelisk','g1');reg('ang',angel(),'Mourning angel','g1')
# ---------- graves
def opengrave(cof=True):
    s=S(56,78);Y,X=np.mgrid[:78,:56];n=noise(56,78,2.5,5)*1.6
    m=(np.maximum(abs(X-27)-19,0)**2+np.maximum(abs(Y-39)-29,0)**2)<(6+n)**2*1.0;s.put(m,3.1+noise(56,78,1,6)*.8+bevel(m,.8),DIRT)
    p=s.rect(12,13,31,54);s.put(p,1+noise(56,78,1,7)*.4,DIRT);q=s.rect(12,13,31,11);s.put(q,2.1-(Y-13)*.1+noise(56,78,.9,8)*.5,DIRT);s.put(s.rect(12,13,3,54),1.7,DIRT);s.flat(s.rect(15,25,28,42),(7,6,7))
    if cof:
        m=s.poly([(22,27),(34,27),(38,37),(34,63),(22,63),(18,37)]);solid(s,m,WOOD,2.3,9,.4,.9);engr(s,s.rect(27,32,2,18)|s.rect(23,37,10,2))
    s.flat(s.rect(12,12,31,1),(5,4,4))
    return s
reg('gv0',opengrave(),'Open grave','g1')
def mound():
    s=S(52,72);Y,X=np.mgrid[:72,:52];m=((X-25)/19.)**2+((Y-35)/30.)**2+noise(52,72,2.5,15)*.07<1
    s.put(m,3.2-(X-25)*.045-(Y-35)*.02+noise(52,72,1.3,16)*.7+bevel(m,.8),DIRT);r=random.Random(3)
    for _ in range(9):
        x,y=r.randint(14,36),r.randint(14,56);k=s.ell(x,y,2,1.5);s.flat(shift(k,1,1),DIRT[0]);s.put(k,3.5+bevel(k,1),STONE)
    s.outline((9,8,7));return s
reg('gv1',mound(),'Fresh grave','g1')
def hand():
    s=S(40,34);Y,X=np.mgrid[:34,:40];m=((X-19)/16.)**2+((Y-25)/7.)**2+noise(40,34,2,1)*.08<1;s.put(m,3+noise(40,34,1,2)*.7+bevel(m,.8),DIRT)
    for a,b in(((18,26),(17,15)),((21,26),(21,15))):bone(s,*a,*b,1,1)
    for x0,x1,y1 in((16,10,8),(17,15,3),(20,20,2),(22,25,5),(23,29,11)):
        k=s.line([(x0,14),((x0+x1)//2-(1 if x1<20 else -1),(14+y1)//2),(x1,y1)],2);s.flat(cv2.dilate(k.astype(np.uint8),np.ones((3,3),np.uint8))>0,BONE[0])
    for x0,x1,y1 in((16,10,8),(17,15,3),(20,20,2),(22,25,5),(23,29,11)):s.put(s.line([(x0,14),((x0+x1)//2-(1 if x1<20 else -1),(14+y1)//2),(x1,y1)],1),5,BONE)
    k=s.ell(19,26,7,2.5);s.put(k,1.5+noise(40,34,1,3)*.6,DIRT);return s.outline()
reg('hnd',hand(),'Grave hand','g1')
# ---------- iron and wood
def fence(broken=False):
    s=S(T,52)
    for y in(17,41):s.put(s.rect(0,y,T,3),3,IRON);s.put(s.rect(0,y,T,1),4,IRON);s.put(s.rect(0,y+2,T,1),1,IRON)
    for i in range(6):
        x=2+i*8
        if broken and i in(2,3):
            if i==2:s.put(s.line([(x,48),(x+7,24),(x+15,14)],3),2.6,IRON)
            continue
        s.put(s.rect(x,9,3,40),2.6,IRON);s.put(s.rect(x,9,1,40),4,IRON);m=s.poly([(x-2,9),(x+1,1),(x+4,9),(x+1,12)]);s.put(m,3.4+bevel(m,1),IRON)
    if broken:s.a[16:21,20:31]=0
    X=np.mgrid[:52,:T][1];n=noise(T,52,1.4,2);k=(s.a[...,3]>0)&(n>1.3);s.a[k,:3]=(84,46,26)
    s.outline();s.shadow(24,49,26,3,80);return s
reg('fe0',fence(),'Iron fence','g2');reg('fe1',fence(True),'Bent fence','g2')
def fside():
    s=S(16,T)
    for i in range(3):
        y=2+i*16;s.put(s.rect(6,y+4,3,12),2,IRON);m=s.poly([(4,y+6),(7,y-2),(10,y+6),(7,y+9)]);s.put(m,3.4+bevel(m,1),IRON)
    s.put(s.rect(9,0,1,T),1,IRON);return s.outline()
reg('fe2',fside(),'Side fence','g2')
def post():
    s=S(34,76);bricks(s,6,20,20,48,STONE,3.4,3,9,(9,14),False);X=np.mgrid[:76,:34][1];s.dark(s.rect(20,20,6,48),.6)
    for y,x,w,h in((15,3,26,5),(11,6,20,4),(66,3,26,6)):solid(s,s.rect(x,y,w,h),STONE,4,y,.35,1)
    m=s.ell(16,6,5.5,5.5);solid(s,m,STONE,4.3,4,.2,1.2);return finish(s,5,17,71,15)
reg('pst',post(),'Gate post','g2')
def lamp():
    s=S(34,82);s.put(s.rect(9,10,3,66),2.6,IRON);s.put(s.rect(9,10,1,66),4,IRON);k=s.line([(10,11),(15,6),(22,7),(24,12)],2);s.put(k,3.5,IRON);solid(s,s.rect(6,72,9,5),IRON,3,1,.2,1)
    m=s.poly([(18,18),(24,13),(30,18)]);s.put(m,3+bevel(m,1),IRON);s.flat(s.rect(20,18,9,13),(240,150,40));s.flat(s.rect(22,21,5,9),(255,225,130));s.flat(s.rect(24,23,2,6),(255,250,215));s.put(s.rect(19,18,1,13)|s.rect(29,18,1,13)|s.rect(18,31,13,2),2.2,IRON);s.outline();s.shadow(12,77,8,3);return s
reg('lmp',lamp(),'Grave lantern','g2',(24,25,120,'warm'))
def tree(seed,w=118,h=132,flip=False):
    s=S(w,h);r=random.Random(seed);seg=[]
    def br(x,y,a,L,th,d):
        n=4
        for i in range(n):
            a+=r.uniform(-.28,.28);x2,y2=x+math.cos(a)*L/n,y+math.sin(a)*L/n;t2=max(1,th*.86);seg.append((x,y,x2,y2,th));x,y,th=x2,y2,t2
        if d<4:
            for q in(-1,1):br(x,y,a+q*r.uniform(.35,.75),L*r.uniform(.6,.78),th*.72,d+1)
            if d<2 and r.random()<.8:br(x,y,a+r.uniform(-.2,.2),L*.7,th*.6,d+1)
    for q in(-1,-.4,.5,1.1):seg.append((w/2,h-20,w/2+q*17,h-7+abs(q)*0,5))
    br(w/2,h-10,-1.57+.08,40,13,0)
    for x,y,X,Y,t in seg:s.flat(s.line([(x,y),(X,Y)],int(t)+0)|s.ell(x,y,t/2,t/2),ROOT[1])
    for x,y,X,Y,t in seg:
        if t>2:s.flat(s.line([(x-t*.18,y-t*.05),(X-t*.18,Y-t*.05)],max(1,int(t*.6))),ROOT[2])
    for x,y,X,Y,t in seg:
        if t>1.4:s.flat(s.line([(x-t*.33,y),(X-t*.33,Y)],max(1,int(t*.2))),ROOT[4] if t>4 else ROOT[3])
    m=s.a[...,3]>0;n=noise(w,h,.8,seed);s.dark(m&(n>1.1),.62)
    return s.outline().shadow(w/2+3,h-7,28,5)
reg('tr0',tree(4,132,132),'Hanging tree','g2');reg('tr1',tree(17,164,128),'Dead tree','g2')
def crow():
    s=art(["..........22....",".........2332...","........22302...","......2222.244..","....222222......","..22333322......","2233222222......",".22..2222.......",".....4.4........",".....4.4........"],IRON);s.a[2,11,:3]=(230,70,40);return s.outline()
c=crow();s=S(18,13);s.blit(c,1,1);reg('crw',s.outline(),'Crow','g2')
def bush():
    s=S(46,34);r=random.Random(5)
    for i in range(26):
        x=23+r.uniform(-14,14);a=-1.57+(x-23)*.06+r.uniform(-.4,.4);p=[(23+(x-23)*.4,30)]
        for k in range(3):a+=r.uniform(-.5,.5);p.append((p[-1][0]+math.cos(a)*8,p[-1][1]+math.sin(a)*8))
        s.flat(s.line(p,2 if i<8 else 1),ROOT[r.choice([2,3,4])])
    return s.outline().shadow(23,30,17,3)
reg('bsh',bush(),'Thorn brush','g2')
# ---------- buildings
def arch(s,cx,y,w,h): return s.rect(cx-w//2,y+w//2,w,h-w//2)|s.ell(cx-.5,y+w//2,w/2,w/2*1.15)
def mausoleum():
    s=S(176,190);bricks(s,18,70,140,96,STONE,3.2,9,12,(18,28),False)
    s.dark(s.rect(18,70,140,8),.45)
    t=s.poly([(8,70),(88,22),(168,70)]);solid(s,t,STONE,3.9,10,.4,1.3);t2=s.poly([(26,65),(88,29),(150,65)]);solid(s,t2,STONE,2.4,11,.4,-1)
    b=bigskull(0);s.blit(b,81,43)
    for q in(-1,1):bone(s,88+q*12,58,88+q*28,60,1)
    solid(s,s.rect(8,68,160,7),STONE,4.4,12,.35,1.2)
    a=arch(s,88,88,52,78);solid(s,a,STONE,4.2,13,.4,1);
    for i in range(9):
        th=math.pi+i*math.pi/8;engr(s,s.line([(88+20*math.cos(th),114+22*math.sin(th)),(88+27*math.cos(th),114+31*math.sin(th))]))
    a=arch(s,88,96,38,70);s.flat(a,(6,6,9))
    for i in range(6):
        y=132+i*6;w=24+i*2;m=s.rect(88-w//2,y,w,6)&a;s.put(m,.6+i*.42,STONE);s.put(m&s.rect(0,y,176,1),1.6+i*.55,STONE)
    glow=a&~s.rect(0,132,176,60);Y=np.mgrid[:190,:176][0];s.a[glow,:3]=np.stack([(18+(Y-96)*1.6),(9+(Y-96)*.75),(8+(Y-96)*.25)],-1)[glow].clip(0,255).astype(np.uint8)
    for x in(24,46,117,139):
        cyl(s,s.rect(x,82,13,78),STONE,x,13,1.5,5,x);solid(s,s.rect(x-3,76,19,7),STONE,4.2,x,.3,1);solid(s,s.rect(x-3,158,19,8),STONE,3.8,x+1,.3,1)
        for d in(3,6,9):s.dark(s.rect(x+d,84,1,73),.78)
    for y,x,w in((166,10,156),(173,3,170)):solid(s,s.rect(x,y,w,7),STONE,4,y,.4,1)
    m=s.rect(85,2,6,24)|s.rect(79,8,18,5);solid(s,m,STONE,4.6,15,.2,1);solid(s,s.rect(80,22,16,5),STONE,4,16,.2,1)
    crack(s,60,76,14,7);crack(s,132,88,12,8);crack(s,110,36,8,3)
    Y=np.mgrid[:190,:176][0];moss(s,(s.a[...,3]==255)&~arch(s,88,96,38,70),33,1.45,(Y/190-.6)*.8)
    for i in range(16):
        x=20+i*3;n=random.Random(i).randint(4,34);k=s.line([(x,74),(x+(i%3)-1,74+n)]);s.flat(k&~arch(s,88,96,38,70),MOSS[1+i%3])
    s.outline();s.shadow(90,181,86,8);return s
reg('mau',mausoleum(),'Mausoleum, way down','g3',(88,140,150,'ember'))
def backdoor():
    s=S(96,124);bricks(s,0,0,96,124,SAND,4,21,13,(20,30));solid(s,s.rect(0,0,96,7),SAND,5,22,.3,1);solid(s,s.rect(0,112,96,12),SAND,3.6,23,.3,1)
    for i,(w,b) in enumerate(((74,5),(64,3.6),(56,4.6))):a=arch(s,48,16+i*5,w,110-i*5);solid(s,a,SAND,b,24+i,.3,1)
    a=arch(s,48,34,46,90);solid(s,a,WOOD,3,28,.4,.5)
    for x in range(27,72,6):s.dark(s.rect(x,30,1,94)&a,.45)
    s.dark(s.rect(47,30,2,94)&a,.2)
    for y in(58,86,110):
        k=(s.rect(26,y,18,4)|s.rect(52,y,18,4))&a;s.put(k,3+bevel(k,1),IRON)
    for x in(43,53):k=s.ell(x,80,3.4,3.4)&~s.ell(x,80,1.6,1.6);s.put(k,4.6,IRON)
    return s
reg('cdr',backdoor(),'Cathedral back door','g3')
def buttress():
    s=S(40,140);bricks(s,6,22,28,112,SAND,4.2,31,13,(12,18),False);s.dark(s.rect(27,22,7,112),.62)
    m=s.poly([(4,26),(20,4),(36,26)]);solid(s,m,SAND,4.9,32,.3,1.2);solid(s,s.rect(3,60,34,6),SAND,5,33,.3,1);solid(s,s.rect(1,124,38,12),SAND,4,34,.3,1);crack(s,14,70,10,3)
    Y=np.mgrid[:140,:40][0];moss(s,s.a[...,3]==255,35,1.4,(Y/140-.7)*1.6);return s.outline()
reg('but',buttress(),'Buttress','g3')
# ---------- catacomb floors
for i in range(4):
    s=flags(T,T,9 if i!=1 else 16,CRYPT,3.15,90+i,1.4)
    if i==2:crack(s,8,4,18,5);crack(s,30,14,12,8)
    if i==3:
        for a in((10,12,20,16),(31,33,26,41)):bone(s,*a,1.6,1)
        s.blit(skull(1),29,8)
    reg(f'cf{i}',s,['Crypt floor','Small stones','Cracked floor','Bones in floor'][i],'c0')
def seal():
    s=flags(T,T,4,CRYPT,2.6,97,1);m=s.rect(4,4,40,40);solid(s,m,CRYPT,3.7,98,.35,1.2);engr(s,s.rect(7,7,34,34)&~s.rect(8,8,32,32));b=bigskull(1);s.blit(b,17,11);engr(s,s.line([(13,32),(35,32)])|s.line([(16,36),(32,36)]));return s
reg('cf4',seal(),'Tomb slab','c0')
s=S(T,T);s.put(np.ones((T,T),bool),.9+noise(T,T,2,3)*.35+noise(T,T,.7,4)*.3,CRYPT);reg('ctp',s,'Wall top','c0')
# ---------- catacomb walls 48x100
WH=100
def cap(s,x=0,w=None,seed=1):
    w=w or s.w;m=s.rect(x,0,w,9);Y=np.mgrid[:s.h,:s.w][0];s.put(m,4.6-(Y>=6)*1.8+(Y==0)*.8+noise(s.w,s.h,1.2,seed)*.4,CRYPT);s.flat(s.rect(x,9,w,1),CRYPT[0]);s.dark(s.rect(x,10,w,5),.5)
def foot(s,x=0,w=None,seed=1):
    w=w or s.w;Y=np.mgrid[:s.h,:s.w][0];y=s.h-9;s.put(s.rect(x,y,w,9),3.6+(Y==y)*1.2-(Y>s.h-4)*1.2+noise(s.w,s.h,1.2,seed+5)*.4,CRYPT);s.flat(s.rect(x,y-1,w,1),CRYPT[0])
def plain(seed,w=T):
    s=S(w,WH);bricks(s,0,0,w,WH,CRYPT,3.3,seed,11,(13,22));cap(s,seed=seed);foot(s,seed=seed);return s
reg('cw0',plain(1),'Crypt wall','c1');reg('cw1',plain(2),'Crypt wall 2','c1')
def femurs(s,y,rows,seed):
    r=random.Random(seed)
    for j in range(rows):
        for i in range(9):
            x=i*6-(j%2)*3+0;b=r.uniform(3.2,4.8) if 0<i<8 else 4
            for q in (0,):
                m=s.ell(x+2.5,y+j*5+2.5,2.7,2.6);s.put(m,b+bevel(m,1.1),BONE);k=s.rect(x+2,y+j*5+2,2,2);s.put(k,1.4,BONE)
def bonewall(seed,var=0):
    s=S(T,WH);s.flat(np.ones((WH,T),bool),(10,7,5));r=random.Random(seed)
    lay=[('f',2),('s',),('f',4),('s',),('f',3),('s',)] if not var else [('s',),('f',3),('s',),('s',),('f',4)]
    y=13
    for l in lay:
        if l[0]=='f':femurs(s,y,l[1],seed+y);y+=l[1]*5+1
        else:
            for i in range(4):s.blit(skull(r.choice([0,0,1,1])),i*12,y+r.choice([0,0,1]),r.uniform(.72,1),r.random()<.4)
            y+=12
    cap(s,seed=seed);foot(s,seed=seed);return s
reg('bw0',bonewall(3),'Bone wall','c1');reg('bw1',bonewall(8,1),'Bone wall 2','c1')
def niche(kind,seed):
    s=plain(seed);Y=np.mgrid[:WH,:T][0]
    for j,y in enumerate((17,52)):
        solid(s,s.rect(2,y-3,44,33),CRYPT,4.2,seed+j,.3,1);o=s.rect(5,y,38,27);s.put(o,.35+(Y-y)*.03,CRYPT);s.put(s.rect(5,y+23,38,4),2.6,CRYPT);k=(kind+j)%3
        if k==0:
            s.blit(skull(1),6,y+12)
            for i in range(4):q=s.line([(20+i*3,y+13),(18+i*3,y+22)]);s.put(q,4-(i>2),BONE)
            s.put(s.line([(17,y+13),(31,y+13)]),4,BONE);bone(s,31,y+20,40,y+21,1,1)
        elif k==1:
            m=s.poly([(6,y+22),(7,y+13),(13,y+10),(18,y+13),(30,y+12),(41,y+15),(42,y+22)]);X=np.mgrid[:WH,:T][1];s.put(m,3.4+np.sin(X*.9+Y*.5)*.8+bevel(m,.8),CLOTH)
            for x in(18,26,34):s.dark(s.line([(x,y+11),(x+2,y+22)]),.4)
        else:
            for x in(7,19,30):s.blit(skull(1),x,y+12,.85)
            s.blit(skull(1),13,y+3,.7);s.blit(skull(1),25,y+3,.7)
    return s
reg('ni0',niche(0,5),'Burial shelves','c1');reg('ni1',niche(2,6),'Skull shelves','c1')
def rootwall():
    s=plain(7);r=random.Random(11)
    for i in range(7):
        x=r.uniform(4,44);y=r.randint(-4,8);p=[(x,y)];a=1.57
        for _ in range(r.randint(5,11)):a+=r.uniform(-.55,.55);a=a*.8+1.57*.2;x+=math.cos(a)*8;y+=math.sin(a)*8;p.append((x,y))
        for j in range(len(p)-1):
            t=max(1,int(5-j*.5)) if i<4 else max(1,3-j//3);q=s.line(p[j:j+2],t+2);s.flat(q,ROOT[0])
        for j in range(len(p)-1):
            t=max(1,int(5-j*.5)) if i<4 else max(1,3-j//3);q=s.line(p[j:j+2],t);s.put(q,2.7+bevel(q,.9),ROOT)
    return s
reg('rtw',rootwall(),'Root-split wall','c1')
def gate():
    s=plain(12,96);
    for i,(w,b) in enumerate(((66,4.6),(56,3))):solid(s,arch(s,48,12+i*5,w,88-i*5),CRYPT,b,40+i,.35,1)
    a=arch(s,48,22,48,78);s.flat(a,(5,4,5))
    for x in range(27,72,8):s.put(s.rect(x,18,3,82)&a,2.6,IRON);s.put(s.rect(x,18,1,82)&a,4,IRON)
    for y in(44,68,90):s.put(s.rect(24,y,48,3)&a,2.8,IRON);s.put(s.rect(24,y,48,1)&a,4,IRON)
    s.blit(bigskull(),41,6);return s
reg('cgt',gate(),'Crypt gate','c1',None)
def torchwall():
    s=plain(14);s.put(s.rect(22,48,4,16),2.8,IRON);s.put(s.rect(18,44,12,5),3.4,IRON);s.flat(s.rect(17,43,14,1),IRON[0]);b=skull();s.blit(b,18,56);flame(s,24,44,2);return s
reg('ctr',torchwall(),'Skull sconce','c1',(24,36,190,'warm'))
# ---------- catacomb props
def coffin(open_):
    s=S(48,86);P=[(17,6),(31,6),(39,24),(32,70),(16,70),(9,24)];m=s.poly(P);b=np.zeros_like(m)
    for i in range(1,9):b|=shift(m,0,i)
    s.put(b,1.6+noise(48,86,.8,3)*.4,WOOD);X=np.mgrid[:86,:48][1];s.put(m,3.6+np.sin(X*.4)*.3+noise(48,86,.8,4)*.45+bevel(m,1),WOOD)
    for x in(17,24,31):s.dark(s.line([(x,7),(x,70)])&m,.55)
    if open_:
        i=s.poly([(19,10),(29,10),(35,24),(29,66),(19,66),(13,24)]);s.flat(i,(12,6,7));s.put(i&~shift(i,3,2),1.6,RED)
        s.blit(skull(),19,12)
        s.put(s.line([(24,24),(24,42)],2),4,BONE)
        for k in range(5):s.put(s.line([(18,27+k*3),(24,25+k*3),(30,27+k*3)]),4.4-k*.3,BONE)
        bone(s,21,45,20,62,1,1);bone(s,27,45,28,62,1,1);bone(s,16,27,16,42,2,1);bone(s,32,27,32,42,2,1)
    else:
        k=s.rect(22,14,4,34)|s.rect(15,23,18,4);solid(s,k,IRON,4,5,.2,1)
        for x,y in((17,10),(31,10),(12,25),(36,25),(18,66),(30,66)):s.flat(s.rect(x,y,2,2),IRON[4])
    s.outline();s.shadow(27,74,16,7);return s
reg('cof',coffin(0),'Coffin','c2');reg('coo',coffin(1),'Opened coffin','c2')
def sarco():
    s=S(92,62);solid(s,s.rect(8,30,74,22),CRYPT,3.2,2,.4,1)
    for i in range(4):m=s.rect(12+i*18,34,14,14);solid(s,m,CRYPT,2.3,i,.3,-1);s.blit(skull(1),14+i*18,36,.8)
    m=s.poly([(12,10),(78,10),(86,30),(4,30)]);solid(s,m,CRYPT,4.6,3,.35,1.1);m=s.poly([(18,13),(72,13),(77,26),(13,26)]);solid(s,m,CRYPT,3.8,4,.3,-1)
    k=s.poly([(26,18),(62,18),(63,21),(25,21)])|s.poly([(34,14),(38,14),(37,25),(32,25)]);solid(s,k,CRYPT,5.3,5,.2,.8)
    solid(s,s.rect(4,30,83,4),CRYPT,4.4,6,.3,1);solid(s,s.rect(5,51,80,6),CRYPT,3.4,7,.3,1);crack(s,58,11,8,4);s.outline();s.shadow(48,57,44,4);return s
reg('sar',sarco(),'Sarcophagus','c2')
def pillar():
    s=S(46,122);cyl(s,s.rect(9,14,28,96),CRYPT,9,28,1.4,5,3)
    for y in range(24,108,12):s.dark(s.rect(9,y,28,1),.4)
    X=np.mgrid[:122,:46][1]
    for y in(36,72):
        s.flat(s.rect(8,y-2,30,16),CRYPT[0])
        for i,x in enumerate((6,17,28)):s.blit(skull([1,0,1][i]),x+0,y,[.75,1,.6][i])
        for q in(-3,13):solid(s,s.rect(7,y+q,32,2),CRYPT,4.8,y,.2,.6)
    for y,x,w,h in((4,4,38,6),(10,7,32,5),(106,6,34,5),(111,3,40,6)):solid(s,s.rect(x,y,w,h),CRYPT,4.5,y,.3,1)
    s.outline();s.shadow(25,117,22,4);return s
reg('cpl',pillar(),'Skull pillar','c2')
def pile(seed,w,h,n):
    s=S(w,h);r=random.Random(seed);m=s.poly([(3,h-4),(w*.2,h*.62),(w*.5,h*.35),(w*.8,h*.6),(w-4,h-4)]);s.put(m,1.5+noise(w,h,1,seed)*.5,BONE)
    L=[]
    for _ in range(n):
        t=r.uniform(-1,1);top=h*(.32+.5*abs(t));L.append((r.uniform(top,h-7),w/2+t*(w/2-9),r.random()))
    for y,x,k in sorted(L):
        if k<.42:s.blit(skull(r.choice([0,1])),int(x-5),int(y-6),r.uniform(.75,1),k<.2)
        else:
            a=r.uniform(-.7,.7);bone(s,x-6*math.cos(a),y-6*math.sin(a),x+6*math.cos(a),y+6*math.sin(a),r.uniform(0,1.4),1)
    s.outline();s.shadow(w/2,h-4,w/2-1,4);return s
reg('pl0',pile(4,74,50,46),'Bone heap','c2');reg('pl1',pile(9,44,30,17),'Small bones','c2')
def candle(s,x,y,h):
    s.put(s.rect(x,y-h,4,h),5,CLOTH);s.put(s.rect(x+3,y-h,1,h),3,CLOTH);s.put(s.rect(x-1,y-2,6,2),4,CLOTH);s.a[y-h+2:y-h+5,x-1]=(*CLOTH[5],255)
def candles():
    s=S(36,34)
    for x,y,h in((7,24,8),(14,22,14),(22,25,9),(17,28,6),(27,27,5)):candle(s,x,y,h)
    s.outline()
    for x,y,h in((7,24,8),(14,22,14),(22,25,9),(17,28,6),(27,27,5)):flame(s,x+2,y-h,.8)
    return s.shadow(18,28,15,4)
reg('cdl',candles(),'Grave candles','c2',(17,12,95,'warm'))
def urn():
    s=S(30,40);m=s.ell(14,21,10.5,11)|s.rect(9,6,11,6)|s.rect(9,30,11,5);cyl(s,m,H('#120b08 #2a1810 #472a1b #6a4128 #8e5e3a #b0804f'),4,21,1,5,2);s.put(s.rect(7,5,15,3),4.5,H('#120b08 #2a1810 #472a1b #6a4128 #8e5e3a #b0804f'))
    for x in range(5,25,4):s.dark(s.line([(x,17),(x+2,20),(x+4,17)])&m,.4)
    s.dark(s.rect(4,14,21,1)&m,.5);s.dark(s.rect(4,23,21,1)&m,.5);crack(s,18,20,4,2);s.outline();s.shadow(16,35,11,3);return s
reg('urn',urn(),'Burial urn','c2')
def altar():
    s=S(98,84);bricks(s,14,42,68,34,CRYPT,3.2,8,11,(14,20),False);solid(s,s.rect(6,34,84,9),CRYPT,4.7,9,.3,1.2);solid(s,s.rect(8,74,80,6),CRYPT,4,10,.3,1)
    m=s.poly([(34,35),(62,35),(62,64),(55,58),(48,67),(41,58),(34,64)]);solid(s,m,RED,2,11,.5,.8);s.blit(bigskull(),41,18)
    for x in(27,57):s.blit(skull(1),x,24)
    s.blit(skull(),42,43,.0) if 0 else None
    for x,h in((12,14),(19,9),(75,8),(82,15)):candle(s,x,35,h)
    s.outline()
    for x,h in((12,14),(19,9),(75,8),(82,15)):flame(s,x+2,35-h,.8)
    return s.shadow(49,79,45,4)
reg('alt',altar(),'Ossuary altar','c2',(48,22,150,'warm'))
def cage():
    s=S(38,94)
    for y in range(0,30,6):m=s.ell(18,y+3,2.6,3.6)&~s.ell(18,y+3,1,1.8);s.put(m,3+(y%12)/8,IRON)
    m=s.poly([(6,42),(18,29),(31,42)]);k=m&~s.poly([(10,42),(18,33),(27,42)]);s.put(k,3.2,IRON)
    s.blit(skull(1),13,58);bone(s,11,80,25,76,1,1);bone(s,18,70,18,79,1,1)
    for y in(42,62,84):s.put(s.rect(5,y,27,3),3.2,IRON);s.put(s.rect(5,y,27,1),4.4,IRON)
    for x in(5,11,18,24,30):s.put(s.rect(x,42,2,44),2.8,IRON);s.put(s.rect(x,42,1,44),4,IRON)
    return s.outline()
reg('cag',cage(),'Gibbet cage','c2')
def stairs():
    s=S(96,84);bricks(s,0,0,96,84,CRYPT,3.4,17,10,(12,20));s.flat(s.rect(10,8,76,72),CRYPT[0])
    for i in range(9):
        y=9+i*8;s.put(s.rect(12+0,y,72,7),.5+i*.42+noise(96,84,1,i)*.25,CRYPT);s.put(s.rect(12,y,72,2),1+i*.5,CRYPT)
    s.dark(s.rect(12,8,8,72),.6);return s
reg('stp',stairs(),'Steps down','c2')
def web():
    s=S(44,44);c=(150,150,158)
    R=[(1+42*math.cos(a),1+42*math.sin(a)) for a in(.05,.4,.78,1.15,1.52)]
    for p in R:s.flat(s.line([(0,0),p]),c,120)
    for t in(.25,.45,.66,.9):
        for i in range(4):
            a,b=R[i],R[i+1];mx,my=(a[0]+b[0])/2*t*.86,(a[1]+b[1])/2*t*.86;s.flat(s.line([(a[0]*t,a[1]*t),(mx,my),(b[0]*t,b[1]*t)]),c,95)
    return s
reg('web',web(),'Cobweb','c2')
def rootfall():
    s=S(64,56);r=random.Random(21)
    for i in range(7):
        x=r.uniform(8,56);y=0;p=[(x,y)];a=1.57
        for _ in range(r.randint(3,8)):a+=r.uniform(-.6,.6);a=a*.75+1.57*.25;x+=math.cos(a)*7;y+=math.sin(a)*7;p.append((x,y))
        for j in range(len(p)-1):q=s.line(p[j:j+2],max(1,4-j//2));s.put(q,2.8+bevel(q,.8),ROOT)
    return s.outline()
reg('rts',rootfall(),'Hanging roots','c2')
if __name__=='__main__':
    c=Image.new('RGB',(1500,1240),(58,60,70));d=ImageDraw.Draw(c);x=y=8;rh=0;g=None
    for k,a in A.items():
        s=a['s'];w=max(s.w,40)*1
        if x+w>1490 or (g and a['g'][0]!=g[0]):x=8;y+=rh+18;rh=0
        g=a['g'];i=s.img();c.paste(i,(x,y+11),i);d.text((x,y),k);x+=w+10;rh=max(rh,s.h)
    c=c.crop((0,0,1500,y+rh+20));c.save('all.png');print(len(A),c.size)
