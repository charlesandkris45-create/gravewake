from extra import *
BAS=H('#090707 #15100f #231a18 #342723 #48362f #5f493f #7c6355')
LAV=H('#2a0804 #6a1806 #b8340a #ee6c14 #ffb236 #ffee9c')
CAVE=H('#070911 #0f131e #19202f #252f43 #35425b #4b5b77 #6a7c9a')
CY=H('#08202e #115064 #1c8aa2 #48cad8 #a4f2f2 #f2ffff')
MG=H('#240a32 #56186c #9632a6 #d664d6 #f6aef0 #fff0ff')
BV=H('#100c38 #2a247c #4a46c4 #7c80f0 #b8c0ff #f0f2ff')
VOID=H('#06040b #100a1a #1c132c #2b1f42 #3d2e5a #554276 #766298')
GLO=H('#22083e #521888 #8a34cc #c472ff #ecc8ff #ffffff')
HEL=H('#0a0404 #1a0a09 #2c1311 #421e1a #5c2c26 #7a4036 #9c5a4a')
GOLD=H('#1a1006 #4a3010 #8a6020 #c89438 #f0cc6a #fff2b8')
STEEL=H('#08080a #181a1e #2a2e34 #434a53 #68727e #98a4b0')
FLESH=H('#120309 #320a18 #5a1628 #862a3c #b04c58 #d88a86')
W={}
def add(th,k,s,name,light=None): W.setdefault(th,{})[k]=dict(s=s,name=name,g='g',light=light)
XY=lambda s:np.mgrid[:s.h,:s.w]
# ---- shared builders
def under(s,m,c): s.flat(cv2.dilate(m.astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))>0,c)
def rock(s,p,ramp,seed,base=3.6,n=16,glow=None):
    m=s.poly(p);Y,X=XY(s);r=np.random.default_rng(seed);ys,xs=np.nonzero(m);i=r.integers(0,len(xs),n);D=np.hypot(X[None]-xs[i][:,None,None],(Y[None]-ys[i][:,None,None])*1.0);o=np.argsort(D,0);k=o[0];e=np.take_along_axis(D,o[1:2],0)[0]-np.take_along_axis(D,o[:1],0)[0]
    cx,cy=xs.mean(),ys.mean();sx,sy=xs.std()+1,ys.std()+1;tone=(-(xs[i]-cx)/sx*.75-(ys[i]-cy)/sy*.65+r.uniform(-.5,.5,n))[k]
    s.put(m,base+tone+noise(s.w,s.h,1,seed)*.3+bevel(m,.9),ramp);l=m&(e<1.1);s.dark(l,.62)
    if glow:
        l=m&(e<1.5)&(noise(s.w,s.h,4,seed+3)>-.1);s.put(l,3+noise(s.w,s.h,1.5,seed+1)*.8,glow)
    return m
def shard(s,x,y,L,w,a,ramp,b=0):
    ca,sa=math.sin(a),-math.cos(a);nx,ny=-sa,ca;tip=(x+ca*L,y+sa*L);sh=(x+ca*L*.78,y+sa*L*.78)
    L0=(x-nx*w/2,y-ny*w/2);R0=(x+nx*w/2,y+ny*w/2);L1=(sh[0]-nx*w/2,sh[1]-ny*w/2);R1=(sh[0]+nx*w/2,sh[1]+ny*w/2);M0=(x-nx*w*.08,y-ny*w*.08);M1=(sh[0]-nx*w*.08,sh[1]-ny*w*.08)
    if nx<0:L0,R0,L1,R1=R0,L0,R1,L1
    al=s.poly([L0,L1,tip,R1,R0]);o=cv2.dilate(al.astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))>0;s.flat(o,ramp[0])
    Y,X=XY(s);g=((X-x)*ca+(Y-y)*sa)/L
    s.put(al,1.3+g*1.1+b,ramp);s.put(s.poly([L0,L1,tip,M1,M0])&al,2.5+g*1.6+b,ramp);s.put(s.poly([L1,tip,M1])&al,4.3+b,ramp);s.put(s.poly([R1,tip,M1])&al,2.7+b,ramp)
    s.put(s.line([L0,L1,tip])&al,4+b,ramp)
def cluster(w,h,ramp,seed,n=7,big=1.):
    s=S(w,h);r=random.Random(seed);L=[]
    for i in range(n):
        u=(i+.5)/n*2-1;L.append((abs(u),w/2+u*w*.3,h-8+r.uniform(-1,2)-(1-abs(u))*3,(h-14)*(1-abs(u)*.55)*r.uniform(.72,1)*big,max(5,w*.17*(1-abs(u)*.45)*r.uniform(.8,1.15)),u*.62+r.uniform(-.1,.1)))
    for _,x,y,l,ww,a in sorted(L,key=lambda q:-q[3]):shard(s,x,y,l,ww,a,ramp,r.uniform(-.4,.3))
    return s
def base_rock(s,ramp,seed,cx,y,rx,ry=5):
    m=s.ell(cx,y,rx,ry);s.put(m,2.6-(XY(s)[0]-y)*.12+noise(s.w,s.h,1.4,seed)*.7+bevel(m,.8),ramp)
def ground(seed,ramp,base,crackn=0,glow=None,spec=None):
    s=S(T,T);f=flags(T,T,4,ramp,base,seed,.6);n=noise(T,T,2.2,seed)*.4+noise(T,T,.7,seed+1)*.45;s.put(np.ones((T,T),bool),base+n,ramp);r=random.Random(seed)
    for _ in range(crackn):
        x,y=r.randint(6,40),r.randint(4,24);p=[(x,y)]
        for _ in range(r.randint(4,8)):x+=r.choice([-4,-2,2,4]);y+=r.randint(1,4);p.append((max(2,min(45,x)),min(45,y)))
        l=s.line(p);s.flat(l,ramp[0]);e=shift(l,1,1)&~l;s.put(e,base+1.2,ramp)
        if glow:s.put(l,3+noise(T,T,1.4,seed)*.9,glow)
    if spec:
        for _ in range(spec[1]):x,y=r.randint(2,44),r.randint(2,44);c=spec[0];s.a[y:y+2,x,:3]=c[4];s.a[y+1,x+1,:3]=c[2];s.a[y+2,x,:3]=ramp[0]
    for _ in range(4):x,y=r.randint(3,43),r.randint(3,43);m=s.ell(x,y,r.uniform(1,2.3),r.uniform(.9,1.6));s.flat(shift(m,1,1),ramp[0]);s.put(m,base+1.4,ramp)
    return s
def stones(ramp,base,seed,keepf=.7,glow=None):
    s=flags(192,192,81,ramp,base,seed,2.0);keep=np.random.default_rng(seed).random(81)<keepf;st=keep[s.k]&(s.e>=2);sh=shift(st,1,1)&~st;o=S(192,192);o.a[sh]=(5,4,5,170);o.a[st]=s.a[st]
    return o
