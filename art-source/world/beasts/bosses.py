# the great ones. They have as many pictures as a move needs, and every move is posed in time (keys), not held.
def act(f,L):
    """which move frame f belongs to, and how far into it"""
    for a,n in L:
        if f<n:return a,f/n if a in('idle','walk') else f/(n-1)
        f-=n
# ================= Ignar the Emberborn: what crawled out of the furnace still wearing its shackles
if WHO=='ignar':
    SK=mat('sk',((.014,.010,.009),(.098,.058,.046)),rough=.66,scale=9,bump=1.5,crack=(1,.17,.010,3.4,3.0,.034));RK=mat('_rk',((.018,.016,.016),(.120,.098,.088)),rough=.9,scale=7,bump=1.4,crack=(1,.19,.012,2.8,2.4,.034));RD=mat('_rd',((.012,.011,.012),(.062,.052,.050)),rough=.64,scale=9,bump=1.)
    LV=molten('lv',1.0,8);HT=molten('ht',1.5,10,((.30,.02,.002),(1,.16,.01),(1,.42,.05),(1,.80,.34)));EY=mat('ey',((1,.7,.2),(1,.8,.3)),emit=(1,.60,.12,9),bump=0);DK=mat('dk',((.008,.004,.003),(.02,.008,.006)));IR=mat('ir',((.045,.040,.038),(.21,.185,.170)),rough=.45,metal=.75,scale=11,bump=1.);TT=mat('tt',((.10,.075,.055),(.40,.31,.21)),rough=.5,bump=.6,scale=14)
