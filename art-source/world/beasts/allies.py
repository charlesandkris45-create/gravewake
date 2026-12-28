# those the Necromancer raises: a hound of raw sinew and bone, a dead sorcerer, and a giant of grave mud. frames: 2 idle, 8 walk, 3 attack
G4=((.004,.03,.018),(.01,.20,.10),(.06,.62,.30),(.42,1,.66))
for n in('a_hound','a_mage','a_mud','a_skel'):ANIM[n]=[('idle',2),('walk',8),('atk',3)]
if WHO.startswith('a_'):
    BO=mat('bo',((.085,.060,.040),(.50,.41,.29)),rough=.6,scale=11,bump=1.3);BD=mat('bd',((.030,.020,.014),(.22,.165,.11)),rough=.7,scale=10,bump=1.3);DK=mat('dk',((.004,.003,.003),(.012,.008,.007)))
    EY=mat('ey',((.3,1,.6),(.5,1,.7)),emit=(.16,1,.45,9),bump=0);HT=molten('ht',1.2,12,G4);FL=molten('fl',1.1,11,G4);LV=molten('lv',1.0,11,G4);IR=mat('ir',((.020,.018,.018),(.13,.115,.105)),rough=.5,metal=.6,scale=10,bump=1.2);TT=mat('tt',((.42,.34,.22),(.75,.66,.46)),rough=.35,bump=.2)
if WHO=='a_hound':SK=mat('sk',((.012,.005,.005),(.105,.024,.020)),rough=.55,scale=9,bump=1.9,coat=.12);RD=BO
if WHO=='a_hound':FUR=mat('_mn',((.003,.003,.004),(.040,.032,.030)),rough=.42,scale=14,bump=1.4,coat=.25)
LIGHT['a_hound']=(((1,.90,.78),4.8),((.25,1,.55),1.9),((.15,1,.45),13,(0,.4,.35)),100,290,232,.27)
_s=open(here+'/bodies.py').read();_s=_s[_s.index('def hound(f):'):_s.index("MAKE['hound']=hound")]
# the cinder hound's bones, starved: a bare skull, a waist of nothing, a back full of spikes, and a tail of bone
for _a,_b in(('def hound(','def _gh('),('blob(h,SK,','blob(h,BO,'),('limb(h,SK,','limb(h,BO,'),('limb(J,SK,','limb(J,BO,'),('[.125,.150,.155,.215,.150]','[.115,.095,.080,.185,.135]'),('(.40 if 1<i<5 else .33)','(.56 if 1<i<5 else .42)'),('.050-.002*i,i,s=5','.046-.002*i,i,s=5'),('op=.10+','op=.30+'),('limb(M,SK,P,[.055,.042,.032,.024]','limb(M,BO,P,[.040,.032,.024,.014]'),("blob(M,LV,P[-1],(.045,.050,.055),30);horn(M,LV,P[-1],(P[-1][0],P[-1][1]-.06,P[-1][2]+.18),.045,31,s=6)","[blob(M,BO,[(x+y)/2 for x,y in zip(P[j],P[j+1])],(.040,.034,.040),30+j) for j in range(3)];blob(M,LV,(0,.16,.02),(.13,.13,.13),34,lump=.3)"),("(s_*.13,-.20,.24),.044","(s_*.17,-.26,.34),.050"),("(s_*.19,-.16,.03),.034","(s_*.26,-.18,.10),.042"),("-.080-.034*(i==3)),.013","-.095-.055*(i==3)),.016"),(".050+.026*(i==3)),.011",".065+.045*(i==3)),.014")):
    assert _a in _s,_a;_s=_s.replace(_a,_b)
