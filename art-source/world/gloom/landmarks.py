"""What stands in the open Gloomwood: a burnt farm, a broken tower, a chapel wall, the great hollow oak, camps, stones.
   OUT=<folder> python3 landmarks.py [name ...]     then pack.py puts them on one sheet for the game"""
import os,sys
here=os.path.dirname(os.path.abspath(__file__));NAMES=sys.argv[1:];sys.argv=['x','none'];__file__=here+'/../../gates/forge.py';exec(open(__file__).read())
T_=open(here+'/../towns/towns.py').read();exec(T_[T_.index('WD=lambda'):T_.index('def candles')]);exec(T_[T_.index('def rag('):T_.index('def hut(')])
K=1.5
def moss(m,c=(.050,.066,.022),lo=.52,hi=.66,up=.35):
    """green creeps over whatever faces the sky"""
    if m.get('ms'):return m
    m['ms']=1;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;g=N.new('ShaderNodeNewGeometry');z=N.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=2.3;z.inputs['Detail'].default_value=9;L.new(g.outputs['Position'],z.inputs['Vector']);sx=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],sx.inputs[0])
    a=N.new('ShaderNodeMath');a.operation='MULTIPLY_ADD';a.inputs[1].default_value=up*.5;L.new(sx.outputs[2],a.inputs[0]);L.new(z.outputs['Fac'],a.inputs[2]);r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=lo;r.inputs[2].default_value=hi;L.new(a.outputs[0],r.inputs[0]);x=N.new('ShaderNodeMix');x.data_type='RGBA';x.inputs[7].default_value=(*c,1);L.new(r.outputs[0],x.inputs[0]);L.new(src,x.inputs[6]);L.new(x.outputs[2],b.inputs['Base Color']);return m
ST=lambda:moss(mat('st',(.235,.230,.205),rough=.92,scale=5,bump=1.,dark=.30));SD=lambda:moss(mat('sd',(.150,.150,.140),rough=.92,scale=5,bump=1.,dark=.30));BA=lambda:moss(mat('ba',(.165,.118,.078),rough=.95,scale=6,bump=1.,dark=.22),lo=.60,hi=.76)
DW=lambda:mat('dw',(.185,.135,.090),rough=.92,scale=8,bump=1.,dark=.28);BW=lambda:mat('bw',(.045,.036,.032),rough=.95,scale=9,bump=1.,dark=.3);TH=lambda:moss(mat('th',(.235,.180,.095),rough=1,scale=16,bump=1.,dark=.30),lo=.62,hi=.8);CL=lambda:mat('cl',(.27,.235,.170),rough=.95,scale=9,bump=.6,dark=.35);CR=lambda:mat('cr',(.20,.060,.042),rough=.95,scale=9,bump=.6,dark=.35);DI=lambda:mat('di',(.082,.062,.040),rough=1,scale=7,dark=.45);INK=lambda:mat('ink',(.004,.003,.003),bump=0)
def objs(f):o0=set(bpy.context.scene.objects);f();bpy.context.view_layer.update();return set(bpy.context.scene.objects)-o0
def at(f,x=0,y=0,z=0,rot=0,s=1.,tilt=0):
    for o in objs(f):o.matrix_world=Matrix.Translation((x,y,z))@Matrix.Rotation(rot,4,'Z')@Matrix.Rotation(tilt,4,'Y')@Matrix.Scale(s,4)@o.matrix_world
def rub(n,w,d=.4,sd=0,s0=.06,s1=.18,hole=.4,m=None):
    R.seed(sd)
    for i in range(n):a=R.uniform(0,6.283);q=w*R.uniform(hole,1.);s=R.uniform(s0,s1);rock(m or SD(),(math.cos(a)*q,math.sin(a)*q*d,s*.22),(s*1.2,s,s*.85),sd+i,(R.random()*3,R.random()*3,R.random()*3))
def grass(n,w,d,sd=0,h=.22):
    R.seed(sd);m=mat('gr',(.085,.100,.034),rough=1,bump=0,dark=.4,scale=3);vs=[];fs=[]
    for i in range(n):
        a=R.uniform(0,6.283);q=math.sqrt(R.uniform(.55,1.1));x,y=math.cos(a)*q*w,math.sin(a)*q*d
        for k in range(7):t=R.uniform(-.5,.5);H=h*R.uniform(.5,1.2);b=x+R.uniform(-.06,.06);c=y+R.uniform(-.04,.04);o=len(vs);vs+=[(b-.012,c,0),(b+.012,c,0),(b+t*H*.6,c,H)];fs.append((o,o+1,o+2))
    mesh(vs,fs,m)
