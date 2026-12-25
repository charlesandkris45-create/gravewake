# who they are. Facing +y, up is z. f: 0-3 idle, 4-9 walk, 10-12 attack (draw back, strike, recover), 13-14 fallen
FR=((1,.86,.72),4.6);LIGHT={}
MAKE={}
def pick(f,idle,walk,atk,die):return idle(f) if f<4 else walk(f-4) if f<10 else atk[f-10] if f<13 else die[f-13]
# ================= the lava golem: slabs of cooled rock riding on what is still molten
if WHO=='golem':
    RK=mat('_rk',((.040,.034,.032),(.185,.145,.125)),rough=.85,crack=(1,.20,.015,4.6,3.2,.045),scale=6,bump=1.);RD=mat('_rd',((.030,.026,.026),(.12,.095,.085)),rough=.7,scale=7,bump=1.);LV=molten('lv',1.05,7);EY=mat('ey',((1,.7,.2),(1,.8,.3)),emit=(1,.62,.12,8),bump=0)
LIGHT['golem']=(FR,((1,.36,.12),2.4),((1,.30,.05),30,(0,.7,.5)),84,264,264,.24)
def golem(f):
    D=dict(neck=.60,ny=.24,shw=.52,shz=.46,ua=.40,fa=.42,abd=22,elb=26,hw=.22,th=.26,sh=.28,spr=9,hf=10,kn=18,lean=16,ank=.09)
    q=pick(f,IDLE,lambda i:gait(i,st=24,arm=16,kn=30,bob=.03,tw=11,sway=7),[dict(arr=150,arl=150,elr=30,ell=30,lean=-20,abr=-8,abl=-8,nod=-16),dict(arr=62,arl=62,elr=-16,ell=-16,lean=34,abr=-14,abl=-14,bob=-.12,hlr=12,hll=12,knr=20,knl=20),dict(arr=48,arl=48,elr=-6,ell=-6,lean=26,abr=-10,abl=-10,bob=-.08,hlr=8,hll=8,knr=14,knl=14)],[dict(root=34,lean=26,arr=40,arl=30,hipz=.42,hlr=50,hll=40,knr=80,knl=70),dict(root=70,lean=20,hipz=.16,arr=80,arl=70,elr=-20,ell=-20,hlr=10,hll=0,knr=0,knl=10,abr=30,abl=24)])
    B=rig(q,D);S=B['tor']
    blob(S,LV,(0,.02,.30),(.34,.27,.36),1);blob(B['hip'],LV,(0,0,.02),(.26,.20,.18),2)
    rock(S,RK,(0,.13,.44),(.72,.42,.50),1);rock(S,RK,(-.26,-.06,.52),(.52,.52,.46),2);rock(S,RK,(.27,-.08,.50),(.50,.54,.50),3);rock(S,RK,(0,.12,.12),(.46,.38,.30),4);rock(S,RD,(0,-.22,.34),(.62,.30,.56),5);rock(B['hip'],RK,(0,.02,-.04),(.50,.40,.28),6)
    for k,(x,z,l,a) in enumerate(((-.25,.62,.30,-30),(.06,.70,.36,6),(.28,.62,.26,34),(-.10,.46,.26,-14))):horn(S,RD,(x,-.18,z-.08),(x+l*math.sin(math.radians(a)),-.40-l*.35,z+l*.72),.150,k,s=5,n=4)
    M=B['head'];rock(M,RK,(0,.02,.07),(.34,.34,.32),7);rock(M,RD,(0,.10,.17),(.36,.22,.12),8);rock(M,RD,(0,.14,-.07),(.28,.20,.12),9)
    for s_ in(-1,1):blob(M,EY,(s_*.085,.175,.085),(.042,.030,.026),3)
    blob(M,LV,(0,.165,-.005),(.095,.035,.022),4)
    for s_,k in((1,'r'),(-1,'l')):
        a,b,h=B['ua'+k],B['fa'+k],B['ha'+k];blob(a,LV,(0,0,-.05),(.15,.15,.15),5);limb(a,LV,[(0,0,0),(0,0,-.40)],[.12,.11],6);blob(b,LV,(0,0,0),(.125,.125,.125),7);limb(b,LV,[(0,0,0),(0,0,-.36)],[.11,.13],8)
        rock(a,RK,(s_*.06,0,.02),(.48,.46,.42),10+(s_>0));rock(a,RK,(s_*.02,0,-.24),(.30,.30,.28),12+(s_>0));horn(a,RD,(s_*.12,-.02,.14),(s_*.27,-.10,.34),.11,9,s=5,n=4)
        rock(b,RK,(0,.02,-.22),(.40,.42,.42),14+(s_>0));rock(h,RK,(0,.05,-.07),(.46,.46,.38),16+(s_>0))
        for j in range(3):rock(h,RD,((j-1)*.14,.18,-.15),(.15,.18,.18),18+j)
        t,n,ft=B['th'+k],B['sh'+k],B['ft'+k];limb(t,LV,[(0,0,0),(0,0,-.26)],[.13,.12],10);limb(n,LV,[(0,0,0),(0,0,-.24)],[.12,.12],11);rock(t,RK,(0,.02,-.12),(.32,.32,.28),21+(s_>0));rock(n,RK,(0,.02,-.16),(.34,.34,.30),23+(s_>0));rock(ft,RK,(0,.06,-.02),(.36,.44,.18),25+(s_>0))
MAKE['golem']=golem
# ================= the cinder imp: small, all arms and teeth, with a coal of a belly and fire held in its hand
if WHO=='imp':
    SK=mat('sk',((.050,.016,.013),(.33,.090,.050)),rough=.50,scale=13,bump=1.1,sss=.05,coat=.15,crack=(1,.20,.015,4.5,1.3,.035));BL=molten('bl',.75,14);HN=mat('hn',((.025,.02,.02),(.13,.10,.085)),rough=.35,coat=.4);TT=mat('tt',((.45,.36,.25),(.75,.65,.48)),rough=.35,bump=.2);EY=mat('ey',((1,.7,.2),(1,.8,.3)),emit=(1,.68,.12,8),bump=0);FI=molten('fi',1.15,16,((.45,.03,.002),(1,.14,.008),(1,.36,.04),(1,.75,.30)));DK=mat('dk',((.01,.005,.004),(.03,.01,.008)))
