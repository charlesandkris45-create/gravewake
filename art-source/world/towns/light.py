# Lastlight: the chancel of a drowned chapel, broken off and still going down. Somebody keeps the lamp lit
clear();P=[(170,560),(330,430),(520,350),(760,300),(1010,268),(1240,280),(1330,230),(1350,40),(1450,40),(1470,240),(1660,330),(1850,470),(1900,640),(1760,800),(1520,880),(1240,930),(960,968),(640,930),(380,840),(210,710)]
ST=mat('st',(.200,.185,.225),rough=.86,scale=5,bump=1.,dark=.36);SK=mat('sk',(.115,.100,.145),rough=.85,scale=4,bump=1.2,dark=.30);SG=mat('sg',(.255,.235,.270),rough=.8,scale=6,bump=.9,dark=.4);CW=mat('cv',(.17,.085,.26),rough=.95,scale=8,dark=.35);SL=mat('sl',(.085,.080,.120),rough=.7,scale=6,bump=.8,dark=.35);VI=FI((.62,.26,1.),5);GO=(1,.62,.24)
def hf(x,y):return 0 if sd_poly(P,x,y)>-6 else -7
def mask(x,y):
    d=sd_poly(P,x,y);c=max(0,1.25-math.hypot((x-985)/420,(y-600)/210));return max(c,1.2 if abs(x-1400)<44 and y<470 else 0,.38)
ground((.105,.092,.128),(.215,.200,.235),hf,mask,(300,210),flag=.95)
# the edge: slabs hanging on, and the ones that have let go
R.seed(6)
for i,(x,y) in enumerate(edge(P,40)):
    dx,dy=x-1024,y-600;L=math.hypot(dx,dy*1.6);X,Y=x+dx/L*8,y+dy/L*8;rock(ST if i%3 else SK,g(X,Y,-.42),(R.uniform(1.5,2.4),R.uniform(1.4,2.2),R.uniform(.8,1.3)),i,(R.uniform(-.2,.2),R.uniform(-.2,.2),R.uniform(0,3)))
    if y>520:
        for k in range(5):rock(SK if k else ST,g(X-dx/L*(6+16*k),Y-dy/L*8*k,-1.6-1.5*k),(R.uniform(1.8,3.),R.uniform(1.6,2.6),R.uniform(1.6,2.6)),i*5+k,(R.uniform(-.4,.4),R.uniform(-.4,.4),R.uniform(0,3)))
    if i%3==0:u=R.uniform(60,190);rock(SK,g(X+dx/L*u,Y+dy/L*u*.8,R.uniform(-3,0)),(R.uniform(.4,1.7),R.uniform(.4,1.5),R.uniform(.3,1.1)),i+90,(R.random()*3,R.random()*3,R.random()*3))
for i in range(50):x,y=R.choice(edge(P,24));rock(ST,g(x+(1024-x)*.03,y+(600-y)*.04,.05),(R.uniform(.25,.8),R.uniform(.25,.7),R.uniform(.15,.45)),i,(R.random()*3,0,R.random()*3))
def arch(h=4.6,win=1):
    """one bay of the wall that is still standing, with glass in it"""
    jamb(ST,-1.55,h*.62,.8,.8,3);jamb(ST,1.55,h*.62,.8,.8,3);voussoirs(ST,2.9,h*.62,1.35,.8,.45,11,.25);box(ST,(0,0,.35),(3.0,.8,.7),bev=.05,rough=.05)
    if win:
        n=0
        for x in range(4):
            for z in range(7):
                X,Z=(x-1.5)*.52,1.0+.50*z
                if Z>h*.62 and math.hypot(X,Z-h*.62)>1.02 or R.random()<.16:continue
                c=((.55,.10,.75),(.12,.25,.80),(.80,.45,.10),(.60,.08,.20))[(x*3+z*5)%4];box(mat('gs%d'%((x*3+z*5)%4),c,rough=.1,bump=0,emit=(*c,.55)),(X,.1,Z),(.46,.05,.44),rough=0,bev=.01)
        for x in(-.52,0,.52):beam(IR(),(x*1,.05,.7),(x*1,.05,h*.62+.7),.035)