ANIM['ignar']=[('idle',8),('walk',10),('slam',10),('hurl',9),('roar',9),('die',7)]
LIGHT['ignar']=(((1,.86,.72),5.2),((1,.34,.10),2.6),((1,.30,.05),36,(0,.9,.9)),104,416,432,.30)
def ignar(f):
    D=dict(neck=.84,ny=.20,shw=.55,shz=.70,ua=.46,fa=.50,abd=20,elb=30,hw=.23,th=.46,sh=.46,spr=9,hf=16,kn=30,lean=14,ank=.09)
    a,u=act(f,ANIM['ignar']);w=2*pi*u;s,c=math.sin(w),math.cos(w);jaw=.0;fire=.0;br=0
    if a=='idle':q=dict(bob=-.022*s,lean=3*s,arr=5*math.sin(w+.6),arl=5*math.sin(w+.3),abr=4*s,abl=4*s,nod=4*math.sin(w+1),twist=3*math.sin(w),look=7*math.sin(w+.4));br=.5+.5*s
    elif a=='walk':q=dict(hlr=32*s,hll=-32*s,knr=8+40*max(0,c),knl=8+40*max(0,-c),arr=-30*s,arl=30*s,elr=8+10*s,ell=8-10*s,twist=14*s,sway=7*c,roll=3*c,bob=.050*abs(c)-.02,lean=9,fpr=-14*max(0,s),fpl=-14*max(0,-s),look=-8*s)
    elif a=='slam':# both fists go up past the horns, hang there, and come down with everything he weighs
        q=keys(u,[(0,{}),(.38,dict(arr=168,arl=168,elr=26,ell=26,lean=-30,abr=-12,abl=-12,nod=-20,bob=.05,hlr=-10,hll=8)),(.52,dict(arr=176,arl=176,elr=20,ell=20,lean=-36,abr=-14,abl=-14,nod=-26,bob=.08,hlr=-12,hll=10)),(.64,dict(arr=52,arl=52,elr=-22,ell=-22,lean=50,abr=-17,abl=-17,bob=-.26,hlr=40,hll=26,knr=46,knl=52,nod=-20)),(.80,dict(arr=46,arl=46,elr=-20,ell=-20,lean=46,abr=-15,abl=-15,bob=-.23,hlr=36,hll=24,knr=42,knl=48,nod=-26)),(1,dict(lean=16,arr=14,arl=14,bob=-.06,hlr=10,hll=6,knr=12,knl=12))]);jaw=1 if .3<u<.9 else .3
    elif a=='hurl':# he digs a coal out of his own chest and throws it
        q=keys(u,[(0,{}),(.26,dict(arr=44,elr=86,abr=-30,arl=-10,lean=12,twist=16,nod=14)),(.50,dict(arr=148,elr=34,abr=4,arl=46,lean=-26,twist=-40,nod=-12,hlr=-22,hll=22,knl=8)),(.66,dict(arr=64,elr=-26,abr=-8,arl=-44,lean=36,twist=38,hlr=26,hll=-26,knr=24,bob=-.10)),(1,dict(arr=12,lean=8,twist=8))]);fire=1 if .2<u<.62 else 0;jaw=.4
    elif a=='roar':# the ribs open, and there is the furnace
        q=keys(u,[(0,{}),(.32,dict(lean=26,arr=36,arl=36,elr=60,ell=60,abr=-10,abl=-10,nod=24,bob=-.14,hlr=22,hll=22,knr=30,knl=30)),(.52,dict(lean=-26,arr=-24,arl=-24,elr=22,ell=22,abr=46,abl=46,nod=-30,bob=.02,hlr=-10,hll=12)),(.84,dict(lean=-20,arr=-20,arl=-20,elr=26,ell=26,abr=42,abl=42,nod=-22,hlr=-8,hll=10)),(1,{})]);jaw=1 if .4<u<.95 else .2;br=1.6 if .4<u<.95 else .4
    else:# the knees go, then he comes down on his hands, then the fire goes out of him
        q=keys(u,[(0,dict(lean=-24,arr=30,arl=40,abr=30,abl=30,nod=-30)),(.32,dict(lean=20,hipz=.66,hlr=56,hll=40,knr=110,knl=96,arr=10,arl=6,nod=20)),(.62,dict(root=34,lean=32,hipz=.52,hlr=46,hll=36,knr=96,knl=90,arr=58,arl=50,nod=0)),(1,dict(root=68,lean=22,hipz=.22,hlr=14,hll=4,knr=6,knl=14,arr=86,arl=66,elr=-20,ell=-10,abr=36,abl=26,nod=10,twist=8))]);
        if u<1 and 'hipz' not in q:q['hipz']=1.
        q['hipz']=keys(u,[(0,dict(z=.93)),(.32,dict(z=.62)),(.62,dict(z=.50)),(1,dict(z=.26))])['z'];jaw=.7;br=1-u
    B=rig(q,D);S=B['tor'];HP=B['hip'];cold=a=='die' and u>.8
    # belly and back: hard, wasted muscle under a burnt hide
    limb(S,SK,[(0,0,-.10),(0,.02,.12),(0,.00,.34),(0,-.02,.56),(0,.02,.76)],[.25,.235,.36,.42,.24],1,s=22,flat=.76);blob(HP,SK,(0,0,-.03),(.29,.21,.18),2,lump=.12);blob(HP,SK,(0,-.01,.09),(.255,.205,.20),4,lump=.10)
    for x in(-1,1):
        blob(S,SK,(x*.27,.13,.62),(.225,.155,.170),3+x,lump=.14,rot=RY(x*18));blob(S,SK,(x*.31,-.13,.60),(.24,.19,.28),6+x,lump=.12);limb(S,SK,[(x*.05,.06,.86),(x*.25,-.03,.86),(x*.50,-.02,.74)],[.12,.17,.16],8+x,s=10)
        for k in range(3):blob(S,SK,(x*.085,.165-.012*k,.30-.125*k),(.090,.060,.068),12+k,lump=.10)
        for k in range(4):limb(S,TT,[(x*.38,-.05,.52-.085*k),(x*.35,.15,.47-.090*k),(x*(.17+.015*k),.310-.035*k,.44-.085*k)],[.030,.038,.018],20+k,s=7)
    # the hole over his heart
    o_=min(1.6,br);blob(S,DK,(0,.250,.50),(.165,.11,.200),30);blob(S,HT if not cold else LV,(0,.285,.50),(.118+.022*o_,.085,.155+.028*o_),31,lump=.25)
    for k in range(10):g=k*2*pi/10;horn(S,RD,(math.cos(g)*.215,.235,.50+math.sin(g)*.245),(math.cos(g)*(.115+.055*min(1,o_)),.415,.50+math.sin(g)*(.140+.06*min(1,o_))),.055,k,s=5,n=5,bend=.1)
    # what cooled on his back, and the fire between
    for k,(x,z,l,g) in enumerate(((-.36,.80,.40,-38),(-.13,.88,.48,-12),(.16,.88,.46,14),(.38,.78,.36,40),(-.20,.58,.40,-28),(.20,.58,.40,28),(0,.62,.46,0),(-.10,.34,.28,-14),(.12,.32,.28,16))):horn(S,RD,(x,-.18,z-.12),(x+l*math.sin(math.radians(g))*.8,-.36-l*.42,z+l*.72),.095,k,bend=.14,s=6,n=7);blob(S,LV,(x,-.21,z-.10),(.085,.07,.08),k)
    rock(S,RK,(0,-.24,.54),(.82,.28,.66),5)
    # the head: horns, brow, and a jaw that opens too far
    limb(S,SK,[(0,.04,.70),(0,.13,.80),(0,.19,.86)],[.17,.14,.12],33,s=12);M=B['head'];blob(M,SK,(0,.02,.12),(.150,.170,.155),34,lump=.12);rock(M,RD,(0,.150,.200),(.36,.20,.115),7,RX(-14));rock(M,RK,(0,-.02,.24),(.24,.28,.10),8)
    for x in(-1,1):
        rock(M,RK,(x*.105,.135,.085),(.105,.13,.085),9+x);blob(M,DK,(x*.066,.160,.128),(.054,.04,.042),35);blob(M,EY,(x*.066,.188,.128),(.026,.016,.013),36,rot=RY(x*20))
        horn(M,RD,(x*.105,.0,.225),(x*.50,.14,.52),.098,11+x,bend=.52*x,side=(0,1,0),s=9,n=14,rings=.10);horn(M,RD,(x*.055,.05,.265),(x*.10,.02,.47),.038,14+x,bend=.1,s=6,n=6);horn(M,RD,(x*.14,-.02,.12),(x*.29,-.10,.17),.045,16+x,s=5,n=5)
    blob(M,DK,(0,.115,.015-.03*jaw),(.100,.085,.050+.04*jaw),37);blob(M,HT,(0,.095,.015-.03*jaw),(.080,.085,.034+.052*jaw),38);J_=M@T(0,.02,.035)@RX(-(6+30*jaw));limb(J_,RD,[(-.125,-.02,.0),(-.095,.115,-.045),(0,.175,-.055),(.095,.115,-.045),(.125,-.02,.0)],[.040,.042,.048,.042,.040],39,s=8);limb(M,RK,[(-.110,.110,.075),(-.05,.190,.080),(0,.205,.095),(.05,.190,.080),(.110,.110,.075)],[.034,.036,.030,.036,.034],40,s=7);horn(M,DK,(0,.215,.105),(0,.225,.150),.026,9,s=4,n=3)
    for k in range(7):x=(k-3)*.030;horn(M,TT,(x,.200-abs(x)*.65,.050),(x*1.05,.212-abs(x)*.65,-.005-.020*(k%2)),.014,k,s=4,n=3);horn(J_,TT,(x*1.05,.172-abs(x)*.6,-.045),(x*1.1,.185-abs(x)*.6,.012+.016*(k%2)),.013,k,s=4,n=3)
    for x,k in((1,'r'),(-1,'l')):
        A_,b,h=B['ua'+k],B['fa'+k],B['ha'+k];big=1.12 if k=='r' else 1.
        blob(A_,SK,(0,0,-.02),(.165,.165,.165),41,lump=.10);limb(A_,SK,[(0,0,0),(x*.02,.02,-.18),(0,0,-.32),(0,0,-.46)],[.14,.140,.105,.085],42,s=12);limb(b,SK,[(0,0,.02),(0,.01,-.14),(0,0,-.36),(0,0,-.48)],[.090,.140*big,.105*big,.085],43,s=12)
        for j in range(3):rock(A_,RK,(x*(.06+.02*j),-.01,.11-.105*j),(.36-.05*j,.38-.05*j,.17),50+j+(3 if x>0 else 0),RY(x*(26-10*j)));horn(A_,RD,(x*(.13+.01*j),-.02,.15-.10*j),(x*(.36-.02*j),-.08,.36-.13*j),.052,j,bend=.15*x,s=6,n=6)
        rock(b,RK,(0,-.06,-.20),(.20*big,.20,.40),60+(x>0));horn(b,RD,(0,-.08,-.02),(0,-.30,.12),.055,17,bend=.2,s=6,n=6);horn(b,RD,(0,-.12,-.16),(0,-.28,-.06),.042,18,s=5,n=5)
        # shackle, and what is left of the chain
        P=[(math.cos(g)*.125*big,math.sin(g)*.125*big,-.385) for g in [i*2*pi/14 for i in range(15)]];limb(b,IR,P,[.036]*15,61,s=6,n=2);limb(b,IR,[(p[0],p[1],-.335) for p in P],[.020]*15,62,s=5,n=2)
        sw=.10*math.sin(w+x) if a in('idle','walk') else 0;C0=(b@np.array([x*.13,-.06,-.40,1]))[:3]
        for j in range(5 if k=='l' else 3):
            z0=C0-np.array([-.02*j*x-sw*j*.25,.012*j,.075*j]);g0=j%2*pi/2;limb(np.eye(4),IR,[(z0[0]+math.cos(g0)*math.cos(g)*.030,z0[1]+math.sin(g0)*math.cos(g)*.030,z0[2]-.03+math.sin(g)*.050) for g in [i*2*pi/8 for i in range(9)]],[.0125]*9,63+j,s=5,n=2)
        blob(h,SK,(0,.01,-.07),(.105*big,.085*big,.105*big),64)
        for j in range(4):y=(j-1.5)*.062*big;cu=.05 if a in('slam','walk') else 0;limb(h,SK,[(y,.02,-.10),(y*1.25,.055,-.20),(y*1.2,.060+cu,-.27+cu)],[.040,.037,.030],65+j,s=7);horn(h,RD,(y*1.2,.060+cu,-.255+cu),(y*1.15,.115+cu*1.4,-.385+cu*2),.032,j,bend=.2,s=5,n=5)
        limb(h,SK,[(-x*.085,.03,-.04),(-x*.135,.085,-.11),(-x*.115,.13,-.17)],[.040,.036,.028],69,s=7);horn(h,RD,(-x*.115,.13,-.16),(-x*.075,.18,-.25),.028,5,s=5,n=4)
        if fire and k=='r':rock(h,HT,(0,.12,-.20),(.30,.30,.30),70);rock(h,RD,(.05,.14,-.24),(.20,.18,.18),71);rock(h,RD,(-.06,.09,-.13),(.18,.18,.16),72)
        t,n,ft=B['th'+k],B['sh'+k],B['ft'+k];limb(t,SK,[(0,0,.03),(0,.02,-.16),(0,0,-.34),(0,0,-.46)],[.165,.165,.115,.095],73,s=12);limb(n,SK,[(0,0,0),(0,-.03,-.13),(0,-.01,-.32),(0,0,-.46)],[.100,.120,.080,.075],74,s=12);rock(t,RK,(x*.05,.06,-.15),(.26,.24,.32),75+(x>0));rock(n,RK,(0,.07,-.02),(.19,.16,.19),77);horn(n,RD,(0,.10,.0),(0,.22,.13),.050,6,s=5,n=5);rock(n,RK,(0,.07,-.24),(.18,.15,.32),79)
        limb(ft,SK,[(0,-.09,-.01),(0,.03,-.005),(0,.15,-.035)],[.080,.095,.080],80,s=10)
        for j in range(3):limb(ft,SK,[((j-1)*.060,.13,-.03),((j-1)*.080,.22,-.045)],[.045,.036],81+j,s=7);horn(ft,RD,((j-1)*.080,.21,-.04),((j-1)*.092,.33,-.065),.034,j,s=5,n=4)
    # rags of iron hung at the hips
    for j in range(7):g=(j-3)*.42;p0=(math.sin(g)*.24,math.cos(g)*.19,-.02);limb(HP,IR,[p0,(p0[0]*1.1,p0[1]*1.18,-.14),(p0[0]*1.1+.02*s,p0[1]*1.15,-.27-.05*(j%2))],[.052,.056,.030],85+j,s=6,flat=.35)