LIGHT['imp']=(FR,((1,.40,.16),2.6),((1,.32,.06),12,(0,.6,.5)),118,232,216,.24)
def imp(f):
    D=dict(neck=.46,ny=.13,shw=.21,shz=.36,ua=.27,fa=.29,abd=26,elb=40,hw=.12,th=.24,sh=.25,spr=14,hf=38,kn=66,lean=30,ank=.03)
    q=pick(f,lambda i:{**IDLE(i,1.8),'twist':6*math.sin(i*pi/2),'look':14*math.sin(i*pi/2+.5)},lambda i:{**gait(i,st=40,arm=34,kn=30,bob=.10,tw=14,sway=6),'lean':12},[dict(arr=165,elr=10,abr=10,arl=20,lean=-26,twist=-26,nod=-10,hlr=-14,hll=16),dict(arr=60,elr=-34,arl=-30,lean=24,twist=30,hlr=20,hll=-26,bob=-.03),dict(arr=20,elr=-10,arl=-10,lean=14,twist=14,hlr=10,hll=-12)],[dict(root=-46,lean=-10,hipz=.26,arr=120,arl=100,abr=30,abl=40,hlr=60,hll=30),dict(root=-84,lean=-28,hipz=.10,arr=110,arl=70,abr=60,abl=60,elr=-20,ell=-10,hlr=30,hll=-20,knr=-30,knl=-40)])
    B=rig(q,D);S=B['tor'];blob(B['hip'],SK,(0,0,.02),(.145,.12,.11),1);limb(S,SK,[(0,0,0),(0,.03,.17),(0,.01,.34),(0,.05,.45)],[.125,.155,.165,.075],2,flat=.86);blob(S,BL,(0,.085,.13),(.115,.10,.135),3)
    for i in range(5):horn(S,HN,(0,-.12+.012*i,.07+.085*i),(0,-.25,.12+.10*i),.030,i,s=5,n=4)
    M=B['head'];blob(M,SK,(0,.02,.09),(.150,.165,.145),4,lump=.10);blob(M,SK,(0,.13,.045),(.125,.095,.075),5);blob(M,DK,(0,.165,.015),(.100,.070,.040),5);limb(M,SK,[(-.115,.05,.0),(-.075,.165,-.045),(0,.205,-.055),(.075,.165,-.045),(.115,.05,.0)],[.034,.036,.038,.036,.034],6,s=8)
    for i in range(7):x=(i-3)*.028;horn(M,TT,(x,.215-abs(x)*.5,.045),(x*1.05,.225-abs(x)*.5,-.005-.012*(i%2)),.013,i,s=4,n=3);horn(M,TT,(x+.012,.205-abs(x)*.5,-.035),(x+.012,.215-abs(x)*.5,.015),.011,i,s=4,n=3)
    for s_ in(-1,1):
        blob(M,EY,(s_*.068,.150,.115),(.036,.024,.024),7);limb(M,SK,[(s_*.02,.17,.135),(s_*.07,.168,.150),(s_*.125,.125,.170)],[.020,.026,.018],8,s=7);horn(M,HN,(s_*.085,.0,.20),(s_*.20,-.10,.42),.045,9,bend=.25*s_,s=8,n=9,rings=.10);horn(M,SK,(s_*.13,.0,.09),(s_*.40,-.10,.20),.055,10,bend=-.1,s=6,n=6)
    P=[(0,-.08,.0),(0,-.26,-.06),(.04*math.sin(f*1.5),-.44,.02),(.10*math.sin(f*1.5+1),-.56,.17),(.12*math.sin(f*1.5+2),-.52,.33)];limb(B['hip'],SK,P,[.055,.042,.030,.022,.018],11,s=8);blob(B['hip'],FI,P[-1],(.05,.05,.065),12);horn(B['hip'],FI,P[-1],(P[-1][0],P[-1][1]-.02,P[-1][2]+.17),.045,13,s=6)
    for s_,k in((1,'r'),(-1,'l')):
        a,b,h=B['ua'+k],B['fa'+k],B['ha'+k];blob(a,SK,(0,0,-.01),(.075,.075,.075),14);limb(a,SK,[(0,0,0),(0,.01,-.12),(0,0,-.27)],[.058,.058,.040],15,s=10);limb(b,SK,[(0,0,0),(0,0,-.10),(0,0,-.29)],[.042,.054,.032],16,s=10);horn(b,HN,(0,-.03,.0),(0,-.15,.05),.028,17,s=5,n=4);claws(h,SK,HN,s_,4,.105,.020,.055,18)
        if k=='r' and f in(0,1,2,3,10,11):
            blob(h,FI,(0,.08,-.13),(.085,.085,.085),19)
            for j in range(6):g=j*pi/3+f;horn(h,FI,(.05*math.cos(g),.08+.05*math.sin(g),-.13),(.10*math.cos(g+.5),.08+.10*math.sin(g+.5),.04+.03*(j%2)),.040,j,s=5,n=5)
        t,n,ft=B['th'+k],B['sh'+k],B['ft'+k];limb(t,SK,[(0,0,0),(0,.02,-.11),(0,0,-.24)],[.085,.080,.046],20,s=10);limb(n,SK,[(0,0,0),(0,-.015,-.09),(0,0,-.25)],[.048,.052,.028],21,s=10);limb(ft,SK,[(0,-.04,0),(0,.05,-.01),(0,.11,-.02)],[.034,.040,.028],22,s=8)
        for j in range(3):horn(ft,HN,((j-1)*.035,.11,-.01),((j-1)*.055,.19,-.025),.017,j,s=5,n=4)
MAKE['imp']=imp
# ================= the shardback: a scorpion that grew up inside a geode
if WHO=='scorp':
    SK=mat('sk',((.035,.055,.075),(.16,.24,.30)),rough=.35,coat=.6,scale=8,cell=7,bump=.9);CR=mat('_cr',((.10,.42,.62),(.55,.88,1.)),rough=.05,coat=1,bump=.25,emit=(.15,.65,1,.22));CV=mat('_cv',((.30,.10,.52),(.78,.45,1.)),rough=.05,coat=1,bump=.25,emit=(.62,.20,1,.25));BL=mat('bl',((.10,.15,.19),(.30,.40,.45)),rough=.5);EY=mat('ey',((1,1,1),(1,1,1)),emit=(.45,.95,1,8),bump=0);DK=mat('dk',((.02,.03,.045),(.08,.11,.15)),rough=.3,coat=.5)
LIGHT['scorp']=(((.92,.96,1),4.8),((.40,.45,1),2.4),((.3,.75,1),14,(0,-.2,1.2)),88,272,250,.26)
def scorp(f):
    st=0 if f<10 else(-1 if f==10 else 1 if f==11 else .45 if f==12 else 0);w=f-4 if 4<=f<10 else None;dead=f>=13;z0=.30-(.02*math.sin(f*pi/2) if f<4 else 0)-(.06 if st else 0);M=T(0,.10*st,z0)@RX(-4*st)
    if dead:M=T(0,0,.16 if f==13 else .24)@RY(40 if f==13 else 168)
    # shell plates, front to back
    for i,(y,wx,h) in enumerate(((.30,.25,.155),(.13,.31,.19),(-.05,.32,.20),(-.22,.28,.18),(-.37,.21,.145))):blob(M,SK,(0,y,.02),(wx,.145,h),i,s=20);blob(M,BL,(0,y,-.05),(wx*.85,.12,h*.7),i+5)
    for s_ in(-1,1):
        blob(M,EY,(s_*.075,.42,.075),(.032,.022,.026),1);blob(M,EY,(s_*.135,.39,.055),(.020,.016,.016),1);horn(M,DK,(s_*.05,.42,-.04),(s_*.02,.53,-.09),.035,2,bend=.2*s_,s=6,n=5)
        # claws
        op=(.35+.10*math.sin(f*1.57+s_)) if st<=0 else .12;c=M@T(s_*.24,.30,.0)@RZ(-s_*(38-34*st*(st>0)+10*(st<0)))@RX(14+16*st);limb(c,SK,[(0,0,0),(s_*.05,.16,.05),(0,.33,.02)],[.065,.060,.075],3,s=10);p=c@T(0,.36,.02)@RZ(s_*30);blob(p,SK,(0,.09,0),(.115,.155,.095),4);horn(p,DK,(-s_*.045,.16,.0),(-s_*.05,.47,.0),.065,5,bend=.22,side=(0,0,-s_),s=8,n=8);horn(p@RZ(-s_*math.degrees(op)*.8),DK,(s_*.060,.15,.0),(s_*.045,.42,.0),.050,6,bend=.22,side=(0,0,s_),s=8,n=8)
        for j,(x,y,L) in enumerate(((-.05,.05,.24),(.03,.08,.17))):horn(p,CR if j else CV,(x,y,.06),(x+s_*.05,y-.06,.06+L),.040,j,s=6,n=4)
        # legs
        for j in range(4):
            y=.20-.17*j;a=(28-22*j);ph=0 if w is None else math.sin(2*pi*w/6+(j%2)*pi+(s_>0)*pi);li=0 if w is None else max(0,math.cos(2*pi*w/6+(j%2)*pi+(s_>0)*pi))*.09
            k=M@T(s_*.24,y,-.02)@RZ(s_*(a+16*ph));lz=-(z0) if not dead else .10;cu=1 if not dead else .45;limb(k,SK,[(0,0,0),(s_*.22*cu,0,.17+li),(s_*.42*cu,0,.02+li),(s_*.56*cu,0,lz+.02+li)],[.050,.042,.034,.018],7+j,s=8);horn(k,DK,(s_*.54*cu,0,lz+.05+li),(s_*.60*cu,0,lz-.0+li),.020,j,s=5,n=3);horn(k,CR,(s_*.22*cu,0,.18+li),(s_*.25*cu,0,.33+li),.028,j,s=5,n=3)
    # tail: over the back, and down when it strikes
    sw=.05*math.sin(f*1.57) if f<10 else 0
    A=[(0,-.44,.05),(sw,-.66,.20),(sw*1.6,-.74,.50),(sw*2,-.62,.80),(sw*2.2,-.34,.98),(sw*2,-.06,.95)] if st<=0 and not dead else [(0,-.44,.05),(0,-.56,.28),(0,-.46,.60),(0,-.12,.84),(0,.30,.80),(0,.62,.50)] if not dead else [(0,-.44,.05),(.05,-.66,.02),(.16,-.86,.0),(.32,-.98,.02),(.50,-1.0,.04),(.64,-.92,.06)]
    if st<0:A=[(x,y-.10,z*1.02) for x,y,z in A]
    for i in range(5):
        a,b=np.array(A[i]),np.array(A[i+1]);r=.115-.012*i;limb(M,SK,[a,(a+b)/2,b],[r*.8,r,r*.75],20+i,s=12);n=nrm(np.cross(b-a,(1,0,0)));n=n if (n[2]>0 or n[1]<0) else -n;m_=(a+b)/2;horn(M,CR if i%2 else CV,m_-n*0+n*r*.7,m_+n*(r+.17),.042,i,s=6,n=4)
    e=np.array(A[-1]);d=nrm(e-np.array(A[-2]));blob(M,SK,e+d*.05,(.10,.10,.10),30);dn=nrm(d+np.array([0,.4,-.9]) if not dead else d);horn(M,CV,e+d*.05,e+dn*.40,.075,31,bend=.12,s=6,n=7)
    # the geode on its back
    g=random.Random(5)
    for i in range(15):a=i*2.4;q=math.sqrt(i/15);x,y=math.cos(a)*q*.24,-.08+math.sin(a)*q*.30;l=(.44-.26*q)*g.uniform(.8,1.2);horn(M,CV if i%4==1 else CR,(x,y,.10),(x*2.1+g.uniform(-.03,.03),y*1.5-.04,.16+l),.070-.025*q,i,s=6,n=4)