def farm():
    """the house burnt from the left: the roof is gone there, the beams stand black"""
    W,D,H=5.0,3.0,1.75;s=ST();R.seed(4)
    def wall(L,sd,br):stonewall(s,L,H,.42,sd,br)
    at(lambda:wall(W,3,.9),y=D/2);at(lambda:wall(D,5,1.5),x=-W/2,rot=math.pi/2);at(lambda:wall(D,8,.2),x=W/2,rot=math.pi/2);at(lambda:wall(W*.40,2,1.5),x=-W*.30,y=-D/2);at(lambda:wall(W*.40,9,.15),x=W*.30,y=-D/2)
    box(INK(),(.0,-D/2+.5,.7),(1.0,.1,1.4));[beam(DW(),(x,-D/2-.12,0),(x,-D/2-.12,1.72),.09) for x in(-.52,.52)];beam(DW(),(-.75,-D/2-.12,1.70),(.75,-D/2-.12,1.74),.10);at(lambda:box(WD(),(0,0,.66),(.86,.07,1.3),rough=.02),x=-.30,y=-D/2-.42,rot=-.9)
    box(INK(),(W*.31,-D/2-.16,1.02),(.62,.18,.52));[box(DW(),(W*.31+x,-D/2-.28,1.02),(.07,.07,.60)) for x in(-.34,0,.34)];[box(DW(),(W*.31,-D/2-.28,z),(.80,.08,.09)) for z in(.72,1.32)]
    # the half of the roof that is left
    zr=H+1.25
    for sgn in(-1,1):
        for i in range(11):
            x=.55+i*.235
            for j in range(9):
                if i<3 and MN.noise(Vector((i*.9,j*.6,sgn)))>-.05-.12*(3-i):continue
                u=j/8.6;box(TH(),(x+R.uniform(-.03,.03),sgn*(u*(D/2+.32)),zr-u*1.42+R.uniform(-.02,.02)),(.27,.30,.16),(-sgn*.70+R.uniform(-.05,.05),R.uniform(-.06,.06),R.uniform(-.05,.05)),bev=.03,rough=.06)
    beam(DW(),(.3,0,zr+.05),(W/2+.45,0,zr+.08),.09)
    # the burnt half
    beam(BW(),(-W/2-.1,0,zr-.45),(.5,0,zr),.08)
    for i in range(6):x=-W/2+.15+i*.46;k=R.uniform(.45,1);[tube(BW(),[(x,-g*(D/2+.1),H-.05),(x+R.uniform(-.1,.1),-g*(D/2+.1)*(1-k*.95),H+1.15*k)],[.06,.04],seg=6,sm=0,disp=.03,dsc=6) for g in((1,-1) if i!=2 else (1,))]
    [beam(BW(),(-1.9+i*.5,-1.7-.2*i,.06),(-1.2+i*.7,-2.2+.2*i,.10),.06) for i in range(3)]
    # chimney
    at(lambda:stonewall(SD(),.75,3.75,.62,7),x=W/2-.55,y=.75);rub(26,2.9,.62,5,.10,.34,.72,ST());grass(90,2.95,1.95,2,.30)
def barn():
    W,H=3.6,1.9;R.seed(6)
    for i in range(16):x=-W/2+i*W/15;h=H*R.uniform(.82,1.02);box(DW() if i%3 else WD(),(x,-1.1,h/2),(.21,.07,h),(R.uniform(-.03,.03),R.uniform(-.03,.03),0),rough=.02) if not 5<i<10 else 0
    for i in range(12):y=-1.1+i*.2;box(DW(),(W/2,y,H/2),(.07,.18,H*R.uniform(.9,1.02)),rough=.02);box(WD(),(-W/2,y,H/2),(.07,.18,H*R.uniform(.7,1.02)),rough=.02)
    box(INK(),(0,-.4,.9),(1.4,.1,1.8));zr=H+1.15
    for g in(-1,1):
        for i in range(15):
            if (i,g) in((4,-1),(5,-1),(9,-1),(3,1)):continue
            box(DW(),(-W/2-.2+i*.285,g*.66,H+.52),(.27,1.72,.06),(-g*.78+R.uniform(-.03,.03),0,R.uniform(-.03,.03)),bev=.01,rough=.03)
    beam(WD(),(-W/2-.3,0,zr),(W/2+.35,0,zr),.07);at(hay,x=2.4,y=-1.0,s=.7);rub(9,2.2,.7,3,.08,.2,.8);grass(70,2.2,1.5,5,.3)
