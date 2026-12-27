# those the Necromancer raises: a hound of raw sinew and bone, a dead sorcerer, and a giant of grave mud. frames: 2 idle, 8 walk, 3 attack
G4=((.004,.03,.018),(.01,.20,.10),(.06,.62,.30),(.42,1,.66))
for n in('a_hound','a_mage','a_mud'):ANIM[n]=[('idle',2),('walk',8),('atk',3)]
if WHO.startswith('a_'):
    BO=mat('bo',((.085,.060,.040),(.50,.41,.29)),rough=.6,scale=11,bump=1.3);BD=mat('bd',((.030,.020,.014),(.22,.165,.11)),rough=.7,scale=10,bump=1.3);DK=mat('dk',((.004,.003,.003),(.012,.008,.007)))
    EY=mat('ey',((.3,1,.6),(.5,1,.7)),emit=(.16,1,.45,9),bump=0);HT=molten('ht',1.2,12,G4);FL=molten('fl',1.1,11,G4);LV=molten('lv',1.0,11,G4);IR=mat('ir',((.020,.018,.018),(.13,.115,.105)),rough=.5,metal=.6,scale=10,bump=1.2);TT=mat('tt',((.42,.34,.22),(.75,.66,.46)),rough=.35,bump=.2)
if WHO=='a_hound':SK=mat('sk',((.012,.005,.005),(.105,.024,.020)),rough=.55,scale=9,bump=1.9,coat=.12);RD=BO
LIGHT['a_hound']=(((1,.90,.78),4.8),((.25,1,.55),1.9),((.15,1,.45),13,(0,.4,.35)),100,290,232,.27)
_s=open(here+'/bodies.py').read();_s=_s[_s.index('def hound(f):'):_s.index("MAKE['hound']=hound")]
# the cinder hound's bones, starved: a bare skull, a waist of nothing, a back full of spikes, and a tail of bone
for _a,_b in(('def hound(','def _gh('),('blob(h,SK,','blob(h,BO,'),('limb(h,SK,','limb(h,BO,'),('limb(J,SK,','limb(J,BO,'),('[.125,.150,.155,.215,.150]','[.115,.095,.080,.185,.135]'),('(.40 if 1<i<5 else .33)','(.56 if 1<i<5 else .42)'),('.050-.002*i,i,s=5','.046-.002*i,i,s=5'),('op=.10+','op=.30+'),('limb(M,SK,P,[.055,.042,.032,.024]','limb(M,BO,P,[.040,.032,.024,.014]'),("blob(M,LV,P[-1],(.045,.050,.055),30);horn(M,LV,P[-1],(P[-1][0],P[-1][1]-.06,P[-1][2]+.18),.045,31,s=6)","[blob(M,BO,[(x+y)/2 for x,y in zip(P[j],P[j+1])],(.040,.034,.040),30+j) for j in range(3)];blob(M,LV,(0,.16,.02),(.13,.13,.13),34,lump=.3)"),("(s_*.13,-.20,.24),.044","(s_*.17,-.26,.34),.050"),("(s_*.19,-.16,.03),.034","(s_*.26,-.18,.10),.042"),("-.080-.034*(i==3)),.013","-.095-.055*(i==3)),.016"),(".050+.026*(i==3)),.011",".065+.045*(i==3)),.014")):
    assert _a in _s,_a;_s=_s.replace(_a,_b)
exec(_s)
def a_hound(f):
    _gh(f*2 if f<2 else 4+(f-2)*.75 if f<10 else f)
if WHO=='a_mage':
    CL=mat('cl',((.006,.007,.008),(.050,.052,.050)),rough=.92,scale=9,bump=1.6);CR=mat('cr',((.010,.012,.008),(.080,.085,.050)),rough=.9,scale=8,bump=1.5)