# heavier in front than behind, the head low and too big for him, the jaw hanging, no horns standing up
for _a,_b in((',(0,.0,.0),(0,.26,.05),(0,.42,.12)],[.115,.095,.080,.185,.135]',',(0,.0,.02),(0,.24,.09),(0,.42,.10)],[.105,.088,.082,.235,.185]'),('RX(-14+(26','RX(2+(26'),('[.155,.130,.105],12','[.190,.160,.120],12'),('T(0,.24,.18)@RX(-8)','T(0,.24,.15)@RX(9)@np.diag([1.36,1.30,1.34,1.])'),('op=.30+','op=.46+'),
 ('(s_*.070,-.03,.09),(s_*.17,-.26,.34),.050','(s_*.070,-.03,.08),(s_*.135,-.27,.13),.040'),('(s_*.10,-.02,.0),(s_*.26,-.18,.10),.042','(s_*.095,-.01,-.01),(s_*.175,-.13,-.05),.030'),
 ('-.095-.055*(i==3)),.016','-.098-.046*(i==3)),.017'),('.065+.045*(i==3)),.014','.066+.038*(i==3)),.015'),('[.098,.088,.052],22','[.158,.128,.076],22'),('[.050,.040,.036],23','[.082,.060,.056],23'),('[.118,.098,.052],25','[.140,.104,.056],25'),('(.050,.080,.036),28','((.082,.110,.046) if fr else (.058,.088,.038)),28'),
 ('((j-1)*.028,.09,-.01),((j-1)*.036,.155,-.035),.014','((j-1)*(.046 if fr else .032),.10,.0),((j-1)*(.066 if fr else .042),(.235 if fr else .180),-.045),(.023 if fr else .016)'),('(.56 if 1<i<5 else .42)','(.36+.13*((i*5)%3)/2 if i>1 else .34)')):
    assert _a in _s,_a;_s=_s.replace(_a,_b)
exec(_s.replace('def _gh(','def _gh0('))
def _gh(f):
    _gh0(f)
    if f>=13:return
    # wet black fur, clotted into points, over the neck and shoulders, and hide hanging in strips under him
    st=-1 if f==10 else 1 if f==11 else .4 if f==12 else 0;p=2*pi*(f-4)/6 if 4<=f<10 else None;z0=.66+(.012*math.sin(f*pi/2) if f<4 else 0)+(.05*math.sin(p) if p is not None else 0)+(-.12 if st<0 else .10 if st>=1 else 0);tl=9*math.sin(p+.8) if p is not None else -12 if st<0 else 16 if st>=1 else 4 if st else 0
    M=T(0,.10*st,z0)@RX(tl);g=random.Random(5)
    for r in range(6):
        y=.52-.095*r;n=9 if r<4 else 7
        for j in range(n):
            t=(j/(n-1)*2-1)*1.95;R_=(.150,.185,.225,.230,.190,.130)[r];cz=(.16,.13,.10,.09,.06,.05)[r];a=t+g.uniform(-.12,.12);x,z=math.sin(a)*R_,cz+math.cos(a)*R_;L=g.uniform(.13,.24)*(1.15 if abs(t)<1 else .85)
            horn(M,FUR,(x*.9,y,cz+(z-cz)*.9),(x*1.28+g.uniform(-.03,.03),y-L,cz+(z-cz)*1.12-.05*abs(t)),.040,r*9+j,s=5,n=4)
    for j in range(7):
        y=.22-.10*j;x=g.uniform(-.07,.07);horn(M,FUR if j%2 else SK,(x,y,-.10),(x+.03,y-.05,-.24-g.uniform(0,.10)),.035,70+j,s=5,n=4)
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
# ---------- the raised skeleton: a soldier who was buried in his iron. Heavy bones, rust, grave light where the heart was, a notched slab of a sword and half a shield
if WHO=='a_skel':
    BN=mat('bn',((.060,.050,.032),(.52,.45,.32)),rough=.62,scale=12,bump=1.5);IR=mat('_ir',((.014,.014,.015),(.120,.115,.112)),rough=.40,metal=.7,scale=9,bump=1.3);RU=mat('_ru',((.045,.020,.010),(.23,.100,.045)),rough=.8,metal=.3,scale=11,bump=1.2);LV=molten('lv',1.15,11,G4);CL=mat('cl',((.006,.007,.006),(.050,.050,.042)),rough=.95,scale=18,bump=1.);EY=mat('ey',((.3,1,.6),(.5,1,.7)),emit=(.16,1,.45,11),bump=0);BL=mat('_bl',((.030,.022,.018),(.26,.215,.185)),rough=.38,metal=.65,scale=7,bump=1.4)