def hay():
    """a rick: straw combed down from the top, a pole through it"""
    m=mat('hy',(.40,.30,.125),rough=1,scale=26,bump=1.,dark=.42);R.seed(2);P=lambda a,z:Vector((math.cos(a)*.82*(1-z**2.1)**.62*(1+.05*math.sin(a*5)),math.sin(a)*.74*(1-z**2.1)**.62,z*1.42))
    vs=[P(i*math.pi/14,k/12)*.95 for k in range(12) for i in range(28)]+[Vector((0,0,1.36))];mesh(vs,[(k*28+i,k*28+(i+1)%28,(k+1)*28+(i+1)%28,(k+1)*28+i) for k in range(11) for i in range(28)]+[(11*28+i,11*28+(i+1)%28,12*28) for i in range(28)],mat('hd',(.20,.145,.060),rough=1,scale=26,bump=1.,dark=.4),1)
    vs=[];fs=[]
    for i in range(3600):
        a=R.uniform(0,6.283);z=R.random()**.9*.97;b=a+R.uniform(-.10,.10);z1=max(0,z-R.uniform(.10,.24));p,q=P(a,z)*R.uniform(.97,1.05),P(b,z1)*R.uniform(1.0,1.12);w=(q-p).cross(p+Vector((0,0,.4))).normalized()*.008;o=len(vs);vs+=[p-w,p+w,q+w*.6,q-w*.6];fs.append((o,o+1,o+2,o+3))
    for i in range(260):a=R.uniform(0,6.283);d=R.uniform(.80,1.02);t=R.uniform(0,3.1);x,y=math.cos(a)*d,math.sin(a)*d*.85;o=len(vs);c_,s_=math.cos(t)*.12,math.sin(t)*.12;vs+=[(x-c_,y-s_,.02),(x-c_,y-s_,.035),(x+c_,y+s_,.035),(x+c_,y+s_,.02)];fs.append((o,o+1,o+2,o+3))
    mesh(vs,fs,m);[tube(mat('rp',(.2,.16,.1)),[P(k*math.pi/12,.62)*1.05 for k in range(25)],.014,seg=5)];beam(WD(),(0,0,1.2),(.03,0,1.80),.035)
def scare():
    beam(DW(),(0,0,0),(0,0,1.75),.05);beam(DW(),(-.62,0,1.24),(.62,0,1.30),.04);rag(CR(),[(-.55,-.06,1.34),(.55,-.06,1.38),(.34,-.04,.42),(-.30,-.04,.36)],-.02,14,.20,3);rag(CL(),[(-.24,-.10,1.35),(.24,-.10,1.35),(.20,-.12,.62),(-.20,-.12,.60)],-.04,10,.25,8);rock(CL(),(0,-.02,1.62),(.30,.28,.34),3);[rock(INK(),(x,-.155,1.64),(.06,.04,.07),2) for x in(-.065,.065)];tube(INK(),[(-.08,-.15,1.55),(0,-.165,1.53),(.08,-.15,1.55)],.010,seg=5)
    tube(WD(),[(0,0,1.76),(0,0,1.80),(0,0,1.84),(.04,0,2.06)],[.30,.29,.16,.03],seg=12,sm=0,disp=.03);[tube(TH(),[(s*.55,0,1.29),(s*.80,-.02,1.20+.05*k)],[.03,.012],seg=5) for s in(-1,1) for k in range(4)];grass(14,.3,.2,1,.25)
def fence(k):
    R.seed(k+3);n=4
    for i in range(n):x=-1.0+i*2/3;beam(DW(),(x,0,-.05),(x+R.uniform(-.06,.06),0,.78*R.uniform(.85,1.1)),.055)
    for z in(.30,.60):
        if k and z>.4:beam(DW(),(-1.05,-.04,z),(.1,-.04,z+.02),.038);beam(DW(),(.05,-.10,.50),(.8,-.3,.03),.038)
        else:beam(DW(),(-1.05,-.04,z),(1.05,-.04,z+R.uniform(-.05,.05)),.038)
    grass(26,1.05,.10,k,.26)
