# the things that stand about in the burning lands and in hell, modelled and lit the way the gates are.
#   OUT=<folder> python scenery.py [name ...]     then pack.py puts them on one sheet for the game
import os,sys
here=os.path.dirname(os.path.abspath(__file__));NAMES=sys.argv[1:];sys.argv=['x','none'];__file__=here+'/../../gates/forge.py';exec(open(__file__).read())
from mathutils import Vector,Matrix,Euler
K=1.5            # finer than the old sprites by this much
BU=lambda c=2.6:mat('bu',(.250,.165,.118),rough=.9,crack=(1,.19,.012,c*.85,2.3,.040),scale=6,bump=1.,dark=.28)
BD=lambda:mat('bd',(.270,.180,.128),rough=.92,scale=6,bump=1.,dark=.25)
HR=lambda:mat('hr',(.31,.100,.066),rough=.88,scale=6,bump=1.,dark=.22);HC=lambda:mat('hc',(.29,.090,.058),rough=.88,crack=(1,.20,.014,2.3,2.2,.040),scale=6,bump=1.,dark=.22)
OB=lambda:mat('ob',(.12,.075,.080),rough=.26,scale=5,bump=.8,dark=.3,coat=.5);HS=lambda:mat('hs',(.195,.108,.096),rough=.72,scale=7,bump=1.,dark=.25)
DT=lambda:mat('dt',(.070,.050,.042),rough=1,scale=8,dark=.4);DH=lambda:mat('dh',(.105,.034,.024),rough=1,scale=8,dark=.35)
CO=lambda:mat('co',(.050,.038,.032),rough=.9,crack=(1,.22,.016,3.4,3.4,.035),scale=14,bump=1.,dark=.3)
IR=lambda:mat('ir',(.135,.125,.120),rough=.5,metal=.7,bump=.9,scale=9,dark=.3);RU=lambda:mat('ru',(.19,.085,.045),rough=.75,metal=.3,bump=1.,scale=11,dark=.3)
def rubble(m,n,w,s0=.05,s1=.15,d=.35,sd=0,hole=0):
    for i in range(n):
        a=R.uniform(0,6.283);q=w*R.uniform(hole or .35,1.);s=R.uniform(s0,s1);rock(m,(math.cos(a)*q,math.sin(a)*q*d,s*.22),(s*1.2,s,s*.85),sd+i,(R.random()*3,R.random()*3,R.random()*3))