LIGHT['a_skel']=(((1,.90,.78),5.2),((.22,1,.55),2.2),((.12,1,.45),13,(0,.5,.8)),96,300,268,.24)
_k=open(here+'/bodies.py').read();_k=_k[_k.index('def ash(f):'):_k.index("MAKE['ash']=ash")]
for _a,_b in (("def ash(f):","def _ash(f):"),("shw=.27","shw=.31"),("[.045,.048,.050,.038],2","[.060,.062,.064,.050],2"),("[.020,.022,.021,.018,.014],4+i","[.029,.031,.030,.026,.020],4+i"),
 # no cloak: rags at the hips only
 ("limb(S,CL,[(x*.9,-.12,.50),(x*1.1,-.20-.02*(i%2),.22),(x*1.35+sw,-.25-abs(sw),-.06),(x*1.4+sw*2,-.29,.50-L-.18)],[.060,.066,.058,.016],15,s=6,flat=.35)","limb(S,CL,[(x*.8,-.10,.46-.05*(i%3)),(x*.95,-.17,.34-.05*(i%2)),(x*1.0+sw*.4,-.17,.20-.06*(i%3))],[.050,.044,.012],15,s=6,flat=.35)"),
 # skull larger, brow heavy; helmet split and plain, no crown of spikes
 ("(.105,.125,.115),17","(.122,.140,.130),17"),("(.075,.060,.060),18","(.086,.074,.072),18"),("(.015,.012,.013),21","(.021,.016,.018),21"),
 ("for i in range(5):a=-.9+i*.45;horn(M,IR,(math.sin(a)*.10,-.02,.12+math.cos(a)*.10),(math.sin(a)*.21,-.05,.14+math.cos(a)*.25),.028,i,s=5,n=4)","horn(M,RU,(0,.10,.23),(0,-.17,.24),.030,3,s=5,n=5)"),
 ("blob(M,IR,(0,-.015,.145),(.125,.140,.100),23)","blob(M,IR,(0,-.025,.165),(.140,.150,.105),23,lump=.08)"),("*.128,-.015+math.cos(a)*.142,.110)","*.143,-.020+math.cos(a)*.155,.125)"),
 # arms and shoulders
 ("[.046,.030,.027,.040],26","[.058,.040,.037,.052],26"),("[.026,.019,.022],27","[.034,.026,.029],27"),("[.026,.019,.022],28","[.034,.026,.029],28"),("(.100-.008*j,.105-.008*j,.050),31+j","(.138-.012*j,.138-.012*j,.066),31+j"),("(s_*.08,0,.06),(s_*.20,-.02,.22),.034,34","(s_*.09,0,.07),(s_*.24,-.02,.17),.046,34"),
 ("[.074,.058,.054,.066],36","[.088,.070,.066,.080],36"),("limb(t,RU,[(-.10","limb(t,IR,[(-.10"),
 # the blade: longer, broader, bitten along its edge, iron and not fire
 ("pr=[(-.038,.09),(.038,.09),(.046,.50),(.034,.72),(.0,.92),(-.030,.74),(-.044,.46)]","pr=[(-.055,.09),(.055,.09),(.062,.26),(.044,.30),(.070,.36),(.074,.56),(.052,.60),(.080,.67),(.074,.86),(.010,1.06),(-.050,.92),(-.060,.50)]")):
    assert _a in _k,_a;_k=_k.replace(_a,_b)
exec(_k)
def a_skel(f):
    g=(0,2)[f] if f<2 else 4+(f-2)*.75 if f<10 else f;_ash(g)
    # half a shield on the left arm: planks, an iron rim, a boss
    q=pick(g,IDLE,lambda i:gait(i,st=30,arm=20,kn=36,bob=.03,tw=9,sway=4),[dict(arr=140,elr=50,abr=16,arl=20,lean=-12,twist=-34,hlr=-10,hll=14),dict(arr=62,elr=-22,abr=-14,arl=-24,lean=22,twist=36,hlr=24,hll=-22,bob=-.06),dict(arr=30,elr=-6,arl=-10,lean=14,twist=18,hlr=14,hll=-12)],[{},{}])
    B=rig(q,dict(neck=.55,ny=.05,shw=.31,shz=.46,ua=.31,fa=.31,abd=12,elb=26,hw=.13,th=.36,sh=.38,spr=7,hf=12,kn=20,lean=10,ank=.04));b=B['fal']
    for j in range(5):
        y=(j-2)*.088;h=math.sqrt(max(.01,.052-y*y))*(1 if j!=3 else .62);limb(b,RU if j%2 else IR,[(-.075,y,-.17-h),(-.092,y,-.17),(-.075,y,-.17+h*(.8 if j==1 else 1))],[.050,.052,.046],60+j,s=6,flat=.42)
    limb(b,IR,[(-.085,math.sin(a)*.225,-.17+math.cos(a)*.232) for a in np.linspace(.35,5.0,11)],[.024]*11,66,s=6,n=2);blob(b,IR,(-.125,.0,-.17),(.040,.066,.066),67)