def wagon():
    def bed():
        for i in range(6):box(DW() if i%2 else WD(),(0,-.42+i*.168,.72),(2.3,.155,.06),rough=.02)
        for g in(-1,1):[box(WD(),(0,g*.50,.86+j*.17),(2.3,.05,.15),rough=.02) for j in range(2)];[beam(WK(),(x,g*.54,.62),(x,g*.54,1.2),.035) for x in(-1.05,0,1.05)]
        beam(WK(),(-.8,-.7,.46),(-.8,.7,.46),.05);beam(WK(),(.8,-.7,.46),(.8,.7,.46),.05)
    def wheel(r=.46):
        tube(WD(),[(math.cos(a)*r,0,math.sin(a)*r) for a in [i*math.pi/12 for i in range(25)]],.045,seg=7,sm=0);tube(IR(),[(math.cos(a)*(r+.04),0,math.sin(a)*(r+.04)) for a in [i*math.pi/12 for i in range(25)]],.022,seg=5);[beam(DW(),(0,0,0),(math.cos(a)*r,0,math.sin(a)*r),.024) for a in [i*math.pi/4 for i in range(8)]];tube(WK(),[(0,-.09,0),(0,.09,0)],.08,seg=8)
    at(bed,tilt=.20,z=-.10);at(wheel,x=-.8,y=-.72,z=.56);at(wheel,x=-.8,y=.72,z=.56);at(wheel,x=1.35,y=-.95,z=.09,rot=.4,tilt=0) if 0 else None
    for o in objs(wheel):o.matrix_world=Matrix.Translation((1.35,-.85,.08))@Matrix.Rotation(1.45,4,'X')@o.matrix_world
    at(lambda:crate(.42),x=.30,y=-1.05,rot=.5);at(lambda:crate(.34),x=-.25,y=-1.25,rot=-.2);at(barrel,x=1.55,y=.2,s=.72);beam(WD(),(-1.1,0,.62),(-2.1,-.35,.05),.045);rag(CL(),[(-.9,.5,1.35),(.6,.5,1.05),(.5,-.62,.95),(-.9,-.60,1.24)],.10,14,.24,5);grass(40,1.7,.9,4,.24)
def tent(k):
    m=CL() if k==0 else CR();H=1.55;R.seed(k)
    for g in(-1,1):rag(m,[(g*.02,-1.0,H),(g*.02,1.0,H-.05),(g*1.05,1.1,.0),(g*1.05,-1.1,.0)],.10,16,.42 if k==0 else .30,k*5+g)
    box(INK(),(0,.2,.45),(1.2,.05,.9));[beam(DW(),(g*.10,y,H+.18),(-g*.55,y-.04,0),.035) for g in(-1,1) for y in(-1.02,)];beam(DW(),(0,-1.1,H),(0,1.1,H-.04),.035);[tube(mat('rp',(.2,.16,.1)),[(0,-1.05,H),(g*.5,-1.9,0)],.010,seg=5) for g in(-1,1)]
    at(lambda:box(CL(),(0,0,.06),(.5,1.1,.10),bev=.05,rough=.05),x=.32,y=-.75,rot=.2);grass(30,1.15,1.1,k,.2)
def fire():
    R.seed(3)
    for i in range(11):a=i*.571;rock(SD(),(math.cos(a)*.42,math.sin(a)*.36,.07),(.24,.2,.2),i)
    for i in range(6):a=i*1.05;beam(BW(),(math.cos(a)*.32,math.sin(a)*.28,.05),(-math.cos(a)*.05,-math.sin(a)*.05,.28),.045)
    rock(mat('em',(1,.3,.05),emit=(1,.24,.03,5)),(0,0,.05),(.42,.36,.10),2);[beam(DW(),(g*.75,0,0),(g*.70,0,.95),.035) for g in(-1,1)];beam(DW(),(-.80,0,.92),(.80,0,.95),.03);tube(IR(),[(0,0,.92),(0,0,.66)],.010,seg=5);tube(IR(),[(0,0,.40),(0,0,.46),(0,0,.58),(0,0,.66),(0,0,.67)],[.08,.16,.18,.15,.02],seg=14)
def logs():
    R.seed(8)
    for r,n in enumerate((4,3,2)):
        for i in range(n):x=(i-(n-1)/2)*.40;tube(BA(),[(x,-.8,.20+r*.34),(x+R.uniform(-.03,.03),.0,.20+r*.34),(x,.8,.20+r*.34)],.19,seg=11,sm=0,disp=.03,dsc=6);tube(DW(),[(x,-.83,.20+r*.34),(x,-.80,.20+r*.34)],.175,seg=11,sm=0)
    [beam(DW(),(g*.92,-.5,0),(g*.90,-.5,.85),.045) for g in(-1,1)];tube(BA(),[(1.45,-.55,0),(1.45,-.55,.34)],[.27,.23],seg=12,sm=0,disp=.04);tube(DW(),[(1.45,-.55,.33),(1.45,-.55,.36)],.215,seg=12,sm=0);beam(DW(),(1.50,-.60,.42),(1.78,-.85,.98),.026);at(lambda:mesh([(-.02,0,-.10),(-.02,0,.10),(-.26,0,.14),(-.26,0,-.16)],[(0,1,2,3)],IR(),bev=0,sub=0),x=1.52,y=-.62,z=.44);rub(8,1.3,.6,2,.05,.12,.7,DW());grass(24,1.4,.9,2,.2)