for x,y,r,s in((560,330,14,1.5),(742,288,8,1.6),(1200,262,-4,1.5),(1640,318,-16,1.5)):put(lambda:arch(4.6),x,y,r,s)
put(lambda:arch(4.2,0),392,402,24,1.4);put(lambda:arch(4.2,0),1788,424,-28,1.4)
# the lamp: a tower no wider than a room, and at the top of it a fire that can be seen from anywhere there is
def tower():
    z=0
    for k in range(17):
        r=1.62-.034*k;n=11
        for i in range(n):a=(i+.5*(k%2))*2*math.pi/n;box(SG if (i*7+k*3)%5 else ST,(math.cos(a)*r,math.sin(a)*r,z+.25),(2*math.pi*r/n*.98,.46,.49),(0,0,a+math.pi/2),bev=.04,rough=.04,j=.03)
        z+=.5
    k_=mat('ink',(.004,.003,.003),bump=0);tube(k_,[(0,0,.1),(0,0,z-.1)],1.0,seg=12,sm=0);box(k_,(0,-1.55,.95),(1.0,.5,1.9));voussoirs(SG,1.25,1.7,.60,.4,.28,7,0,-1.72);[box(k_,(math.sin(a)*1.45,-math.cos(a)*1.45,q),(.26,.5,.80),(0,0,a)) for a,q in((.5,3.8),(-.45,5.6))]
    tube(ST,[(0,0,z),(0,0,z+.18),(0,0,z+.36)],[1.5,1.95,1.95],seg=18,sm=0,disp=.05)
    for i in range(8):a=i*math.pi/4;beam(IR(),(math.cos(a)*1.45,math.sin(a)*1.45,z+.3),(math.cos(a)*1.35,math.sin(a)*1.35,z+2.6),.085)
    for q in(.9,1.7,2.5):tube(IR(),[(math.cos(a)*1.42,math.sin(a)*1.42,z+q) for a in [i*math.pi/10 for i in range(21)]],.045,seg=5)
    tube(SL,[(0,0,z+2.6),(0,0,z+3.1),(0,0,z+4.4)],[1.75,1.25,.05],seg=8,sm=0,disp=.05);spike(IR(),(0,0,z+4.2),(0,0,z+5.8),.10,4,1)
    rock(FI((1,.52,.14),9),(0,0,z+1.0),(1.4,1.4,1.0),3);[tube(FI((1,.52,.14),9),[(math.cos(a)*.4,math.sin(a)*.4,z+1.0),(math.cos(a)*.35,math.sin(a)*.35,z+1.6),(math.cos(a+.8)*.1,math.sin(a+.8)*.1,z+2.3)],[.24,.20,.01],seg=6) for a in [i*1.05 for i in range(6)]]
put(tower,985,392,0,1.12);light(985,392,11.5,(1,.66,.30),5200,.8);light(985,470,3.0,(1,.66,.30),700,.6)
def camp():
    for i in range(12):a=i*6.283/12;rock(ST,(math.cos(a)*.9,math.sin(a)*.9,.12),(.42,.36,.30),i)
    candles(24,.75,3,12)
put(camp,757,556,0,1.35);light(757,560,1.0,GO,620,.4)
def pew(d=0):
    box(WD(),(0,0,.52),(2.5,.62,.09),rough=.03);box(WD(),(0,.30,.95),(2.5,.09,.80),(-.12,0,0),rough=.03);[box(WD(),(x,.05,.52),(.10,.72,1.04 if x<0 or not d else .5),rough=.03) for x in(-1.2,1.2)]