for n,q in(('a_hound',a_hound),('a_mage',a_mage),('a_mud',a_mud),('a_skel',a_skel)):MAKE[n]=q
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
# ================= Iron Shout: four beaten plates of iron, riveted, dented and torn along the edge
ANIM['x_iron']=[('idle',4)];LIGHT['x_iron']=(((1,.95,.88),5.2),((.55,.70,1),3.2),None,150,360,240,.5)
if WHO=='x_iron':
    IP=mat('_ip',((.045,.046,.052),(.40,.40,.42)),rough=.36,metal=.85,scale=7,bump=1.5);IE=mat('_ie',((.10,.10,.11),(.62,.60,.58)),rough=.28,metal=.9,scale=12,bump=.8);IU=mat('_iu',((.05,.022,.012),(.26,.12,.06)),rough=.8,scale=9,bump=1.2)
def x_iron(f):
    M=RZ(180+(-14,10,-6,16)[f])@RY((-4,5,3,-6)[f]);g=random.Random(f*11+4);W=(.27,.23,.30,.25)[f];H=(.86,.98,.78,.90)[f];n,k=15,13;V=[]
    top=[g.uniform(-.05,.05)+(.10-.16*abs(b/(k-1)*2-1) if f%2 else .05*math.sin(b*1.1)) for b in range(k)];side=[g.uniform(-.014,.014) for _ in range(n)]
    for y,o in((0,0),(.05,1)):
        for a in range(n):
            u=a/(n-1)
            for b in range(k):
                v=b/(k-1)*2-1;w=W*(.80+.26*math.sin(u*2.6+.3))+side[a]*(abs(v)>.9);d=.12*v*v+.025*math.sin(u*7+b*.9+f)*.6
                V.append((v*w,d+y-.03*math.sin(u*3.1),u*(H+top[b])))
    F=grid(n,k);m=n*k;Q=[]
    for a in range(n-1):
        for b in range(k-1):p=a*k+b;Q+=[(p,p+1,p+k+1,p+k),(m+p,m+p+k,m+p+k+1,m+p+1)]
    for a in range(n-1):
        for b in(0,k-1):p=a*k+b;Q.append((p,p+k,m+p+k,m+p))
    for b in range(k-1):p=(n-1)*k+b;Q.append((p,p+1,m+p+1,m+p))
    add(M,IP,V,Q,f);P=lambda v,u,e=.0:(v*W*(.80+.26*math.sin(u*2.6+.3)),.12*v*v-.03*math.sin(u*3.1)-.012-e,u*H)
    for u in(.16,.74):limb(M,IE,[P(v,u+.02*v*(f%3-1)) for v in(-.96,-.5,0,.5,.96)],[.036]*5,f,s=7,flat=.5)
    for u in(.16,.74):
        for v in(-.8,-.27,.27,.8):blob(M,IE,P(v,u+.02*v*(f%3-1),.026),(.028,.022,.028),3,n=6,s=9)
    limb(M,IE,[P(0,u,.012) for u in(.24,.45,.66)],[.018,.034,.018],2,s=7,flat=.6)
    for j in range(5):blob(M,IU,P(g.uniform(-.7,.7),g.uniform(.25,.65),-.004),(g.uniform(.03,.07),.012,g.uniform(.03,.08)),j,lump=.5,n=6,s=9)