MAKE['scorp']=scorp
# ================= the rime troll: a wall of white fur with tusks
if WHO=='yeti':
    SK=mat('sk',((.10,.15,.21),(.27,.36,.44)),rough=.6,scale=9,bump=.8,sss=.05);FU=mat('fu',((.40,.46,.52),(.84,.88,.92)),rough=.9,scale=14,bump=.8);FD=mat('fd',((.22,.27,.33),(.50,.57,.64)),rough=.95,scale=14,bump=.8);HN=mat('hn',((.10,.085,.075),(.36,.30,.24)),rough=.4,coat=.3);TT=mat('tt',((.50,.44,.32),(.80,.72,.55)),rough=.35,bump=.2);EY=mat('ey',((.6,1,1),(.8,1,1)),emit=(.35,.90,1,7),bump=0);DK=mat('dk',((.02,.012,.015),(.06,.03,.035)));IC=mat('_ic',((.35,.65,.85),(.85,.96,1.)),rough=.06,coat=1,bump=.3,emit=(.25,.6,1,.12))
LIGHT['yeti']=(((.95,.97,1),4.2),((.38,.58,1),2.4),None,86,264,276,.28)
def fur(M,c,r,n,L,sd,m=None,down=(0,-.15,-1),lo=-1.,hi=1.,wid=.050,front=1):
    """locks lying over an oval, each falling the way hair falls"""
    g=random.Random(sd);c=np.array(c);r=np.array(r);dn=np.array(down,float)
    for i in range(n):
        z=1-2*(i+.5)/n
        if z<lo or z>hi:continue
        a=i*2.39996+sd;q=math.sqrt(1-z*z);v=np.array([math.cos(a)*q,math.sin(a)*q,z])
        if not front and v[1]>.45:continue
        b=c+v*r*.90;t=b+v*r*.16+dn*L*g.uniform(.7,1.25)+v*L*.34;horn(M,m or(FU if g.random()<.75 else FD),b,t,wid*g.uniform(.8,1.2),i%9,bend=.14,side=(v[1],-v[0],.1),s=5,n=4)
def yeti(f):
    D=dict(neck=.50,ny=.24,shw=.42,shz=.48,ua=.40,fa=.42,abd=16,elb=20,hw=.18,th=.27,sh=.28,spr=8,hf=16,kn=28,lean=24,ank=.06)
    q=pick(f,IDLE,lambda i:gait(i,st=28,arm=26,kn=34,bob=.05,tw=12,sway=6),[dict(arr=165,arl=165,elr=24,ell=24,abr=-6,abl=-6,lean=-24,nod=-14),dict(arr=78,arl=78,elr=-14,ell=-14,lean=22,abr=-10,abl=-10,hlr=20,hll=-14,bob=-.04),dict(arr=40,arl=40,lean=14,hlr=12,hll=-8)],[dict(root=36,lean=20,hipz=.42,arr=40,arl=30,hlr=46,hll=30,knr=70,knl=60),dict(root=74,lean=12,hipz=.18,arr=100,arl=60,abr=30,abl=30,hlr=6,hll=-6,knr=-10,knl=0)])
    B=rig(q,D);S=B['tor'];blob(B['hip'],FD,(0,0,.02),(.27,.23,.20),1);limb(S,FD,[(0,0,0),(0,.02,.26),(0,0,.50),(0,.10,.60)],[.26,.32,.34,.16],2,flat=.80);blob(S,SK,(0,.19,.38),(.22,.10,.17),3,lump=.1)
    fur(S,(0,-.02,.42),(.38,.29,.30),170,.19,3,front=0,wid=.036);fur(S,(0,.0,.14),(.31,.26,.24),110,.17,5,wid=.036);fur(B['hip'],(0,0,.0),(.28,.24,.18),56,.17,7)
    M=B['head'];blob(M,SK,(0,.05,.06),(.165,.165,.165),4,lump=.08);blob(M,SK,(0,.17,.0),(.13,.09,.085),5);blob(M,DK,(0,.235,-.045),(.085,.03,.028+(.035 if f in(10,11) else 0)),6);blob(M,SK,(0,.245,.045),(.045,.030,.028),7)
    for s_ in(-1,1):blob(M,EY,(s_*.070,.200,.095),(.026,.018,.018),8);limb(M,SK,[(0,.205,.125),(s_*.075,.205,.135),(s_*.14,.15,.12)],[.026,.032,.024],9,s=7);horn(M,TT,(s_*.075,.225,-.065),(s_*.105,.285,.085),.030,10,bend=.12*s_,s=7);horn(M,HN,(s_*.12,.02,.17),(s_*.40,.02,.34),.070,11,bend=-.30,side=(0,s_,0),s=9,n=10,rings=.10)
    fur(M,(0,-.03,.09),(.185,.175,.175),60,.13,9,front=0,wid=.042)
    for i in range(9):x=(i-4)*.034;horn(M,FU,(x,.20-abs(x)*.8,-.085),(x*1.3,.20-abs(x)*.6,-.26+abs(x)*.6),.028,i,s=5,n=4)
    for s_,k in((1,'r'),(-1,'l')):
        a,b,h=B['ua'+k],B['fa'+k],B['ha'+k];limb(a,FD,[(0,0,.02),(0,.01,-.18),(0,0,-.40)],[.17,.145,.115],12,s=12);limb(b,FD,[(0,0,0),(0,.0,-.18),(0,0,-.42)],[.115,.150,.095],13,s=12);fur(a,(0,0,-.10),(.18,.17,.24),84,.16,11+(s_>0),wid=.034);fur(b,(0,0,-.20),(.150,.150,.22),84,.18,13+(s_>0),wid=.034);blob(h,SK,(0,.02,-.05),(.105,.085,.10),14);claws(h@T(0,.02,-.09),SK,HN,s_,4,.13,.036,.085,15)
        t,n,ft=B['th'+k],B['sh'+k],B['ft'+k];limb(t,FD,[(0,0,0),(0,.01,-.27)],[.155,.12],16,s=12);limb(n,FD,[(0,0,0),(0,0,-.26)],[.12,.095],17,s=12);fur(t,(0,0,-.12),(.155,.155,.18),36,.13,17);fur(n,(0,0,-.12),(.125,.125,.16),34,.12,19);blob(ft,SK,(0,.06,-.01),(.10,.16,.06),18)
        for j in range(3):horn(ft,HN,((j-1)*.055,.18,.0),((j-1)*.075,.28,-.03),.026,j,s=5,n=4)
    if f in(10,):rock(B['head'],IC,(0,.05,.62),(.62,.56,.50),3)
    for i,(x,z) in enumerate(((-.24,.62),(.22,.64),(-.05,.70),(.08,.46))):horn(S,IC,(x,-.20,z-.06),(x*1.3,-.40,z+.20),.055,i,s=6,n=4)