LIGHT['a_mage']=(((1,.88,.76),5.0),((.22,1,.55),2.4),((.12,1,.45),16,(.3,.8,.9)),104,320,372,.16)
def a_mage(f):
    a,u=act(f,ANIM['a_mage']);w=2*pi*u;s,c=math.sin(w),math.cos(w);jaw=.25;E=np.eye(4);back=.04;fire=1.
    D=dict(neck=.50,ny=.12,shw=.20,shz=.44,ua=.30,fa=.32,abd=12,elb=30,hw=.09,th=.40,sh=.42,spr=5,hf=4,kn=8,lean=22,ank=.05);sa=0
    if a=='idle':k=1 if f else -1;q=dict(bob=.012*k,arr=30+3*k,elr=44,arl=34-3*k,ell=50,nod=-8+3*k)
    elif a=='walk':q=dict(hlr=22*s,hll=-22*s,knr=6+26*max(0,c),knl=6+26*max(0,-c),arr=30-6*s,elr=44,arl=30+12*s,ell=50,twist=7*s,sway=4*c,bob=.02*abs(c),nod=-8);back=.14
    else:i=f-10;q=[dict(arr=118,elr=26,arl=96,ell=40,lean=-22,nod=-20,bob=.04),dict(arr=78,elr=2,arl=70,ell=10,lean=16,twist=14,nod=-14,hlr=22,hll=-18,knr=20),dict(arr=48,elr=30,arl=46,ell=40,lean=6,nod=-8,hlr=8)][i];jaw=[.5,1,.4][i];fire=[1.5,1.9,.8][i];sa=[-10,34,8][i];back=[.02,.20,.10][i]
    B=rig(q,D);S=B['tor'];H=B['hip']
    for k in 'rl':
        t,n,ft=B['th'+k],B['sh'+k],B['ft'+k];limb(t,BO,[(0,0,0),(0,.01,-.20),(0,0,-.40)],[.034,.025,.034],1,s=7);limb(n,BO,[(0,0,0),(0,0,-.21),(0,0,-.42)],[.030,.020,.024],2,s=7);limb(ft,BO,[(0,-.05,-.01),(0,.04,-.01),(0,.13,-.035)],[.034,.034,.018],3,s=7)
    robe(H,CR,f,w,.13,.26,.05,-.70,.26,back,.05*s,i=1);robe(H,CL,f,w+1,.145,.30,.06,-.52,.40,back,.05*s,i=3);cape(S@T(0,0,.46),CL,w,.24,1.02,back,3,.34)
    blob(H,BO,(0,0,.02),(.12,.08,.06),4,lump=.1);ribs(S,.37,.135,.115,5,BO,8,hz=.066);blob(S,HT,(0,.02,.27),(.045,.04,.07),9,lump=.3)
    for x in(-1,1):blob(S,CL,(x*.18,-.02,.45),(.10,.09,.07),10,lump=.35);horn(S,BO,(x*.19,-.05,.47),(x*.34,-.14,.66),.032,11,bend=.25*x,s=6,n=7);horn(S,BO,(x*.14,-.08,.47),(x*.22,-.20,.70),.028,12,bend=.2*x,s=6,n=7)
    limb(S,BO,[(0,-.05,.42),(0,.03,.49),(0,.09,.53)],[.030,.028,.030],13,s=7)
    for k,x in(('r',1),('l',-1)):
        armbones(B,k,x,14,.30,.32,.92,0);hand(B['ha'+k],BO,x,1. if k=='r' else .1,18,1.05)
        limb(B['ua'+k],CL,[(0,0,.03),(0,-.02,-.14),(0,-.03,-.30)],[.070,.062,.070],20,s=10);robe(B['fa'+k],CL,f,w,.055,.115,.02,-.20,.22,.03,0,i=5+(x>0))
    M=B['head']@T(0,.04,.02);skullhead(M,jaw,30,1.02)
    for x in(-1,1):horn(M,BD,(x*.085,.02,.19),(x*.20,-.10,.36),.034,31,bend=.35*x,s=6,n=8,rings=.08)
    # the hood hangs off the back of the skull, torn
    V=[]
    for r in range(9):
        t=r/8
        for b in range(25):g=math.radians(-40+260*b/24);rr=.150+.012*math.sin(b*2.1)+.05*t;V.append((math.cos(g)*rr,-.03-.17*t-.02*math.sin(g*5)*t,.125+math.sin(g)*(rr+.01)-.10*t*t))
    cloth(M,CL,V,9,25,32)
    # the staff: a spine, with a horned skull on it, burning
    G=B['har']@T(0,.03,-.09)@RX(-(q.get('arr',0)+D['elb']+q.get('elr',0))+D['lean']*.3+sa+q.get('lean',0)*0);limb(G,BD,[(0,0,-.62),(.015,0,-.2),(-.01,0,.2),(0,0,.52)],[.020,.026,.024,.028],40,s=7)
    for j in range(7):blob(G,BO,(0,0,-.05+.085*j),(.036,.036,.022),41+j)
    K=G@T(0,0,.56);skullhead(K,.6,50,.78)
    for x in(-1,1):horn(K,BO,(x*.06,0,.14),(x*.22,-.02,.26),.030,51,bend=.5*x,s=6,n=8)
    C=(K@np.array([0,0,.20,1]))[:3];flames(E,C,.055*fire,.26*fire,f,8);flames(E,C,.03*fire,.36*fire,f+2,5,HT,3)
    h=B['hal'];C=(h@np.array([0,.05,-.16,1]))[:3];blob(E@T(*C),HT,(0,0,0),(.036*fire,)*3,52,lump=.3);flames(E,C,.040*fire,.18*fire,f+1,6)