MAKE['x_iron']=x_iron
# ================= the bone wall, seven ways to build it, and what flies out of a body
ANIM['x_wall']=[('idle',7)];ANIM['x_gib']=[('idle',7)];LIGHT['x_wall']=(((1,.90,.78),5.4),((.55,.72,.82),1.8),None,150,360,300,.24);LIGHT['x_gib']=(((1,.92,.82),5.2),((.60,.75,.80),1.8),None,150,360,240,.4)
if WHO in('x_wall','x_gib'):GO=mat('_go',((.055,.002,.002),(.30,.010,.008)),rough=.16,scale=7,bump=.9,coat=1);MT=mat('_mt',((.10,.012,.010),(.34,.060,.045)),rough=.3,scale=12,bump=1.4,coat=.7)
def x_wall(f):
    M=RZ(180);g=random.Random(f*7+3);foot=lambda:[rock(M,BD,(x,-.02+g.uniform(-.04,.05),.0),(.20,.15,.10),j+f*3) for j,x in enumerate((-.26,-.09,.09,.26))]
    if f==0:# two great ribs that lean together over a spine
        for s_ in(-1,1):horn(M,BO,(s_*.27,.0,-.05),(s_*.06,-.03,1.02),.085,3+s_,bend=.42*s_,s=9,n=12);horn(M,BO,(s_*.12,-.07,-.05),(s_*.04,-.10,.62),.055,6+s_,bend=.25*s_,s=8,n=9)
    elif f==1:# thigh bones side by side, bound with sinew
        for j,(x,h) in enumerate(((-.23,.78),(-.08,.96),(.08,.84),(.23,.70))):long_bone(M,(x,-.02*(j%2),-.05),(x*1.04,-.02,h),.062,j*4,.015)
        for z in(.26,.52):limb(M,RT,[(-.32,-.05,z),(-.15,-.115,z+.02),(0,-.09,z-.01),(.15,-.115,z+.02),(.32,-.05,z)],[.020]*5,9,s=6)
    elif f==2:# a horned skull on a post of spine
        for j in range(9):blob(M,BO,(0,.02,.02+.072*j),(.085-.003*j,.075,.040),j,lump=.15);horn(M,BO,(0,-.03,.02+.072*j),(0,-.14,.0+.072*j),.026,j,s=5,n=4)
        H=M@T(0,-.04,.66)@RZ(180);skullhead(H,.35,31,1.55)
        for s_ in(-1,1):horn(H,BD,(s_*.13,0,.24),(s_*.38,-.02,.52),.050,40,bend=.45*s_,s=8,n=9,rings=.08);long_bone(M,(s_*.24,0,-.05),(s_*.19,0,.52),.052,20+s_,.02)
    elif f==3:# a chest, standing, whole
        ribs(M@T(0,0,.10)@RZ(180),.72,.25,.18,6,BO,31,hz=.105);limb(M,BO,[(0,.06,-.05),(0,.08,.4),(0,.05,.90)],[.050,.046,.040],3,s=8);skullhead(M@T(.02,-.02,.86)@RZ(168)@RY(8),.55,33,1.12)
    elif f==4:# skulls, one on another
        for x,z,r,k in((-.17,.0,14,1.25),(.16,.0,-12,1.30),(-.01,.27,6,1.32),(.0,.56,-8,1.18)):skullhead(M@T(x,-.05,z)@RZ(180+r)@RY(r*.5),.25,30+int(z*9),k)
        for s_ in(-1,1):long_bone(M,(s_*.27,.05,-.05),(s_*.21,.04,.80),.050,8+s_,.02)
    elif f==5:# split bones sharpened to stakes
        for j,(x,h,l) in enumerate(((-.25,.72,-.05),(-.10,1.02,-.02),(.07,.88,.03),(.23,.66,.06))):P=[(x,-.02*(j%2),-.05),(x+l*.4,-.02,h*.5),(x+l,-.02,h)];limb(M,BO,P,[.078,.060,.006],j*3,s=9);blob(M,BO,(x,-.02,.05),(.095,.08,.07),j,lump=.2)
    else:# hips and thighs of something big, crossed
        long_bone(M,(-.30,-.02,-.05),(.18,-.06,.86),.066,2,.03);long_bone(M,(.30,.03,-.05),(-.18,.02,.90),.066,5,.03);skullhead(M@T(0,-.13,.34)@RZ(180),.45,31,1.35)
    foot()