MAKE['yeti']=yeti
# ================= the watcher: one great eye that hangs in the dark
if WHO=='watcher':
    SK=mat('sk',((.022,.007,.028),(.17,.055,.165)),rough=.34,coat=.45,scale=11,bump=1.3,sss=.06);SL=mat('sl',((.055,.018,.055),(.27,.105,.22)),rough=.30,coat=.55,scale=13,bump=1.1);WH=mat('wh',((.55,.42,.34),(.80,.70,.58)),rough=.12,coat=1,scale=14,bump=.15);IR=molten('ir',.95,13,((.10,.03,.0),(.42,.20,.01),(.80,.52,.04),(1,.86,.30)));DK=mat('dk',((.004,.002,.006),(.01,.004,.012)),bump=0,rough=.1,coat=1);TT=mat('tt',((.42,.34,.30),(.75,.66,.55)),rough=.35,bump=.2);VN=mat('vn',((.45,.06,.10),(.65,.10,.14)),rough=.3,coat=.6);GL=mat('gl',((.8,.4,1),(1,.7,1)),emit=(.70,.20,1,4),bump=0)
LIGHT['watcher']=(((.92,.88,1),4.6),((.62,.25,1),2.6),((.7,.3,1),16,(0,-.6,.5)),92,256,248,.10)
def watcher(f):
    w=f if f<10 else 0;b=.05*math.sin(w*pi/2 if f<4 else (f-4)*pi/3);st=-1 if f==10 else 1 if f==11 else .4 if f==12 else 0;dead=f>=13;z=.98+b+(.08 if st<0 else 0);M=T(0,.10*st*(st>0)-.08*(st<0),z)@RX((14 if st<0 else -10*st)+(4*math.sin((f-4)*pi/3) if 4<=f<10 else 0))@RY(5*math.sin(w*1.2))
    if 4<=f<10:M=M@RX(-9)
    if dead:M=T(0,0,.62 if f==13 else .36)@RX(-34 if f==13 else -62)@RY(24 if f==13 else 40)
    ph=f*1.3
    blob(M,SK,(0,-.06,0),(.46,.44,.44),1,lump=.10,n=17,s=28)
    # the eye, sunk in heavy lids
    lid=.10 if st<0 else -.05 if st>0 else .0
    if f==2:lid=.10
    if dead:lid=.17
    blob(M,WH,(0,.12,.05),(.335,.315,.320),2,n=17,s=28);e=M@T(0,.12,.05);blob(e,IR,(0,.215,0),(.200,.110,.200),3,n=13,s=26);blob(e,DK,(0,.268,0),(.050 if st>=0 else .085,.075,.155),4,n=11)
    for i in range(9):a=i*.698+.3;P=[(math.cos(a)*r*.325,.315*math.sqrt(max(0,1-r*r))+.004,math.sin(a)*r*.312) for r in(.97,.88,.78,.70)];P=[(x+.012*math.sin(i*3+j*2),y,z_+.012*math.cos(i*5+j)) for j,(x,y,z_) in enumerate(P)];limb(e,VN,P,[.012,.010,.008,.004],5,s=5,n=3)
    for up in(1,-1):
        for r_,o in((.055,0),(.045,.055)):P=[];n=9;[P.append((math.cos(a)*.355,.12+.20*math.sin(a)+.10*math.sin(a)**2-o*.6,.05+up*((.265-lid*(1 if up>0 else .5))*math.sin(a)+.02+o))) for a in np.linspace(.12,pi-.12,n)];limb(M,SL if not o else SK,P,[r_*.7]+[r_]*(n-2)+[r_*.7],6,s=10,n=3)
    # the mouth under it
    op=.05+(.10 if st>0 else 0)+(.02*math.sin(ph) if f<10 else 0);blob(M,DK,(0,.20,-.33),(.21,.15,.055+op*.6),7);limb(M,SL,[(-.24,.10,-.30),(-.13,.27,-.36-op),(0,.31,-.385-op),(.13,.27,-.36-op),(.24,.10,-.30)],[.035,.045,.048,.045,.035],8,s=8)
    for i in range(9):x=(i-4)*.046;y=.315-abs(x)*.42;horn(M,TT,(x,y,-.285),(x*1.02,y+.01,-.375-.03*(i%2)),.021,i,s=5,n=4);horn(M,TT,(x+.02,y-.01,-.375-op),(x+.02,y,-.300-op*.7),.018,i,s=5,n=4)
    # small eyes on stalks
    for i in range(7):
        a=-1.25+i*.417;l=.34+.07*(i%2);sw=.06*math.sin(ph+i*1.7);x,zz=math.sin(a),math.cos(a);P=[(x*.36,-.12,zz*.36),(x*.52+sw,-.20,zz*(.36+l*.45)),(x*.62+sw*1.6,-.10,zz*(.36+l*.8)+.03),(x*.64+sw*1.9,.02,zz*(.36+l)+.02)]
        if dead:P=[(p[0]*1.1,p[1]-.05*j,p[2]*(1-.25*j)) for j,p in enumerate(P)]
        limb(M,SL,P,[.052,.036,.030,.034],10+i,s=8,n=4);t=np.array(P[-1]);blob(M,SK,t,(.058,.058,.058),20);blob(M,GL,t+np.array([0,.038,.004]),(.036,.028,.036),21)
    # and what trails below
    for i in range(9):
        a=i*.698+.2;r=.25;L=.62+.16*(i%3);x,y=math.cos(a)*r,-.10+math.sin(a)*r;s1,s2=.09*math.sin(ph+i),.13*math.sin(ph+i*1.4+1);dr=.16 if 4<=f<10 else 0;P=[(x,y,-.28),(x*1.25+s1,y*1.2-dr*.4,-.28-L*.35),(x*1.1+s2,y*1.1-dr,-.28-L*.68),(x*1.35-s1,y*1.3-dr*1.7,-.28-L)]
        if dead:P=[(x,y,-.28),(x*1.9,y*1.9-.1,-.40),(x*2.6+s1,y*2.6-.14,-.44),(x*3.1,y*3.1-.10+s2,-.42)]
        limb(M,SL if i%2 else SK,P,[.070,.050,.032,.010],30+i,s=8,n=5)
MAKE['watcher']=watcher
# ================= the gravebound: what was left over, sewn into one, with a cleaver
if WHO=='hulk':
    SK=mat('sk',((.030,.026,.016),(.36,.305,.195)),rough=.72,scale=11,bump=1.7,sss=.03);S2=mat('s2',((.050,.010,.008),(.33,.115,.080)),rough=.48,scale=13,bump=1.7,sss=.04,coat=.2);S3=mat('s3',((.022,.026,.020),(.235,.250,.195)),rough=.75,scale=12,bump=1.7);GO=mat('go',((.030,.003,.003),(.26,.018,.012)),rough=.18,coat=.8,scale=16,bump=1.4);HR=mat('hr',((.010,.008,.007),(.055,.045,.038)),rough=.8,scale=20);CL=mat('cl',((.035,.022,.018),(.14,.085,.06)),rough=.95,scale=16,bump=1.);BN=mat('bn',((.34,.28,.18),(.68,.60,.44)),rough=.5,scale=9,bump=.6);IR=mat('_ir',((.05,.048,.05),(.20,.19,.19)),rough=.45,metal=.6,bump=.8);ST=mat('_st',((.16,.13,.12),(.50,.47,.45)),rough=.35,metal=.7,bump=.7);WD=mat('wd',((.05,.03,.02),(.18,.115,.07)),rough=.85,scale=10);EY=mat('ey',((1,.4,.1),(1,.6,.2)),emit=(1,.30,.05,6),bump=0);DK=mat('dk',((.02,.008,.006),(.07,.02,.015)));TH=mat('th',((.02,.015,.012),(.05,.04,.03)))