if WHO=='a_mud':
    MU=mat('mu',((.016,.010,.006),(.115,.070,.038)),rough=.34,scale=5,bump=1.9,coat=.55);MD=mat('md',((.010,.007,.005),(.060,.042,.026)),rough=.55,scale=9,bump=1.8,coat=.2);RT=mat('rt',((.03,.022,.014),(.13,.09,.055)),rough=.8,scale=14,bump=1.4);MS=mat('ms',((.012,.018,.006),(.055,.075,.022)),rough=.9,scale=16,bump=2.)
LIGHT['a_mud']=(((1,.90,.78),5.2),((.45,.75,.60),1.7),((.15,1,.45),7,(0,.8,.9)),88,290,290,.22)
def a_mud(f):
    a,u=act(f,ANIM['a_mud']);w=2*pi*u
    D=dict(neck=.60,ny=.27,shw=.47,shz=.50,ua=.44,fa=.46,abd=17,elb=24,hw=.20,th=.28,sh=.30,spr=9,hf=10,kn=18,lean=20,ank=.07)
    if a=='idle':k=1 if f else -1;q=dict(bob=.014*k,lean=2*k,arr=4*k,arl=-3*k,nod=3*k)
    elif a=='walk':q=gait((f-2)*6/8,st=24,arm=18,kn=30,bob=.03,tw=11,sway=7)
    else:q=[dict(arr=154,arl=150,elr=30,ell=30,lean=-24,abr=-6,abl=-6,nod=-18),dict(arr=64,arl=60,elr=-16,ell=-16,lean=36,abr=-10,abl=-10,bob=-.12,hlr=12,hll=12,knr=20,knl=20),dict(arr=48,arl=46,elr=-6,ell=-6,lean=26,abr=-8,abl=-8,bob=-.08,hlr=8,hll=8,knr=14,knl=14)][f-10]
    B=rig(q,D);S=B['tor'];E=np.eye(4);g=random.Random(5)
    B2=lambda M,m,c,r,i,l=.42:blob(M,m,c,r,i,lump=l,n=20,s=30)
    B2(S,MU,(0,.02,.32),(.42,.32,.42),1);B2(S,MU,(-.27,-.05,.50),(.27,.27,.25),2);B2(S,MU,(.28,-.06,.48),(.29,.28,.26),3);B2(S,MD,(0,-.18,.46),(.40,.24,.30),4,.5);B2(B['hip'],MU,(0,.02,-.02),(.32,.27,.23),5);B2(S,MU,(0,.20,.10),(.28,.20,.20),6)
    B2(S,MS,(-.16,-.24,.68),(.24,.18,.10),7,.7);B2(S,MS,(.30,-.10,.70),(.18,.17,.08),8,.7)
    # what the grave gave up along with the mud: ribs in the open chest, a skull, long bones, roots
    ribs(S@T(0,.17,.05),.38,.20,.13,4,BO,10,hz=.085);blob(S,LV,(0,.28,.32),(.07,.05,.10),11,lump=.4);skullhead(S@T(.29,.13,.46)@RY(28)@RX(-10),.7,12,.86);skullhead(S@T(-.24,-.30,.42)@RZ(170)@RX(-14),.5,13,.80)
    for k,(p0,p1,r) in enumerate((((-.30,-.12,.60),(-.52,-.30,.98),.040),((.10,-.26,.62),(.18,-.52,.96),.042),((-.06,-.28,.60),(-.16,-.60,.86),.036),((.40,-.12,.58),(.62,-.26,.86),.036))):limb(S,BO,[p0,[(x+y)/2+.02 for x,y in zip(p0,p1)],p1],[r,r*.8,r*1.1],14+k,s=7);blob(S,BO,p1,(r*1.5,r*1.3,r*1.2),15+k)
    for k in range(7):a0=g.uniform(-2.6,2.6);x,y=math.sin(a0)*.36,.02+math.cos(a0)*.28;limb(S,RT,[(x*.8,y*.8,.55-.05*k),(x*1.12,y*1.12,.34-.04*k),(x*1.02,y*1.1,.10-.05*k),(x*1.2,y*1.2,-.10-.05*k)],[.026,.022,.016,.007],20+k,s=6)
    M=B['head'];B2(M,MU,(0,0,.07),(.20,.20,.19),30,.35);B2(M,MU,(0,.13,.15),(.18,.10,.06),31,.35);B2(M,MU,(0,.10,-.07),(.15,.13,.07),32,.4);blob(M,DK,(0,.185,.015),(.10,.045,.045+(.03 if f==11 else 0)),33,lump=.2)
    for x in(-1,1):blob(M,DK,(x*.075,.178,.100),(.046,.036,.036),34);blob(M,EY,(x*.075,.205,.098),(.021,.014,.019),35)
    for j in range(5):x=(j-2)*.034;horn(M,TT,(x,.205-abs(x)*.4,.045),(x*1.05,.215-abs(x)*.4,-.012-.012*(j%2)),.014,j,s=4,n=3)
    for x in(-1,1):limb(M,RT,[(x*.10,-.02,.20),(x*.20,-.08,.30),(x*.24,-.14,.42),(x*.33,-.15,.47)],[.034,.026,.017,.006],36,s=6);limb(M,RT,[(x*.20,-.08,.30),(x*.31,-.03,.34),(x*.36,-.04,.43)],[.018,.013,.005],37,s=5)
    def drip(M,c,L,r,i):limb(M,MU,[c,(c[0]+.01,c[1],c[2]-L*.6),(c[0],c[1],c[2]-L)],[r,r*.62,r*.8],i,s=7)
    for x,k in((1,'r'),(-1,'l')):
        a_,b,h=B['ua'+k],B['fa'+k],B['ha'+k];B2(a_,MU,(x*.03,0,-.02),(.21,.21,.22),40+(x>0));limb(a_,MU,[(0,0,0),(0,0,-.22),(0,0,-.44)],[.15,.125,.135],42,s=14);B2(b,MU,(0,.02,-.26),(.18,.19,.27),43+(x>0));limb(b,BO,[(x*.13,.10,-.05),(x*.17,.13,-.24),(x*.12,.12,-.42)],[.026,.020,.028],45,s=6);B2(h,MU,(0,.05,-.08),(.22,.22,.19),46+(x>0))
        for j in range(4):y=(j-1.5)*.095;limb(h,MU,[(y,.12,-.12),(y*1.2,.20,-.22),(y*1.15,.19,-.32)],[.056,.046,.030],48+j,s=8);horn(h,BO,(y*1.15,.19,-.29),(y*1.1,.17,-.42),.024,j,s=5,n=5)
        for j in range(4):drip(b,(x*(.02+.05*j),-.12+.05*j,-.34),.16+.05*(j%2),.030,52+j)
        limb(a_,RT,[(x*.14,.08,.08),(x*.18,.12,-.14),(x*.10,.15,-.34)],[.022,.018,.010],56,s=6)
        t,n,ft=B['th'+k],B['sh'+k],B['ft'+k];limb(t,MU,[(0,0,.03),(0,.01,-.14),(0,0,-.28)],[.17,.155,.14],57,s=14);B2(n,MU,(0,.02,-.16),(.17,.17,.22),58+(x>0));B2(ft,MU,(0,.05,-.01),(.21,.26,.09),60+(x>0),.55);B2(ft,MD,(0,.02,-.045),(.29,.33,.035),62+(x>0),.8)
    for j in range(6):x=(j-2.5)*.13;drip(S,(x,.16-.6*abs(x)*.4,.04),.14+.06*(j%3),.034,64+j)