def tower():
    """a round watchtower, its top bitten off"""
    R.seed(11);r0=1.30;z=0;k=0;m=ST()
    while z<5.2:
        h=R.uniform(.28,.38);n=20
        for i in range(n):
            a=(i+(k%2)*.5)*2*math.pi/n+R.uniform(-.02,.02);top=3.0+1.9*(.5+.5*math.sin(a*1.0+2.4))+.5*MN.noise(Vector((a*1.3,2,2)));r=r0*(1-.022*z)
            if z>top or abs(math.atan2(math.sin(a+1.57),math.cos(a+1.57)))<.34 and z<1.45 or abs(math.atan2(math.sin(a+1.15),math.cos(a+1.15)))<.10 and 2.1<z<2.8:continue
            box(m if (i*7+k*3)%5 else SD(),(math.cos(a)*r,math.sin(a)*r,z+h/2),(.40,2*math.pi*r/n*.97,h*.96),(0,0,a),bev=.035,rough=.05,j=.05)
        z+=h;k+=1
    tube(INK(),[(0,0,.0),(0,0,2.85)],r0-.22,seg=18,sm=0);at(lambda:voussoirs(SD(),.50,.95,.24,.4,.26,7),y=-r0-.02) if 0 else [box(SD(),(0,-r0-.10,1.52),(1.05,.36,.24),rough=.04)]
    [beam(DW(),(-.9+i*.45,-.9,2.95+.03*i),(-.7+i*.42,.95,3.0),.07) for i in range(4)];at(lambda:[beam(DW(),(g*.17,0,0),(g*.17,0,2.6),.035) for g in(-1,1)]+[beam(DW(),(-.2,0,.2+i*.3),(.2,0,.2+i*.3),.025) for i in range(8)],x=1.05,y=-1.45,tilt=-.10)
    rub(34,2.15,.72,6,.14,.42,.66,ST());rag(CR(),[(-1.10,-.95,3.6),(-.62,-1.22,3.55),(-.60,-1.27,2.35),(-1.12,-1.0,2.45)],.0,14,.22,2);grass(70,2.1,1.5,8,.28);box(FI((1,.45,.12),4),(.50,-1.13,2.45),(.16,.06,.5))
def chapel():
    m=ST();W=4.4;R.seed(5)
    def inside(x,z):# the hole of the pointed window and of the door
        def arch(cx,w,z0,h):q=abs(x-cx)/w;return q<1 and z0<z<z0+h*(1-.55*q**2.2)
        return arch(0,.72,1.55,2.35) or arch(-1.45,.40,.55,1.7) or arch(1.45,.40,.55,1.7)
    z=0;r=0
    while z<4.7:
        h=R.uniform(.26,.34);x=-W/2-(.22 if r%2 else 0)
        while x<W/2:
            w=R.uniform(.34,.58);cx=x+w/2;top=4.7-abs(cx+.25)*1.05-(1.3*max(0,cx-.5)) +.45*MN.noise(Vector((cx*1.1,3,3)))
            if z+h*.5<top and not any(inside(cx+d,z+h*.5) for d in(-w*.34,0,w*.34)):box(m if R.random()<.8 else SD(),(cx,R.uniform(-.02,.02),z+h/2),(w*.97,.50,h*.96),(0,0,R.uniform(-.02,.02)),bev=.035,rough=.05,j=.04)
            x+=w
        z+=h;r+=1
    def rim(cx,w,z0,h,rr):
        P=[(cx+w*q,-.24,z0+h*(1-.55*abs(q)**2.2)) for q in np.linspace(-1,1,17)];tube(SD(),[(cx-w,-.24,z0)]+P+[(cx+w,-.24,z0)],rr,seg=7,sm=0,disp=.02);return
    rim(0,.74,1.55,2.35,.085);rim(-1.45,.42,.55,1.7,.06);rim(1.45,.42,.55,1.7,.06);tube(SD(),[(0,-.2,1.55),(0,-.2,2.9)],.05,seg=7);tube(SD(),[(-.05,-.2,2.85),(-.32,-.2,3.2),(-.50,-.2,3.15)],.04,seg=6)
    for g in(-1,1):
        for j in range(3):at(lambda:stonewall(m,.55-.05*j,(3.1,2.2,1.2)[j]*(1 if g<0 else .62),.45,j+5),x=g*(W/2+.05),y=-.30-.30*j)
    rub(40,2.75,.42,9,.12,.38,.55,m);at(lambda:grave(ST(),1.0,.10),x=-1.2,y=-1.15,s=.9);at(lambda:grave(SD(),.9,-.16),x=1.35,y=-1.3,s=.85);[tube(mat('iv',(.070,.095,.030),rough=.9,scale=12,dark=.35),[(x0,-.30,0),(x0+.1,-.32,.9),(x0-.12,-.31,1.7+.4*k),(x0+.1,-.3,2.5+.4*k)],[.09,.08,.07,.02],seg=6,disp=.07,dsc=9) for k,x0 in enumerate((-2.0,-.95,.95))];grass(80,2.7,.9,7,.28)