LIGHT['hulk']=(((1,.90,.76),5.0),((.36,.46,.66),1.7),None,84,280,264,.25)
def hulk(f):
    D=dict(neck=.60,ny=.24,shw=.42,shz=.50,ua=.36,fa=.36,abd=20,elb=28,hw=.20,th=.26,sh=.27,spr=9,hf=10,kn=18,lean=18,ank=.06)
    q=pick(f,IDLE,lambda i:gait(i,st=24,arm=16,kn=28,bob=.03,tw=10,sway=9),[dict(arr=165,elr=30,abr=6,arl=30,lean=-14,twist=-24,nod=-8),dict(arr=58,elr=-20,abr=-6,arl=-20,lean=26,twist=26,hlr=16,hll=-12,bob=-.05),dict(arr=30,elr=-10,arl=-8,lean=18,twist=14,hlr=8,hll=-8)],[dict(root=30,lean=20,hipz=.40,arr=50,arl=20,hlr=46,hll=36,knr=80,knl=66),dict(root=72,lean=14,hipz=.20,arr=90,arl=50,abr=30,abl=20,hlr=4,hll=0,knr=0,knl=4)])
    B=rig(q,D);S=B['tor'];blob(B['hip'],CL,(0,0,.02),(.31,.27,.21),1);blob(S,SK,(0,.10,.18),(.40,.37,.33),2,lump=.12,n=15,s=24);limb(S,S3,[(0,-.02,.10),(0,-.03,.42),(0,.06,.62)],[.32,.33,.17],3,flat=.82);blob(S,S2,(-.19,.13,.44),(.21,.17,.16),4,lump=.12);blob(S,SK,(.19,.14,.43),(.21,.17,.16),5,lump=.12)
    # opened side: ribs, and seams with thick thread
    blob(S,DK,(.27,.27,.17),(.12,.11,.14),6)
    for i in range(4):limb(S,BN,[(.12,.41-.015*i,.25-.065*i),(.25,.415-.02*i,.265-.07*i),(.37,.28-.01*i,.27-.07*i)],[.020,.024,.018],7,s=7)
    limb(S,TH,[(-.30,.30,.36),(-.12,.45,.24),(.0,.475,.06),(-.03,.40,-.08)],[.012]*4,8,s=5)
    for i in range(8):u=i/7;x=-.28+.27*u;y=.33+.15*math.sin(u*pi*.6);z=.36-.42*u;limb(S,TH,[(x-.045,y+.005,z-.03),(x,y+.025,z),(x+.045,y+.005,z+.03)],[.010]*3,9,s=5,n=2)
    for i in range(7):a=-1.2+i*.4;c=B['hip'];limb(c,CL,[(math.sin(a)*.30,math.cos(a)*.26,.02),(math.sin(a)*.34,math.cos(a)*.31,-.15),(math.sin(a)*.33,math.cos(a)*.30,-.30-.05*(i%2))],[.075,.070,.030],10,s=6,flat=.4)
    limb(B['hip'],IR,[(-.32,.03,.10),(-.20,.29,.06),(0,.38,.04),(.20,.29,.06),(.32,.03,.10)],[.035]*5,11,s=7)
    # grave marker chained on his back
    G=S@T(0,-.33,.34)@RX(8)@RY(12);
    for (x,z,sx,sz) in((0,.10,.12,.98),(0,.34,.62,.13)):V=[(x+a*sx/2,b*.045,z+c*sz/2) for a,b,c in((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1))];add(G,WD,V,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],12)
    for i in range(11):u=i/10;c=(-.36+.72*u,.40*math.sin(u*pi)-.02,.62-.42*u);limb(S,IR,[(c[0]-.03,c[1],c[2]-.012),(c[0]+.03,c[1]+.01,c[2]+.012)],[.024,.024],13+i%2,s=6,n=2)
    # the head: half of it has skin on, half of it does not, and the jaw is held on with wire
    M=B['head'];blob(M,BN,(0,.02,.075),(.138,.158,.150),14,lump=.14);blob(M,BN,(0,.12,.0),(.105,.085,.085),15,lump=.16);blob(M,S3,(-.035,.0,.082),(.128,.158,.152),14,lump=.30);blob(M,S2,(-.075,.105,-.005),(.060,.075,.075),15,lump=.3)
    for s_ in(-1,1):blob(M,DK,(s_*.058,.150,.075),(.044,.040,.042),17,lump=.2);limb(M,BN if s_>0 else S3,[(s_*.012,.180,.108),(s_*.060,.178,.128),(s_*.118,.130,.115)],[.024,.030,.020],17,s=7);limb(M,BN if s_>0 else S2,[(s_*.035,.170,.020),(s_*.090,.140,.030),(s_*.125,.070,.045)],[.024,.028,.018],18,s=7)
    blob(M,EY,(.058,.160,.075),(.017,.014,.015),18);blob(M,EY,(-.058,.168,.078),(.010,.008,.009),18);blob(M,DK,(0,.198,.022),(.020,.018,.030),16)
    op=.10+(.10 if f in(10,11) else 0);J=M@T(0,.03,-.035)@RX(-math.degrees(op)*1.4);blob(M,GO,(0,.120,-.055),(.080,.070,.050+op*.25),16);limb(J,BN,[(-.105,.02,.02),(-.085,.115,-.055),(0,.165,-.070),(.085,.115,-.055),(.105,.02,.02)],[.024,.030,.034,.030,.024],19,s=8);limb(J,S2,[(-.112,.03,.0),(-.090,.120,-.062),(-.02,.170,-.080)],[.026,.034,.020],20,s=7)
    for i in range(8):x=(i-3.5)*.021;horn(M,BN,(x,.196-abs(x)*.55,-.020),(x*1.02,.202-abs(x)*.55,-.062-.012*((i*3)%4==1)),.013,i,s=4,n=3);(i!=2 and i!=5) and horn(J,BN,(x,.166-abs(x)*.55,-.050),(x,.170-abs(x)*.5,-.008),.012,i,s=4,n=3)
    for i in range(5):z=.16-.052*i;limb(M,TH,[(-.004+.012*math.sin(i*2),.150-.02*abs(i-2)+.024*(i>0),z+.012),(.012,.166-.02*abs(i-2)+.024*(i>0),z),(.030,.150-.02*abs(i-2)+.024*(i>0),z-.010)],[.008]*3,21,s=5,n=2)
    for i in range(16):a=-1.9+i*.24;l=.17+.09*((i*7)%5)/4;horn(M,HR,(math.sin(a)*.115-.02,-.03-.075*math.cos(a)*.6,.165),(math.sin(a)*.200-.03,-.10-.09*math.cos(a),.09-l),.021,i,bend=.2,s=4,n=5)
    horn(M,IR,(.07,.02,.20),(.13,-.01,.40),.026,20,s=6,n=3);horn(M,IR,(-.10,.05,.17),(-.20,.09,.30),.020,20,s=6,n=3);horn(M,IR,(.02,-.06,.21),(.0,-.12,.38),.022,20,s=6,n=3)
    # what leaks, what hangs, what was nailed on
    blob(S,GO,(.27,.275,.15),(.105,.090,.120),6,lump=.4)
    for i in range(7):x=.17+.032*i;z=.06-.02*(i%3);limb(S,GO,[(x,.365-.012*i,z+.04),(x+.01,.375-.012*i,z-.07),(x+.004,.355-.012*i,z-.15-.05*(i%3))],[.020,.016,.007],22,s=6,n=3)
    g=random.Random(9)
    for i in range(26):
        a=g.uniform(-1.5,1.5);z=g.uniform(-.02,.52);w=.40*math.sqrt(max(.05,1-((z-.20)/.42)**2));blob(S,(S2,S3,GO,SK)[i%4],(math.sin(a)*w,.08+math.cos(a)*w*.90,z),(g.uniform(.025,.065),g.uniform(.018,.03),g.uniform(.025,.07)),23,lump=.4,n=7,s=9)
    for i,(x,z) in enumerate(((-.26,.30),(.10,.42),(-.12,.12),(-.33,.44))):horn(S,IR,(x,.30+.08*(i==2),z),(x*1.25,.52+.06*(i%2),z+.10),.020,i,s=6,n=3)
    for t0 in(.05,.13):limb(S,TH,[(math.sin(a)*.405,.09+math.cos(a)*.375,t0+.03*math.sin(a*3)) for a in np.linspace(-2.2,2.2,12)],[.017]*12,24,s=6,n=2)
    for s_,k in((1,'r'),(-1,'l')):
        a,b,h=B['ua'+k],B['fa'+k],B['ha'+k];m1,m2=(SK,S2) if s_>0 else(S3,SK);blob(a,m1,(0,0,0),(.17,.165,.17),21+s_,lump=.1);limb(a,m1,[(0,0,0),(0,.01,-.17),(0,0,-.36)],[.15,.140,.10],22+s_,s=12);limb(b,m2,[(0,0,0),(0,0,-.15),(0,0,-.36)],[.105,.140,.090],23+s_,s=12)
        for i in range(8):g=i*pi/4;limb(b,TH,[(math.cos(g)*.108,math.sin(g)*.108,.03),(math.cos(g)*.118,math.sin(g)*.118,-.03)],[.010,.010],24,s=5,n=2)
        limb(b,IR,[(0,0,-.29),(0,0,-.35)],[.112,.112],25,s=12);blob(h,m2,(0,.02,-.06),(.095,.095,.10),26)
        if k=='r':
            W_=h@T(0,.03,-.08)@RX(96);limb(W_,WD,[(0,0,-.14),(0,0,.30)],[.030,.030],27,s=8);V=[];pr=[(.02,.24),(.30,.20),(.36,.42),(.33,.78),(.02,.84),(-.05,.80),(-.05,.28)]
            for y in(-.022,.022):V+=[(0+y*(.15 if x>.29 else 1),x,z) for x,z in pr]
            n=len(pr);add(W_,ST,V,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],28)
        else:claws(h@T(0,.02,-.08),m2,BN,s_,4,.10,.032,.075,29)
        t,n,ft=B['th'+k],B['sh'+k],B['ft'+k];limb(t,CL,[(0,0,0),(0,.01,-.26)],[.155,.120],30,s=12);limb(n,m1,[(0,0,0),(0,-.01,-.10),(0,0,-.27)],[.105,.110,.070],31,s=12);blob(ft,m1,(0,.06,-.005),(.085,.15,.055),32)