MAKE['ignar']=ignar
# ================= the Gravewaker, three times: the crowned king with the burning sword; what flew out of him; what was under the graves
def cloth(M,m,V,n,k,i=0,back=1):add(M,m,V,[(a*k+b,a*k+b+1,(a+1)*k+b+1,(a+1)*k+b) for a in range(n-1) for b in range(k-1)],i)
if WHO.startswith('waker'):
    BO=mat('bo',((.070,.045,.032),(.52,.42,.31)),rough=.6,scale=11,bump=1.3);BD=mat('bd',((.030,.018,.014),(.23,.165,.12)),rough=.7,scale=10,bump=1.3);DK=mat('dk',((.004,.002,.003),(.012,.006,.007)))
    CL=mat('cl',((.008,.007,.009),(.052,.044,.054)),rough=.92,scale=9,bump=1.6);CR=mat('cr',((.010,.004,.005),(.070,.020,.020)),rough=.9,scale=8,bump=1.4,crack=(1,.035,.018,3.2,3.4,.045));IR=mat('ir',((.020,.018,.021),(.155,.135,.140)),rough=.42,metal=.7,scale=10,bump=1.2);RI=mat('ri',((.040,.012,.010),(.20,.075,.055)),rough=.55,metal=.4,scale=12,bump=1.)
    HT=molten('ht',1.15,12,((.16,.002,.002),(.80,.018,.008),(1,.085,.020),(1,.46,.16)));FL=molten('fl',1.0,11,((.16,.002,.002),(.60,.008,.005),(.95,.030,.010),(1,.19,.05)));EY=mat('ey',((1,.2,.1),(1,.3,.2)),emit=(1,.13,.06,10),bump=0);WG=mat('wg',((.012,.004,.005),(.095,.018,.018)),rough=.8,scale=7,bump=1.4,crack=(1,.030,.016,2.4,2.4,.040));ST=mat('_st',((.022,.020,.022),(.135,.120,.118)),rough=.9,scale=7,bump=1.3)
WL=(((1,.84,.76),5.0),((1,.10,.07),2.8),((1,.06,.03),30,(0,.9,1.0)))
ANIM['waker1']=[('idle',8),('walk',10),('slash',11),('plunge',11),('cast',9)];ANIM['waker2']=[('idle',10),('dive',10),('cast',10),('storm',10)];ANIM['waker3']=[('idle',8),('slam',10),('roar',10),('die',8)]
LIGHT['waker1']=(*WL,96,470,440,.24);LIGHT['waker2']=(*WL,92,480,464,.20);LIGHT['waker3']=(*WL,92,480,464,.31)
def skullhead(M,jaw,i=0,big=1.,horns=0):
    k=big;blob(M,BO,(0,.0*k,.125*k),(.112*k,.140*k,.120*k),i,lump=.05);blob(M,BO,(0,.085*k,.035*k),(.078*k,.075*k,.060*k),i+1);limb(M,BO,[(-.090*k,.085*k,.140*k),(0,.135*k,.150*k),(.090*k,.085*k,.140*k)],[.024*k,.022*k,.024*k],i+2,s=7)
    for x in(-1,1):blob(M,DK,(x*.046*k,.115*k,.105*k),(.034*k,.036*k,.031*k),i+3);blob(M,EY,(x*.046*k,.142*k,.104*k),(.013*k,.010*k,.013*k),i+3);blob(M,BO,(x*.082*k,.070*k,.055*k),(.030*k,.050*k,.022*k),i+4)
    horn(M,DK,(0,.150*k,.050*k),(0,.154*k,.092*k),.017*k,2,s=4,n=3);blob(M,DK,(0,.085*k,-.005*k-.03*jaw*k),(.058*k,.060*k,.026*k+.038*jaw*k),i+5)
    J=M@T(0,.0,.02*k)@RX(-(4+30*jaw));limb(J,BO,[(-.076*k,-.01*k,.02*k),(-.068*k,.065*k,-.050*k),(0,.118*k,-.066*k),(.068*k,.065*k,-.050*k),(.076*k,-.01*k,.02*k)],[.018*k,.022*k,.028*k,.022*k,.018*k],i+6,s=7)
    for j in range(8):x=(j-3.5)*.0145*k;y=.148*k-abs(x)*.55;limb(M,BO,[(x,y,.010*k),(x,y+.002,-.016*k)],[.0075*k,.005*k],j,s=5,n=2);y=.122*k-abs(x)*.5;limb(J,BO,[(x,y,-.045*k),(x,y+.002,-.016*k)],[.0075*k,.005*k],j,s=5,n=2)