def x_gib(f):
    M=RZ(20)@RX(24);wet=lambda c,r,i=0:blob(M,GO,c,r,i,lump=.5,n=8,s=11)
    if f==0:# half a thigh bone, snapped
        long_bone(M,(-.40,0,0),(.42,0,0),.075,2,.02);limb(M,GO,[(.12,0,0),(.30,0,.01),(.47,.0,0)],[.060,.078,.070],3,s=9);[horn(M,BO,(.40,y,z),(.60,y*1.6,z*1.5),.030,j,s=5,n=4) for j,(y,z) in enumerate(((.03,.03),(-.03,.02),(.0,-.04)))];wet((.36,-.02,.03),(.11,.08,.08))
    elif f==1:# joints of a back, still together
        for j in range(4):blob(M,BO,(-.24+.16*j,0,.02*math.sin(j)),(.066,.095,.085),j,lump=.2);[horn(M,BO,(-.24+.16*j,.0,.05*k),(-.28+.16*j,.0+.03*k,.24*k),.030,j,s=5,n=4) for k in(-1,1)];limb(M,GO,[(-.17+.16*j,-.04,0),(-.10+.16*j,-.05,.01)],[.045,.045],j,s=7)
    elif f==2:# a rib with meat along it
        P=[(-.45,0,-.12),(-.25,0,.12),(.05,0,.20),(.32,0,.08),(.46,0,-.14)];limb(M,BO,P,[.040,.050,.048,.044,.026],2,s=8,flat=.6);limb(M,MT,[(-.30,-.02,.03),(-.05,-.03,.13),(.20,-.02,.08)],[.020,.055,.018],5,s=8);wet((-.42,0,-.10),(.07,.06,.07))
    elif f==3:# a skull, broken open, wet
        H=M@T(0,0,-.15)@RZ(150);skullhead(H,.7,4,1.55);blob(H,GO,(.05,-.05,.36),(.13,.12,.06),3,lump=.5);blob(H,GO,(-.08,.12,.10),(.06,.05,.09),5,lump=.5);limb(H,GO,[(.10,.05,.30),(.12,.12,.14),(.10,.12,.0)],[.022,.016,.020],6,s=7)
    elif f==4:# a jaw
        V=[(-.26,.18,.10),(-.24,.02,-.02),(-.12,-.16,-.05),(0,-.21,-.05),(.12,-.16,-.05),(.24,.02,-.02),(.26,.18,.10)];limb(M,BO,V,[.050,.052,.046,.048,.046,.052,.050],2,s=8);[horn(M,BO,(x,-.19+.9*x*x*2.2,-.01),(x,-.20+.9*x*x*2.2,.075),.022,j,s=5,n=3) for j,x in enumerate((-.17,-.10,-.04,.03,.09,.16))];wet((.25,.10,.05),(.075,.09,.07))
    elif f==5:# meat
        blob(M,MT,(0,0,0),(.22,.16,.12),3,lump=.6,n=9,s=13);blob(M,GO,(.10,-.05,.06),(.13,.10,.08),5,lump=.5);limb(M,BO,[(-.30,0,.02),(-.12,0,.0)],[.050,.040],7,s=8)
    else:# splinters
        for j,(a,b) in enumerate((((-.30,0,-.05),(.34,0,.06)),((-.14,-.03,.14),(.28,-.05,.20)))):limb(M,BO,[a,((a[0]+b[0])/2,a[1],(a[2]+b[2])/2+.03),b],[.012,.052,.008],j,s=6);wet(a,(.05,.04,.045),j)
MAKE['x_wall']=x_wall;MAKE['x_gib']=x_gib
# ================= pillars of ice, grown up through the ground: 0-1 tall, 2 broad, 3 a low ridge, 4 broken off
ANIM['x_frost']=[('idle',5)];LIGHT['x_frost']=(((1,1,1),4.8),((.35,.62,1),4.2),None,150,360,360,.22)
if WHO=='x_frost':
    FI=mat('_fi',((.035,.13,.30),(.30,.58,.80)),rough=.07,scale=3.2,bump=.7,coat=1,emit=(.06,.22,.42,.22));FW=mat('_fw',((.42,.62,.78),(.90,.97,1)),rough=.35,scale=7,bump=1.2,coat=.5,emit=(.25,.42,.6,.14));FD=mat('_fd',((.015,.06,.15),(.10,.28,.50)),rough=.10,scale=4,bump=.9,coat=1)
def x_frost(f):
    M=RZ(180);g=random.Random(f*19+2)
    J={0:[(0,0,1.18,.15,.04),(-.15,.05,.80,.10,-.16),(.16,.02,.66,.10,.20),(.05,-.10,.46,.085,.10),(-.10,-.11,.36,.075,-.16)],1:[(-.05,0,1.30,.14,-.10),(.13,.04,.96,.12,.14),(-.20,.0,.52,.09,-.26),(.02,-.12,.50,.08,.04),(.24,-.04,.36,.07,.24)],2:[(-.24,.02,.72,.14,-.16),(0,.03,.90,.17,.02),(.25,0,.66,.13,.18),(-.11,-.12,.46,.10,-.08),(.13,-.12,.40,.09,.12)],3:[(-.34,0,.40,.10,-.22),(-.12,.02,.58,.12,-.08),(.12,0,.50,.12,.08),(.34,.02,.36,.09,.24),(0,-.12,.30,.08,.02)],4:[(0,0,.62,.19,.03),(-.22,.02,.50,.10,-.24),(.22,-.02,.44,.10,.26),(.06,-.14,.34,.08,.08)]}[f]
    for i,(x,y,h,r,l) in enumerate(J):crystal(M,[FI,FI,FD,FW,FI][i%5],(x,y,-.10),(x+l*h,y-.03,h),r,i*3+f,s=6+(i%2),neck=.08);crystal(M,FW,(x-r*.5,y-r*.7,-.06),(x-r*.4+l*h*.35,y-r*.85,h*.42),r*.36,i*7+f+1,s=5)
    for j in range(16):a=g.uniform(0,6.28);d=g.uniform(.12,.44);rock(M,FW if j%3 else FI,(math.cos(a)*d,math.sin(a)*d*.55-.03,.0),(g.uniform(.10,.20),g.uniform(.09,.15),g.uniform(.05,.12)),j+f)