for n,q in(('a_hound',a_hound),('a_mage',a_mage),('a_mud',a_mud)):MAKE[n]=q
# ================= loose pieces for the spells: 0 the bone spear, 1-4 pieces of the bone wall, 5 a long bone, 6 a skull, 7 half a ribcage, 8 a blade; and a ghost, seen from everywhere
ANIM['x_bits']=[('idle',9)];ANIM['x_ghost']=[('idle',2)]
if WHO.startswith('x_'):
    BO=mat('bo',((.10,.070,.045),(.60,.49,.34)),rough=.55,scale=11,bump=1.3);BD=mat('bd',((.045,.030,.020),(.30,.22,.14)),rough=.7,scale=10,bump=1.4);DK=mat('dk',((.004,.003,.003),(.012,.008,.007)));IR=mat('ir',((.05,.05,.055),(.34,.32,.33)),rough=.35,metal=.6,scale=10,bump=1.);CL=mat('cl',((.10,.10,.10),(.55,.55,.55)),rough=.9,scale=7,bump=1.4);RT=mat('rt',((.12,.012,.010),(.30,.035,.025)),rough=.4,scale=9,coat=.3)
    EY=mat('ey',((1,1,1),(1,1,1)),emit=(1,1,1,5),bump=0) if WHO=='x_ghost' else DK;HT=FL=IR