def crown(M,big,n,h,mt,hot=None,i=0):
    P=[(math.cos(g)*.128*big,-.005+math.sin(g)*.150*big,.185*big) for g in [j*2*pi/18 for j in range(19)]];limb(M,mt,P,[.022*big]*19,i,s=6,n=2)
    for j in range(n):
        g=pi/2+j*2*pi/n;t=h*(1 if j%2==0 else .62)*(1.18 if j==0 else 1);b=(math.cos(g)*.130*big,-.005+math.sin(g)*.152*big,.18*big);horn(M,mt,b,(math.cos(g)*.185*big,-.03+math.sin(g)*.20*big,(.19+t)*big),.030*big,j,bend=.05,s=5,n=6)
        if hot and j%2==0:horn(M,hot,(b[0]*.98,b[1]*.98,b[2]+.03),(math.cos(g)*.165*big,-.02+math.sin(g)*.18*big,(.19+t*.72)*big),.016*big,j,s=4,n=4)
def ribs(S,z0,w,d,n,m,i=0,op=0,hz=.075):
    limb(S,m,[(0,-.05,-.05),(0,-.07,.15),(0,-.075,z0-.10),(0,-.04,z0+.10)],[.040,.042,.044,.034],i,s=8)
    for k in range(n):
        z=z0-k*hz;q=1-.055*abs(k-1.5)
        for x in(-1,1):limb(S,m,[(x*.03,-.075,z+.02),(x*w*q,-.05,z+.02),(x*w*q*1.02,d*.55,z-.03),(x*(w*.42+op*.09),d*(1+.25*op),z-.055),(x*(.020+op*.13),d*(1.06+.5*op),z-.050)],[.018,.022,.022,.019,.012],i+k,s=7,n=4)
def flames(M,c,r,h,f,n=7,m=None,sd=0):
    for j in range(n):g=j*2*pi/n+f*.7+sd;t=h*(.55+.45*math.sin(f*1.9+j*2.3+sd));horn(M,m or FL,(c[0]+r*math.cos(g),c[1]+r*math.sin(g),c[2]-.02),(c[0]+r*.7*math.cos(g+.8),c[1]+r*.7*math.sin(g+.8),c[2]+t),r*.42,j+sd,bend=.28*math.sin(f+j),s=5,n=6)
def hand(h,m,x,cur,i=0,L=1.):
    blob(h,m,(0,.0,-.045*L),(.040*L,.028*L,.050*L),i)
    for j in range(4):y=(j-1.5)*.022*L;limb(h,m,[(y,0,-.07*L),(y*1.4,.02+.025*cur,-.13*L),(y*1.3,.03+.075*cur,-.175*L+.05*cur)],[.014*L,.013*L,.010*L],i+j,s=6);horn(h,BD,(y*1.3,.03+.07*cur,-.165*L+.05*cur),(y*1.2,.05+.11*cur,-.225*L+.08*cur),.0115*L,j,s=5,n=4)
    limb(h,m,[(-x*.035*L,0,-.03*L),(-x*.065*L,.035*L,-.07*L),(-x*.05*L,.06*L,-.11*L)],[.014*L,.013*L,.009*L],i+5,s=6)
def armbones(B,k,x,i,L=.38,F=.40,z=1.,arm=1):
    a,b,h=B['ua'+k],B['fa'+k],B['ha'+k];blob(a,BO,(0,0,0),(.045*z,.045*z,.045*z),i);limb(a,BO,[(0,0,0),(0,.005,-L*.5),(0,0,-L)],[.030*z,.024*z,.034*z],i+1,s=8);limb(b,BO,[(x*.014,0,0),(x*.022,.012,-F*.5),(x*.012,0,-F)],[.022*z,.017*z,.022*z],i+2,s=7);limb(b,BO,[(-x*.014,0,0),(-x*.022,-.012,-F*.5),(-x*.012,0,-F)],[.018*z,.015*z,.018*z],i+3,s=7)
    if arm:
        limb(b,IR,[(0,0,-F*.25),(0,0,-F*.6),(0,0,-F*.92)],[.080*z,.066*z,.058*z],i+4,s=9);[limb(b,IR,[(math.cos(g)*.080*z,math.sin(g)*.080*z,-F*u) for g in [j*2*pi/10 for j in range(11)]],[.012*z]*11,i+5,s=5,n=2) for u in(.28,.58,.88)]
        for j in range(3):horn(b,IR,(x*.05*z,-.04*z,-F*(.32+.2*j)),(x*.15*z,-.12*z,-F*(.20+.2*j)),.022*z,j,s=5,n=5)
def pauldron(a,x,i,z=1.):
    for j in range(3):rock(a,IR,(x*(.035+.012*j)*z,0,(.045-.075*j)*z),(.26*z-.03*j,.27*z-.03*j,.13*z),i+j,RY(x*(24-8*j)));horn(a,BD,(x*.10*z,-.01,(.08-.07*j)*z),(x*(.30-.02*j)*z,-.06,(.32-.12*j)*z),.036*z,j,bend=.22*x,s=6,n=7)
    blob(a,BO,(x*.05*z,.115*z,.035*z),(.052*z,.045*z,.056*z),i+3);[blob(a,DK,(x*.05*z+q*.020*z,.152*z,.040*z),(.013*z,.012*z,.013*z),i+4) for q in(-1,1)]
def sword(h,f,ang,L=1.42):
    """black iron as long as he is tall, notched, with the fire still running down the middle of it"""
    G=h@T(0,.035,-.09)@RX(ang);limb(G,CL,[(0,0,-.20),(0,0,.10)],[.024,.022],1,s=7);blob(G,BO,(0,0,-.235),(.040,.040,.045),2);limb(G,IR,[(-.23,0,.10),(-.10,0,.125),(0,0,.12),(.10,0,.125),(.23,0,.10)],[.018,.032,.046,.032,.018],3,s=7);horn(G,IR,(-.21,0,.10),(-.30,0,.21),.028,4,s=5,n=4);horn(G,IR,(.21,0,.10),(.30,0,.21),.028,5,s=5,n=4);blob(G,BO,(0,.03,.12),(.050,.045,.055),4)
    V=[];n=17
    for k in range(n):
        u=k/(n-1);w=(.088-.030*u+.018*math.sin(k*2.6)+(.020 if k%4==1 else 0))*(1 if u<.86 else (1-u)/.14+.02);z=.15+L*u;V+=[(-w,0,z),(0,.020*(1-u*.6),z+.01),(w,0,z),(0,-.020*(1-u*.6),z+.01)]
    add(G,IR,V,caps(n,4),6);limb(G,HT,[(0,0,.20),(.01,0,.60),(-.01,0,1.0),(0,0,L*.98)],[.030,.028,.024,.010],7,s=6,flat=1.1)
    for j in range(13):u=.12+.066*j;s_=1 if j%2 else -1;z=.15+L*u;horn(G,FL,(s_*.055,0,z),(s_*(.15+.05*math.sin(f*1.7+j)),-.05+.05*math.sin(f+j*2),z+.17+.06*math.sin(f*2+j)),.036,j,bend=.3*s_,s=5,n=6)