MAKE['hulk']=hulk
# ================= the ram: a horned brute of hell in black iron, built to run through things
if WHO=='ram':
    SK=mat('sk',((.045,.010,.009),(.33,.062,.040)),rough=.62,scale=13,bump=1.3,sss=.04);DR=mat('dr',((.05,.012,.012),(.17,.045,.035)),rough=.9,scale=14,bump=.9);HN=mat('hn',((.10,.075,.055),(.38,.30,.22)),rough=.45,coat=.25);IR=mat('_ir',((.030,.028,.030),(.15,.14,.145)),rough=.40,metal=.65,bump=.8);EM=molten('em',1.2,16);EY=mat('ey',((1,.7,.2),(1,.8,.3)),emit=(1,.62,.10,8),bump=0);DK=mat('dk',((.015,.006,.005),(.04,.012,.01)));TT=mat('tt',((.45,.36,.25),(.75,.65,.48)),rough=.35,bump=.2)
LIGHT['ram']=(((1,.88,.78),4.6),((1,.30,.14),2.2),((1,.34,.08),14,(0,.8,.7)),86,264,268,.29)
def ram(f):
    D=dict(neck=.56,ny=.22,shw=.38,shz=.46,ua=.34,fa=.35,abd=18,elb=34,hw=.17,th=.32,sh=.34,spr=8,hf=30,kn=52,lean=26,ank=.08)
    q=pick(f,IDLE,lambda i:gait(i,st=32,arm=26,kn=32,bob=.05,tw=10,sway=4),[dict(lean=-16,nod=-24,arr=-20,arl=-20,abr=20,abl=20,hlr=-10,hll=10),dict(lean=34,nod=44,arr=-46,arl=-46,elr=-10,ell=-10,hlr=26,hll=-30,bob=-.10),dict(lean=22,nod=24,arr=-20,arl=-20,hlr=14,hll=-14,bob=-.05)],[dict(root=34,lean=16,hipz=.44,arr=40,arl=20,hlr=30,hll=16,knr=40,knl=40),dict(root=74,lean=10,hipz=.18,arr=90,arl=60,abr=30,abl=30,hlr=-20,hll=-26,knr=-30,knl=-20)])
    B=rig(q,D);S=B['tor'];blob(B['hip'],DR,(0,0,.0),(.21,.19,.17),1);limb(S,SK,[(0,0,0),(0,.03,.20),(0,.01,.42),(0,.06,.58)],[.19,.225,.29,.16],2,flat=.80)
    for s_ in(-1,1):blob(S,SK,(s_*.135,.165,.42),(.150,.095,.115),3,lump=.06);[blob(S,SK,(s_*.060,.175,.24-.085*i),(.060,.040,.043),4+i) for i in range(3)];limb(S,IR,[(s_*.30,.02,.60),(s_*.16,.23,.40),(-s_*.20,.20,.10)],[.034,.034,.034],8,s=7,flat=.6)
    blob(S,EM,(0,.255,.37),(.050,.026,.050),9);limb(S,IR,[(math.cos(a)*.080,.235,.37+math.sin(a)*.080) for a in np.linspace(0,2*pi,10)],[.022]*10,9,s=6,n=2)
    for i in range(6):horn(S,HN,(0,-.18-.02*(i%2),.12+.09*i),(0,-.36,.20+.10*i),.042,i,s=6,n=4)
    M=B['head'];blob(M,SK,(0,.03,.07),(.135,.160,.140),10,lump=.06);limb(M,SK,[(0,.08,.06),(0,.20,.01),(0,.285,-.035)],[.115,.088,.066],11,s=12,flat=.85);blob(M,DK,(0,.300,-.060),(.050,.026,.018),12);limb(M,IR,[(-.035,.325,-.03),(0,.350,-.070),(.035,.325,-.03)],[.010]*3,13,s=6)
    for s_ in(-1,1):
        blob(M,EY,(s_*.080,.150,.095),(.024,.022,.018),14);limb(M,SK,[(s_*.03,.175,.125),(s_*.095,.150,.135),(s_*.14,.08,.12)],[.022,.028,.020],15,s=7)
        # the great curled horns
        P=[];n=13
        for i in range(n):a=-.55+i*.40;r=.205-.0075*i;P.append((s_*(.115+.020*i),-.03-math.sin(a)*r*0+math.cos(a+1.4)*r,.10+math.sin(a+1.4)*r+.02))
        limb(M,HN,P,[.085*(1-i/(n-1))**.8*(1+.10*(i%2))+.006 for i in range(n)],16,s=10,n=3);horn(M,SK,(s_*.12,-.0,.04),(s_*.29,-.06,.0),.036,17,s=6,n=4)
    for i in range(12):a=i*.52;x=math.sin(a)*.12;horn(M,DR,(x,-.05+.05*math.cos(a),.15),(x*1.6,-.24,.02-.05*(i%2)),.040,i,s=5,n=4)
    for i in range(5):x=(i-2)*.026;horn(M,DR,(x,.24,-.075),(x*1.3,.245,-.23+abs(x)),.026,i,s=5,n=4)
    for i in range(9):a=-1.6+i*.4;c=B['hip'];limb(c,DR if i%2 else IR,[(math.sin(a)*.205,math.cos(a)*.185,.02),(math.sin(a)*.25,math.cos(a)*.235,-.13),(math.sin(a)*.25,math.cos(a)*.23,-.27-.03*(i%2))],[.062,.058,.022],18,s=6,flat=.4)
    for s_,k in((1,'r'),(-1,'l')):
        a,b,h=B['ua'+k],B['fa'+k],B['ha'+k];blob(a,SK,(0,0,.0),(.145,.145,.145),20);limb(a,SK,[(0,0,0),(0,.02,-.15),(0,0,-.34)],[.115,.122,.080],21,s=12);limb(b,SK,[(0,0,0),(0,0,-.11),(0,0,-.35)],[.082,.108,.062],22,s=12)
        for j in range(3):blob(a,IR,(s_*(.05+.02*j),0,.07-.075*j),(.165-.012*j,.165-.012*j,.070),23+j)
        for j in range(3):horn(a,IR,(s_*(.10+.03*j),.0,.13-.07*j),(s_*(.24+.05*j),-.02,.33-.10*j),.040,j,s=5,n=4)
        limb(b,IR,[(0,0,-.13),(0,0,-.20),(0,0,-.32)],[.118,.112,.088],26,s=12)
        for j in range(3):horn(b,IR,(0,-.09,-.14-.07*j),(0,-.22,-.10-.07*j),.026,j,s=5,n=3)
        blob(h,SK,(0,.02,-.05),(.080,.075,.085),27);claws(h@T(0,.02,-.07),SK,HN,s_,4,.105,.028,.065,28)
        t,n,ft=B['th'+k],B['sh'+k],B['ft'+k];limb(t,DR,[(0,0,0),(0,.03,-.14),(0,0,-.32)],[.145,.140,.085],30,s=12);limb(n,DR,[(0,0,0),(0,-.02,-.10),(0,0,-.32)],[.085,.080,.048],31,s=10);fz=[(math.cos(j*1.05)*.06,math.sin(j*1.05)*.06) for j in range(6)]
        for j,(x,y) in enumerate(fz):horn(n,DR,(x*.8,y*.8,-.22),(x*1.7,y*1.7-.02,-.36),.034,j,s=5,n=3)
        for j in(-1,1):horn(ft,HN,(j*.030,-.01,.035),(j*.036,.15,-.05),.052,j+3,s=7,n=5)
