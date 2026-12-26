# Quenchwell: the cistern under the burning city. The fire has gone round it for three hundred years, because of the water
clear();P=[(150,600),(300,440),(470,360),(720,318),(960,300),(1210,300),(1300,235),(1310,60),(1490,60),(1500,250),(1700,330),(1890,480),(1920,700),(1760,850),(1420,930),(1000,960),(620,945),(330,880),(170,760)]
BS=mat('bs',(.155,.128,.118),rough=.88,scale=4,bump=1.1,dark=.32);BL=mat('bl',(.095,.078,.074),rough=.8,scale=3.4,bump=1.2,dark=.28,crack=(1,.18,.012,3.2,.62,.030));BK=mat('bk',(.21,.150,.120),rough=.9,scale=6,bump=.9,dark=.4);TIN=mat('tin',(.155,.105,.080),rough=.62,metal=.45,scale=5,bump=1.,dark=.35);CL=mat('cl',(.30,.085,.045),rough=.95,scale=8,dark=.35);CG=mat('cg',(.27,.215,.15),rough=.95,scale=8,dark=.35)
pool=(1010,500);pd=lambda x,y:math.hypot((x-pool[0])/172,(y-pool[1])/104)
def hf(x,y):
    q=pd(x,y);d=sd_poly(P,x,y);return -.9 if q<.9 else -max(0,min(1.2,(-d-26)/60))
def mask(x,y):
    q=pd(x,y);road=max(0,1-abs(x-(1400-(y-60)*.62 if y<420 else 1177))/70) if y<470 else 0;return max(1.1-max(0,q-1.05)*1.5,road*1.2,.75 if abs(y-(690+30*math.sin(x/160)))<44 and 380<x<1600 else 0,.35)*(1 if sd_poly(P,x,y)>10 else 0)
ground((.150,.112,.092),(.225,.185,.165),hf,mask)
# outside: the city, or what the city has turned into
mesh([(-40,-34,-.95),(40,-34,-.95),(40,40,-.95),(-40,40,-.95)],[(0,1,2,3)],mat('out',(.085,.066,.060),rough=.85,scale=3,bump=1.4,dark=.3,crack=(1,.13,.006,1.5,.30,.030)))
R.seed(21)
for i in range(110):x,y=R.uniform(-30,2080),R.uniform(-60,1090);(sd_poly(P,x,y)<-95) and rock(BL if i%2 else BS,g(x,y,-.9),(R.uniform(.8,3.2),R.uniform(.8,2.6),R.uniform(.5,2.4)),i,(R.random()*3,R.random()*.3,R.random()*3))
# what it is cut into: black cliff all round, with the fire showing through it
R.seed(4)
for i,(x,y) in enumerate(edge(P,44)):
    if y<120 and 1290<x<1510:continue
    back=y<560;n=2 if back else 1
    for k in range(n):
        dx,dy=x-1024,y-600;L=math.hypot(dx,dy*1.6);u=30+34*k+R.uniform(0,16);X,Y=x+dx/L*u,y+dy/L*u*1.2;s=R.uniform(2.,3.1);h=(R.uniform(3.2,5.4)+1.7*k) if back else R.uniform(.9,1.7);rock(BL if (i+k)%3 else BS,g(X,Y,h*.22),(s*1.15,s*1.1,h),i*3+k,(R.uniform(-.15,.15),R.uniform(-.15,.15),R.uniform(0,3)))
for x,y,h in((330,340,6.5),(560,270,8),(900,232,7.4),(1120,226,6.6),(1640,240,7.),(1850,360,6.4),(200,430,6.)):
    for j in range(5):spike(BL,g(x+(j-2)*34+R.uniform(-9,9),y+R.uniform(-14,20),-.4),g(x+(j-2)*40+R.uniform(-20,20),y,h*R.uniform(.55,1.)),R.uniform(.7,1.05),6,j+int(x),.12)