def robe(H,m,f,w,R0,R1,zt,zb,rag=.16,back=0,sway=0,split=0,i=0,hem=None):
    """what he was buried in. Folds that hang, a hem that has rotted"""
    k=60;n=15;V=[]
    for a in range(n):
        u=a/(n-1)
        for b in range(k+1):
            g=b*2*pi/k;L=zb-rag*(.5+.5*MN.noise(Vector((math.cos(g)*4,math.sin(g)*4,i+.5)))*1.9)-(.13 if b%5==0 else .05 if b%3==0 else 0)*rag*4;fold=1+(.05+.24*u)*math.sin(g*8+1.6*math.sin(g*2+i))*(.7+.5*math.sin(g*3+i))+.07*u*math.sin(g*19+w);r=(R0+(R1-R0)*u**.8)*fold;z=zt+(-L*-1-zt)*u if 0 else zt+(L-zt)*u
            V.append((math.cos(g)*r+sway*u*u*.5+.03*u*math.sin(w+g*2),math.sin(g)*r*.86-back*u*u+.03*u*math.cos(w+g*3),z))
    cloth(H,m,V,n,k+1,i)
def cape(S,m,w,wd,L,trail,i=0,rag=.2,wave=1.):
    k=34;n=17;V=[]
    for a in range(n):
        u=a/(n-1)
        for b in range(k):v=b/(k-1)*2-1;r=(.20+.10*u)*wd/.3;LL=L-rag*(.5+.5*MN.noise(Vector((v*5,i,.3)))*2.)-(rag*.8 if b%5==1 else rag*.3 if b%3==0 else 0);V.append((v*wd*(1+.35*u)+.03*u*math.sin(w+v*3),-.10-.16*(1-v*v)-trail*u*u-(.03+.05*u)*math.sin(v*15+w*.5)-.05*wave*u*math.sin(w-u*3),.10-LL*u))
    cloth(S,m,V,n,k,i)
def wing(S,x,op,fl,i=0,z=1.,mem=None,skulls=0,f=0):
    """long broken fingers, and what is stretched between them, torn"""
    R_=S@T(x*.10,-.16,.50)@RZ(-x*(34-26*op))@RY(-x*(26*fl));P0=np.array([0,0,0.]);E1=np.array([x*.52*z,-.10,.44*z]);W_=np.array([x*(.62+.34*op)*z,-.16,(.92-.10*op)*z]);limb(R_,BD,[P0,E1*.5+np.array([0,-.03,.05]),E1],[.060*z,.050*z,.050*z],i,s=8);limb(R_,BD,[E1,(E1+W_)/2+np.array([x*.03,0,.03]),W_],[.050*z,.038*z,.034*z],i+1,s=8);horn(R_,BO,W_,W_+np.array([-x*.02,.10,.26*z]),.036*z,i,bend=.2,s=6,n=6);horn(R_,BO,E1,E1+np.array([-x*.08,.05,.20*z]),.034*z,i+1,s=5,n=5)
    T_=[W_+np.array([x*(.72*op+.10)*z,-.10,-.38*z+.30*op*z]),W_+np.array([x*(.60*op+.04)*z,-.16,-.92*z]),W_+np.array([x*(.18*op-.10)*z,-.18,-1.22*z]),E1+np.array([x*-.02*z,-.16,-1.10*z]),np.array([x*.10,-.16,-.55*z])]
    F=[]
    for j,t in enumerate(T_[:4]):b=W_ if j<3 else E1;md=(b+t)/2+np.array([x*.10*z*(1 if j<2 else .4),.02,.10*z]);F.append([b,md,t]);limb(R_,BD,[b,md,t],[.026*z,.020*z,.008*z],i+2+j,s=6);horn(R_,BO,t,t+(t-md)*.22,.012*z,j,s=4,n=3)
    F.append([P0,(P0+T_[4])/2,T_[4]])
    q=lambda C,u:(1-u)**2*C[0]+2*u*(1-u)*(2*C[1]-.5*C[0]-.5*C[2])+u*u*C[2]
    for j in range(4):
        A,C=F[j],F[j+1];V=[];n=11;k=9
        for a in range(n):
            u=.06+.94*a/(n-1)
            for b in range(k):v=b/(k-1);c=q(A,u)*(1-v)+q(C,u)*v;dip=math.sin(v*pi);c=c+np.array([0,-.05*dip,(.30*z*dip*u**4)+(.05*z*(b%2)*u**6)]);V.append(c)
        cloth(R_,mem or WG,V,n,k,i+10+j)
        if skulls:
            for h_ in range(2):c=q(A,.42+.27*h_)*.5+q(C,.42+.27*h_)*.5;M=R_@T(*c)@T(0,.03,-.06)@RZ(x*10)@RY(x*(8*h_-6));skullhead(M,.8,i+j,.62)
    for j in range(5):b=E1+(W_-E1)*(j/4);horn(R_,FL,b,b+np.array([x*.05*math.sin(f+j),-.05,.20*z+.06*math.sin(f*1.7+j*2)]),.034*z,j,bend=.25*math.sin(f+j),s=5,n=6)