for x,y,r in((668,620,64),(850,622,-62),(690,500,140)):put(pew,x,y,r,1.25)
# the smith: a bell, cracked, turned on its side, with a forge inside it
def bell():
    prof=[(1.95,0),(1.72,.28),(1.45,.8),(1.28,1.5),(1.12,2.2),(.78,2.72),(.2,2.95)];BZ=mat('bz',(.30,.20,.105),rough=.45,metal=.8,scale=6,bump=.8,dark=.3);o0=set(bpy.context.scene.objects);n=36;vs=[(math.cos(i*2*math.pi/n)*r,math.sin(i*2*math.pi/n)*r,z) for r,z in prof for i in range(n) ]+[(math.cos(i*2*math.pi/n)*r*.90,math.sin(i*2*math.pi/n)*r*.90,z-.02) for r,z in prof for i in range(n)];m_=len(prof);fs=[(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for b in(0,m_) for k in range(b,b+m_-1) for i in range(n) if not(3<=i<=5 and k%m_<3)];mesh(vs,fs,BZ,1);[tube(BZ,[(math.cos(a)*r,math.sin(a)*r,z) for a in [i*math.pi/18 for i in range(37)]],.055,seg=6) for r,z in((1.95,.02),(1.50,.72),(1.18,2.0))];bpy.context.view_layer.update()
    for o in set(bpy.context.scene.objects)-o0:o.matrix_world=Matrix.Translation((0,1.4,1.72))@Matrix.Rotation(math.radians(98),4,'X')@o.matrix_world
    rock(FI((1,.34,.08),7),(0,.6,.45),(1.5,1.6,.7),3);box(WD(),(1.5,-1.5,.30),(.6,.6,.6),j=.05);box(IR(),(1.5,-1.5,.72),(1.0,.36,.20),rough=0);tube(IR(),[(2.0,-1.5,.74),(2.35,-1.5,.78)],[.10,.02],seg=6);[beam(WD(),(x,.4,0),(x*.8,.4,1.),.2) for x in(-1.7,1.7)]
put(bell,360,622,18,1.55);light(372,690,1.6,(1,.42,.12),900,.5);[put(crate,x,y,r,s) for x,y,r,s in((510,726,14,1.3),(536,748,-8,1.))];put(barrel,236,726,0,1.3)
# graves, and the ones who sit on them
for i,(x,y,t) in enumerate(((1236,372,.05),(1302,388,-.10),(1230,436,-.03),(1306,450,.12),(1160,900,.08),(1240,890,-.12),(1318,874,.05),(420,832,.10),(500,866,-.06),(1820,560,.07),(1846,620,-.1))):put(lambda:grave(SG if i%2 else ST,1.15,t),x,y,R.uniform(-8,8),1.35);put(lambda:candles(4,.5,i,9),x+4,y+18,0,1.1)
def dummy():beam(WK(),(0,0,0),(0,0,1.7),.10);beam(WK(),(-.6,0,1.25),(.6,0,1.25),.08);tube(CW,[(0,0,.65),(0,0,1.0),(0,0,1.45)],[.24,.30,.20],seg=10,sm=0,disp=.06);skull(BO(),(0,-.05,1.80),.20)
put(dummy,1392,470,10,1.35);put(dummy,1210,500,-12,1.35)
# the seller: a confessional with the doors off, and everything anybody was ever buried with
def booth():
    for x in(-1.7,-.6,.6,1.7):beam(WD(),(x,.5,0),(x,.5,2.7),.10);beam(WD(),(x,-.5,0),(x,-.5,2.7),.10)
    box(WD(),(0,.55,1.35),(3.5,.08,2.6),rough=.04);[box(WD(),(x,0,1.35),(.08,1.0,2.6),rough=.04) for x in(-1.7,-.6,.6,1.7)];box(WK(),(0,0,2.78),(3.9,1.4,.16),rough=.05);[spike(WD(),(x,0,2.8),(x,0,3.6),.14,4,3,0) for x in(-1.7,0,1.7)];rag(CW,[(-.6,-.52,2.6),(.6,-.52,2.6),(.62,-.56,.5),(-.62,-.56,.5)],.02,10,.5,4);box(WD(),(0,-1.4,.85),(3.6,.8,.10),rough=.03);[beam(WK(),(x,-1.4,0),(x,-1.4,.85),.07) for x in(-1.6,1.6)]
    for i in range(13):x=-1.6+.265*i;[lambda:rock(mat('go',(.75,.50,.16),rough=.3,metal=.9,bump=.3),(x,-1.4,.98),(.20,.20,.14),i),lambda:skull(BO(),(x,-1.4,1.02),.11),lambda:tube(mat('sv',(.5,.5,.55),rough=.3,metal=.9,bump=.2),[(x,-1.4,.9),(x,-1.4,1.02),(x,-1.4,1.25)],[.07,.03,.09],seg=8)][i%3]()
put(booth,1560,800,-12,1.35);[put(crate,x,y,r,s) for x,y,r,s in((1420,836,10,1.2),(1700,806,-20,1.2))]
# the bone-setter's table under a wing of the roof
def lean():
    [beam(WD(),(x,y,0),(x,y,2.6-.4*(y<0)),.11) for x in(-2,2) for y in(-1.2,1.2)]
    for i in range(9):
        for j in range(4):box(SL,(-2.2+.55*i+R.uniform(-.04,.04),1.3-.85*j,2.95-.16*j),(.56,.95,.07),(.18,R.uniform(-.08,.08),R.uniform(-.1,.1)),bev=.01,rough=.03) if R.random()>.12 else None
    box(ST,(0,0,.85),(3.0,1.1,.16),rough=.04,bev=.04);[box(ST,(x,0,.4),(.35,.9,.8),rough=.04) for x in(-1.2,1.2)];[tube(mat('gl%d'%i,c,rough=.12,bump=0,emit=(*c,1.)),[(-1.2+.40*i,-.1,.94),(-1.2+.40*i,-.1,1.12),(-1.2+.40*i,-.1,1.34)],[.11,.12,.03],seg=9) for i,c in enumerate(((.5,.1,.7),(.1,.4,.6),(.6,.35,.08),(.4,.1,.1),(.2,.6,.4),(.6,.5,.7),(.3,.1,.6)))]
put(lean,1600,540,-10,1.35);light(1590,560,2.0,(.62,.42,1),260,.4)
# the way on: a stair of slabs with nothing under it
for i in range(7):put(lambda:box(ST,(0,0,-.1),(2.6,1.3,.34),(R.uniform(-.05,.05),R.uniform(-.06,.06),R.uniform(-.08,.08)),bev=.05,rough=.06),1400+R.uniform(-8,8),214-36*i,0,1.1,R.uniform(-.1,.1))
def post():stonewall(ST,1.1,3.0,1.0,5);candles(5,.35,4,12) if 0 else rock(VI,(0,0,3.35),(.5,.5,.7),4);[spike(IR(),(x,y,3.0),(x*.6,y*.6,4.0),.08,4,1,0) for x in(-.35,.35) for y in(-.3,.3)]
put(post,1298,262,0,1.25);put(post,1506,262,0,1.25);light(1298,262,4.6,(.62,.30,1),420,.4);light(1506,262,4.6,(.62,.30,1),420,.4)
# candles where people have stopped
for i,(x,y,n) in enumerate(((560,470,14),(880,500,9),(1110,470,10),(1130,640,10),(640,800,14),(980,880,16),(1400,740,9),(1740,690,14),(1500,430,8))):put(lambda:candles(n,.8,i+20,10),x,y,0,1.25);light(x,y+4,.8,GO,120,.25)
for x,y,r in((900,896,10),(1060,884,-14),(760,884,24)):put(pew,x,y,r+180*(x==1060),1.25)
put(lambda:(tube(ST,[(0,0,0),(0,0,.4),(0,0,.9),(0,0,1.0)],[.62,.34,.34,.70],seg=14,sm=0,disp=.03),tube(mat('wa',(.05,.03,.12),rough=.05,bump=.05,emit=(.35,.18,.8,.6)),[(0,0,1.01),(0,0,1.03)],[.60,.60],seg=16)),1130,560,0,1.45);light(1130,556,2.2,(.6,.35,1),160,.3)
for i in range(60):
    x,y=R.uniform(220,1860),R.uniform(330,900)
    if sd_poly(P,x,y)>20:rock(ST,g(x,y,.02),(R.uniform(.10,.36),R.uniform(.10,.3),R.uniform(.06,.18)),i,(R.random()*3,0,R.random()*3))
render('light',((.66,.64,1),1.7),((.62,.30,1),1.1),(.010,.007,.020),.30,-50)