MAKE['ram']=ram
# ================= the ashbone: a knight the fire took down to the bone, who kept the sword
if WHO=='ash':
    BN=mat('bn',((.045,.035,.030),(.30,.235,.180)),rough=.65,scale=12,bump=1.,crack=(1,.22,.02,5,1.5,.035));IR=mat('_ir',((.030,.026,.025),(.17,.145,.13)),rough=.42,metal=.65,scale=9,bump=1.);RU=mat('_ru',((.06,.03,.02),(.22,.11,.06)),rough=.75,metal=.3,scale=11,bump=1.);LV=molten('lv',1.15,11);CL=mat('cl',((.030,.012,.010),(.15,.040,.028)),rough=.95,scale=18,bump=1.);EY=mat('ey',((1,.7,.2),(1,.8,.3)),emit=(1,.62,.12,8),bump=0);DK=mat('dk',((.01,.006,.005),(.03,.015,.01)));BL=mat('_bl',((.05,.035,.03),(.24,.17,.13)),rough=.4,metal=.6,crack=(1,.26,.03,6,3.4,.06),scale=9)
LIGHT['ash']=(FR,((1,.38,.14),2.2),((1,.32,.06),12,(0,.4,.9)),92,272,256,.25)
def ash(f):
    D=dict(neck=.55,ny=.05,shw=.27,shz=.46,ua=.31,fa=.31,abd=12,elb=26,hw=.13,th=.36,sh=.38,spr=7,hf=12,kn=20,lean=10,ank=.04)
    q=pick(f,IDLE,lambda i:gait(i,st=30,arm=20,kn=36,bob=.03,tw=9,sway=4),[dict(arr=140,elr=50,abr=16,arl=20,lean=-12,twist=-34,hlr=-10,hll=14),dict(arr=62,elr=-22,abr=-14,arl=-24,lean=22,twist=36,hlr=24,hll=-22,bob=-.06),dict(arr=30,elr=-6,arl=-10,lean=14,twist=18,hlr=14,hll=-12)],[dict(root=-30,lean=-14,hipz=.52,arr=80,arl=90,abr=30,abl=30,hlr=44,hll=30,knr=60,knl=50),dict(root=-82,lean=-8,hipz=.11,arr=30,arl=60,abr=60,abl=50,elr=-20,ell=-10,hlr=6,hll=16,knr=-10,knl=10)])
    B=rig(q,D);S=B['tor'];H=B['hip'];blob(H,BN,(0,0,.02),(.145,.10,.075),1,lump=.2);limb(S,BN,[(0,-.05,0),(0,-.06,.22),(0,-.05,.46),(0,.0,.56)],[.045,.048,.050,.038],2,s=9);blob(S,LV,(0,.02,.32),(.115,.085,.135),3,lump=.2)
    for i in range(6):
        z=.16+.058*i;w=.135+.075*math.sin(i/5*2.2+.35);
        for s_ in(-1,1):limb(S,BN,[(0,-.085,z+.035),(s_*w*.8,-.05,z+.03),(s_*w,.045,z),(s_*w*.55,.135,z-.015),(s_*.02,.150,z-.005)],[.020,.022,.021,.018,.014],4+i,s=6,n=3)
    limb(S,BN,[(0,.152,.20),(0,.158,.46)],[.024,.032],11,s=7)
    # what is left of the mail: one shoulder, half a breastplate, a torn cloak
    blob(S,IR,(.10,.075,.42),(.155,.115,.105),12,lump=.08);limb(S,RU,[(-.20,.10,.52),(.0,.185,.36),(.20,.10,.18)],[.030,.030,.030],13,s=7,flat=.5);limb(H,RU,[(-.16,.0,.06),(-.09,.12,.05),(.09,.12,.05),(.16,.0,.06)],[.030]*4,14,s=7)
    sw=.05*math.sin(f*1.3)
    for i in range(7):
        x=(i-3)*.075;L=.62+.09*((i*5)%3);limb(S,CL,[(x*.9,-.12,.50),(x*1.1,-.20-.02*(i%2),.22),(x*1.35+sw,-.25-abs(sw),-.06),(x*1.4+sw*2,-.29,.50-L-.18)],[.060,.066,.058,.016],15,s=6,flat=.35)
        if i%2 or i==3:limb(H,CL,[(x*.8,.105 if i%2 else -.09,.03),(x*.95,.13 if i%2 else -.12,-.16),(x,.12+sw if i%2 else -.13,-.34)],[.050,.045,.014],16,s=6,flat=.35)
    M=B['head'];blob(M,BN,(0,.0,.10),(.105,.125,.115),17);blob(M,BN,(0,.085,.035),(.075,.060,.060),18);blob(M,LV,(0,.055,.05),(.066,.066,.066),19)
    for s_ in(-1,1):blob(M,DK,(s_*.043,.105,.085),(.031,.026,.027),20);blob(M,EY,(s_*.043,.125,.085),(.015,.012,.013),21)
    limb(M,BN,[(-.070,.03,.0),(-.045,.115,-.045),(.045,.115,-.045),(.070,.03,.0)],[.020,.022,.022,.020],22,s=7)
    for i in range(6):horn(M,BN,((i-2.5)*.018,.140,.005),((i-2.5)*.018,.143,-.028),.010,i,s=4,n=3)
    blob(M,IR,(0,-.015,.145),(.125,.140,.100),23);limb(M,RU,[(math.sin(a)*.128,-.015+math.cos(a)*.142,.110) for a in np.linspace(0,2*pi,13)],[.018]*13,24,s=6,n=2);horn(M,IR,(0,.12,.13),(0,.150,.01),.024,25,s=5,n=4)
    for i in range(5):a=-.9+i*.45;horn(M,IR,(math.sin(a)*.10,-.02,.12+math.cos(a)*.10),(math.sin(a)*.21,-.05,.14+math.cos(a)*.25),.028,i,s=5,n=4)
    for s_,k in((1,'r'),(-1,'l')):
        a,b,h=B['ua'+k],B['fa'+k],B['ha'+k];limb(a,BN,[(0,0,0),(0,0,-.05),(0,0,-.25),(0,0,-.31)],[.046,.030,.027,.040],26,s=8);limb(b,BN,[(.014,0,0),(.022,0,-.15),(.012,0,-.30)],[.026,.019,.022],27,s=7);limb(b,BN,[(-.016,0,0),(-.022,0,-.15),(-.012,0,-.30)],[.026,.019,.022],28,s=7);blob(h,BN,(0,.01,-.045),(.042,.034,.050),29)
        if s_<0:claws(h@T(0,.01,-.06),BN,BN,s_,4,.075,.015,.045,30)
        for j in range(3 if s_>0 else 1):blob(a,IR,(s_*(.03+.012*j),0,.04-.062*j),(.100-.008*j,.105-.008*j,.050),31+j)
        horn(a,IR,(s_*.08,0,.06),(s_*.20,-.02,.22),.034,34,s=5,n=4);limb(b,IR,[(0,0,-.10),(0,0,-.18),(0,0,-.27)],[.060,.054,.046],35,s=9)
        t,n,ft=B['th'+k],B['sh'+k],B['ft'+k];limb(t,BN,[(0,0,0),(0,.0,-.05),(0,0,-.30),(0,0,-.36)],[.052,.034,.030,.048],36,s=8);limb(n,BN,[(0,0,0),(0,0,-.18),(0,0,-.37)],[.040,.026,.028],37,s=8);limb(n,RU,[(0,.012,-.04),(0,.016,-.18),(0,.010,-.33)],[.058,.054,.040],38,s=9);limb(ft,IR,[(0,-.05,.01),(0,.05,.0),(0,.15,-.02)],[.040,.044,.022],39,s=8)
        if s_>0:
            W_=h@T(0,.025,-.05)@RX(98);limb(W_,CL,[(0,0,-.13),(0,0,.08)],[.020,.020],40,s=7);blob(W_,IR,(0,0,-.15),(.032,.032,.032),41);limb(W_,IR,[(-.13,0,.09),(0,0,.07),(.13,0,.09)],[.020,.030,.020],42,s=7);V=[];pr=[(-.038,.09),(.038,.09),(.046,.50),(.034,.72),(.0,.92),(-.030,.74),(-.044,.46)]
            for y in(-.012,.012):V+=[(x,y,z) for x,z in pr]
            m_=len(pr);add(W_,BL,V,[tuple(range(m_)),tuple(range(2*m_-1,m_-1,-1))]+[(i,i+m_,(i+1)%m_+m_,(i+1)%m_) for i in range(m_)],43)