def waker(f):
    ph=int(WHO[-1]);a,u=act(f,ANIM[WHO]);w=2*pi*u;s,c=math.sin(w),math.cos(w);jaw=.15;fire=1.;op=.55;fl=0;E=np.eye(4)
    if ph==1:
        D=dict(neck=.66,ny=.05,shw=.27,shz=.56,ua=.38,fa=.40,abd=16,elb=20,hw=.10,th=.52,sh=.54,spr=5,hf=4,kn=8,lean=6,ank=.05);sa=100;back=.05;sw=0;tr=.10
        if a=='idle':q=dict(bob=-.012*s,lean=2*s,arr=-8+3*math.sin(w+.6),abr=10,elr=4,arl=38+4*math.sin(w+.3),ell=52,abl=8,nod=3*math.sin(w+1),look=6*math.sin(w+.4));sa=112+3*s
        elif a=='walk':q=dict(hlr=24*s,hll=-24*s,knr=6+28*max(0,c),knl=6+28*max(0,-c),arr=-18-8*s,abr=12,elr=6,arl=30+12*s,ell=44,twist=9*s,sway=4*c,bob=.028*abs(c)-.01,lean=8,look=-6*s);back=.20;tr=.34;sw=.10*s;sa=118
        elif a=='slash':# the sword goes far back, and then all the way round
            q=keys(u,[(0,dict(arr=-8,abr=10)),(.36,dict(arr=62,abr=72,elr=34,twist=-62,yaw=-14,lean=-4,arl=50,ell=40,sway=-6,hlr=-16,hll=18)),(.48,dict(arr=66,abr=78,elr=36,twist=-70,yaw=-18,lean=-6,arl=54,ell=44,sway=-8,hlr=-18,hll=20)),(.62,dict(arr=84,abr=6,elr=-14,twist=46,yaw=10,lean=22,arl=-20,ell=20,bob=-.10,hlr=26,hll=-22,knr=20)),(.76,dict(arr=74,abr=-34,elr=-6,twist=74,yaw=16,lean=20,arl=-30,ell=24,bob=-.10,hlr=26,hll=-24,knr=20)),(1,dict(arr=4,abr=6,twist=8,lean=4))]);sa=keys(u,[(0,dict(z=112)),(.4,dict(z=62)),(.6,dict(z=8)),(.8,dict(z=16)),(1,dict(z=110))])['z'];back=.14;tr=.30;jaw=.9 if .4<u<.8 else .2
        elif a=='plunge':# both hands on it, point down, into the ground
            q=keys(u,[(0,{}),(.36,dict(arr=142,abr=-20,elr=40,arl=146,abl=-24,ell=46,lean=-20,nod=-10,bob=.06)),(.48,dict(arr=150,abr=-20,elr=38,arl=152,abl=-24,ell=44,lean=-24,nod=-14,bob=.09)),(.62,dict(arr=62,abr=-26,elr=34,arl=62,abl=-28,ell=38,lean=30,bob=-.24,hlr=46,hll=12,knr=62,knl=66,nod=-16)),(.86,dict(arr=62,abr=-26,elr=34,arl=62,abl=-28,ell=38,lean=28,bob=-.23,hlr=44,hll=12,knr=60,knl=64,nod=-24)),(1,dict(arr=20,arl=30,lean=8,bob=-.06,hlr=10,knr=16,knl=12))]);sa=keys(u,[(0,dict(z=110)),(.30,dict(z=196)),(.62,dict(z=170)),(.86,dict(z=170)),(1,dict(z=116))])['z'];jaw=.8 if u>.4 else .2;fire=.2 if .2<u<.9 else 1
        else:# the left hand goes up, and the dead go up with it
            q=keys(u,[(0,dict(arl=38,ell=52)),(.30,dict(arl=20,ell=80,abl=-16,lean=14,nod=14,twist=-12)),(.52,dict(arl=152,ell=16,abl=14,lean=-14,nod=-18,twist=14,arr=-16,abr=22,bob=.05)),(.82,dict(arl=148,ell=20,abl=12,lean=-12,nod=-16,twist=12,arr=-14,abr=20,bob=.04)),(1,dict(arl=38,ell=52))]);jaw=.9 if u>.4 else .2;fire=1+1.1*max(0,1-abs(u-.6)*3)
        q.setdefault('ell',30);B=rig(q,D);S=B['tor'];H=B['hip']
        for k,x in(('r',1),('l',-1)):
            t,n,ft=B['th'+k],B['sh'+k],B['ft'+k];limb(t,BO,[(0,0,0),(0,.01,-.26),(0,0,-.52)],[.042,.030,.044],1,s=7);limb(n,BO,[(0,0,0),(0,0,-.27),(0,0,-.54)],[.036,.024,.028],2,s=7);limb(n,IR,[(0,.0,-.10),(0,-.01,-.30),(0,0,-.50)],[.066,.070,.056],3,s=9);horn(n,IR,(0,.05,.0),(0,.13,.12),.040,4,s=5,n=5);limb(ft,IR,[(0,-.07,-.01),(0,.04,.0),(0,.15,-.03)],[.055,.060,.034],5,s=8)
        robe(H,CR,f,w,.15,.36,.06,-1.03,.20,back,sw,i=1);robe(H,CL,f,w+1,.165,.40,.07,-.94,.42,back,sw,i=3);robe(H,CL,f,w+2,.180,.35,.08,-.50,.30,back*.5,sw*.5,i=2);cape(S@T(0,0,.60),CL,w,.30,1.52,tr,3,.34)
        blob(H,BO,(0,.0,.03),(.155,.10,.075),6,lump=.1);skullhead(H@T(0,.115,.0)@RX(8),.3,7,.62);[limb(E,RI,[(H@np.array([x*.15,.11,.03,1]))[:3],(H@np.array([x*.10,.21,-.17-.05*j,1]))[:3],(H@np.array([-x*.02,.22,-.25-.09*j,1]))[:3]],[.011]*3,8+j,s=5) for x in(-1,1) for j in range(2)]
        for j in range(6):g=(j-2.5)*.36;p0=(math.sin(g)*.19,math.cos(g)*.15,.0);limb(H,IR,[p0,(p0[0]*1.18,p0[1]*1.35,-.15),(p0[0]*1.24,p0[1]*1.42,-.30)],[.048,.054,.016],10+j,s=6,flat=.35)
        ribs(S,.47,.165,.135,6,BO,12);blob(S,HT,(0,.02,.34),(.060,.050,.085),18,lump=.3);limb(S,BO,[(-.27,-.01,.56),(-.10,.08,.555),(0,.10,.53),(.10,.08,.555),(.27,-.01,.56)],[.022,.021,.024,.021,.022],19,s=7);limb(S,BO,[(0,-.04,.55),(0,.0,.64),(0,.02,.70)],[.034,.032,.034],20,s=7)
        blob(S,CL,(0,-.10,.52),(.27,.12,.16),21,lump=.2)
        for k,x in(('r',1),('l',-1)):armbones(B,k,x,22);pauldron(B['ua'+k],x,24);hand(B['ha'+k],BO,x,1. if k=='r' else .25,28)
        sword(B['har'],f,sa)
        h=B['hal'];C=(h@np.array([0,.05,-.20,1]))[:3];blob(E@T(*C),HT,(0,0,0),(.055*fire,.055*fire,.06*fire),30,lump=.3);flames(E,C,.075*fire,.34*fire,f,9);flames(E,C+np.array([0,0,.05]),.045*fire,.48*fire,f+2,6,HT,3)
        M=B['head']@T(0,.02,.0);skullhead(M,jaw,31);crown(M,1.0,9,.30,IR,HT,34)
        # the hood lies on his shoulders and up round the back of the skull
        k_=17;n_=7;V=[]
        for r_ in range(n_):
            v=r_/(n_-1)
            for b_ in range(k_):g=-pi*.10+(b_/(k_-1))*pi*1.20+pi;R_=.150+.10*v**1.6;V.append((math.cos(g)*R_,math.sin(g)*(R_+.03)-.015,.215-.34*v+.02*math.sin(b_*1.9)*v))
        cloth(M,CL,V,n_,k_,40)
    elif ph==2:
        D=dict(neck=.68,ny=.06,shw=.29,shz=.57,ua=.40,fa=.42,abd=24,elb=30,hw=.10,th=.5,sh=.5,spr=5,hf=4,kn=8,lean=8,ank=.05);q=dict();lift=.30;tl=.10;fire=1.
        if a=='idle':fl=math.sin(w);op=.62;q=dict(arr=26+5*s,arl=26+5*math.sin(w+.7),elr=34,ell=34,lean=3*math.sin(w+.5),nod=4*math.sin(w+1),look=6*math.sin(w));lift=.30+.07*math.sin(w+2.2);tl=.14+.05*s
        elif a=='dive':q=keys(u,[(0,dict(arr=26,arl=26,elr=34,ell=34,z=.30,op=.62,fl=0)),(.32,dict(arr=150,arl=150,abr=20,abl=20,elr=46,ell=46,lean=-30,nod=-20,z=.55,op=1.05,fl=1.1)),(.46,dict(arr=158,arl=158,abr=22,abl=22,elr=46,ell=46,lean=-34,nod=-24,z=.60,op=1.05,fl=1.2)),(.62,dict(arr=50,arl=50,abr=-20,abl=-20,elr=-10,ell=-10,lean=46,nod=-20,z=.08,op=.35,fl=-1.)),(.78,dict(arr=40,arl=40,abr=-14,abl=-14,lean=40,nod=-24,z=.08,op=.42,fl=-.7)),(1,dict(arr=26,arl=26,elr=34,ell=34,z=.30,op=.62,fl=0))]);jaw=.95 if .35<u<.9 else .2
        elif a=='cast':q=keys(u,[(0,dict(arr=26,arl=26,elr=34,ell=34,z=.30,op=.62)),(.34,dict(arr=60,arl=60,elr=84,ell=84,abr=-26,abl=-26,lean=20,nod=20,z=.24,op=.22,fl=-.4)),(.54,dict(arr=74,arl=74,abr=58,abl=58,elr=6,ell=6,lean=-16,nod=-16,z=.44,op=1.1,fl=.5)),(.84,dict(arr=70,arl=70,abr=54,abl=54,elr=8,ell=8,lean=-14,nod=-14,z=.42,op=1.05,fl=.3)),(1,dict(arr=26,arl=26,elr=34,ell=34,z=.30,op=.62))]);jaw=.9 if u>.45 else .2;fire=1+.9*max(0,1-abs(u-.55)*3)
        else:q=keys(u,[(0,dict(arr=26,arl=26,elr=34,ell=34,z=.30,op=.62)),(.36,dict(arr=130,arl=130,elr=30,ell=30,abr=30,abl=30,lean=-22,nod=-26,z=.52,op=.9,fl=1.2)),(.55,dict(arr=172,arl=172,elr=10,ell=10,abr=6,abl=6,lean=-26,nod=-34,z=.60,op=1.1,fl=.2)),(.85,dict(arr=168,arl=168,elr=12,ell=12,abr=8,abl=8,lean=-24,nod=-32,z=.58,op=1.1,fl=.5)),(1,dict(arr=26,arl=26,elr=34,ell=34,z=.30,op=.62))]);jaw=1. if u>.4 else .2;fire=1+1.2*max(0,1-abs(u-.62)*3)
        lift=q.pop('z',lift);op=q.pop('op',op);fl=q.pop('fl',fl);q['hipz']=.96+lift;B=rig(q,D);S=B['tor'];H=B['hip'];tl+=.004*q.get('lean',0)
        robe(H,CR,f,w,.17,.46,.08,-1.12,.30,tl*1.6,.05*s,i=1);robe(H,CR,f,w+1,.18,.36,.10,-.66,.30,tl,.03*s,i=2);robe(H,CL,f,w+2,.19,.28,.12,-.34,.22,tl*.4,0,i=3)
        for j in range(12):g=j*2*pi/12+.2;r=.36+.05*math.sin(j*3);zz=-.55-.12*(j%3);horn(H,FL,(math.cos(g)*r,math.sin(g)*r*.86-tl*.8,zz),(math.cos(g)*(r+.10),math.sin(g)*(r+.08)*.86-tl,zz-.34-.08*math.sin(f+j)),.040,j,bend=.25*math.sin(f+j*2),s=5,n=6)
        ribs(S,.48,.180,.15,6,BO,12,op=.35 if jaw>.5 else .15);blob(S,HT,(0,.07,.36),(.085,.080,.105),18,lump=.3);limb(S,BO,[(-.29,-.01,.57),(-.10,.08,.565),(0,.10,.54),(.10,.08,.565),(.29,-.01,.57)],[.024,.022,.026,.022,.024],19,s=7);limb(S,BO,[(0,-.04,.55),(0,.02,.70)],[.036,.036],20,s=7);blob(S,CR,(0,-.12,.48),(.24,.11,.22),21,lump=.2)
        for k,x in(('r',1),('l',-1)):
            armbones(B,k,x,22,.40,.42,1.1);pauldron(B['ua'+k],x,24,1.12);h=B['ha'+k];hand(h,BO,x,.3,28,1.25);C=(h@np.array([0,.06,-.16,1]))[:3];blob(E@T(*C),HT,(0,0,0),(.06*fire,.06*fire,.065*fire),30,lump=.3);flames(E,C,.08*fire,.32*fire,f+x,8);flames(E,C+np.array([0,0,.05]),.05*fire,.44*fire,f+2+x,5,HT,3);wing(S,x,op,fl,32,1.12,f=f)
        M=B['head'];skullhead(M,jaw,50,1.08);crown(M,1.08,9,.30,IR,HT,54)
        G=B['head']@T(0,-.16,.20)@RZ(f*0);P=[(math.cos(g)*.36,0,math.sin(g)*.36) for g in [j*2*pi/36 for j in range(37)]];limb(G,IR,P,[.024]*37,56,s=6,n=2);limb(G,HT,[(p_[0]*.92,.0,p_[2]*.92) for p_ in P],[.012]*37,57,s=5,n=2)
        for j in range(16):g=j*2*pi/16;horn(G,IR,(math.cos(g)*.35,0,math.sin(g)*.35),(math.cos(g)*(.50+.06*(j%2)),0,math.sin(g)*(.50+.06*(j%2))),.022,j,s=5,n=4)
    else:# he does not walk any more. He stands in the grave to the waist, and it goes where he goes
        D=dict(neck=.80,ny=.14,shw=.44,shz=.68,ua=.52,fa=.54,abd=26,elb=34,hw=.2,th=.5,sh=.5,spr=5,hf=4,kn=8,lean=14,ank=.05);op=.80;die=0;hz=.42
        if a=='idle':q=dict(lean=4*s,arr=20+4*s,arl=20+4*math.sin(w+.8),abr=8,abl=8,elr=6,ell=6,nod=5*math.sin(w+1),look=8*math.sin(w),twist=4*math.sin(w+.5));fl=.45*math.sin(w);br=.3+.2*s;jaw=.45+.2*s
        elif a=='slam':q=keys(u,[(0,dict(arr=20,arl=20,abr=8,abl=8,elr=6,ell=6,op=.8,fl=0,br=.3)),(.36,dict(arr=160,arl=160,elr=34,ell=34,lean=-30,nod=-20,op=1.1,fl=.9,br=.7)),(.48,dict(arr=168,arl=168,elr=30,ell=30,lean=-34,nod=-26,op=1.12,fl=1.,br=.8)),(.62,dict(arr=70,arl=70,abr=-10,abl=-10,elr=-24,ell=-24,lean=52,nod=-20,op=.55,fl=-.8,br=.5)),(.82,dict(arr=64,arl=64,abr=-8,abl=-8,elr=-20,ell=-20,lean=48,nod=-26,op=.6,fl=-.6,br=.5)),(1,dict(arr=20,arl=20,abr=8,abl=8,elr=6,ell=6,op=.8,fl=0,br=.3))]);jaw=.95
        elif a=='roar':q=keys(u,[(0,dict(arr=20,arl=20,abr=8,abl=8,elr=6,ell=6,op=.8,br=.3)),(.32,dict(arr=54,arl=54,elr=80,ell=80,abr=-24,abl=-24,lean=30,nod=26,op=.35,fl=-.5,br=0)),(.52,dict(arr=-10,arl=-10,elr=24,ell=24,abr=62,abl=62,lean=-26,nod=-34,op=1.15,fl=.6,br=1.5)),(.86,dict(arr=-6,arl=-6,elr=26,ell=26,abr=58,abl=58,lean=-22,nod=-30,op=1.12,fl=.4,br=1.4)),(1,dict(arr=20,arl=20,abr=8,abl=8,elr=6,ell=6,op=.8,br=.3))]);jaw=1.15 if .4<u<.95 else .3
        else:q=keys(u,[(0,dict(arr=60,arl=70,abr=50,abl=50,elr=30,ell=30,lean=-30,nod=-36,op=1.1,fl=.8,br=1.6,hz=.42)),(.30,dict(arr=130,arl=110,abr=20,abl=30,elr=30,ell=40,lean=-16,nod=-30,op=.9,fl=1.,br=1.8,hz=.30,twist=12)),(.62,dict(arr=96,arl=84,abr=14,abl=20,elr=-10,ell=10,lean=40,nod=10,op=.4,fl=-.6,br=1.,hz=-.05,twist=-8)),(1,dict(arr=120,arl=60,abr=30,abl=30,elr=-10,ell=10,lean=64,nod=30,op=.15,fl=-1.2,br=.2,hz=-.62,twist=-14))]);jaw=1.2;hz=q.pop('hz')
        op=q.pop('op',op);fl=q.pop('fl',fl);br=q.pop('br',.3 if a!='idle' else br);q['hipz']=hz;B=rig(q,D);S=B['tor'];H=B['hip']
        # the grave
        g0=random.Random(9)
        for j in range(15):
            g=j*2*pi/15;r=.62+.10*g0.random();b_=(math.cos(g)*r,math.sin(g)*r*.80,-.08);horn(E,ST,b_,(b_[0]*(1.22+.2*g0.random()),b_[1]*1.2,.20+.26*g0.random()),.15,j,bend=.1,s=5,n=5)
            if j%2:horn(E,FL,(b_[0]*.80,b_[1]*.80,-.05),(b_[0]*.84,b_[1]*.84,.34+.14*math.sin(f*1.7+j*2)),.085,j,bend=.3*math.sin(f+j),s=5,n=6)
        for x,y,r_ in((-.92,.10,14),(.90,-.02,-12),(-.62,-.50,20),(.66,-.52,-16)):
            G=T(x,y,-.04)@RY(-r_)@RX(-6);V=[(p_[0]*.15,d_,p_[1]*.46) for d_ in(-.045,.045) for p_ in [(-1,0),(-1,.66),(-.72,.90),(0,1.04),(.72,.90),(1,.66),(1,0)]];add(G,ST,V,[tuple(range(7)),tuple(range(7,14))[::-1]]+[(i_,(i_+1)%7,(i_+1)%7+7,i_+7) for i_ in range(7)],int(x*9)+20);add(G@T(0,.05,.28),HT,[(-.012,0,-.12),(.012,0,-.12),(.012,0,.10),(-.012,0,.10),(-.07,0,.02),(.07,0,.02),(.07,0,.045),(-.07,0,.045)],[(0,1,2,3),(4,5,6,7)],3)
        for j in range(5):G=T(.52*math.cos(j*1.35+.4),.46*math.sin(j*1.35+.4),.05)@RZ(math.degrees(j*1.35-1.2));skullhead(G,.4,60+j,.62)
        blob(E,HT,(0,0,-.06),(.60,.48,.10),59,lump=.3)
        limb(H,BD,[(0,-.05,-.30),(0,-.06,-.05),(0,-.06,.25)],[.075,.070,.065],1,s=9);robe(H,CR,f,w,.25,.42,.16,-.42,.22,0,0,i=2)
        ribs(S,.58,.27,.22,7,BO,12,op=.25+br,hz=.082);blob(S,HT,(0,.10,.38),(.125+.05*br,.115+.02*br,.165+.05*br),20,lump=.3);limb(S,BO,[(-.44,-.02,.70),(-.16,.10,.69),(0,.13,.66),(.16,.10,.69),(.44,-.02,.70)],[.040,.034,.040,.034,.040],21,s=8);limb(S,BO,[(0,-.05,.66),(0,.05,.78),(0,.10,.84)],[.055,.05,.05],22,s=8);blob(S,CR,(0,-.16,.52),(.38,.15,.28),23,lump=.25)
        if br>.8:flames(S,(0,.24,.36),.10,.42,f,8,HT)
        for k in range(7):g=(k-3)*.36;horn(S,BD,(math.sin(g)*.34,-.20,.62-.05*abs(k-3)),(math.sin(g)*.62,-.42,.98-.09*abs(k-3)),.070,k,bend=.12,s=6,n=7)
        for k,x in(('r',1),('l',-1)):armbones(B,k,x,26,.52,.54,1.75);pauldron(B['ua'+k],x,30,1.65);hand(B['ha'+k],BO,x,.55,34,1.9);wing(S@T(0,-.04,.10),x,op,fl,40,1.28,skulls=a!='die' or u<.6,f=f)
        M=B['head'];skullhead(M,jaw,70,1.62,1);crown(M,1.62,9,.24,BD,HT,74)
        for x in(-1,1):horn(M,BD,(x*.15,-.02,.26),(x*.52,.02,.66),.085,75,bend=.45*x,side=(0,1,0),s=8,n=12,rings=.10);horn(M,BD,(x*.18,-.03,.16),(x*.46,-.02,.30),.055,76,bend=.25*x,side=(0,1,0),s=6,n=8)
        flames(M,(0,-.05,.34),.14,.40,f,9)
for k in(1,2,3):MAKE['waker%d'%k]=waker