def wedge(m,x,y,h,w,lean,sd):
    """a tooth of rock: broken faces, ledges where a layer has split away, and a tip that has snapped"""
    n=7;K_=9;vs=[];fs=[];st=[R.uniform(.88,1.10) for _ in range(K_+1)];ph=R.uniform(0,6)
    for k in range(K_+1):
        u=k/K_;q=w*.5*((1-u)**.86+.012)*(st[k//2*2] if u<.92 else 1);cx=x+lean*h*u+.02*w*math.sin(k*1.3+ph);cy=y+.02*w*math.cos(k*1.7+ph)
        for i in range(n):a=i*2*math.pi/n+ph;e=1+.42*MN.noise(Vector((math.cos(a)*1.6+sd*3.1,math.sin(a)*1.6,u*1.5)));vs.append((cx+math.cos(a)*q*e,cy+math.sin(a)*q*e*.74,h*u*(1+.02*math.sin(i*2.1))-.05))
    for k in range(K_):
        for i in range(n):j=(i+1)%n;fs.append((k*n+i,k*n+j,(k+1)*n+j,(k+1)*n+i))
    fs.append(tuple(range(K_*n,(K_+1)*n)));mesh(vs,fs,m,0,sub=2,disp=.05*w/.5,dsc=6)
def crags(m,L,d,sd=0):
    for k,(x,y,h,w,ln) in enumerate(L):wedge(m,x,y,h,w*1.45,ln*.8,sd*9+k)
    W_=max(abs(l[0])+l[3]*.7 for l in L)
    for i in range(9):a=R.uniform(3.3,6.1);q=W_*R.uniform(.55,.95);z=R.uniform(.16,.32);rock(m,(math.cos(a)*q,math.sin(a)*q*.42,z*.22),(z*1.3,z,z*.9),sd+i+30,(R.random()*3,R.random()*3,R.random()*3))
    rubble(d,14,W_,.04,.12,.42,sd,.5)
def tree(m,sd,lean):
    R.seed(sd)
    def limb(p,d,r,l,g):
        P=[Vector(p)];q=Vector(d).normalized()
        for i in range(5):q=(q+Vector((R.uniform(-.24,.24),R.uniform(-.14,.14),R.uniform(-.06,.16)))).normalized();P.append(P[-1]+q*l/5)
        tube(m,P,[r*(1-.42*i/5) for i in range(6)],seg=9 if g<2 else 6,disp=.02 if g<2 else 0,dsc=7)
        if g<4 and r>.010:
            for k in range(3 if g<1 else 2+(R.random()<.45)):t=P[5 if k<2 else R.choice([2,3,4])];s=(1 if k%2 else -1);limb(t,q+Vector((s*R.uniform(.45,1.05),R.uniform(-.4,.4),R.uniform(-.05,.40))),r*R.uniform(.44,.60),l*R.uniform(.56,.78),g+1)
        elif r>.004:spike(m,P[-1],P[-1]+q*l*.4,r*.6,4,sd,0)
    limb((-.06*lean,0,0),(lean*.42,0,1),.115,.72,0)
    for i in range(7):a=i*.9+R.uniform(-.2,.2);tube(m,[(math.cos(a)*.03,math.sin(a)*.03,.18),(math.cos(a)*.16,math.sin(a)*.12,.05),(math.cos(a)*R.uniform(.28,.42),math.sin(a)*.24,-.04)],[.066,.044,.012],seg=7,disp=.015)
def drum(m,z,r,h,sd,fl=12,x=0,t=(0,0,0)):
    """one block of a fluted column, its edges knocked off"""
    vs=[];fs=[];n=fl*4;K_=6;RT=Euler(t).to_matrix()
    for k in range(K_+1):
        for i in range(n):a=i*2*math.pi/n;q=r*(1-.055*(.5+.5*math.cos(a*fl)))*(1+.05*MN.noise(Vector((math.cos(a)*2+sd,math.sin(a)*2,z*3+k*.6))))*(.95 if k in(0,K_) else 1);v=RT@Vector((math.cos(a)*q,math.sin(a)*q,h*(k/K_-.5)));vs.append((v.x+x,v.y,v.z+z+h/2))
    for k in range(K_):
        for i in range(n):j=(i+1)%n;fs.append((k*n+i,k*n+j,(k+1)*n+j,(k+1)*n+i))
    fs+=[tuple(range(n))[::-1],tuple(range(K_*n,(K_+1)*n))];mesh(vs,fs,m,0,disp=.03,dsc=5,sub=1)
def column(m,h,d,broken=0,r=.20,sd=0):
    m0=m;m=BD();R.seed(sd+3);box(m,(0,0,.06),(.62,.5,.13),j=.05);box(m,(0,0,.17),(.52,.42,.10),j=.05);z=.22;i=0
    while z<h-.05:q=min(R.uniform(.26,.36),h-z);drum(m0 if i in(0,1,3) else m,z,r*(1-.05*z),q*.975,sd+i,x=R.uniform(-.012,.012),t=(0,R.uniform(-.02,.02),R.random()));z+=q;i+=1
    if broken:
        for i in range(5):a=i*1.25;spike(m,(math.cos(a)*r*.6,math.sin(a)*r*.5,h-.1),(math.cos(a)*r*.75,math.sin(a)*r*.5,h+R.uniform(.05,.26)),r*.42,5,i,.04)
    else:box(m,(0,0,h+.05),(.50,.42,.11),j=.05);box(m,(0,0,h+.16),(.62,.50,.12),j=.06)
    rubble(d,9,.36,.05,.13,.55,sd)
def hexes(m,d):
    for i in range(19):
        x=(i%7-3)*.150+(.075 if (i//7)%2 else 0);y=.16-.15*(i//7);h=(1.42-.62*abs(x+.05*(i%3))-.20*(i//7))*R.uniform(.62,1.08);n=6;vs=[];r=.086
        for z,k in((0,1.),(h*.5,1.02),(h-.03,.99),(h,.90)):
            for j in range(n):a=j*math.pi/3+.1;vs.append((x+math.cos(a)*r*k+R.uniform(-.004,.004),y+math.sin(a)*r*k,z+(R.uniform(-.03,.02) if z else 0)))
        fs=[(k*n+j,k*n+(j+1)%n,(k+1)*n+(j+1)%n,(k+1)*n+j) for k in range(3) for j in range(n)]+[tuple(range(3*n,4*n))];mesh(vs,fs,m,0,sub=2,disp=.022,dsc=7)
    rubble(d,14,.62,.05,.14,.42,4,.6)
def pillar(m,k,d):
    """what holds hell up: black stone, cut with faces, and nobody has mended it"""
    R.seed(k+9);H=[1.42,2.05,2.05,1.95][k];BN=mat('bn',(.40,.31,.21),scale=9,bump=.8,dark=.35);tl=Matrix.Rotation(.13 if k==3 else 0,4,'Y');o0=set(bpy.context.scene.objects)
    box(m,(0,0,.10),(1.02,.74,.20),j=.04,rough=.05);box(m,(0,0,.27),(.86,.62,.16),j=.04,rough=.04);z=.35
    while z<H-.05:q=min(R.uniform(.30,.42),H-z);box(m,(R.uniform(-.012,.012),0,z+q/2),(.60*R.uniform(.96,1.03),.48,q*.97),(0,0,R.uniform(-.02,.02)),j=.05,rough=.05,bev=.04);z+=q
    for s in(-1,1):tube(m,[(s*.31,-.18,.34),(s*.32,-.19,H*.5),(s*.31,-.18,H-.02)],.052,seg=9,disp=.03)
    if k==0:
        for i in range(6):spike(m,(R.uniform(-.24,.24),R.uniform(-.1,.1),H-.12),(R.uniform(-.28,.28),R.uniform(-.1,.1),H+R.uniform(.05,.28)),.12,5,i,.05)
    else:
        box(m,(0,0,H+.07),(.78,.60,.16),j=.04,rough=.04);box(m,(0,0,H+.23),(.98,.72,.18),j=.05,rough=.05)
        for i in range(3):skull(BN,((i-1)*.25,-.33,H+.08),.082,(0,0,(i-1)*.12))
    skull(BN,(0,-.27,.86 if k!=2 else 1.12),.15,(-.05,0,.06));[spike(m,(s*.13,-.27,(.97 if k!=2 else 1.23)),(s*.30,-.30,(1.20 if k!=2 else 1.46)),.045,6,k,0) for s in(-1,1)]
    for i in range(3):tube(IR(),[(-.33,-.24,.62+.45*i),(0,-.31,.54+.45*i),(.33,-.24,.62+.45*i)],.020,seg=6)
    if k==3:
        for o in set(bpy.context.scene.objects)-o0:o.matrix_world=tl@o.matrix_world
        rock(m,(.62,-.1,.09),(.26,.22,.22),5);rock(m,(.44,-.25,.05),(.14,.12,.12),6)
    rubble(d,12,.62,.05,.13,.42,k*5,.7)
def pikes():
    i=IR();b=mat('bn',(.44,.35,.24),scale=9,bump=.8,dark=.3);bl=mat('bl',(.16,.012,.008),rough=.25,coat=.7,scale=9);d=DH()
    for k,(x,h,a) in enumerate(((-.34,1.02,-.05),(0,1.30,.02),(.34,.92,.07))):
        tube(i,[(x-a*.2,0,-.05),(x+a*.4,0,h*.5),(x+a,0,h)],.024,seg=7);spike(i,(x+a,0,h-.02),(x+a*1.3,0,h+.26),.052,4,k,0);skull(b,(x+a,-.02,h-.10),.115,(.18,0,(k-1)*.4));tube(bl,[(x+a-.01,-.04,h-.20),(x+a*.6-.012,-.04,h-.44)],[.022,.006],seg=6)
    rubble(d,20,.52,.05,.16,.40,3,.1)
def totem():
    b=mat('bn',(.44,.35,.24),scale=9,bump=.8,dark=.3);i=IR();d=DH();tube(i,[(0,.06,0),(0,.06,1.68)],.035,seg=7);spike(i,(0,.06,1.62),(0,.06,1.92),.06,4,2,0)
    for k in range(6):skull(b,(R.uniform(-.03,.03),-.02,.20+.255*k),.140-.007*k,(.1,0,R.uniform(-.5,.5)))
    for s in(-1,1):
        tube(b,[(s*.08,0,.86),(s*.30,-.02,.92),(s*.46,-.02,1.14),(s*.44,-.03,1.34)],[.045,.050,.040,.012],seg=8)
        for q in range(4):tube(b,[(s*.05,.02,.40+.10*q),(s*.24,-.07,.42+.10*q),(s*.26,-.15,.34+.10*q)],[.020,.022,.008],seg=6)
    rubble(d,16,.42,.05,.14,.42,5,.1);rubble(b,8,.44,.04,.09,.42,9,.3)
def gallows(hook):
    """a post, an arm, a chain, and what is at the end of it"""
    w=mat('gwd',(.095,.055,.035),rough=.9,scale=10,bump=1.,dark=.3);i=IR();r=RU();d=DH();b=mat('bn',(.44,.35,.24),scale=9,bump=.8,dark=.3);bl=mat('bl',(.16,.012,.008),rough=.25,coat=.7,scale=9)
    box(w,(-.36,0,.80),(.13,.13,1.66),(0,-.03,0),j=.05,rough=.03);box(w,(-.02,0,1.58),(.86,.12,.12),(0,.02,0),j=.05,rough=.03);box(w,(-.20,0,1.36),(.08,.09,.50),(0,.80,0),j=.05);spike(i,(-.40,0,1.60),(-.43,0,1.84),.07,4,1,0)
    n=5 if hook else 3
    for k in range(n):
        z=1.48-k*.085;P=[(.28+(math.cos(a)*.030 if k%2 else 0),math.cos(a)*.030 if not k%2 else 0,z+math.sin(a)*.052) for a in [j*math.pi/5 for j in range(11)]];tube(r,P,.013,seg=6)
    z=1.48-n*.085
    if hook:
        P=[(.28,0,z+.04),(.28,0,z-.24)]+[(.28-.15+math.cos(a)*.15,0,z-.26-math.sin(a)*.17) for a in [j*.40 for j in range(8)]];tube(i,P,[.030]*3+[.040]*5+[.030,.006],seg=9,disp=.006);spike(i,(.02,0,z-.37),(.10,0,z-.26),.020,4,1,0);tube(bl,[(.13,-.03,z-.44),(.125,-.03,z-.60)],[.024,.005],seg=6);rock(bl,(.13,-.02,z-.42),(.10,.08,.07),3)
    else:
        for a in range(8):q=a*math.pi/4;tube(i,[(.28+math.cos(q)*.03,math.sin(q)*.03,z+.06),(.28+math.cos(q)*.17,math.sin(q)*.15,z-.10),(.28+math.cos(q)*.17,math.sin(q)*.15,z-.62)],.013,seg=5)
        for zz in(z-.10,z-.36,z-.62):tube(i,[(.28+math.cos(q)*.175,math.sin(q)*.155,zz) for q in [j*math.pi/8 for j in range(17)]],.017,seg=5)
        skull(b,(.26,-.03,z-.40),.09,(.25,0,.3));tube(b,[(.28,.02,z-.46),(.30,.03,z-.62)],.035,seg=6);[tube(b,[(.28,.03,z-.50-.035*k),(.28+s*.09,-.03,z-.50-.035*k),(.28+s*.05,-.09,z-.53-.035*k)],.011,seg=5) for k in range(3) for s in(-1,1)]
    rubble(d,14,.34,.05,.14,.42,2,.1)
    for o in list(bpy.context.scene.objects)[-14:]:o.location.x-=.32
def demon():
    m=HS();g=mat('dg',(1,.4,.1),bump=0,emit=(1,.26,.02,3.5));d=DH();b=mat('bn',(.34,.26,.18),scale=9,bump=.8,dark=.35);box(m,(0,.04,.12),(1.24,.72,.24),j=.05,rough=.05);box(m,(0,.04,.32),(1.02,.60,.18),j=.05,rough=.04)
    rock(m,(0,.04,.74),(.78,.50,.78),3);rock(m,(-.24,-.08,.62),(.34,.30,.36),4);rock(m,(.24,-.08,.62),(.34,.30,.36),5);rock(m,(0,-.04,1.10),(.60,.44,.44),6);skull(m,(0,-.16,1.40),.20)
    for s in(-1,1):
        rock(g,(s*.064,-.31,1.42),(.045,.02,.04),7);tube(b,[(s*.10,-.08,1.52),(s*.30,-.08,1.66),(s*.42,-.12,1.86),(s*.34,-.18,2.02)],[.075,.062,.040,.006],seg=9);tube(m,[(s*.32,-.02,1.16),(s*.46,-.12,.86),(s*.30,-.30,.62)],[.13,.10,.09],seg=10,disp=.03)
        for k in range(4):tube(m,[(s*.26,.14,1.20),(s*(.50+.04*k),.22,1.50-.20*k),(s*(.72-.03*k),.20,1.20-.26*k)],[.05,.036,.012],seg=6)
        mesh([(s*.24,.16,1.22),(s*.52,.23,1.50),(s*.70,.20,1.18),(s*.62,.20,.68),(s*.30,.18,.62)],[(0,1,2),(0,2,3),(0,3,4)],m,0,sub=3,disp=.05,dsc=5)
    rock(g,(0,-.30,.92),(.17,.06,.17),8);rubble(d,12,.66,.05,.13,.40,2,.7)
def face():
    m=BU(3.);g=mat('dg',(1,.4,.1),bump=0,emit=(1,.26,.02,3.5));d=DT();rock(m,(0,.12,.66),(1.42,.80,1.36),2);rock(m,(-.36,-.20,.80),(.50,.34,.20),3,(0,.28,0));rock(m,(.36,-.20,.80),(.50,.34,.20),4,(0,-.28,0));rock(m,(0,-.30,.60),(.22,.26,.34),5);rock(m,(-.42,-.16,.46),(.36,.30,.34),6);rock(m,(.42,-.16,.46),(.36,.30,.34),7);k=mat('ink',(.004,.003,.003),bump=0);box(k,(0,-.27,.26),(.80,.10,.24),bev=.05);rock(m,(0,-.24,.08),(1.0,.36,.18),8)
    for s in(-1,1):rock(k,(s*.33,-.24,.68),(.26,.16,.14),9);rock(g,(s*.33,-.31,.68),(.085,.05,.07),10)
    for i in range(7):x=(i-3)*.115;spike(m,(x,-.33,.40),(x,-.34,.22),.045,5,i,0);spike(m,(x+.05,-.33,.12),(x+.05,-.35,.28),.040,5,i+9,0)
    rubble(d,14,.80,.06,.18,.36,2,.7)
def golemstone():
    m=BU(3.4);d=DT();
    for (x,y,z,a,b,c),sd in zip(((0,.02,1.00,.92,.56,.72),(-.42,0,1.08,.54,.52,.54),(.42,0,1.08,.54,.52,.54),(0,-.08,1.42,.40,.38,.38),(-.52,-.04,.68,.38,.38,.70),(.52,-.04,.68,.38,.38,.70),(0,0,.64,.70,.46,.56),(-.21,0,.26,.40,.40,.66),(.21,0,.26,.40,.40,.66),(-.55,-.10,.34,.30,.30,.26),(.55,-.10,.34,.30,.30,.26)),range(3,20)):rock(m,(x,y,z),(a,b,c),sd,(0,0,sd))
    g=mat('dg',(1,.4,.1),bump=0,emit=(1,.26,.02,1.6))
    for s in(-1,1):rock(g,(s*.075,-.225,1.43),(.055,.02,.03),2)
    rubble(d,14,.52,.05,.15,.40,3,.3)
def arch():m=BD();voussoirs(m,1.02,.92,.52,.46,.26,9);jamb(m,-.62,.95,.30,.5,5);jamb(m,.62,.95,.30,.5,5);rubble(DT(),18,.86,.06,.18,.34,2,.6);[tube(CO(),[(-.62+.05*i,-.26,1.0-.1*i),(-.60+.1*i,-.29,.5),(-.55+.12*i,-.27,.06)],.018,seg=5) for i in range(3)]
def banner():
    i=IR();c=mat('cl',(.24,.022,.016),rough=.95,scale=12,bump=1.,dark=.22);b=mat('bn',(.44,.35,.24),scale=9,bump=.8,dark=.3);tube(i,[(0,.05,0),(0,.05,1.50)],.028,seg=7);tube(i,[(-.32,.03,1.32),(.32,.03,1.32)],.022,seg=7);spike(i,(0,.05,1.46),(0,.05,1.70),.055,4,1,0);vs=[];n=15;K_=11
    for k in range(K_+1):
        for a in range(n+1):x=(a/n-.5)*.54;z=1.30-.86*k/K_*(1-.22*(abs(math.sin(a*2.1))) if k>K_-4 else 1);vs.append((x*(1-.05*k/K_),-.01+.035*math.sin(a*1.3+k*.5)*k/K_,z))
    mesh(vs,[(k*(n+1)+a,k*(n+1)+a+1,(k+1)*(n+1)+a+1,(k+1)*(n+1)+a) for k in range(K_) for a in range(n) if not(k>K_-5 and MN.noise(Vector((a*.8,k*.7,1)))>.12)],c,1);skull(b,(0,-.07,.98),.105);rubble(DH(),9,.24,.05,.11,.45,2,.1)
def fallen():
    m=BD();[drum(m,-.17,.20,.34,i*3+1,x=0,t=(0,1.5708+R.uniform(-.03,.03),0)) for i in range(0)]
    for i in range(4):
        x=-.50+i*.335;o=set(bpy.context.scene.objects);drum(m,-.16,.205,.32,i*3+1)
        for q in set(bpy.context.scene.objects)-o:q.matrix_world=Matrix.Translation((x+.03*(i==3),R.uniform(-.02,.02),.20+.02*i))@Matrix.Rotation(1.5708+R.uniform(-.04,.04)-(.12 if i==3 else 0),4,'Y')@q.matrix_world
    rubble(DT(),13,.66,.05,.13,.30,3,.5)
def vent():
    m=BU(3.);l=mat('lv',(1,.3,.05),rough=.5,emit=(1,.24,.018,3.),scale=6,dark=.2)
    for i in range(15):a=i*2*math.pi/15;q=.36+.05*(i%3);spike(m,(math.cos(a)*q*1.2,math.sin(a)*q*.75,-.04),(math.cos(a)*.17,math.sin(a)*.11,.50+R.uniform(-.06,.10)),.19,6,i,.05)
    rock(l,(0,0,.46),(.34,.24,.10),3);tube(l,[(.05,-.12,.47),(.13,-.27,.30),(.10,-.42,.06)],[.05,.045,.06],seg=8,disp=.03);rubble(DT(),12,.52,.05,.13,.42,3,.6)
FK=((1,.86,.70),5.8,(.42,.46,.70),1.6);FH=((1,.80,.68),5.6,(.58,.34,.46),1.7)
S=dict(z_vs1=(lambda:crags(BU(),[(0,.05,1.72,.56,.02),(-.34,-.02,.92,.42,-.10),(.34,0,1.08,.42,.10),(.12,-.18,.62,.36,.06)],DT(),1),84,122,FK),z_vs2=(lambda:crags(BD(),[(0,.05,1.32,.48,-.03),(-.28,-.04,.74,.36,-.10),(.29,-.02,.86,.38,.08)],DT(),2),72,96,FK),
z_es1=(lambda:crags(HC(),[(0,.05,1.78,.54,-.02),(-.32,-.02,1.02,.42,-.08),(.32,0,.90,.42,.12),(-.08,-.18,.60,.36,.0)],DH(),3),80,126,FH),z_es2=(lambda:crags(HR(),[(0,.05,1.26,.44,.03),(-.24,-.04,.80,.34,-.10),(.25,-.02,.66,.34,.10)],DH(),4),60,92,FH),
z_vbs=(lambda:hexes(BD(),DT()),80,104,FK),z_vt1=(lambda:tree(CO(),5,-1),140,130,FK),z_vt2=(lambda:tree(CO(),11,1),140,130,FK),z_et1=(lambda:tree(mat('co',(.058,.026,.022),rough=.9,crack=(1,.18,.012,4,2.4,.04),scale=14,bump=1.,dark=.3),23,.6),140,130,FH),
z_vc1=(lambda:column(BU(3.4),1.55,DT(),0,.19,1),44,130,FK),z_fcl=(lambda:column(BU(3.6),1.50,DT(),0,.19,5),44,126,FK),z_vc2=(lambda:column(BU(3.),.86,DT(),1,.19,3),44,86,FK),z_vc3=(fallen,86,40,FK),z_var=(arch,108,112,FK),z_vvn=(vent,72,56,FK),z_vfc=(face,100,92,FK),z_fgo=(golemstone,74,104,FK),
z_vb1=(lambda:(rubble(BU(3.4),9,.34,.22,.42,.42,1,.1),rubble(DT(),12,.44,.05,.14,.42,7,.5)),62,44,FK),z_vb2=(lambda:(rubble(BD(),10,.32,.18,.36,.42,4,.1),rubble(DT(),12,.42,.05,.13,.42,2,.5)),60,40,FK),z_erb=(lambda:(rubble(HR(),10,.30,.18,.36,.42,6,.1),rubble(DH(),12,.40,.05,.13,.42,3,.5)),58,38,FH),
h_pil0=(lambda:pillar(HS(),0,DH()),92,163,FH),h_pil1=(lambda:pillar(HS(),1,DH()),96,164,FH),h_pil2=(lambda:pillar(HS(),2,DH()),108,164,FH),h_pil3=(lambda:pillar(HS(),3,DH()),115,165,FH),
z_esp=(pikes,66,96,FH),z_ebn=(totem,56,120,FH),z_ecg=(lambda:gallows(0),60,110,FH),z_hook=(lambda:gallows(1),60,110,FH),z_edm=(demon,98,118,FH),z_eba=(banner,44,104,FH))
for k in range(5):S['h_st%d'%k]=(lambda k=k:([spike(OB(),(x,y,-.04),(x*1.5+R.uniform(-.05,.05),y,h),w,6,k*5+i,.03,.04) for i,(x,y,h,w) in enumerate(((0,.04,R.uniform(.6,.74),.13),(-.20,-.02,R.uniform(.3,.5),.11),(.20,-.02,R.uniform(.3,.5),.11),(-.08,-.10,R.uniform(.2,.34),.09),(.11,-.10,R.uniform(.2,.34),.09)))],rubble(DH(),8,.32,.05,.11,.4,k,.4)),54,54,FH)
for n in NAMES or S:
    fn,w,h,l=S[n];R.seed(sum(map(ord,n)));clear();fn();lights(*l);W=round(w*K)//2*2;H=round(h*K)//2*2
    # keep every one of them inside the picture its old sprite had
    bpy.context.view_layer.update();P=[o.matrix_world@Vector(c) for o in bpy.context.scene.objects if o.type=='MESH' for c in o.bound_box];ca,sa=math.cos(math.radians(16)),math.sin(math.radians(16));mx=max(abs(p.x) for p in P);up=max(p.z*ca+p.y*sa for p in P);z=min(1.,(W/PX/2-.02)/mx,(H/PX*.90-.02)/up)
    if z<1:
        for o in bpy.context.scene.objects:
            if o.type=='MESH':o.matrix_world=Matrix.Scale(z,4)@o.matrix_world
    shoot('s_'+n,W,H,.10,16)