exec(T_[T_.index('def grave('):T_.index('def render(')])
def oak():
    """as old as the wood, and hollow"""
    m=BA();R.seed(17)
    H=3.1;n=34;K_=22;vs=[];fs=[]
    for k in range(K_+1):
        u=k/K_
        for i in range(n):
            a=i*2*math.pi/n;r=1.05*(1-.42*u**.8)+.95*math.exp(-u*7.)*(.55+.45*math.cos(a*6+.6))+.10*math.sin(a*9+u*3)+.13*MN.noise(Vector((math.cos(a)*1.5,math.sin(a)*1.5,u*3)));vs.append((math.cos(a)*r+.25*math.sin(u*2.4),math.sin(a)*r*.92,u*H-.05))
    for k in range(K_):
        for i in range(n):
            j=(i+1)%n;a=(i+.5)*2*math.pi/n;u=(k+.5)/K_
            q=((math.atan2(math.sin(a+1.45),math.cos(a+1.45)))/.42)**2+((u-.24)/.25)**2
            if q<1:continue
            fs.append((k*n+i,k*n+j,(k+1)*n+j,(k+1)*n+i))
    mesh(vs,fs,m,1,sub=1,disp=.10,dsc=4);tube(INK(),[(0,.10,0),(.1,.10,2.4)],[.80,.55],seg=16);rock(FI((.65,1,.45),1.6),(.05,-.66,.42),(.10,.08,.22),4);rock(FI((.65,1,.45),1.6),(.22,-.68,.72),(.07,.06,.10),5);rock(FI((.65,1,.45),1.6),(-.12,-.68,.90),(.05,.05,.07),6)
    def limb(p,d,r,l,g,sd):
        P=[Vector(p)];q=Vector(d).normalized();rs=[r]
        for i in range(6):q=(q+Vector((R.uniform(-.30,.30),R.uniform(-.2,.2),R.uniform(-.14,.22)))).normalized();P.append(P[-1]+q*l/6);rs.append(r*(1-.50*(i+1)/6))
        tube(m,P,rs,seg=12 if g<1 else 7,disp=.05 if g<2 else 0,dsc=5)
        if g<4 and r>.018:
            for k in range(3 if g<2 else 2):t=P[6 if k<2 else 4];s=(1 if k%2 else -1);limb(t,q+Vector((s*R.uniform(.5,1.1),R.uniform(-.5,.5),R.uniform(-.1,.45))),rs[-1]*R.uniform(.62,.85),l*R.uniform(.58,.76),g+1,sd+k)
        else:LV.append(P[-1])
    global LV;LV=[]
    for d,r,l in(((-1.1,-.1,.9),.42,1.9),((.95,.1,1.0),.46,1.9),((-.1,.3,1.3),.44,1.7),((-1.3,.2,.35),.26,1.5),((1.35,-.1,.30),.27,1.6)):limb((.17+d[0]*.35,0,2.75 if d[2]>.5 else 2.35),d,r,l,0,3)
    lf=mat('lf',(.095,.105,.034),rough=1,scale=4,bump=0,dark=.32);vs=[];fs=[]
    for p in LV:
        for c in range(26):
            v=Vector((R.gauss(0,.26),R.gauss(0,.22),R.gauss(0,.17)));q=p+v;e=Euler((R.uniform(-1,1),R.uniform(-1,1),R.uniform(0,6.28))).to_matrix();s=R.uniform(.045,.085);o=len(vs);vs+=[q+e@Vector((-s,0,0)),q+e@Vector((0,-s*.6,0)),q+e@Vector((s,0,0)),q+e@Vector((0,s*.6,0))];fs.append((o,o+1,o+2,o+3))
    mesh(vs,fs,lf)
    for i in range(9):a=i*.70+.2;tube(m,[(math.cos(a)*.9,math.sin(a)*.8,.32),(math.cos(a)*1.6,math.sin(a)*1.2,.10),(math.cos(a+.2)*2.4,math.sin(a+.2)*1.6,-.05)],[.24,.15,.04],seg=8,disp=.05,dsc=5)
    grass(90,2.2,1.5,9,.26);rub(9,2.1,.7,4,.08,.22,.7)