for i in range(60):x,y=R.choice(edge(P,30));rock(BS,g(x+R.uniform(-24,24),y+R.uniform(-16,16),.05),(R.uniform(.25,.8),R.uniform(.25,.7),R.uniform(.2,.5)),i,(R.random()*3,R.random()*3,R.random()*3))
# the well
WA=mat('wa',(.012,.040,.052),rough=.06,bump=.12,scale=2.2,dark=.6);mesh([(*g(pool[0]+math.cos(a)*176,pool[1]+math.sin(a)*106)[:2],-.34) for a in [i*2*math.pi/48 for i in range(48)]],[tuple(range(48))[::-1]],WA)
for i in range(38):a=i*2*math.pi/38;x,y=pool[0]+math.cos(a)*180,pool[1]+math.sin(a)*109;box(BK,g(x,y,.16),(.98,.72,.62+R.uniform(-.05,.10)),(0,0,math.atan2(-math.cos(a)*109/SN*-1,-math.sin(a)*180) if 0 else -math.atan2(math.sin(a)*109/SN,math.cos(a)*180)+math.pi/2),bev=.05,rough=.05,j=.04)
for i in range(30):a=i*2*math.pi/30+.05;x,y=pool[0]+math.cos(a)*206,pool[1]+math.sin(a)*127;box(BS,g(x,y,.02),(1.35,.70,.30),(0,0,-math.atan2(math.sin(a)*109/SN,math.cos(a)*180)+math.pi/2),bev=.05,rough=.06,j=.05)
def crane():
    beam(WK(),(0,0,0),(0,0,5.4),.22);beam(WK(),(-.9,0,0),(0,0,2.6),.14);beam(WK(),(.2,1.,0),(0,0,2.6),.14);beam(WK(),(-1.2,0,5.0),(4.0,0,5.9),.16);beam(WK(),(0,0,3.6),(2.0,0,5.5),.11);tube(IR(),[(3.8,0,5.85),(3.8,0,2.0)],.035,seg=6);tube(IR(),[(-1.1,0,5.0),(-.6,0,2.5),(-.5,0,1.1)],.030,seg=6);tube(WD(),[(3.8,0,1.15),(3.8,0,1.5),(3.8,0,1.95)],[.34,.42,.46],seg=12,sm=0,disp=.02);tube(IR(),[(-.95,0,1.1),(0,0,1.1)],.24,seg=12,sm=0)
put(crane,852,420,-8,1.15)
# the smith lives in the mouth of a dead furnace, and has lit one corner of it
def furnace():
    stonewall(BK,5.4,4.4,1.,3);o0=set(bpy.context.scene.objects);stonewall(BK,3.6,2.6,.8,7,.2);bpy.context.view_layer.update()
    for o in set(bpy.context.scene.objects)-o0:o.matrix_world=Matrix.Translation((-2.5,-1.7,0))@Matrix.Rotation(math.pi/2,4,'Z')@o.matrix_world
    k=mat('ink',(.004,.003,.003),bump=0);box(k,(0,-.40,1.15),(2.3,.5,2.3));rock(FI((1,.30,.05),7),(0,-.55,.35),(1.9,.7,.8),3);voussoirs(BS,2.6,1.7,.85,.42,.40,9,0,-.58);tube(BK,[(1.2,.2,4.2),(1.2,.2,6.4),(1.25,.2,8.2)],[.95,.80,.72],seg=12,sm=0,disp=.10);[tube(IR(),[(1.2+math.cos(a)*r,.2+math.sin(a)*r,z) for a in [i*math.pi/9 for i in range(19)]],.06,seg=5) for z,r in((5.2,.92),(6.8,.84))]
    [beam(IR(),(x,-.7,4.0),(x,-3.3,3.0),.07) for x in(-2.4,-.2,2.0)];[beam(WK(),(x,-3.3,0),(x,-3.3,3.0),.12) for x in(-2.4,2.0)];[box(TIN,(-2.2+.62*i,-2.0,3.62+R.uniform(-.03,.03)),(.66,2.9,.06),(-.36,R.uniform(-.04,.04),R.uniform(-.04,.04)),rough=.05,bev=.01) for i in range(8)]
    box(WD(),(.3,-2.6,.30),(.62,.62,.62),j=.05);box(IR(),(.3,-2.6,.72),(1.0,.36,.20),rough=0);tube(IR(),[(.8,-2.6,.74),(1.15,-2.6,.78)],[.10,.02],seg=6);[beam(IR(),(-2.2+.18*i,-.62,1.0),(-2.2+.18*i,-.62,2.0+.1*(i%3)),.03) for i in range(4)]