def liquid(ramp,seed,gap,hot=True,N=96):
    s=flags(N,N,16,ramp,1.2,seed,gap);n=noise(N,N,2.5,seed)
    if hot:v=np.where(s.e<gap,4.4-s.e*.5,np.where(s.e<gap+2.2,2.7,1.55))+n*.35
    else:v=1.5+n*.55+np.where(s.e<1.6,.8,0)
    s.put(np.ones((N,N),bool),v,ramp);return s
def wall(ramp,seed,w=T,base=3.2,ch=11):
    s=S(w,WH);bricks(s,0,0,w,WH,ramp,base,seed,ch,(14,24));Y=XY(s)[0]
    m=s.rect(0,0,w,9);s.put(m,4.7-(Y>=6)*1.8+(Y==0)*.8+noise(w,WH,1.2,seed)*.4,ramp);s.flat(s.rect(0,9,w,1),ramp[0]);s.dark(s.rect(0,10,w,5),.5)
    y=WH-9;s.put(s.rect(0,y,w,9),3.6+(Y==y)*1.2-(Y>WH-4)*1.2+noise(w,WH,1.2,seed+5)*.4,ramp);s.flat(s.rect(0,y-1,w,1),ramp[0]);return s
def archgate(ramp,seed,glow,open_,top=None,bars=IRON,h=100):
    s=wall(ramp,seed,96);Y=XY(s)[0]
    for i,(w,b) in enumerate(((68,4.8),(58,3))):solid(s,arch(s,48,12+i*5,w,88-i*5),ramp,b,seed+i,.35,1)
    for i in range(9):
        th=math.pi+i*math.pi/8;engr(s,s.line([(48+27*math.cos(th),46+30*math.sin(th)),(48+33*math.cos(th),46+37*math.sin(th))]))
    a=arch(s,48,22,48,78);s.flat(a,(5,4,6))
    if open_:
        g=np.array(glow[2]);g2=np.array(glow[4]);u=np.clip((Y-22)/78,0,1)[...,None];s.a[a,:3]=(g*(u*.8)+g2*(u**4)*.45)[a].clip(0,255).astype(np.uint8)
        for i in range(5):s.put(s.rect(24,70+i*6,48,2)&a,1.5+i*.6,ramp)
    else:
        for x in range(27,72,8):s.put(s.rect(x,18,3,82)&a,2.6,bars);s.put(s.rect(x,18,1,82)&a,4,bars)
        for y in(44,68,90):s.put(s.rect(24,y,48,3)&a,2.8,bars);s.put(s.rect(24,y,48,1)&a,4,bars)
    if top:s.blit(top,48-top.w//2,3)
    return s
def cliff(ramp,seed,door,w=352,h=150):
    s=S(w,h);Y,X=XY(s);r=random.Random(seed);p=[(0,h)];x=0
    while x<w:p.append((x,r.randint(4,26)));x+=r.randint(14,34)
    p+=[(w,18),(w,h)];rock(s,p,ramp,seed,3.4,90);m=s.a[...,3]>0;s.dark(m&(Y>h-14),.7);s.blit(door,w//2-48,h-door.h);s.outline();return s
def column(ramp,seed,h,brk=0,crackc=None,w=44):
    s=S(w,h);t=22 if brk else 14;m=s.rect(8,t,26,h-t-12)
    if brk:m|=s.poly([(8,t+1),(13,t-9),(18,t-3),(24,t-13),(30,t-4),(33,t+1)])
    cyl(s,m,ramp,8,26,1.5,5.4,seed)
    for d in(5,10,15,20):s.dark(m&s.rect(8+d,0,1,h),.72)
    for y in range(t+16,h-14,18):s.dark(m&s.rect(8,y,26,1),.45)
    if not brk:
        for y,x,ww,hh in((3,3,36,6),(9,6,30,5)):solid(s,s.rect(x,y,ww,hh),ramp,4.7,y,.3,1)
    for y,x,ww,hh in((h-13,6,30,5),(h-9,3,36,6)):solid(s,s.rect(x,y,ww,hh),ramp,4.4,y,.3,1)
    crack(s,18,t+12,12,seed)
    if crackc:
        rr=random.Random(seed);
        for x0 in(14,26):
            x,y=x0,h-14;p=[(x,y)]
            for _ in range(9):x+=rr.choice([-3,-1,1,3]);y-=rr.randint(2,5);p.append((x,y))
            l=s.line(p)&m;s.put(l,3.6,crackc);s.put(shift(l,1,0)&m&~l,1.6,crackc)
    s.outline();return s.shadow(w/2+1,h-4,20,4)
def fallen(ramp,seed):
    s=S(86,40);m=s.poly([(6,16),(66,10),(74,14),(76,24),(70,30),(8,34),(4,26)]);Y,X=XY(s);v=(Y-(16-(X-6)*.1))/18;s.put(m,5-np.abs(v-.25)*4.4+noise(86,40,.9,seed)*.3,ramp)
    for x in(20,36,52):s.dark(s.line([(x,13),(x+2,34)])&m,.45)
    e=s.ell(71,21,6,9);solid(s,e,ramp,4.4,seed,.3,1);s.dark(s.ell(71,21,3,5),.6);rock(s,[(2,38),(8,30),(16,33),(18,38)],ramp,seed,3.4,5);s.outline();return s.shadow(42,35,38,4)
def torchbowl(ramp,metal,h=64,big=1.7):
    s=S(38,h+10);s.put(s.rect(17,34,5,h-30),2.8,metal);s.put(s.rect(17,34,1,h-30),4,metal)
    for a in(-9,0,9):s.put(s.line([(19+a*.3,h-6),(19+a,h+4)],3),2.6,metal)
    m=s.poly([(6,24),(33,24),(27,35),(12,35)]);solid(s,m,metal,3.4,1,.3,1.1);s.put(s.rect(5,22,29,3),4.4,metal);s.outline();return s,(19,23)
def fire(s,x,y,k,cols=FIRE):
    old=FIRE[:];FIRE[:]=cols;flame(s,x,y,k);FIRE[:]=old
def brazier(metal,cols=FIRE,h=60):
    s,(x,y)=torchbowl(None,metal,h);fire(s,x-6,y,1.3,cols);fire(s,x+6,y,1.3,cols);fire(s,x,y,2.3,cols);return s.shadow(19,h+4,13,3)
def pileof(ramp,seed,w,h,n,glow=None):
    s=S(w,h);r=random.Random(seed)
    for i in range(n):
        u=r.uniform(-1,1);cx=w/2+u*(w/2-11);cy=h-9-(1-abs(u))*r.uniform(0,h*.42);q=r.uniform(5,10)*(1.1-abs(u)*.4);p=[(cx+math.cos(a)*q*r.uniform(.75,1.1),cy+math.sin(a)*q*.8*r.uniform(.75,1.1)) for a in np.arange(0,6.28,.9)];under(s,s.poly(p),ramp[0]);rock(s,p,ramp,seed+i,3.5,5,glow if r.random()<.3 else None)
    s.outline();return s.shadow(w/2,h-4,w/2-2,4)
def burnt(seed,ember=True):
    s=tree(seed,140,130);m=s.a[...,3]==255;l=s.a[...,:3].sum(-1);s.a[m,:3]=(s.a[m,:3]*np.array([.62,.55,.55])).astype(np.uint8)
    if ember:n=noise(140,130,1.1,seed);k=m&(n>1.55)&(l>40);s.put(k,3.3,LAV)
    return s
def spire(w,h,ramp,seed,glow=None,n=26):
    r=random.Random(seed);s=S(w,h);p=[(3,h-6),(w*.08,h*.7),(w*.15,h*.5),(w*.22,h*.6),(w*.29,h*.38),(w*.38,h*.13),(w*.47,4),(w*.55,h*.16),(w*.6,h*.4),(w*.69,h*.3),(w*.76,h*.5),(w*.84,h*.62),(w*.9,h*.56),(w*.95,h*.76),(w-4,h-6)];p=[(x+r.uniform(-2,2),y+r.uniform(-3,3)) for x,y in p];rock(s,p,ramp,seed,3.5,n,glow);s.outline();return s.shadow(w/2+2,h-6,w/2-3,5)
# ======================================================= VOLCANIC (outside)
V='volcano'
for i in range(4):add(V,f'vg{i}',ground(200+i,BAS,2.3,[0,1,2,1][i],LAV if i==2 else None),['Ash ground','Cracked ash','Ember cracks','Cracked ash 2'][i])
add(V,'vtr',ground(210,H('#14100e #221b18 #332a25 #463b34 #5b4e45 #72645a #8a7b70'),2.9),'Ash road');add(V,'vpt',stones(BAS,4,212,.62),'Broken paving');add(V,'vlv',liquid(LAV,5,2.6),'Lava')
add(V,'vc1',column(BAS,3,130,0,LAV),'Scorched column');add(V,'vc2',column(BAS,8,86,1,LAV),'Broken column');add(V,'vc3',fallen(BAS,4),'Fallen column')
add(V,'vs1',spire(84,122,BAS,6,LAV),'Lava spire');add(V,'vs2',spire(72,96,BAS,14),'Basalt spire');add(V,'vb1',spire(62,44,BAS,21,LAV,10),'Ember boulder');add(V,'vb2',pileof(BAS,9,60,40,12),'Basalt rubble')
add(V,'vt1',burnt(4),'Burning dead tree');add(V,'vt2',burnt(31),'Charred tree');add(V,'vbr',brazier(IRON),'Iron brazier',(19,24,150,'warm'))
def basalt(seed):
    s=S(80,104);r=random.Random(seed);L=[(x,r.randint(6,46)) for x in range(8,66,11)]
    for x,y in L+[(x+5,y+26+r.randint(0,14)) for x,y in L[:-1]]:
        m=s.rect(x,y+3,11,94-y);under(s,m,BAS[0]);cyl(s,m,BAS,x,11,1.4,4.4,x);t=s.poly([(x,y+3),(x+3,y),(x+8,y),(x+11,y+3),(x+8,y+6),(x+3,y+6)]);s.put(t,5+bevel(t,.7),BAS)
    s.outline();return s.shadow(40,98,34,5)
add(V,'vbs',basalt(3),'Basalt columns')
def vent():
    s=S(72,56);rock(s,[(3,50),(14,30),(24,14),(48,14),(58,30),(69,50)],BAS,31,3.5,18,LAV);m=s.ell(36,15,12,4);s.put(m,4.4-np.hypot((XY(s)[1]-36)/12,(XY(s)[0]-15)/4)*1.6,LAV)
    for p in([(28,17),(25,27),(27,38),(22,49)],[(43,17),(47,26),(45,34)]):s.put(s.line(p,4),2.4,LAV);s.put(s.line(p,2),4.2,LAV)
    s.outline();return s.shadow(36,51,33,4)
add(V,'vvn',vent(),'Lava vent',(36,16,190,'warm'))
def face():
    s=S(100,92);m=s.poly([(10,86),(8,44),(18,18),(38,6),(62,6),(82,18),(92,44),(90,86)]);solid(s,m,BAS,3.9,4,.4,1.4,1);Y,X=XY(s);s.put(m&(X>66),2.7+noise(100,92,1,5)*.4,BAS)
    engr(s,s.poly([(18,36),(44,42),(44,46),(18,41)])|s.poly([(82,36),(56,42),(56,46),(82,41)]))
    for x in(32,68):e=s.ell(x,51,9,6);s.flat(e,BAS[0]);s.put(s.ell(x,51,6,3.6),3.2,LAV);s.put(s.ell(x,51,2.6,2),5,LAV)
    n=s.poly([(47,46),(53,46),(58,66),(42,66)]);solid(s,n,BAS,4.6,6,.3,1.2);mo=s.poly([(26,73),(74,73),(70,86),(30,86)]);s.flat(mo,BAS[0])
    for x in range(30,70,8):t=s.poly([(x,73),(x+6,73),(x+3,80)]);s.put(t,5,BAS)
    cr=s.poly([(38,6),(62,6),(66,16),(50,22),(34,16)]);solid(s,cr,BAS,5,7,.3,1);crack(s,24,20,12,3);crack(s,72,24,14,5);s.outline();rock(s,[(0,91),(6,78),(18,82),(24,91)],BAS,3,3.4,6);rock(s,[(74,91),(82,80),(94,82),(99,91)],BAS,4,3,6);s.outline();return s.shadow(50,88,46,4)
add(V,'vfc',face(),'Buried fire god',(50,52,160,'warm'))
def ruinarch():
    s=S(108,112)
    for x in(6,80):bricks(s,x,40,22,66,BAS,3.5,x,11,(9,14),False);solid(s,s.rect(x-3,100,28,8),BAS,4.2,x,.3,1)
    a=(s.ell(54,48,48,42)&~s.ell(54,50,28,24))&s.rect(0,0,108,50);solid(s,a,BAS,3.8,8,.4,1.2)
    for i in range(11):th=math.pi+i*math.pi/10;engr(s,s.line([(54+27*math.cos(th),50+23*math.sin(th)),(54+48*math.cos(th),48+42*math.sin(th))]))
    cut=s.poly([(62,0),(108,0),(108,34),(88,28),(78,34),(70,22)]);s.a[cut]=0;crack(s,30,16,10,2);s.outline();return s.shadow(54,107,48,4)
add(V,'var',ruinarch(),'Ruined arch')
add(V,'vfr',cliff(BAS,12,A['cgo']['s']),'Catacomb mouth')
def anvilcrest():
    s=S(26,18);m=s.poly([(2,3),(22,3),(24,6),(16,8),(16,12),(20,15),(6,15),(10,12),(10,8),(2,6)]);solid(s,m,GOLD,3.4,1,.3,1);return s.outline()
add(V,'vgc',archgate(BAS,41,LAV,0,anvilcrest()),'Forge gate');add(V,'vgo',archgate(BAS,41,LAV,1,anvilcrest()),'Forge gate, open')
# ======================================================= FORGE (inside)
F='forge';FB=H('#0a0808 #181312 #28201e #3a2f2b #4f413a #67564c #857264')
def plate(seed,kind=0):
    s=S(T,T);solid(s,s.rect(0,0,T,T),FB,3,seed,.4,0);
    for a in range(2):
        for b in range(2):
            m=s.rect(a*24+1,b*24+1,22,22);solid(s,m,FB,3.1+random.Random(seed+a*2+b).uniform(-.45,.45),seed+a+b*2,.45,1)
    s.flat(s.rect(0,0,T,1)|s.rect(0,24,T,1)|s.rect(0,0,1,T)|s.rect(24,0,1,T),FB[0])
    if kind==1:crack(s,10,4,16,seed)
    if kind==2:
        s.flat(s.rect(5,5,38,38),IRON[0]);Y,X=XY(s);s.put(s.rect(7,7,34,34),2.9+noise(T,T,3,seed)*1.1,LAV)
        for q in range(7,41,7):s.put(s.rect(q,5,3,38),2.2,IRON);s.put(s.rect(5,q,38,2),2.8,IRON)
        s.put((s.rect(4,4,40,40)&~s.rect(7,7,34,34)),3.4,IRON)
    if kind==3:
        m=s.ell(23.5,23.5,17,17);solid(s,m,GOLD,1.8,seed,.3,.9);engr(s,m&~s.ell(23.5,23.5,14,14)&s.ell(23.5,23.5,15.4,15.4));c=anvilcrest();s.blit(c,11,15,.7)
    return s
for i in range(3):add(F,f'ff{i}',plate(300+i,1 if i==2 else 0),['Forge floor','Forge floor 2','Cracked floor'][i])
add(F,'ff3',plate(304,2),'Lava grate');add(F,'ff4',plate(305,3),'Smith seal')
add(F,'fw0',wall(FB,51),'Forge wall');add(F,'fw1',wall(FB,52),'Forge wall 2')
def lavafall():
    s=wall(FB,53);solid(s,s.rect(8,12,32,14),IRON,3.3,2,.3,1);Y,X=XY(s);m=s.rect(13,20,22,71);s.put(m,3.4+np.sin(X*1.1+noise(T,WH,5,3)*1.5)*1.1+noise(T,WH,1,4)*.3,LAV);s.put(s.rect(12,20,1,71)|s.rect(35,20,1,71),1,LAV);s.put(s.ell(23.5,90,16,5),4+noise(T,WH,1,5)*.6,LAV);return s
def furnace():
    s=wall(FB,54);solid(s,arch(s,24,24,40,68),FB,4.7,3,.35,1);a=arch(s,24,31,28,61);Y,X=XY(s);s.put(a,1+(Y-31)/14.+noise(T,WH,2.4,6)*.7,LAV)
    for x in(12,20,28,36):s.put(s.rect(x-1,31,2,61)&a,2,IRON)
    s.put(s.rect(8,60,32,3)&a,2.4,IRON);return s
def gears():
    s=wall(FB,55);Y,X=XY(s)
    for cx,cy,r in((17,38,15),(33,64,12)):
        th=np.arctan2(Y-cy,X-cx);d=np.hypot(X-cx,Y-cy);m=d<r+np.where(np.sin(th*8)>0,3,0);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0;s.flat(o,IRON[0]);s.put(m,3+bevel(m,1.1)+noise(T,WH,1,cx)*.3,GOLD);s.flat((d<r*.62)&(d>r*.34),FB[1]);s.put(((np.abs(X-cx)<1.6)|(np.abs(Y-cy)<1.6))&(d<r*.65),3,GOLD);s.put(d<3,4.2,GOLD)
    return s
def racks():
    s=wall(FB,56);s.put(s.rect(4,30,40,4),3,WOOD);s.put(s.rect(4,66,40,4),3,WOOD)
    for i,x in enumerate((9,18,27,36)):
        m=s.poly([(x,24),(x+3,24),(x+3,56),(x+1,61),(x,56)]);s.flat(cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0,IRON[0]);s.put(m,4.4,STEEL);s.put(s.rect(x+2,24,2,32)&m,2.8,STEEL);s.put(s.rect(x-2,22,8,2),3.4,GOLD);s.put(s.rect(x,16,3,6),3.4,WOOD)
    for x in(12,30):m=s.ell(x,79,8,8.5);s.flat(s.ell(x,79,9,9.5),IRON[0]);solid(s,m,STEEL,3,x,.3,1.2);s.put(s.ell(x,79,3,3),3.6,GOLD)
    return s
def chains(ramp=FB,seed=57):
    s=wall(ramp,seed)
    for x,n in((10,11),(24,7),(37,13)):
        for i in range(n):m=s.ell(x,14+i*6,2.6,3.6)&~s.ell(x,14+i*6,1,1.8);s.put(m,3.2+(i%2)*.8,IRON)
        s.put(s.poly([(x-3,14+n*6),(x+3,14+n*6),(x+3,20+n*6),(x-1,22+n*6)]),3.6,IRON)
    return s
for k,f,n in(('fw2',lavafall,'Lava fall'),('fw3',furnace,'Furnace wall'),('fw4',gears,'Great gears'),('fw5',racks,'Weapon rack'),('fw6',chains,'Hanging chains')):add(F,k,f(),n)
add(F,'fcl',column(FB,12,126,0,LAV,44),'Forge pillar');add(F,'fbr',brazier(IRON),'Brazier',(19,24,150,'warm'))
def anvil():
    s=S(58,50);solid(s,s.rect(18,34,24,10),WOOD,3,1,.5,1);m=s.poly([(4,8),(46,8),(54,12),(44,18),(36,20),(36,28),(42,34),(16,34),(22,28),(22,20),(8,16)]);solid(s,m,STEEL,3.1,2,.3,1.3);s.put(s.rect(8,8,36,3),4.6,STEEL);h=s.rect(26,2,3,7);b=s.line([(14,5),(34,5)],4);s.put(b,3.4,LAV);s.outline();return s.shadow(30,45,22,4)
add(F,'fan',anvil(),'Anvil')
def cauldron():
    s=S(66,64);m=s.ell(32,34,25,23)&s.rect(0,20,66,44);Y,X=XY(s);s.put(m,3.9-np.hypot(X-24,Y-28)*.09+noise(66,64,1,1)*.3,IRON);s.put(s.ell(32,20,26,8),3.6,IRON);l=s.ell(32,20,22,5.6);s.put(l,3.9+noise(66,64,2,2)*.7,LAV);s.put(s.line([(20,24),(18,34),(20,42)],3),3.6,LAV)
    for x in(12,32,52):s.put(s.rect(x-2,50,5,9),2.6,IRON)
    s.outline();return s.shadow(32,59,26,4)
add(F,'fca',cauldron(),'Molten cauldron',(32,20,170,'warm'))
def ingots():
    s=S(58,40)
    for y,xs in((28,(4,20,36)),(19,(12,28)),(10,(20,))):
        for x in xs:m=s.poly([(x+2,y),(x+14,y),(x+17,y+8),(x-1,y+8)]);under(s,m,GOLD[0]);solid(s,m,GOLD,3.3,x,.3,1.2)
    s.outline();return s.shadow(28,36,26,3)
add(F,'fin',ingots(),'Gold ingots')
def coal():
    s=pileof(H('#050506 #0e0e11 #1a1a1f #2a2a31 #3c3c45 #52525c #70707a'),4,52,38,14,LAV);return s
add(F,'fco',coal(),'Coal heap')
def bellows():
    s=S(98,96);bricks(s,10,30,78,58,FB,3.4,8,11,(14,20),False);solid(s,s.rect(4,24,90,8),FB,4.7,9,.3,1.2);solid(s,s.rect(4,84,90,7),FB,4.2,10,.3,1);ch=s.poly([(32,24),(38,2),(60,2),(66,24)]);solid(s,ch,FB,3.8,3,.4,1.1);a=arch(s,49,40,46,44);Y,X=XY(s);s.put(a,.8+(Y-40)/11.+noise(98,96,2.2,7)*.8,LAV)
    for x in(31,42,54,66):s.put(s.rect(x,40,2,44)&a,1.8,IRON)
    c=anvilcrest();s.blit(c,36,24);s.outline();return s.shadow(49,92,46,3)
add(F,'fal',bellows(),'Great forge',(49,60,220,'warm'))
def golem():
    s=S(74,104);
    for x in(18,40):solid(s,s.rect(x,70,16,26),BAS,3.4,x,.4,1.2)
    solid(s,s.poly([(12,30),(62,30),(58,72),(16,72)]),BAS,3.6,3,.4,1.4)
    for q,x in((-1,2),(1,56)):solid(s,s.poly([(x,32),(x+15,32),(x+14,74),(x+1,74)]),BAS,3.3+(q<0)*.5,x,.4,1.2)
    solid(s,s.poly([(24,10),(50,10),(54,32),(20,32)]),BAS,4,5,.3,1.3);s.put(s.rect(27,19,7,3)|s.rect(40,19,7,3),4.2,LAV);r=s.ell(37,50,8,8);s.put(r,3.2,LAV);s.put(s.ell(37,50,4.5,4.5),5,LAV);l=s.line([(37,58),(33,66),(37,72)],2)|s.line([(29,48),(20,42)],2)|s.line([(45,48),(54,40)],2);s.put(l,3,LAV);solid(s,s.rect(8,95,58,6),FB,4.2,6,.3,1);s.outline();return s.shadow(37,101,32,3)
add(F,'fgo',golem(),'Sleeping golem',(37,50,110,'warm'));add(F,'fgc',archgate(FB,61,LAV,0,anvilcrest()),'Inner gate');add(F,'fgx',archgate(FB,61,LAV,1,anvilcrest()),'Inner gate, open')
# ======================================================= CRYSTAL CAVERN
C='crystal'
for i in range(4):add(C,f'cg{i}',ground(400+i,CAVE,2.3,[0,1,0,1][i],None,([CY,MG,BV,CY][i],[2,0,5,3][i])),['Cave floor','Cracked cave floor','Glitter floor','Glitter floor 2'][i])
add(C,'ctr',ground(410,H('#10131e #1b2130 #2a3346 #3c4760 #51607c #6b7c98 #8c9cb6'),2.8,0),'Cave trail');add(C,'cpt',stones(H('#0c1220 #1a2438 #2c3a56 #42557a #5c74a0 #7e9ac6 #a8c4ea'),3.7,7,.5),'Blue stepping stones');add(C,'cwa',liquid(H('#04121e #082a3e #0e4a64 #1a7490 #3ca8bc #8ae4e8'),8,2,False),'Glowing water')
add(C,'cc1',cluster(92,124,CY,3,8),'Great cyan crystal',(46,60,230,'c'));add(C,'cc2',cluster(80,104,MG,5,7),'Great rose crystal',(40,50,210,'m'));add(C,'cc3',cluster(72,92,BV,9,7),'Great blue crystal',(36,44,190,'b'))
add(C,'ck1',cluster(46,42,CY,12,5),'Cyan shards',(23,24,110,'c'));add(C,'ck2',cluster(44,38,MG,15,5),'Rose shards',(22,22,100,'m'));add(C,'ck3',cluster(40,34,BV,18,5),'Blue shards',(20,20,90,'b'))
add(C,'cs1',spire(74,128,CAVE,5,None,24),'Stalagmite');add(C,'cs2',spire(58,92,CAVE,16,None,16),'Small stalagmite');add(C,'cs3',spire(92,104,CAVE,27,None,28),'Rock tower')
def geode():
    s=S(96,76);rock(s,[(4,70),(8,34),(24,10),(54,4),(80,16),(92,46),(90,70)],CAVE,6,3.7,20);m=s.ell(50,42,31,25);s.flat(s.ell(50,42,33,27),CAVE[0]);s.put(m,1.2,MG);r=random.Random(3)
    for i in range(26):
        a=r.uniform(0,6.28);q=r.uniform(.55,.98);x,y=50+31*q*math.cos(a),42+25*q*math.sin(a);L=r.uniform(8,17);t=s.poly([(x-3*math.sin(a),y+3*math.cos(a)),(x+3*math.sin(a),y-3*math.cos(a)),(x-math.cos(a)*L,y-math.sin(a)*L)])&m;s.put(t,2.4+(i%4)*.7+(-math.cos(a)-math.sin(a))*.3,MG)
    s.put(s.ell(50,42,7,5),4.6,MG);s.outline();return s.shadow(48,71,44,4)
add(C,'cge',geode(),'Giant geode',(50,42,190,'m'))
def shroom(seed,n=5):
    s=S(62,54);r=random.Random(seed);L=sorted([(r.randint(30,47),r.randint(10,50),r.randint(6,12)) for _ in range(n)]+[(46,30,14)])
    for y,x,q in L:
        h=q*2.1;s.put(s.rect(x-2,int(y-h),4,int(h)),4,CLOTH);s.put(s.rect(x+1,int(y-h),1,int(h)),2.6,CLOTH);m=s.ell(x,y-h,q,q*.72)&s.rect(0,0,62,int(y-h+2));under(s,m,CY[0]);Y,X=XY(s);s.put(m,3.7-(X-x)*.09-(Y-(y-h))*-.02+bevel(m,.6),CY)
        for d in(-.5,.1,.55):s.put(s.ell(x+q*d,y-h-q*.3,1.3,1.1)&m,5,CY)
    s.outline();return s.shadow(31,48,26,4)
add(C,'csh',shroom(4),'Glowing mushrooms',(31,28,130,'c'))
def cart():
    s=S(64,58);
    for a in(-14,-4,6,16):shard(s,32+a,24,22-abs(a)*.6,9,a*.03,[CY,MG,CY,BV][(a+14)//10])
    m=s.poly([(6,20),(57,20),(51,44),(12,44)]);solid(s,m,WOOD,3.1,4,.5,1)
    for y in(28,36):s.dark(s.rect(6,y,52,1)&m,.45)
    for x in(6,52):s.put(s.poly([(x,20),(x+5,20),(x+(5 if x<20 else 0),44),(x+(9 if x<20 else -4),44)]),3.4,IRON)
    s.put(s.rect(5,18,53,4),3.8,IRON)
    for x in(19,45):w=s.ell(x,48,7,7);s.put(w,2.8+bevel(w,1),IRON);s.put(s.ell(x,48,2.5,2.5),4.4,IRON)
    s.outline();return s.shadow(32,54,27,3)
add(C,'cca',cart(),'Crystal cart',(32,14,120,'c'))
def frame():
    s=S(100,112)
    for x in(8,80):m=s.rect(x,16,12,90);solid(s,m,WOOD,3.1,x,.6,1.1)
    m=s.poly([(2,8),(98,5),(98,18),(2,21)]);solid(s,m,WOOD,3.5,3,.6,1.2)
    for p in([(20,40),(36,20)],[(80,40),(64,20)]):s.put(s.line(p,5),2.8,WOOD)
    for x in(12,85):s.put(s.rect(x-4,22,12,3),3.6,IRON)
    s.outline();return s.shadow(50,107,46,3)
add(C,'cfr',frame(),'Mine frame')
def trapped():
    s=S(68,92);k=S(68,92);k.blit(bigskull(),27,26)
    k.put(k.line([(34,42),(34,62)],3),4,BONE)
    for i in range(4):k.put(k.line([(26,46+i*4),(34,44+i*4),(42,46+i*4)]),4,BONE)
    bone(k,30,64,27,80,.6);bone(k,38,64,41,80,.6);shard(s,34,86,80,44,.04,BV);m=(k.a[...,3]>0);c=k.a[m][:,:3]*.62+np.array(BV[3])*.34;s.a[m,:3]=c.clip(0,255).astype(np.uint8);s.put(s.line([(19,70),(22,28),(30,14)],2),4.6,BV);shard(s,12,88,26,11,-.35,CY);shard(s,56,88,30,12,.35,BV);s.outline();return s.shadow(34,87,30,4)
add(C,'ctd',trapped(),'Miner in crystal',(34,46,150,'b'))
def clamp():
    s=S(34,70);s.a=lamp().a[12:82].copy();return s
add(C,'clm',lamp(),'Miner lantern',(24,25,120,'warm'));add(C,'cfa',cliff(CAVE,33,archgate(FB,61,LAV,1,anvilcrest())),'Forge back door')
def bigskC():
    return cluster(30,24,CY,3,5)
add(C,'cgc',archgate(CAVE,71,CY,0,bigskC(),BV),'Crystal gate');add(C,'cgx',archgate(CAVE,71,MG,1,bigskC()),'Crystal gate, open')
# ======================================================= ABYSS
B='abyss'
def rune(s,cx,cy,q,seed,ramp=GLO,v=3.4):
    r=random.Random(seed);P=[(0,-1),(0,1),(-.6,-.5),(.6,-.5),(-.6,.5),(.6,.5),(0,0)];L=[]
    for _ in range(4):a,b=r.sample(P,2);L.append((a,b))
    L.append(((0,-1),(0,1)));m=np.zeros((s.h,s.w),bool)
    for a,b in L:m|=s.line([(cx+a[0]*q,cy+a[1]*q),(cx+b[0]*q,cy+b[1]*q)])
    s.put(shift(m,1,0)|shift(m,0,1),1.2,ramp);s.put(m,v,ramp)
def eye(s,cx,cy,rx,ry,ramp=GLO,look=0):
    s.flat(s.ell(cx,cy,rx+2,ry+2),VOID[0]);m=s.poly([(cx-rx,cy),(cx-rx*.45,cy-ry),(cx+rx*.45,cy-ry),(cx+rx,cy),(cx+rx*.45,cy+ry),(cx-rx*.45,cy+ry)]);Y,X=XY(s);s.put(m,4.4-np.hypot((X-cx)/rx,(Y-cy)/ry)*1.3,BONE);i=s.ell(cx+look,cy,ry*.8,ry*.9)&m;s.put(i,3.6-np.hypot(X-cx-look,Y-cy)/ry*2+bevel(i,.5),ramp);s.flat(s.ell(cx+look,cy,ry*.22,ry*.72)&m,(6,2,10));s.flat(s.ell(cx+look-ry*.3,cy-ry*.35,1.2,1.2)&m,(255,250,255))
def vfloor(seed,kind=0):
    s=flags(T,T,9 if kind!=1 else 4,VOID,3.0,seed,1.4)
    if kind==2:rune(s,24,24,13,seed)
    if kind==3:eye(s,24,24,15,9)
    if kind==4:
        m=s.ell(24,24,20,20)&~s.ell(24,24,17,17);s.put(m,2.8,GLO);m=s.ell(24,24,12,12)&~s.ell(24,24,10.6,10.6);s.put(m,2.2,GLO)
        for i in range(6):a=i*1.047;rune(s,24+14.5*math.cos(a),24+14.5*math.sin(a),2.6,seed+i,GLO,3.6)
    return s
for i,n in enumerate(['Void stone','Void slabs','Rune stone','Watching stone','Summoning ring']):add(B,f'bf{i}',vfloor(500+i,i),n)
add(B,'bw0',wall(VOID,81),'Abyss wall');add(B,'bw1',wall(VOID,82),'Abyss wall 2')
def tent(s,x,y,L,w,seed,bend=1,up=True,ramp=None):
    ramp=ramp or H('#0c0614 #22102e #3e1c4c #60306e #8a4e94 #b67cb8');r=random.Random(seed);a=-1.57 if up else 1.57;P=[];n=int(L/2);c=r.choice([-1,1])*bend
    for i in range(n):
        u=i/n;P.append((x,y,w*(1-u)**.8/2+.8));a+=c*(.02+.11*u*u*2)+math.sin(i*.25+seed)*.045;x+=math.cos(a)*2;y+=math.sin(a)*2
    m=np.zeros((s.h,s.w),bool)
    for X,Y,q in P:m|=s.ell(X,Y,q+1,q+1)
    s.flat(m,ramp[0])
    for X,Y,q in P:s.put(s.ell(X,Y,q,q),1.9,ramp)
    for X,Y,q in P:s.put(s.ell(X-q*.25,Y-q*.1,q*.62,q*.62),3,ramp)
    for X,Y,q in P:s.put(s.ell(X-q*.45,Y-q*.15,max(.6,q*.22),max(.6,q*.22)),4,ramp)
    for i,(X,Y,q) in enumerate(P):
        if i%4==2 and q>1.8:s.put(s.ell(X+q*.45,Y,q*.3,q*.26),4.8,ramp);s.put(s.ell(X+q*.45,Y,q*.12,q*.12),1,ramp)
def eyewall():
    s=wall(VOID,83);solid(s,s.ell(24,50,22,17),VOID,4.6,2,.4,1.2);eye(s,24,50,17,11);
    for a in range(0,360,40):t=math.radians(a);s.put(s.line([(24+19*math.cos(t),50+14*math.sin(t)),(24+25*math.cos(t),50+20*math.sin(t))]),2.6,GLO)
    return s
def tentwall():
    s=wall(VOID,84);h=s.ell(24,46,14,22);s.flat(h,VOID[0]);solid(s,s.ell(24,46,17,25)&~s.ell(24,46,14,22),VOID,4.4,3,.4,1);tent(s,18,52,46,8,3,1,False);tent(s,30,50,40,7,8,1,False);tent(s,24,56,34,6,5,.6,True);return s
def starwall():
    s=wall(VOID,85);solid(s,arch(s,24,16,38,72),VOID,4.8,3,.3,1);a=arch(s,24,21,30,67);Y,X=XY(s);s.put(a,1+noise(T,WH,5,3)*.8+(Y-20)/60.,GLO);r=random.Random(4)
    for _ in range(24):
        x,y=r.randint(10,37),r.randint(24,86)
        if a[y,x]:s.a[y,x,:3]=GLO[r.choice([3,4,5])]
    s.put(s.ell(26,46,6,6)&a,4.2,GLO);s.put(s.ell(29,44,5.4,5.4)&a,1.4,GLO);s.put(s.rect(23,20,2,70)&a,3.4,VOID);s.put(s.rect(8,58,32,2)&a,3.4,VOID);return s
def runewall():
    s=wall(VOID,86);solid(s,s.rect(8,18,32,68),VOID,4.3,4,.35,1.2)
    for j in range(3):
        for i in range(2):rune(s,16+i*15,29+j*21,7,j*2+i)
    return s
for k,f,n in(('bw2',eyewall,'Watching wall'),('bw3',tentwall,'Broken through'),('bw4',starwall,'Window on the void'),('bw5',runewall,'Rune tablet'),('bw6',lambda:chains(VOID,87),'Abyss chains')):add(B,k,f(),n)
def runecol():
    s=column(VOID,14,126);
    for j in range(3):rune(s,21,34+j*26,8,j+20)
    return s
add(B,'bcl',runecol(),'Rune pillar',(22,60,100,'v'))
def orbaltar():
    s=S(98,110);bricks(s,14,68,68,34,VOID,3.2,8,11,(14,20),False);solid(s,s.rect(6,60,84,9),VOID,4.7,9,.3,1.2);solid(s,s.rect(8,100,80,6),VOID,4,10,.3,1);tent(s,22,62,52,9,2,1);tent(s,74,62,54,9,7,-1);o=s.ell(48,30,18,18);Y,X=XY(s);s.flat(s.ell(48,30,20,20),GLO[0]);s.put(o,4.6-np.hypot(X-42,Y-23)*.16+noise(98,110,3,3)*.5,GLO);
    for i in range(4):rune(s,24+i*16,84,6,40+i)
    s.outline();return s.shadow(49,105,45,4)
add(B,'bal',orbaltar(),'Altar of the void',(48,30,240,'v'))
def tents():
    s=S(80,104);tent(s,24,96,84,13,3,.7);tent(s,54,98,96,15,11,-.7);tent(s,40,100,58,10,6,.5);base_rock(s,VOID,3,40,97,34,6);s.outline();return s.shadow(40,99,36,4)
add(B,'btn',tents(),'Tentacles')
def pod():
    s=S(52,66);Y,X=XY(s);m=s.ell(26,34,18,25);s.put(m,3.3-np.hypot((X-20)/18,(Y-26)/25)*1.9+noise(52,66,1.2,3)*.4,FLESH)
    g=s.ell(27,38,10,15);s.put(g,4-np.hypot((X-27)/10,(Y-38)/15)*1.8,GLO)
    for p in([(12,18),(20,34),(14,52)],[(38,14),(34,30),(40,50)]):s.put(s.line(p,2),4.2,FLESH)
    for x,q in((10,-6),(24,2),(40,7)):s.put(s.line([(x+2,54),(x+q*.6,62)],4),2.4,FLESH)
    s.outline();return s.shadow(26,61,20,4)
add(B,'bpd',pod(),'Living cocoon',(27,38,120,'v'))
def stalk():
    s=S(54,92);tent(s,26,86,62,12,2,.28);x,y=27,22
    s.flat(s.ell(x,y,17,16),VOID[0]);s.put(s.ell(x,y,16,15),3-(XY(s)[1]-x)*.05+bevel(s.ell(x,y,16,15),.8),FLESH);eye(s,x,y,12,9);s.outline();return s.shadow(27,87,16,4)
add(B,'bey',stalk(),'Eye stalk')
def monolith():
    s=stonebody(56,112,lambda s:s.poly([(8,104),(10,14),(20,6),(38,8),(44,18),(46,104)]),91,VOID,3.6,(5,-2))
    for j in range(4):rune(s,27,26+j*20,8,60+j)
    for y in(40,82):
        for i in range(8):m=s.ell(8+i*6,y+math.sin(i*.8)*3,3.4,2.4)&~s.ell(8+i*6,y+math.sin(i*.8)*3,1.7,1);s.put(m,3.6,IRON)
    s.outline();return s.shadow(28,105,24,4)
add(B,'bmo',monolith(),'Chained monolith',(27,60,120,'v'));add(B,'bcr',cluster(48,46,GLO,4,5),'Void shards',(24,26,110,'v'))
def lect():
    s=S(44,60);solid(s,s.rect(18,28,8,24),VOID,3.6,1,.3,1);solid(s,s.rect(10,50,24,6),VOID,4,2,.3,1);m=s.poly([(4,16),(40,16),(36,28),(8,28)]);solid(s,m,VOID,4,3,.3,1)
    for q in(-1,1):p=s.poly([(22,12),(22+q*16,9),(22+q*15,22),(22,25)]);s.put(p,4.6-(q>0)*.5,PAP)
    for y in(14,17,20):s.put(s.line([(10,y-1),(19,y+1)])|s.line([(25,y+1),(34,y-1)]),2.6,GLO)
    s.outline();return s.shadow(22,55,15,3)
add(B,'blc',lect(),'Forbidden book',(22,16,100,'v'))
add(B,'bbr',brazier(IRON,H('#2a0a5a #6a22c0 #a85cff #dcb4ff #ffffff')),'Void brazier',(19,24,150,'v'))
def bones2():
    s=S(74,50);s.a=A['pl0']['s'].a.copy();m=s.a[...,3]==255;s.a[m,:3]=(s.a[m,:3]*np.array([.78,.68,.95])).astype(np.uint8);return s
add(B,'bbo',bones2(),'Pale bone heap')
def eyecrest():
    s=S(30,18);eye(s,15,9,12,7);return s
add(B,'bgc',archgate(VOID,91,GLO,0,eyecrest()),'Abyss gate');add(B,'bgx',archgate(VOID,91,GLO,1,eyecrest()),'Abyss gate, open')
# ======================================================= HELL (adds to the hell sheet the game already has)
E_='hell'
for i in range(3):add(E_,f'eg{i}',ground(600+i,HEL,2.4,[1,0,2][i],LAV if i==2 else None),['Scorched earth','Red earth','Burning cracks'][i])
add(E_,'etr',ground(610,H('#180b09 #2a1512 #40221c #583229 #704438 #8a5a4a #a87664'),2.8,1),'Blood road');add(E_,'ept',stones(HEL,4.2,611,.66),'Hell paving');add(E_,'elv',liquid(H('#3a0604 #8a1406 #d83a08 #ff7a14 #ffbe3c #fff4b0'),15,3.4),'Lake of fire')
add(E_,'ebr',brazier(IRON),'Hell brazier',(19,24,160,'warm'));add(E_,'et1',burnt(9),'Burning tree');add(E_,'es1',spire(80,126,HEL,8,LAV),'Hell spire');add(E_,'es2',spire(60,92,HEL,18),'Red spire');add(E_,'erb',pileof(HEL,7,58,38,11,LAV),'Red rubble')
def demon():
    s=S(98,118);m=s.poly([(30,48),(68,48),(74,92),(24,92)]);solid(s,m,HEL,3.7,1,.4,1.3)
    for q in(-1,1):
        X=lambda x:49+q*x
        w=s.poly([(X(14),50),(X(30),18),(X(46),26),(X(44),50),(X(38),44),(X(34),62),(X(27),54),(X(20),72)]);solid(s,w,HEL,3.3 if q<0 else 2.6,5+q,.35,1);engr(s,s.line([(X(15),50),(X(31),21)])|s.line([(X(17),54),(X(43),30)]))
        solid(s,s.poly([(X(14),52),(X(22),56),(X(18),78),(X(8),74)]),HEL,3.8,7+q,.3,1);h=s.poly([(X(7),22),(X(18),10),(X(17),1),(X(24),12),(X(13),29)]);solid(s,h,BONE,3.2,3,.3,1)
    h=s.poly([(37,20),(61,20),(63,36),(55,48),(43,48),(35,36)]);solid(s,h,HEL,4.3,9,.3,1.2);s.put(s.poly([(39,30),(47,33),(46,36),(40,34)])|s.poly([(59,30),(51,33),(52,36),(58,34)]),4.6,LAV);s.flat(s.rect(43,41,12,4),HEL[0])
    for x in(44,48,52):s.put(s.rect(x,41,2,3),5,BONE)
    for y,w,hh in((90,56,6),(96,66,10),(106,76,7)):solid(s,s.rect(49-w//2,y,w,hh),HEL,4.2,y,.35,1)
    c=s.ell(49,64,6,7);s.put(c,3.8,LAV);s.outline();return s.shadow(49,113,42,4)
add(E_,'edm',demon(),'Demon idol',(49,40,150,'warm'))
def spikes():
    s=S(66,96)
    for x,h in((14,70),(33,86),(52,64)):
        s.put(s.rect(x-1,92-h,3,h),2.8,IRON);s.put(s.rect(x-1,92-h,1,h),4.2,IRON);t=s.poly([(x-3,94-h),(x+.5,84-h),(x+4,94-h)]);s.put(t,3.8,IRON);s.blit(bigskull(1),x-6,98-h+(h%7))
    base_rock(s,HEL,3,33,90,28,5);s.outline();return s.shadow(33,91,30,4)
add(E_,'esp',spikes(),'Warning spikes')
def banner():
    s=S(44,104);s.put(s.rect(20,4,4,94),2.8,IRON);s.put(s.rect(20,4,1,94),4.2,IRON);s.put(s.rect(4,10,36,3),3.4,IRON);m=s.poly([(6,13),(38,13),(38,62),(31,56),(27,68),(21,58),(15,70),(12,57),(6,63)]);Y,X=XY(s);s.put(m,2+np.sin(X*.5)*.6+noise(44,104,1,2)*.3+bevel(m,.6),RED);b=bigskull();s.blit(b,15,24);t=s.poly([(22,1),(26,8),(22,12),(18,8)]);s.put(t,4,IRON);s.outline();return s.shadow(22,99,12,3)
add(E_,'eba',banner(),'War banner')
def bonearch():
    s=S(56,120);r=random.Random(2)
    s.put(s.rect(26,8,4,100),2.6,IRON)
    for i in range(8):s.blit(bigskull(i%2),21+(i%2)*2-1,96-i*12,1-.04*i,i%2>0)
    t=s.poly([(24,12),(28,0),(33,12)]);s.put(t,4,IRON);
    for q in(-1,1):h=s.poly([(28+q*6,60),(28+q*20,48),(28+q*24,34),(28+q*25,52),(28+q*8,68)]);solid(s,h,BONE,3.5,3,.3,1)
    base_rock(s,HEL,4,28,113,22,5);s.outline();return s.shadow(28,114,24,4)
add(E_,'ebn',bonearch(),'Skull totem')
def hcage():
    s=S(60,110);s.put(s.rect(10,8,5,96),3,WOOD);s.put(s.rect(10,8,40,5),3.4,WOOD);s.put(s.line([(14,30),(28,12)],4),2.8,WOOD);c=A['cag']['s'];q=S(38,66);q.a=c.a[28:94].copy();s.blit(q,24,20);s.outline();return s.shadow(16,105,14,3)
add(E_,'ecg',hcage(),'Hanging cage')
def hgate(open_):
    s=S(200,196);rock(s,[(2,190),(6,90),(24,40),(60,16),(140,16),(176,40),(194,90),(198,190)],HEL,5,3.5,50);solid(s,arch(s,100,54,104,138),HEL,4.8,3,.4,1.3);a=arch(s,100,66,80,126);Y,X=XY(s)
    if open_:s.put(a,.6+(Y-66)/30.+noise(200,196,5,3)*.9,LAV);s.dark(a&(Y<100),.75)
    else:
        s.flat(a,(8,3,3))
        for x in range(64,140,11):s.put(s.rect(x,60,5,134)&a,2.6,IRON);s.put(s.rect(x,60,1,134)&a,4.2,IRON)
        for y in(100,140,176):s.put(s.rect(58,y,84,4)&a,3,IRON)
    for q in(-1,1):
        X2=lambda x:100+q*x;h=s.poly([(X2(30),42),(X2(62),34),(X2(80),4),(X2(86),30),(X2(70),58),(X2(34),62)]);solid(s,h,BONE,3.6 if q<0 else 2.9,6+q,.3,1.2)
    f=s.poly([(70,30),(130,30),(134,52),(116,70),(84,70),(66,52)]);solid(s,f,HEL,4.6,8,.35,1.4);s.put(s.poly([(76,42),(95,48),(92,55),(78,51)])|s.poly([(124,42),(105,48),(108,55),(122,51)]),4.6,LAV)
    for x in range(86,116,6):t=s.poly([(x,64),(x+5,64),(x+2.5,76)]);s.put(t,5,BONE)
    s.outline();return s.shadow(100,191,96,4)
add(E_,'egc',hgate(0),'Gate of Hell, shut');add(E_,'ego',hgate(1),'Gate of Hell, open')
add(E_,'efr',cliff(HEL,44,archgate(VOID,91,GLO,1,eyecrest())),'Way out of the abyss')
if __name__=='__main__':
    from pack import pack
    import os
    for t,I in W.items():
        pack(I,list(I),'sheet_'+t);c=Image.new('RGB',(1500,900),(58,60,70));d=ImageDraw.Draw(c);x=y=6;rh=0
        for k,a in I.items():
            i=a['s'].img()
            if x+i.width>1494:x=6;y+=rh+18;rh=0
            c.paste(i,(x,y+11),i);d.text((x,y),k);x+=i.width+9;rh=max(rh,i.height)
        c.crop((0,0,1500,y+rh+20)).save(f'all_{t}.png');print(t,len(I),os.path.getsize(f'sheet_{t}.webp'))