def stone(k):
    R.seed(k);m=ST();h=(1.95,1.55,2.2)[k];vs=[];fs=[];n=10;K_=9;ph=k*2.
    for a in range(K_+1):
        u=a/K_
        for i in range(n):t=i*2*math.pi/n;r=(.36-.10*u)*(1+.22*MN.noise(Vector((math.cos(t)*1.3+k*4,math.sin(t)*1.3,u*2))))*(1 if u<.94 else .72);vs.append((math.cos(t)*r*1.15+(.10,-.16,.04)[k]*u,math.sin(t)*r*.62,u*h-.06+(.10*math.cos(t+ph) if a==K_ else 0)))
    for a in range(K_):
        for i in range(n):j=(i+1)%n;fs.append((a*n+i,a*n+j,(a+1)*n+j,(a+1)*n+i))
    fs.append(tuple(range(K_*n,(K_+1)*n)));mesh(vs,fs,m,0,sub=2,disp=.10,dsc=4);g=mat('gl',(.5,1,.7),emit=(.30,1.,.55,1.5),bump=0)
    x0=(.05,-.08,.02)[k];tube(g,[(x0+math.cos(a)*.13*(a/9+.25),-.30,h*.56+math.sin(a)*.15*(a/9+.25)) for a in np.linspace(0,10,26)],.013,seg=5);tube(g,[(x0,-.31,h*.40),(x0,-.31,h*.24)],.012,seg=5);rub(8,.52,.6,k,.06,.16,.6);grass(24,.5,.32,k,.26)
def altar():
    m=ST();box(m,(0,0,.30),(1.5,.8,.22),(0,0,.05),bev=.05,rough=.06);box(m,(0,0,.52),(1.75,.95,.20),(0,.02,.05),bev=.05,rough=.06);[rock(SD(),(g*.5,0,.12),(.5,.6,.34),g+4) for g in(-1,1)];skull(BO(),(-.35,-.15,.76),.13,(0,0,.4));candles_(5);tube(mat('bl',(.12,.01,.008),rough=.4),[(.2,-.2,.63),(.35,-.45,.62),(.36,-.50,.30)],[.10,.07,.02],seg=8);grass(30,.95,.6,2,.24)
def candles_(n):
    for i in range(n):x=.15+.13*i;y=.18*math.sin(i*2.3);h=.10+.07*(i%3);tube(WX(),[(x,y,.62),(x,y,.62+h)],.035,seg=7);tube(FI((1,.62,.22),9),[(x,y,.63+h),(x,y,.68+h),(x,y,.76+h)],[.010,.024,.003],seg=6)
def well():
    R.seed(4)
    for r in range(4):
        for i in range(13):a=(i+(r%2)*.5)*2*math.pi/13;box(ST(),(math.cos(a)*.56,math.sin(a)*.56,.11+r*.21),(.24,.27,.20),(0,0,a),bev=.03,rough=.04,j=.06)
    tube(INK(),[(0,0,.0),(0,0,.76)],.44,seg=16);[beam(DW(),(g*.66,0,0),(g*.62,0,1.75),.055) for g in(-1,1)];beam(DW(),(-.70,0,1.35),(.70,0,1.35),.06);[box(DW(),(-.75+i*.25,g*.30,1.86),(.24,.72,.05),(-g*.62,0,R.uniform(-.04,.04)),rough=.02) for i in range(7) for g in(-1,1) if (i,g)!=(4,-1)];tube(mat('rp',(.2,.16,.1)),[(0,0,1.35),(0,-.02,.9)],.014,seg=5);at(barrel,y=-.02,z=.70,s=.32);rub(7,.9,.7,2,.07,.16,.75);grass(30,.85,.65,3,.24)
def sign():
    beam(DW(),(0,0,0),(.03,0,1.5),.05);[at(lambda:mesh([(-.38,-.03,-.09),(.30,-.03,-.10),(.44,-.03,0),(.30,-.03,.10),(-.38,-.03,.09),(-.38,.03,-.09),(.30,.03,-.10),(.44,.03,0),(.30,.03,.10),(-.38,.03,.09)],[(0,1,2,3,4),(9,8,7,6,5)]+[(i,i+5,(i+1)%5+5,(i+1)%5) for i in range(5)],WD(),sub=2,disp=.02,dsc=6),x=dx,y=-.05,z=z,rot=ro,tilt=t) for dx,z,ro,t in((.12,1.30,0,.05),(-.10,1.05,3.05,.06),(.08,.82,.1,-.10))];rub(6,.25,.7,1,.06,.12,.4);grass(14,.3,.2,1,.2)