MAKE['x_frost']=x_frost
# ================= the eyes a Watcher sends out: torn from something, lids and all, seen from eight sides
ANIM['x_eye']=[('idle',1)];LIGHT['x_eye']=(((1,.92,.86),5.0),((.62,.34,1),3.4),None,150,300,300,.5)
if WHO=='x_eye':
    SC=mat('_sc',((.34,.10,.09),(.80,.70,.60)),rough=.12,scale=5,bump=.25,coat=1);LD=mat('_ld',((.030,.010,.022),(.17,.060,.10)),rough=.42,scale=9,bump=1.8,coat=.35);VN=mat('_vn',((.22,.004,.01),(.42,.02,.03)),rough=.25,coat=.8);IRS=mat('_ir',((.20,.02,.42),(.62,.22,1)),emit=(.50,.10,1,3.2),bump=.4,scale=16);PU=mat('_pu',((.001,.001,.001),(.004,.002,.006)),rough=.05,coat=1)
def x_eye(f):
    M=np.eye(4);g=random.Random(3);blob(M,SC,(0,0,0),(.36,.36,.36),1,n=15,s=24);blob(M,IRS,(0,.245,.0),(.19,.135,.19),2,n=11,s=20);blob(M,PU,(0,.335,.0),(.040,.060,.155),3)
    for j in range(15):
        a=j*.419+g.uniform(-.1,.1);P=[]
        for k in range(5):t=.62+.42*k;b=a+.16*math.sin(k*1.7+j);P.append((math.cos(b)*math.sin(t)*.362,math.cos(t)*.362,math.sin(b)*math.sin(t)*.362))
        limb(M,VN,P,[.004,.008,.011,.013,.015],j,s=5,n=3)
    # the lids: heavy, wet, ragged, drawn back over it above and below
    for s_,op in((1,.30),(-1,.44)):
        V=[];n,k=9,21
        for a in range(n):
            u=a/(n-1)
            for b in range(k):
                w=(b/(k-1)-.5)*2.9;el=(op+(1.62-op)*u)+.05*math.sin(b*2.3+s_)*(1-u);r=.405+.045*math.sin(w*5+u*4)*.5+.03*(u==0);V.append((math.sin(w)*math.cos(el)*r,math.cos(w)*math.cos(el)*r,s_*math.sin(el)*r))
        cloth(M,LD,V,n,k,5+s_);limb(M,LD,[(math.sin((b/10-.5)*2.6)*math.cos(op)*.42,math.cos((b/10-.5)*2.6)*math.cos(op)*.42,s_*math.sin(op)*.42) for b in range(11)],[.02,.034,.042,.046,.05,.05,.05,.046,.042,.034,.02],9+s_,s=8,n=3)
        for j in range(7):w=(j/6-.5)*2.3;c=(math.sin(w)*math.cos(op)*.43,math.cos(w)*math.cos(op)*.43,s_*math.sin(op)*.43);horn(M,LD,c,(c[0]*1.42,c[1]*1.24,c[2]+s_*(.17+.05*(j%2))),.026,j,s=5,n=5)
    blob(M,LD,(0,-.20,.0),(.38,.27,.38),12,lump=.45,n=11,s=16)
    for j in range(6):a=j*1.047+.3;horn(M,LD,(math.cos(a)*.24,-.30,math.sin(a)*.24),(math.cos(a)*.44,-.52,math.sin(a)*.44),.055,j+20,bend=.1,s=6,n=6)