LIGHT['x_bits']=(((1,.90,.78),5.4),((.60,.75,.80),1.6),None,150,360,300,.24);LIGHT['x_ghost']=(((1,1,1),4.2),((1,1,1),3.2),None,110,260,300,.5)
def long_bone(M,p0,p1,r,i=0,bow=.03):
    p0,p1=np.array(p0,float),np.array(p1,float);d=nrm(p1-p0);e=nrm(np.cross(d,(.3,1,.2)));m=(p0+p1)/2+e*bow;limb(M,BO,[p0,p0*.75+p1*.25+e*bow*.7,m,p0*.25+p1*.75+e*bow*.7,p1],[r*1.35,r*.86,r*.74,r*.86,r*1.3],i,s=9)
    for q in(p0,p1):
        for s_ in(-1,1):blob(M,BO,q+e*s_*r*.95,(r*1.18,)*3,i+1+(s_>0),lump=.12)
def x_bits(f):
    M=np.eye(4) if f in(0,8) else RZ(180);g=random.Random(f*13+1)
    if f==0:# a leg bone broken to a point, with splinters standing off it. It flies to the right
        P=[(.95,0,.30),(.70,.02,.31),(.30,0,.30),(-.10,-.02,.31),(-.50,0,.30),(-.95,.0,.305)];limb(M,BO,P,[.085,.062,.066,.074,.060,.008],1,s=9)
        for s_ in(-1,1):blob(M,BO,(.99,0,.30+s_*.075),(.085,.08,.075),2+s_,lump=.15)
        for x,y,z,l,r in((-.05,.03,.335,.34,.050),(-.22,.02,.270,.30,.046),(.22,.05,.270,.30,.044),(.14,.0,.34,.26,.042),(-.40,.02,.325,.28,.036),(.48,.02,.335,.24,.040)):horn(M,BO,(x-l*.2,y,z),(x+l*.8,y,z+(z-.30)*2.6),r,3,bend=.05,s=5,n=6)
        limb(M,BD,[(.55,-.066,.31),(.1,-.074,.32),(-.45,-.060,.30)],[.012,.016,.006],9,s=5);limb(M,RT,[(.86,-.07,.34),(.70,-.066,.33),(.58,-.062,.30)],[.030,.022,.008],10,s=6)
    elif f<5:# they stand in the earth crooked and close, long bones and ribs, with skulls caught among them
        for j in range(4):
            x=(j-1.5)*.15+g.uniform(-.03,.03);h=g.uniform(.62,1.02);long_bone(M,(x,g.uniform(-.05,.08),-.05),(x+g.uniform(-.16,.16),g.uniform(-.02,.08),h),g.uniform(.040,.054),j*3+f,g.uniform(-.05,.05))
        for j in range(3):
            x=g.uniform(-.24,.24);s_=1 if g.random()<.5 else -1;h=g.uniform(.50,.82);limb(M,BO,[(x,-.10,-.04),(x+s_*.10,-.13,h*.45),(x+s_*.10,-.10,h*.8),(x-s_*.03,-.06,h)],[.032,.030,.024,.010],20+j,s=7)
        long_bone(M,(-.30,-.12,g.uniform(.16,.30)),(.30,-.10,g.uniform(.22,.44)),.036,30,.02)
        if f!=3:skullhead(M@T(g.uniform(-.12,.12),-.17,(.02,.40,.10,.0,.24)[f])@RZ(180+g.uniform(-24,24))@RY(g.uniform(-16,16)),.45,31,1.25)
        if f==3:ribs(M@T(0,-.10,.10)@RZ(180),.46,.19,.15,5,BO,31,hz=.082)
        for j in range(5):x=g.uniform(-.30,.30);rock(M,BD,(x,-.10+g.uniform(-.05,.06),.0),(.16,.13,.09),j+f)
    elif f==5:long_bone(M,(-.42,0,.2),(.42,0,.2),.056,1,.03)
    elif f==6:skullhead(M@T(0,0,.1)@RZ(180-24),.4,1,1.5)
    elif f==7:ribs(M@T(0,0,0)@RZ(180-30),.50,.22,.18,5,BO,3,hz=.09)
    else:# a knight's blade, point down
        G=M@T(0,0,.96)@RX(180);limb(G,IR,[(0,0,-.26),(0,0,.02)],[.024,.026],1,s=7);blob(G,IR,(0,0,-.29),(.045,.03,.045),2);limb(G,IR,[(-.20,0,.05),(0,0,.02),(.20,0,.05)],[.030,.036,.030],3,s=7);V=[]
        for k in range(12):u=k/11;w=.066*(1-.30*u) if u<.84 else .046*(1-u)/.16+.002;z=.03+.92*u;V+=[(-w,0,z),(0,-.018,z),(w,0,z),(0,.018,z)]
        add(G,IR,V,caps(12,4),4)