def cairn():
    R.seed(2);[rock(ST(),(R.uniform(-.5,.5)*(1-z),R.uniform(-.3,.3)*(1-z),z*.62+.06),(R.uniform(.26,.42),R.uniform(.24,.36),.24),i,(0,0,i)) for i,z in enumerate([0]*13+[.3]*8+[.6]*5+[.85]*2)];beam(DW(),(0,0,.5),(.03,0,1.45),.035);beam(DW(),(-.26,0,1.12),(.28,0,1.16),.03);tube(IR(),[(-.10,-.05,1.42),(-.12,-.06,1.52),(0,-.06,1.60),(.12,-.04,1.52),(.11,-.03,1.42)],[.15,.16,.12,.16,.14],seg=10) if 0 else skull(BO(),(.02,-.10,.78),.11);grass(26,.65,.4,2,.22)
def bones():
    b=BO();R.seed(5);tube(b,[(-.9,.05,.16),(-.3,0,.24),(.35,0,.22),(.8,-.06,.10)],[.05,.06,.055,.03],seg=7,disp=.03)
    for i in range(7):x=-.55+i*.16;[tube(b,[(x,0,.24),(x+.03,g*.24,.40),(x+.05,g*.38,.24),(x+.06,g*.36,.02)],[.025,.022,.018,.01],seg=5) for g in(-1,1)]
    tube(b,[(-.9,.05,.16),(-1.12,-.05,.22),(-1.42,-.16,.10)],[.05,.13,.07],seg=9,disp=.03);[tube(b,[(-1.10,g*.05-.03,.28),(-1.02,g*.24,.52),(-1.12,g*.38,.74)],[.035,.025,.006],seg=6) for g in(-1,1)];[tube(b,[(R.uniform(-.8,.8),R.uniform(-.7,-.4),.03),(R.uniform(-.8,.8),R.uniform(-.7,-.4),.04)],.022,seg=5) for _ in range(4)];grass(20,1.,.45,2,.2)
L1=((1,.86,.68),4.6,(.40,.50,.66),1.3);G=lambda *p:(L1[0],L1[1],L1[2],L1[3],list(p))
S=dict(gw_farm=(farm,440,372,G(((-1.6,.2,.8),30,(1,.45,.14),.3))),gw_barn=(barn,410,300,L1),gw_hay=(hay,140,152,L1),gw_scare=(scare,112,150,L1),gw_fe0=(lambda:fence(0),150,78,L1),gw_fe1=(lambda:fence(1),150,78,L1),gw_wagon=(wagon,310,176,L1),gw_tent0=(lambda:tent(0),196,200,L1),gw_tent1=(lambda:tent(1),196,200,L1),gw_fire=(fire,122,90,G(((0,-.1,.5),26,(1,.42,.12),.15))),gw_logs=(logs,220,138,L1),gw_tower=(tower,340,440,G(((0,-1.9,2.2),18,(1,.45,.14),.2))),gw_chapel=(chapel,400,390,L1),gw_oak=(oak,600,600,G(((.05,-.9,.6),12,(.55,1,.40),.2))),
gw_st0=(lambda:stone(0),86,150,L1),gw_st1=(lambda:stone(1),86,124,L1),gw_st2=(lambda:stone(2),86,170,L1),gw_altar=(altar,150,104,G(((.4,-.3,1.),8,(1,.5,.2),.1))),gw_well=(well,124,176,L1),gw_sign=(sign,84,118,L1),gw_cairn=(cairn,104,112,L1),gw_bones=(bones,196,112,L1))
# how far up the picture the middle of the thing stands on the ground
FT=dict(farm=.27,barn=.29,wagon=.36,tent0=.34,tent1=.34,logs=.36,oak=.17,tower=.20,chapel=.20,bones=.36,hay=.22,well=.16,altar=.22,fire=.24)
if __name__=='__main__':
    for n in NAMES or S:
        fn,w,h,l=S[n];R.seed(sum(map(ord,n)));clear();fn();lights(*l);W=round(w*K)//2*2;H=round(h*K)//2*2;shoot('s_'+n,W,H,FT.get(n[3:],.13),24);print('done',n,flush=True)