put(furnace,320,610,14,1.3);light(345,700,1.8,(1,.40,.10),1300,.5);[put(crate,x,y,r,s) for x,y,r,s in((560,742,14,1.4),(590,764,-8,1.1),(566,716,30,1.))];put(barrel,216,752,0,1.35);put(barrel,252,772,0,1.25)
# houses
put(lambda:hut(BK,TIN,4.6,3.2,2.0,3),1690,464,-12,1.42);put(lambda:hut(BS,WK(),4.0,3.0,1.8,8,0),622,392,8,1.36);put(lambda:hut(BS,TIN,3.8,2.9,1.8,12),1770,706,-24,1.32)
# the market: a cloth on four poles
def stall():
    L=[(-1.9,-1.1,2.1),(1.9,-1.1,2.1),(1.9,1.1,2.8),(-1.9,1.1,2.8)];[beam(WK(),(x,y,0),(x,y,z),.09) for x,y,z in L];rag(CL,[(-2.2,1.3,2.85),(2.2,1.3,2.85),(2.3,-1.5,2.0),(-2.3,-1.5,2.0)],.22,14,.5,2);box(WD(),(0,-.7,.92),(3.5,.85,.10),rough=.03);[beam(WK(),(x,-.7,0),(x,-.7,.9),.07) for x in(-1.6,1.6)]
    for i in range(12):x=-1.5+.27*i;(rock(RU(),(x,-.7,1.04),(.24,.22,.18),i) if i%3 else tube(IR(),[(x,-.8,1.0),(x,-.8,1.30)],[.09,.05],seg=8))
    put_=[box(CG,(x,1.2,1.2),(.7,.04,1.4),(0,0,0),rough=.05) for x in(-1.2,-.2,.9)]
put(stall,1560,800,-10,1.3);[put(crate,x,y,r,s) for x,y,r,s in((1424,806,10,1.3),(1452,830,-20,1.1),(1690,866,14,1.3))];put(barrel,1398,838,0,1.3);put(barrel,1716,846,0,1.2)
# the healer's still
def still():
    tube(RU(),[(0,0,.5),(0,0,.7),(0,0,1.1),(0,0,1.5),(0,0,1.8)],[.30,.62,.70,.50,.16],seg=16,disp=.02);[beam(IR(),(math.cos(a)*.7,math.sin(a)*.7,0),(math.cos(a)*.5,math.sin(a)*.5,.8),.06) for a in(.6,2.6,4.7)];tube(RU(),[(0,0,1.75),(.1,0,2.2),(.7,0,2.3),(1.1,0,1.7),(1.2,0,.9)],.06,seg=8);rock(FI((1,.30,.05),6),(0,0,.12),(.7,.6,.3),2);tube(mat('gl',(.05,.35,.16),rough=.1,bump=0,emit=(.1,.9,.35,1.2)),[(1.2,0,.15),(1.2,0,.35),(1.2,0,.6),(1.2,0,.85)],[.16,.22,.18,.06],seg=12)