MAKE['ash']=ash
# ================= the cinder hound: a wolf's bones with a furnace shut inside them
if WHO=='hound':
    SK=mat('sk',((.022,.017,.016),(.135,.095,.080)),rough=.75,scale=12,bump=1.2,crack=(1,.20,.015,4.5,2.6,.042));RD=mat('_rd',((.025,.021,.021),(.12,.095,.085)),rough=.7,scale=10,bump=1.);LV=molten('lv',1.1,11);TT=mat('tt',((.42,.34,.24),(.75,.65,.48)),rough=.35,bump=.2);EY=mat('ey',((1,.7,.2),(1,.8,.3)),emit=(1,.62,.12,8),bump=0);DK=mat('dk',((.012,.006,.005),(.03,.012,.01)))
LIGHT['hound']=(FR,((1,.38,.14),2.4),((1,.32,.06),14,(0,.5,.4)),96,280,224,.27)
def hound(f):
    w=f-4 if 4<=f<10 else None;st=-1 if f==10 else 1 if f==11 else .4 if f==12 else 0;dead=f>=13;z0=.66+(.012*math.sin(f*pi/2) if f<4 else 0)
    if w is not None:p=2*pi*w/6;z0+=.05*math.sin(p);tilt=9*math.sin(p+.8)
    else:tilt=-12 if st<0 else 16 if st>=1 else 4 if st else 0
    if st<0:z0-=.12
    if st>=1:z0+=.10
    M=T(0,.10*st,z0)@RX(tilt)
    if dead:M=T(0,0,.40 if f==13 else .20)@RY(38 if f==13 else 84)
    limb(M,SK,[(0,-.46,.02),(0,-.28,.05),(0,.0,.0),(0,.26,.05),(0,.42,.12)],[.125,.150,.155,.215,.150],1,s=16);blob(M,LV,(0,.0,-.045),(.135,.30,.115),2,lump=.15)
    for i in range(6):
        y=.30-.095*i
        for s_ in(-1,1):limb(M,RD,[(0,y-.02,.20-.012*i),(s_*(.19-.012*i),y,.08),(s_*(.17-.012*i),y+.03,-.09),(s_*.04,y+.05,-.17+.012*i)],[.026,.032,.026,.014],3+i,s=6,n=3)
    for i in range(9):horn(M,RD,(0,.36-.105*i,.17-.014*i),(0,.24-.115*i,(.40 if 1<i<5 else .33)-.02*i),.050-.002*i,i,s=5,n=5)
    # neck and head
    nd=(-.12 if st<0 else .02 if st else .03*math.sin(f*1.57));N=M@T(0,.42,.12)@RX(-14+(26 if st<0 else -16 if st>=1 else 0)+(6*math.sin(f*pi/2) if f<4 else 0));limb(N,SK,[(0,-.06,-.02),(0,.10,.10),(0,.22,.16)],[.155,.130,.105],12,s=14);h=N@T(0,.24,.18)@RX(-8)
    op=.10+(.30 if st>=1 else .22 if st<0 else .05*math.sin(f*1.57) if f<10 else .12)
    blob(h,SK,(0,.02,.02),(.115,.135,.105),13,lump=.08);limb(h,SK,[(0,.08,.02),(0,.20,-.005),(0,.33,-.030)],[.088,.066,.046],14,s=12,flat=.80);blob(h,DK,(0,.365,-.018),(.028,.022,.020),15);J=h@T(0,.02,-.055)@RX(-math.degrees(op));limb(J,SK,[(0,.0,0),(0,.15,-.015),(0,.28,-.012)],[.062,.044,.028],16,s=10,flat=.6);blob(h,LV,(0,.11,-.055),(.050,.130,.030+op*.10),17)
    for s_ in(-1,1):
        blob(h,EY,(s_*.066,.115,.055),(.023,.024,.017),18);limb(h,RD,[(s_*.03,.14,.080),(s_*.075,.11,.090),(s_*.105,.05,.085)],[.016,.022,.014],19,s=6);horn(h,RD,(s_*.070,-.03,.09),(s_*.13,-.20,.24),.044,20,bend=.18*s_,s=6,n=6);horn(h,RD,(s_*.10,-.02,.0),(s_*.19,-.16,.03),.034,21,s=5,n=4)
        for i in range(4):horn(h,TT,(s_*(.045-.004*i),.20+.040*i,-.040),(s_*(.047-.004*i),.205+.040*i,-.080-.034*(i==3)),.013,i,s=4,n=3);horn(J,TT,(s_*(.036-.003*i),.17+.034*i,.010),(s_*(.038-.003*i),.17+.034*i,.050+.026*(i==3)),.011,i,s=4,n=3)
    # legs: a gallop when he runs
    for s_ in(-1,1):
        for fr in(1,0):
            if w is not None:ph=p+(0 if fr else 2.6)+(.55 if s_>0 else 0);sw=34*math.sin(ph);lf=max(0,math.cos(ph))
            else:sw,lf=(18 if fr else -14,0) if st<0 else(46 if fr else -40,.5) if st>=1 else(20 if fr else -8,0) if st else(0,0)
            if dead:sw=(26 if fr else -20)+(10*s_);lf=.3
            L=M@T(s_*(.145 if fr else .125),.30 if fr else -.38,.0)@RX(-tilt+sw)
            if fr:limb(L,SK,[(0,-.02,.06),(0,-.03,-.14),(0,.0,-.30)],[.098,.088,.052],22,s=11);n=L@T(0,0,-.30)@RX(-6-60*lf-(10 if st<0 else 0));limb(n,SK,[(0,0,0),(0,.01,-.14),(0,.0,-.30)],[.050,.040,.036],23,s=9);ft=n@T(0,0,-.30)@RX(6+40*lf-sw*.5);horn(L,RD,(s_*.05,-.05,-.02),(s_*.14,-.20,.10),.040,24,s=5,n=4)
            else:limb(L,SK,[(0,.0,.05),(0,.05,-.13),(0,.10,-.25)],[.118,.098,.052],25,s=11);n=L@T(0,.10,-.25)@RX(-44-34*lf);limb(n,SK,[(0,0,0),(0,0,-.20)],[.046,.036],26,s=9);n=n@T(0,0,-.20)@RX(50+10*lf);limb(n,SK,[(0,0,0),(0,0,-.17)],[.036,.034],27,s=9);ft=n@T(0,0,-.17)@RX(-6+24*lf-sw*.5)
            blob(ft,SK,(0,.04,-.01),(.050,.080,.036),28);[horn(ft,TT,((j-1)*.028,.09,-.01),((j-1)*.036,.155,-.035),.014,j,s=4,n=3) for j in range(3)]
    # a tail of embers
    a=.10*math.sin(f*1.4);P=[(0,-.48,.05),(a*.5,-.66,.10+.04*(st<0)),(a,-.82,.18),(a*1.6,-.94,.30)];limb(M,SK,P,[.055,.042,.032,.024],29,s=8);blob(M,LV,P[-1],(.045,.050,.055),30);horn(M,LV,P[-1],(P[-1][0],P[-1][1]-.06,P[-1][2]+.18),.045,31,s=6)
MAKE['hound']=hound