def x_ghost(f):
    """what is left of somebody: a screaming skull, reaching hands, and rags that thin out to nothing behind"""
    w=f*pi;M=T(0,.18,.10)@RX(-62);V=[];k=26;n=16
    for a in range(n):
        u=a/(n-1)
        for b in range(k+1):g=b*2*pi/k;r=(.17+.05*math.sin(u*3)-.15*u)*(1+.14*math.sin(g*6+u*5+w)+.10*math.sin(g*11));V.append((math.cos(g)*r+.09*u*math.sin(u*5+w),math.sin(g)*r*.8+.05*u*math.cos(u*4+w),.02-1.05*u-.10*math.sin(g*5+f)*u))
    cloth(M,CL,V,n,k+1,3);H=M@T(0,.04,.12)@RX(58);skullhead(H,1.25,5,1.12);V=[]
    for r in range(8):
        t=r/7
        for b in range(21):g=math.radians(-30+240*b/20);rr=.155+.06*t;V.append((math.cos(g)*rr,-.02-.30*t,.13+math.sin(g)*rr-.05*t))
    cloth(H,CL,V,8,21,6)
    for x in(-1,1):
        P=[(x*.16,.02,-.04),(x*.27,.16,-.10-.03*f*x),(x*.20,.40,-.02+.06*(f-.5)*x)];E=np.eye(4)@T(0,.16,.10);limb(E,BO,P,[.036,.028,.026],7,s=7);limb(E,CL,[P[0],P[1]],[.080,.055],8,s=9);hand(E@T(*P[2])@RX(80),BO,x,.5,9,1.25)