MAKE['x_eye']=x_eye
# ================= what reaches up out of the Maw's floor: five arms, no two alike, round and heavy, with suckers; and a stone on fire (5, 6)
ANIM['x_tent']=[('idle',7)];LIGHT['x_tent']=(((1,.90,.86),5.0),((.55,.30,1),3.8),None,150,300,420,.12)
if WHO=='x_tent':
    TS_=mat('_ts',((.020,.006,.026),(.155,.050,.130)),rough=.24,scale=6,bump=1.1,coat=.9);TU=mat('_tu',((.10,.04,.06),(.42,.22,.24)),rough=.28,scale=9,bump=.6,coat=.7);TC=mat('_tc',((.16,.09,.09),(.62,.46,.42)),rough=.3,coat=.6);MR=mat('_mr',((.018,.014,.013),(.10,.075,.062)),rough=.9,scale=5,bump=2.4);ML=molten('_ml',1.15,6)
def x_tent(f):
    M=np.eye(4)
    if f>4:
        blob(M,ML,(0,0,.9),(.40,.40,.40),1,lump=.2,n=11,s=16);g=random.Random(f)
        for j in range(34):b=g.uniform(-1,1);w=g.uniform(0,6.28);c=math.sqrt(1-b*b);rock(M,MR,(math.cos(w)*c*.36,math.sin(w)*c*.36,.9+b*.36),(g.uniform(.20,.36),g.uniform(.20,.34),g.uniform(.18,.30)),j+f*40)
        return
    P,R,sk={0:([(0,0,-.1),(.04,0,.35),(-.10,0,.75),(-.04,0,1.12),(.22,.02,1.36),(.40,.04,1.26),(.36,.05,1.08)],[.26,.225,.185,.145,.105,.066,.026],1),
      1:([(0,0,-.1),(-.10,0,.30),(-.26,0,.62),(-.24,0,.98),(-.02,0,1.20),(.14,0,1.42),(.10,0,1.64)],[.22,.20,.17,.135,.10,.062,.020],-1),
      2:([(0,0,-.1),(.10,0,.24),(.30,.02,.44),(.52,.06,.42),(.66,.10,.22),(.80,.12,.12),(.95,.10,.18)],[.27,.245,.205,.165,.125,.080,.026],1),
      3:([(0,0,-.1),(0,0,.36),(.05,0,.70),(.02,0,.98),(-.04,0,1.16),(-.05,0,1.24),(-.05,0,1.28)],[.24,.20,.165,.19,.235,.17,.05],1),
      4:([(0,0,-.1),(.02,0,.30),(.14,0,.58),(.08,0,.84),(-.12,0,.94),(-.24,0,.82),(-.18,0,.70)],[.30,.275,.23,.18,.13,.080,.034],1)}[f]
    # a smooth curve through the points
    Q,W=[],[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=[np.array(P[max(0,min(len(P)-1,k))],float) for k in(i-1,i,i+1,i+2)]
        for s in range(6):t=s/6;Q.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3));W.append((R[i]*(1-t)+R[i+1]*t)*(1+.035*math.sin((i*6+s)*1.25)))
    Q.append(np.array(P[-1],float));W.append(R[-1]);limb(M,TS_,Q,W,f,s=22,n=2)
    for i in range(2,len(Q)-2):
        d=nrm(Q[i+1]-Q[i-1]);n1=nrm(np.cross(d,np.array([0,1.,0])))*sk;fr=np.array([0,1.,0]);r=W[i]
        for s_ in(-1,1):
            v=nrm(fr*.82+n1*.30*s_+n1*.38);c=Q[i]+v*r*.93;q=r*.25
            if q>.012:blob(M,TU,c,(q,q*.72,q),i*3,n=7,s=11);blob(M,TC,c+v*q*.42,(q*.62,q*.40,q*.62),i,n=6,s=10);blob(M,DK,c+v*q*.72,(q*.28,q*.20,q*.28),i,n=5,s=8)
    if f==3:# this one has a mouth at the end
        for j in range(9):w=j*.698;horn(M,TT if 'TT' in globals() else BO,(-.05+math.cos(w)*.15,math.sin(w)*.15,1.20),(-.05+math.cos(w)*.10,math.sin(w)*.10,1.42),.032,j,s=5,n=5)
        blob(M,DK,(-.05,0,1.24),(.13,.13,.05),3)
    for j in range(11):w=j*.571;rock(M,MR,(math.cos(w)*.34,math.sin(w)*.24,-.02),(.20,.17,.13),j+f*11)
MAKE['x_tent']=x_tent