put(still,1574,588,0,1.25)
def table():box(WD(),(0,0,.8),(2.2,.8,.10),rough=.03);[beam(WK(),(x,y,0),(x,y,.8),.06) for x in(-.95,.95) for y in(-.3,.3)];[tube(mat('gl%d'%i,c,rough=.12,bump=0,emit=(*c,.7)),[(-.8+.32*i,0,.86),(-.8+.32*i,0,1.0),(-.8+.32*i,0,1.18)],[.09,.10,.03],seg=9) for i,c in enumerate(((.6,.1,.05),(.1,.5,.2),(.5,.35,.05),(.1,.25,.6),(.5,.05,.3),(.2,.5,.1)))]
put(table,1470,584,-12,1.25)
# the yard where they still drill: posts that have been hit a great deal
def dummy():beam(WK(),(0,0,0),(0,0,1.7),.10);beam(WK(),(-.6,0,1.25),(.6,0,1.25),.08);tube(CG,[(0,0,.65),(0,0,1.0),(0,0,1.45)],[.24,.30,.20],seg=10,sm=0,disp=.06);rock(IR(),(0,0,1.75),(.34,.34,.36),3)
for x,y in((1240,378),(1318,420)):put(dummy,x,y,R.uniform(-20,20),1.4)
def rack():beam(WK(),(-1,0,0),(-1,0,1.3),.08);beam(WK(),(1,0,0),(1,0,1.3),.08);beam(WK(),(-1.1,0,1.1),(1.1,0,1.1),.07);[beam(IR() if i%2 else WD(),(-.8+.3*i,-.25,0),(-.8+.3*i,.05,1.6+.2*(i%3)),.035) for i in range(6)]
put(rack,1440,378,-14,1.4)
# the gate: iron, and always hot on the far side
def gatepost():stonewall(BK,1.3,3.8,1.2,5);spike(IR(),(0,0,3.7),(0,0,5.0),.25,4,1)
put(gatepost,1288,204,0,1.3);put(gatepost,1516,204,0,1.3);[put(lambda:beam(IR(),(0,0,0),(0,0,3.3),.05),x,190) for x in(1322,1336,1350,1452,1466,1480)];light(1400,40,2.5,(1,.30,.06),2600,1.5)
# the people who did not get in are on the wall behind the water; candles, always
box(BS,g(1010,352,1.05),(4.6,.55,2.3),bev=.05,rough=.05);[box(mat('nm',(.05,.04,.04),bump=0),g(1010-62+x*16,352,.75+.32*z)[:1]+(g(1010,352)[1]-.29,.65+.30*z),(.30,.02,.05)) for x in range(9) for z in range(5)];put(lambda:candles(26,2.1,5),1010,378,0,1.3);light(1010,380,1.0,(1,.55,.22),260,.4)
put(lambda:bowl(),1190,640,0,1.45);put(lambda:bowl(),560,560,0,1.45);put(lambda:bowl(),1640,640,0,1.45);put(lambda:bowl(),1250,250,0,1.45);put(lambda:bowl(),1552,262,0,1.45)
for x,y in((1190,640),(560,560),(1640,640),(1250,250),(1552,262)):light(x,y+6,1.9,(1,.42,.12),420,.3)
# the fire everybody sits round
def camp():
    for i in range(14):a=i*6.283/14;rock(BS,(math.cos(a)*.95,math.sin(a)*.95,.12),(.42,.36,.34),i)
    for i in range(6):a=i*1.047;beam(WK(),(math.cos(a)*.7,math.sin(a)*.7,.10),(math.cos(a)*.08,math.sin(a)*.08,.55),.09)
    rock(FI((1,.30,.05),6),(0,0,.12),(1.1,1.1,.3),6)
put(camp,757,556,0,1.25);light(757,560,1.0,(1,.42,.12),700,.4);[put(lambda:box(WD(),(0,0,.28),(1.7,.42,.18),rough=.04),x,y,r) for x,y,r in((672,590,40),(846,594,-38),(700,520,-30))]
for i in range(70):
    x,y=R.uniform(220,1860),R.uniform(330,930)
    if sd_poly(P,x,y)>20 and pd(x,y)>1.35:rock(BS,g(x,y,.02),(R.uniform(.10,.34),R.uniform(.10,.3),R.uniform(.08,.2)),i,(R.random()*3,0,R.random()*3))