MAKE['x_bits']=x_bits;MAKE['x_ghost']=x_ghost
# ================= ice for the Sorcerer: 0 the bolt, a spray of crystals grown along one point; 1 a splinter; 2-4 hailstones
ANIM['x_ice']=[('idle',5)];LIGHT['x_ice']=(((1,1,1),4.6),((.35,.62,1),3.6),None,150,360,240,.5)
if WHO=='x_ice':
    ICE=mat('_ic',((.05,.20,.46),(.46,.76,1)),rough=.10,scale=5,bump=.5,coat=1,emit=(.10,.34,.62,.30));ICW=mat('_iw',((.50,.74,.92),(.95,.99,1)),rough=.25,scale=9,bump=.8,coat=.6,emit=(.35,.60,.85,.22));ICD=mat('_id',((.03,.12,.30),(.18,.46,.78)),rough=.12,scale=6,bump=.6,coat=1)
def crystal(M,m,b,t,r,i=0,s=6,neck=.16):
    """a column of ice with a cut point at the far end"""
    b,t=np.array(b,float),np.array(t,float);d=t-b;L=np.linalg.norm(d);d=d/L;e=nrm(np.cross(d,np.array([.2,.3,1.])));u=np.cross(d,e);g=random.Random(i*17+5);J=[g.uniform(.72,1.22) for _ in range(s)];V=[]
    for q,w in((0,.55),(neck,1.),(.62,.86),(.80,.60),(1,.02)):
        for k in range(s):f=k*2*pi/s+i;V.append(b+d*L*(q+(.05*(J[k]-1) if .5<q<1 else 0))+(e*math.cos(f)+u*math.sin(f))*r*w*J[k])
    add(M,m,V,caps(5,s),i)
def x_ice(f):
    M=np.eye(4) if f<2 else RZ(37*f)
    if f==0:# flies to the right: +x is to the left of the picture
        crystal(M,ICE,(.55,0,0),(-.98,0,.0),.135,1);crystal(M,ICW,(.45,-.04,.05),(-.52,-.09,.075),.070,2)
        for j,(x,y,z,dx,dz,r,m) in enumerate(((.42,.02,.06,-.62,.26,.085,ICE),(.46,.0,-.06,-.58,-.25,.080,ICE),(.62,-.05,.03,-.34,.30,.060,ICW),(.60,-.05,-.04,-.36,-.28,.062,ICD),(.20,-.07,.06,-.46,.17,.055,ICW),(.16,-.07,-.05,-.44,-.16,.050,ICE))):crystal(M,m,(x,y,z),(x+dx,y,z+dz),r,j+3,s=5)
        for j in range(5):rock(M,ICW,(.50-.05*j,-.05,.07*math.sin(j*2.4)),(.14,.14,.12),j)
    elif f==1:crystal(M,ICE,(.40,0,0),(-.55,0,0),.085,1);crystal(M,ICW,(.36,-.03,.02),(-.10,-.05,.13),.045,2,s=5);crystal(M,ICD,(.36,-.03,-.02),(-.04,-.04,-.12),.045,3,s=5)
    else:# frozen round and round in the cloud, lumpy, white over blue
        blob(M,ICE,(0,0,0),(.30,.29,.28),f,lump=.42,n=9,s=11);g=random.Random(f)
        for j in range(9):a,b=g.uniform(0,6.28),g.uniform(-1,1);c=math.sqrt(1-b*b);blob(M,ICW if j%3 else ICE,(math.cos(a)*c*.20,math.sin(a)*c*.20,b*.19),(g.uniform(.09,.15),)*3,f+j,lump=.35,n=7,s=9)
MAKE['x_ice']=x_ice