# at the front: a cart that will not go again, two tents, the end of a colonnade, and the buckets, waiting their turn
def cart():
    [box(WD(),(-1.5+.38*i,0,1.0),(.34,1.7,.09),rough=.03,j=.03) for i in range(9)];[box(WD(),(0,y,1.32),(3.4,.08,.5),rough=.03) for y in(-.85,.85)];[beam(WD(),(1.6,y,1.0),(3.3,y*.6,.25),.07) for y in(-.6,.6)]
    for x,y in((-1.,-1.),(-1.,1.)):tube(WK(),[(x+math.cos(a)*.78,y,.80+math.sin(a)*.78) for a in [i*math.pi/10 for i in range(21)]],.075,seg=6);[beam(WK(),(x,y,.8),(x+math.cos(a)*.75,y,.8+math.sin(a)*.75),.045) for a in [i*math.pi/4 for i in range(8)]]
    [rock(CG,(-1.1+.6*i,.1*(i%2),1.35),(.75,.8,.6),i) for i in range(4)]
put(cart,600,862,-16,1.35)
def tent(c):
    beam(WK(),(0,-1.5,0),(0,-1.5,2.2),.08);beam(WK(),(0,1.5,0),(0,1.5,2.2),.08);beam(WK(),(0,-1.7,2.2),(0,1.7,2.2),.06);rag(c,[(0,-1.7,2.22),(0,1.7,2.22),(-1.7,1.7,.0),(-1.7,-1.7,.0)],.05,12,.55,1);rag(c,[(0,1.7,2.22),(0,-1.7,2.22),(1.7,-1.7,.0),(1.7,1.7,.0)],.05,12,.55,7);box(CG,(0,0,.12),(1.2,2.2,.18),rough=.05)
put(lambda:tent(CG),392,850,-28,1.3);put(lambda:tent(CL),1210,892,24,1.25)
def colm(h):
    [tube(BK,[(0,0,.2+.42*k),(0,0,.2+.42*k+.20),(0,0,.2+.42*k+.40)],[.40,.42,.40],seg=16,sm=0,disp=.04) for k in range(h)];box(BK,(0,0,.1),(1.2,1.2,.24),bev=.05,rough=.05)
for x,y,h in((880,908,3),(1000,916,6),(1118,914,2)):put(lambda:colm(h),x,y,0,1.2)
rock(BK,g(940,936,.3),(1.2,.8,.7),4)
bk=lambda c=0:(tube(WD() if c else IR(),[(0,0,0),(0,0,.3),(0,0,.52)],[.20,.25,.29],seg=12,sm=0),tube(WA,[(0,0,.42),(0,0,.44)],[.24,.24],seg=12))
for i in range(13):a=.62+i*.125;put(lambda:bk(i%2),pool[0]+math.cos(a)*(248+6*(i%2)),pool[1]+math.sin(a)*(160+5*(i%3)),0,1.05)
# the only green thing for a hundred miles
GN=mat('gn',(.055,.150,.060),rough=.7,scale=8,dark=.4);R.seed(8)
for i in range(120):
    a=R.uniform(0,6.28);q=R.uniform(1.17,1.36);x,y=pool[0]+math.cos(a)*pool[0]*0+math.cos(a)*172*q,pool[1]+math.sin(a)*104*q
    if .5<a<2.2:continue
    b=g(x,y,0);[tube(GN,[b,(b[0]+.10*math.cos(k*1.6),b[1]+.10*math.sin(k*1.6),.22),(b[0]+.26*math.cos(k*1.6+.3),b[1]+.26*math.sin(k*1.6+.3),.30+.1*(k%2))],[.030,.035,.004],seg=4) for k in range(4)]
# chains across, with lamps on them
for a,b in(((560,300,6.),(1010,250,6.4)),((1180,250,6.),(1700,300,6.2))):
    A,B=Vector(g(*a)),Vector(g(*b));Q=[A.lerp(B,k/14)-Vector((0,0,1.6*math.sin(math.pi*k/14))) for k in range(15)];tube(IR(),Q,.035,seg=5)
    for k in(3,6,9,12):q=Q[k];rock(FI((1,.50,.16),9),(q.x,q.y,q.z-.42),(.26,.26,.34),k);tube(IR(),[(q.x,q.y,q.z),(q.x,q.y,q.z-.24)],.02,seg=4)
light(1010,500,2.6,(.35,.75,1),300,.05);render('quench',((1,.60,.40),2.3),((.34,.42,.70),1.0),(.036,.028,.034),.28)
