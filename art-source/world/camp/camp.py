"""The clearing where a hero is chosen: a graveyard at night with a church, a moon and logs for the fire, made in Blender.
   Two pictures of the same place: one by moonlight only, one by firelight only, so the game can let the fire flicker over the graves.
   python3 camp.py moon|fire|front OUT [spp] [scale]"""
import bpy,sys,math,random,numpy as np
from mathutils import noise as N,Vector,Matrix
WHAT,OUT=sys.argv[1:3];SPP=int(sys.argv[3]) if len(sys.argv)>3 else 48;SC=float(sys.argv[4]) if len(sys.argv)>4 else 1.5
W,H,F,HZ,CH=1288,724,1252,395,1.22
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;R=random.Random(7)
at=lambda px,py:((px-W/2)*(F*CH/(py-HZ))/F,F*CH/(py-HZ))   # a spot on the ground under a point of the picture
FOG=WHAT!='fire';MT={}
def mat(n,a,b,sc=6,ro=.85,bump=.5,c3=None,em=None,far=1):
    if n in MT:return MT[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;L=t.links.new;nd=t.nodes;nd.clear();q=lambda k:nd.new('ShaderNode'+k)
    o=q('OutputMaterial');g=q('NewGeometry') if 0 else q('TexCoord');P=g.outputs['Object']
    n1=q('TexNoise');n1.inputs['Scale'].default_value=sc;n1.inputs['Detail'].default_value=9;n1.inputs['Roughness'].default_value=.62;L(P,n1.inputs['Vector'])
    r=q('ValToRGB');r.color_ramp.elements[0].position=.34;r.color_ramp.elements[1].position=.68;r.color_ramp.elements[0].color=(*a,1);r.color_ramp.elements[1].color=(*b,1);L(n1.outputs[0],r.inputs[0]);col=r.outputs[0]
    if c3:# moss and damp, in patches
        n2=q('TexNoise');n2.inputs['Scale'].default_value=sc*.28;n2.inputs['Detail'].default_value=7;L(P,n2.inputs['Vector']);r2=q('ValToRGB');r2.color_ramp.elements[0].position=.50;r2.color_ramp.elements[1].position=.62;L(n2.outputs[0],r2.inputs[0]);x=q('MixRGB');x.inputs[2].default_value=(*c3,1);L(r2.outputs[0],x.inputs[0]);L(col,x.inputs[1]);col=x.outputs[0]
    b1=q('BsdfPrincipled');b1.inputs['Roughness'].default_value=ro;L(col,b1.inputs['Base Color']);bp=q('Bump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.04;n3=q('TexNoise');n3.inputs['Scale'].default_value=sc*3.1;n3.inputs['Detail'].default_value=8;L(P,n3.inputs['Vector']);L(n3.outputs[0],bp.inputs['Height']);L(bp.outputs[0],b1.inputs['Normal'])
    if em:b1.inputs['Emission Color'].default_value=(*em[:3],1);b1.inputs['Emission Strength'].default_value=em[3] if WHAT!='fire' else 0
    # night mist: the further and the lower, the paler
    cd=q('CameraData');mr=q('MapRange');mr.inputs[1].default_value=11;mr.inputs[2].default_value=78;mr.inputs[4].default_value=.80*far;L(cd.outputs['View Distance'],mr.inputs[0])
    ge=q('NewGeometry');sx=q('SeparateXYZ');L(ge.outputs['Position'],sx.inputs[0]);m2=q('MapRange');m2.inputs[1].default_value=0;m2.inputs[2].default_value=11;m2.inputs[3].default_value=1.12;m2.inputs[4].default_value=.42;L(sx.outputs[2],m2.inputs[0])
    mu=q('Math');mu.operation='MULTIPLY';mu.use_clamp=True;L(mr.outputs[0],mu.inputs[0]);L(m2.outputs[0],mu.inputs[1]);e=q('Emission');e.inputs[0].default_value=(.052,.085,.125,1) if FOG else (0,0,0,1);e.inputs[1].default_value=1
    ms=q('MixShader');L(mu.outputs[0],ms.inputs[0]);L(b1.outputs[0],ms.inputs[1]);L(e.outputs[0],ms.inputs[2]);L(ms.outputs[0],o.inputs[0]);MT[n]=m;return m
STONE=lambda:mat('stone',(.055,.058,.062),(.21,.215,.21),5,.88,.7,(.045,.062,.030));DARK=lambda:mat('dark',(.022,.023,.028),(.075,.078,.088),2.2,.9,.6)
BARK=lambda:mat('bark',(.018,.015,.013),(.075,.062,.052),7,.95,1.);IRON=lambda:mat('iron',(.010,.011,.013),(.045,.042,.042),14,.55,.4)
DIRT=lambda:mat('dirt',(.012,.010,.009),(.046,.038,.030),1.9,.97,1.,(.020,.026,.013));COB=lambda:mat('cob',(.026,.025,.026),(.105,.098,.092),4.2,.78,.8,(.030,.036,.020));GRASS=lambda:mat('grass',(.012,.018,.009),(.055,.066,.030),3,.9,.1);LOG=lambda:mat('log',(.012,.009,.008),(.080,.048,.030),9,.9,1.);CHAR=lambda:mat('char',(.004,.004,.004),(.020,.017,.016),12,.9,1.)
def mesh(V,Fc,m,smooth=True,name='o'):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(map(float,v)) for v in V],[],Fc);me.materials.append(m)
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=bpy.data.objects.new(name,me);S.collection.objects.link(o);return o
def rough(V,k,sc,seed=0):
    return [Vector(v)+Vector(N.noise_vector(Vector(v)*sc+Vector((seed*7.1,seed*3.3,0))))*k+Vector(N.noise_vector(Vector(v)*sc*3.7+Vector((seed,9,4))))*k*.35 for v in V]
def tube(P,Rr,n=8,sd=0,k=.18):
    V=[];Q=[];P=[Vector(p) for p in P]
    for i,p in enumerate(P):
        d=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();u=d.cross(Vector((.31,.17,.93)) if abs(d.z)<.9 else Vector((1,.2,0))).normalized();v=d.cross(u)
        for j in range(n):a=j*2*math.pi/n;r=Rr[i]*(1+k*N.noise(Vector((j*1.7+sd,i*(.45 if n<14 else .16),sd*2.))));V.append(p+(u*math.cos(a)+v*math.sin(a))*r)
    for i in range(len(P)-1):
        for j in range(n):Q.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    Q+= [tuple(range(n))[::-1],tuple(range((len(P)-1)*n,len(P)*n))];return V,Q
class Bag:
    def __init__(s):s.V=[];s.F=[]
    def add(s,V,Q):
        o=len(s.V);s.V+=list(V);s.F+=[tuple(i+o for i in f) for f in Q]
def box(x0,x1,y0,y1,z0,z1):return[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
def slab(prof,th,n=5):# a flat stone cut to an outline, its edges worn round
    V=[];Q=[];k=len(prof);cx=sum(p[0] for p in prof)/k;cz=sum(p[1] for p in prof)/k;L=[(-th/2,.93),(-th/2+.022,.985),(-th/4,1),(th/4,1),(th/2-.022,.985),(th/2,.93)]
    for y,s in L:V+=[(cx+(p[0]-cx)*s,y,cz+(p[1]-cz)*s if p[1]>.02 else p[1]) for p in prof]
    for i in range(len(L)-1):
        for j in range(k):Q.append((i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j))
    # faces filled ring by ring, so they can be worn as well
    for side in(0,len(L)-1):
        b=side*k;o=len(V);y=L[side][0]
        for m in(1,2,3):V+=[(cx+(V[b+j][0]-cx)*(1-m/4),y,cz+(V[b+j][2]-cz)*(1-m/4)) for j in range(k)]
        V.append((cx,y,cz));R_=[b,o,o+k,o+2*k]
        for m in range(3):
            for j in range(k):
                q=(R_[m]+j,R_[m]+(j+1)%k,R_[m+1]+(j+1)%k,R_[m+1]+j);Q.append(q if side else q[::-1])
        for j in range(k):q=(R_[3]+j,R_[3]+(j+1)%k,len(V)-1);Q.append(q if side else q[::-1])
    return V,Q
def outline(kind,w,h):
    if kind=='round':a=[(w/2*math.cos(t),h-w/2+w/2*math.sin(t)) for t in np.linspace(0,math.pi,15)];return[(w/2,z) for z in np.linspace(0,h-w/2,7)[:-1]]+a+[(-w/2,z) for z in np.linspace(h-w/2,0,7)[1:]]
    if kind=='goth':
        a=[];n=9
        for i in range(n):t=i/(n-1);a.append((w/2*(1-t)**.62,h*.62+h*.38*t))
        return[(w/2,z) for z in np.linspace(0,h*.62,7)[:-1]]+a+[(-p[0],p[1]) for p in a[::-1][1:]]+[(-w/2,z) for z in np.linspace(h*.62,0,7)[1:]]
    s=w*.42;return[(w/2,0),(w/2,h*.3),(w/2,h*.62),(w/2+.05,h*.68),(w*.3,h*.76),(w*.28,h*.86),(w*.12,h*.95),(0,h),(-w*.12,h*.95),(-w*.28,h*.86),(-w*.3,h*.76),(-w/2-.05,h*.68),(-w/2,h*.62),(-w/2,h*.3),(-w/2,0)]
def grave(px,py,h,kind='round',lean=0,turn=0,w=None):
    x,y=at(px,py);sd=R.random()*99;w=w or h*.66;M=Matrix.Translation((x,y,-.06))@Matrix.Rotation(turn,4,'Z')@Matrix.Rotation(lean,4,'Y')@Matrix.Rotation(R.uniform(-.07,.10),4,'X');B=Bag()
    if kind=='cross':
        t=h*.13;pr=[(t,0),(t*.92,h*.58),(h*.30,h*.585),(h*.30,h*.585+2*t),(t*.92,h*.585+2*t),(t*.9,h),(-t*.9,h),(-t*.92,h*.585+2*t),(-h*.30,h*.585+2*t),(-h*.30,h*.585),(-t*.92,h*.58),(-t,0)];pp=[]
        for a,b in zip(pr,pr[1:]+pr[:1]):pp+=[(a[0]+(b[0]-a[0])*i/4,a[1]+(b[1]-a[1])*i/4) for i in range(4)]
        V=[];Q=[];k=len(pp)
        for yy,s in((-t*.8,.0),(-t*.62,.012),(t*.62,.012),(t*.8,.0)):V+=[(p[0]*(1+s) ,yy,p[1]) for p in pp]
        for i in range(3):
            for j in range(k):Q.append((i*k+j,i*k+(j+1)%k,(i+1)*k+(j+1)%k,(i+1)*k+j))
        Q+=[tuple(range(k))[::-1],tuple(range(3*k,4*k))];B.add(rough(V,.02,3,sd),Q);b=box(-h*.24,h*.24,-h*.17,h*.17,-.05,h*.12);B.add(b[0],b[1])
    else:
        V,Q=slab(outline(kind,w,h),h*.17);B.add(rough(V,.022*h,2.6/h,sd),Q);b=slab([(w*.62,0),(w*.62,h*.06),(w*.6,h*.10),(-w*.6,h*.10),(-w*.62,h*.06),(-w*.62,0)],h*.34);B.add(rough(b[0],.02*h,3/h,sd+3),b[1])
        if h>.8:# a carved panel and lines that nobody can read any more
            for i in range(5):z=h*(.60-.075*i);l=w*(.30-.05*(i%2)-.03*R.random());b=box(-l,l,-h*.094,-h*.080,z,z+h*.018);B.add(rough(b[0],.006,9,sd+i),b[1])
            b=box(-.018*h,.018*h,-h*.1,-h*.08,h*.68,h*.86);B.add(*b);b=box(-.06*h,.06*h,-h*.1,-h*.08,h*.78,h*.812);B.add(*b)
    o=mesh([M@Vector(v) for v in B.V],B.F,STONE() if y<16 else DARK(),smooth=kind!='cross')
    if y<16:x_=o.modifiers.new('b','BEVEL');x_.width=.012*h;x_.segments=2;x_.limit_method='ANGLE'
def tree(px,py,h,sd,lean=0,dep=6):
    r=random.Random(sd);x,y=at(px,py);B=Bag()
    def limb(p,d,l,w,k):
        P=[p];Rr=[w*(1.55 if k==dep else 1)];d=d.normalized();n=(16 if k==dep else 8) if k>3 else 4
        for i in range(n):d=(d+Vector((r.uniform(-1,1),r.uniform(-1,1)*.7,r.uniform(-.55,.7)))*(.085 if k==dep else .19 if k==dep-1 else .34)).normalized();P.append(P[-1]+d*l/n);Rr.append(max(.006,w*(1-(i+1)/n*.42)*(1+.55*math.exp(-(i+1)*1.1) if k==dep else 1)))
        B.add(*tube(P,Rr,14 if k==dep else 9 if k>3 else 5,r.random()*50,.26 if k>3 else .15))
        if k<=0:return
        for j in range(3 if r.random()<.5 else 2):
            i=r.choice([n-1,n,n,max(2,n-2 if k<dep else n-5)]);a=(d+Vector((r.uniform(-1,1)*1.15,r.uniform(-1,1)*.7,r.uniform(-.30,.75)))).normalized();limb(P[i],a,l*r.uniform(.62,.82),Rr[i]*r.uniform(.58,.80),k-1)
    limb(Vector((x,y,-.1)),Vector((lean,0,1)),h*.30,h*.055,dep)
    for a in np.linspace(0,6.28,7)[:-1]:a+=r.random();q=Vector((x,y,.25));e=h*.055;B.add(*tube([q,q+Vector((math.cos(a)*e*1.6,math.sin(a)*e*1.6,-.14)),q+Vector((math.cos(a)*e*4.2,math.sin(a)*e*4.2,-.34))],[e*.62,e*.40,e*.12],6,a))
    mesh(B.V,B.F,BARK())
# ---- the ground: uneven earth, worn cobbles in the middle
def hgt(x,y):return .07*N.noise(Vector((x*.5,y*.5,3)))+.025*N.noise(Vector((x*2.3,y*2.3,1)))+.25*max(0,(abs(x)-4.5-y*.10)*.11)
xs=np.concatenate([np.linspace(-60,-9,40),np.linspace(-8.8,8.8,180),np.linspace(9,60,40)]);ys=np.concatenate([np.linspace(3.2,16,170),np.geomspace(16.3,150,60)]);V=[(x,y,hgt(x,y)) for y in ys for x in xs];n=len(xs);mesh(V,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(len(ys)-1) for i in range(n-1)],DIRT())
B=Bag();bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1);o=bpy.context.object;IV=[v.co.copy() for v in o.data.vertices];IF=[tuple(p.vertices) for p in o.data.polygons];bpy.data.objects.remove(o)
def pebble(B,x,y,z,sx,sy,sz,sd,k=.24):
    a=sd*2.1;c,s=math.cos(a),math.sin(a)
    for v in[0]:
        P=[]
        for v in IV:
            m=max(abs(v.x),abs(v.y),abs(v.z));q=v*(.62+.38/m*.75)*(1+k*N.noise(v*1.5+Vector((sd*3,sd,0)))+.07*N.noise(v*5+Vector((sd,0,0))));P.append((x+(q.x*c-q.y*s)*sx,y+(q.x*s+q.y*c)*sy,z+q.z*sz))
        B.add(P,IF)
for j in range(62):
    y=4.0+j*.235*(1+j*.012)
    for i in range(-34,35):
        x=(i+(j%2)*.5+R.uniform(-.16,.16))*.30;e=abs(x)/(3.6+.10*y)+.35*N.noise(Vector((x*.6,y*.6,8)))
        if e>1 or math.hypot(x,y-8.7)<.62 or R.random()<.06+max(0,e-.6)*1.3:continue
        yy=y+R.uniform(-.05,.05);pebble(B,x,yy,hgt(x,yy)-.012+R.uniform(-.018,.008),.150*R.uniform(.85,1.1),.118*R.uniform(.85,1.12),.052,R.random()*99)
if WHAT!='front':mesh(B.V,B.F,COB())
# ---- grass and weeds
B=Bag()
def tuft(x,y,h,n):
    for i in range(n):
        a=R.uniform(0,6.28);l=h*R.uniform(.45,1.1);bx,by=x+R.gauss(0,.05),y+R.gauss(0,.05);z=hgt(bx,by);w=.006+.004*R.random();dx,dy=math.cos(a)*l*R.uniform(.2,.7),math.sin(a)*l*.3;o=len(B.V);B.V+=[(bx-w,by,z),(bx+w,by,z),(bx+dx*.4-w*.8,by+dy*.4,z+l*.62),(bx+dx*.4+w*.8,by+dy*.4,z+l*.62),(bx+dx,by+dy,z+l*.9)];B.F+=[(o,o+1,o+3,o+2),(o+2,o+3,o+4)]
for i in range(3400):
    y=R.uniform(3.7,24) if i%3 else R.uniform(3.7,9);x=R.uniform(-1,1)*(2.6+y*.62)
    if abs(x)<3.3+.10*y and R.random()<.93 or N.noise(Vector((x*.8,y*.8,2)))<-.18:continue
    tuft(x,y,R.uniform(.07,.24),R.randint(6,14))
mesh(B.V,B.F,GRASS(),False)
# ---- graves, near and far
if WHAT!='front':
    for a in[(118,668,1.18,'round',.10,.34),(1192,672,1.24,'goth',-.09,-.36),(28,640,1.05,'goth',-.13,.5),(1262,606,1.25,'cross',.07,-.3),(208,520,1.0,'round',-.10,.2),(1010,500,1.55,'cross',.05,-.12),(1110,505,1.0,'goth',.09,-.25),(92,528,1.35,'cross',-.08,.3),(1218,520,1.1,'round',-.1,-.3),(320,482,1.0,'goth',.07,.1),(150,482,1.0,'round',-.12,.1),(950,470,1.0,'round',.1,0),(1150,474,1.2,'cross',-.09,0),(30,492,1.2,'round',.08,.3)]:grave(*a)
    x,y=at(344,478);B=Bag()# the tall stone needle
    for s0,s1,z0,z1 in((.62,.60,0,.35),(.50,.48,.35,.62),(.36,.24,.62,3.5),(.24,.0,3.5,3.95)):V=[(x+a*s,y+b*s,z) for z,s in((z0,s0),(z1,max(s1,.01))) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))];B.add(V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)])
    o=mesh(B.V,B.F,STONE(),False);m=o.modifiers.new('b','BEVEL');m.width=.03;m.segments=2
    for i in range(95):
        y=R.uniform(20,52);x=R.uniform(-1,1)*y*.56
        if abs(x)<2.2 and y<30:continue
        px=W/2+x/y*F;grave(px,HZ+F*CH/y,R.uniform(.8,1.5),R.choice(['round','goth','cross','round']),R.uniform(-.16,.16),R.uniform(-.4,.4))
    # the fence: iron, leaning, a few bars gone
    B=Bag();y=24.5
    for i in range(-96,97):
        x=i*.17
        if R.random()<.07 or abs(x)<1.7:continue
        h=1.62+.05*R.random()+(.35 if i%14==0 else 0);l=.05*N.noise(Vector((x*.4,0,0)))+R.uniform(-.012,.012);r=.017 if i%14 else .05;B.add(*tube([(x,y,0),(x+l,y,h*.6),(x+l*1.8,y,h)],[r,r,r],5));B.add(*tube([(x+l*1.8,y,h),(x+l*1.8,y,h+.07),(x+l*1.8,y,h+.24)],[r*.9,r*2.3,.003],4))
    for z in(.28,1.36):
        for s in(-1,1):B.add(*tube([(s*q,y+.01,z+.05*N.noise(Vector((q*.4,0,z)))) for q in np.linspace(1.75,16.3,40)],[.017]*40,4))
    mesh(B.V,B.F,IRON(),False)
    tree(150,512,8.6,int(5),.10);tree(1170,510,8.8,int(12),-.12);tree(20,470,8.5,int(31),.2,5);tree(1290,466,8.8,int(44),-.2,5);tree(455,446,5.4,int(52),.1,5);tree(1060,440,5.4,int(63),0,5)
    # ---- the church
    B=Bag();G=Bag();cx,cy=11.0,66.
    def add(x0,x1,y0,y1,z0,z1):B.add(*box(cx+x0,cx+x1,cy+y0,cy+y1,z0,z1))
    def spire(x,y,w,z0,z1,n=8,b=B):
        V=[(cx+x+w*math.cos(a+.3927),cy+y+w*math.sin(a+.3927),z0) for a in np.linspace(0,6.2832,n+1)[:-1]]+[(cx+x,cy+y,z1)];b.add(V,[(i,(i+1)%n,n) for i in range(n)])
    def arch(x,y,w,z,h,b):# a pointed window, let in from the front
        P=[(w,0),(w,h*.6),(w*.72,h*.80),(0,h),(-w*.72,h*.80),(-w,h*.6),(-w,0)];b.add([(cx+x+p,cy+y,z+q) for p,q in P],[tuple(range(7))])
    def frame(x,y,w,z,h):
        P=[(w,0),(w,h*.6),(w*.72,h*.80),(0,h),(-w*.72,h*.80),(-w,h*.6),(-w,0)];B.add(*tube([(cx+x+p*1.12,cy+y-.03,z+q*1.03) for p,q in P],[.09]*7,5))
    for tx,th in((-4.6,13.2),(1.3,11.7)):
        w=1.75
        add(tx-w,tx+w,0,2*w,0,th*.52);add(tx-w*.93,tx+w*.93,.14,2*w-.14,th*.52,th*.80);add(tx-w*.84,tx+w*.84,.26,2*w-.26,th*.80,th)
        for z in(th*.26,th*.52,th*.80,th):add(tx-w*1.07,tx+w*1.07,-.14,2*w+.14,z-.10,z+.13)
        for sx in(-1,1):
            for sy in(0,1):
                for k,(ww,z1) in enumerate(((.40,th*.52),(.30,th*.80),(.22,th*1.03))):add(tx+sx*w-ww,tx+sx*w+ww,sy*2*w-ww,sy*2*w+ww,0 if k==0 else th*.5,z1)
                spire(tx+sx*w,sy*2*w,.34,th*1.03,th*1.20,4)
        spire(tx,w,w*.98,th,th*1.50)
        for a in range(8):t=a*.7854+.39;B.add(*tube([(cx+tx+math.cos(t)*w*.98,cy+w+math.sin(t)*w*.98,th),(cx+tx,cy+w,th*1.50)],[.07,.02],4))
        B.add(*tube([(cx+tx,cy+w,th*1.48),(cx+tx,cy+w,th*1.58)],[.06,.05],4));B.add(*box(cx+tx-.28,cx+tx+.28,cy+w-.04,cy+w+.04,th*1.545,th*1.555))
        for z,h,ww in((th*.07,th*.15,.40),(th*.31,th*.17,.40),(th*.57,th*.19,.30),(th*.835,th*.13,.24)):
            for s in(-1,1):arch(tx+s*.72,-.02 if z<th*.5 else .12 if z<th*.8 else .24,ww,z,h,G);frame(tx+s*.72,-.02 if z<th*.5 else .12 if z<th*.8 else .24,ww,z,h)
    # the front between the towers, the long roof behind, the side with its buttresses
    add(-3.0,-.4,.5,3,0,8.4);B.add([(cx-3.1,cy+.45,8.4),(cx-.3,cy+.45,8.4),(cx-1.7,cy+.45,11.0),(cx-3.1,cy+3,8.4),(cx-.3,cy+3,8.4),(cx-1.7,cy+3,11.0)],[(0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2)])
    arch(-1.7,.46,.75,0,2.9,G);frame(-1.7,.42,.80,0,3.05);RS=[(cx-1.7+math.cos(a)*.92,cy+.46,6.1+math.sin(a)*.92) for a in np.linspace(0,6.2832,25)];G.add(RS[:-1],[tuple(range(24))]);B.add(*tube(RS,[.13]*25,5))
    for a in range(8):t=a*.7854;B.add(*tube([(cx-1.7,cy+.40,6.1),(cx-1.7+math.cos(t)*.9,cy+.40,6.1+math.sin(t)*.9)],[.045,.045],4))
    X0,X1=3.05,14.5;add(X0-1.5,X1,1.2,8,0,6.4);B.add([(cx+a,cy+b,c) for a in(X0-1.6,X1+.2) for b,c in((.9,6.3),(8.3,6.3),(4.6,11.2))],[(0,2,1),(3,4,5),(0,3,5,2),(1,2,5,4)])
    for i in range(6):
        x=X0+.75+i*2.1;add(x-.2,x+.2,-.3,1.3,0,5.4);spire(x,-.05,.30,5.4,7.6,4);arch(x+1.05,1.18,.48,1.4,3.6,G);frame(x+1.05,1.16,.48,1.4,3.6);B.add(*tube([(cx+x,cy+0,4.6),(cx+x,cy+1.3,6.2)],[.12,.12],4))
    for i in range(12):spire(X0+i*1.0,4.6,.08,11.1,11.7,4)
    mesh(B.V,B.F,mat('church',(.020,.022,.030),(.085,.090,.105),1.1,.9,.7),False);mesh(G.V,G.F,mat('glass',(.02,.02,.02),(.03,.03,.03),3,.3,0,em=(1,.50,.16,.55),far=.55),False)
    # hills
    V=[];xs=np.linspace(-120,120,140)
    for x in xs:V+=[(x,118,-1),(x,118,3.4+3.4*N.noise(Vector((x*.03,0,0)))+1.2*N.noise(Vector((x*.13,4,0)))+.5*N.noise(Vector((x*.9,4,0))))]
    mesh(V,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(xs)-1)],DARK(),False)
# ---- the hearth: a ring of stones, logs leaned together, ash
def ring(front):
    B=Bag();C=Bag()
    for i in range(17):
        a=i*2*math.pi/17+R.uniform(-.08,.08);s=R.uniform(.11,.175);x,y=math.cos(a)*.62,8.7+math.sin(a)*.56
        if(math.sin(a)<-.15)!=front:pass
        else:pebble(B,x,y,hgt(x,y)+s*.42,s*1.15,s*.95,s*.84,i*3.7+1,.34)
    return B
R=random.Random(21);r0=R.getstate();FR=ring(True);R.setstate(r0);BK=ring(False)
B=Bag();q=R
def log(a,b,r,sd):
    a,b=Vector(a),Vector(b);n=16;P=[a.lerp(b,i/n)+Vector(N.noise_vector(Vector((i*.3,sd,0))))*.018 for i in range(n+1)];return tube(P,[r*(1+.10*N.noise(Vector((i*.6,sd,5)))) for i in range(n+1)],16,sd,.22)
Y=8.7
LG=[((-.52,Y-.10,.06),(.30,Y+.16,.20),.072,1),((.50,Y-.16,.06),(-.26,Y+.12,.24),.066,2),((-.12,Y+.42,.05),(.05,Y-.22,.34),.062,3),((-.34,Y+.26,.05),(.10,Y-.06,.50),.055,4),((.40,Y+.24,.05),(-.06,Y+.0,.54),.055,5),((-.30,Y-.34,.055),(.36,Y-.30,.07),.070,6)]
for l in LG:B.add(*log(*l))
E_=Bag()
for i in range(90):a,k=R.uniform(0,6.28),R.random()**.6*.42;pebble(E_,math.cos(a)*k,Y+math.sin(a)*k*.85,.03,*(R.uniform(.018,.045) for _ in range(3)),i*1.3,.4)
if WHAT=='front':mesh(FR.V,FR.F,STONE())
else:mesh(FR.V,FR.F,STONE());mesh(BK.V,BK.F,STONE());mesh(B.V,B.F,LOG());mesh(E_.V,E_.F,mat('coal',(.01,.006,.004),(.05,.03,.02),20,.9,1.,em=(1,.18,.02,2.2)))
if WHAT=='front':# only the stones in front of the flames, on nothing
    for o in list(S.collection.objects):
        if o.data.materials[0].name!='stone':o.is_holdout=False;o.hide_render=True
# ---- light
def sun(d,e,c,a=.02):l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=c;l.angle=a;o=bpy.data.objects.new('s',l);o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector(d).to_track_quat('-Z','Y');S.collection.objects.link(o)
def pt(p,e,c,r):l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=c;l.shadow_soft_size=r;o=bpy.data.objects.new('p',l);o.location=p;S.collection.objects.link(o)
if WHAT!='fire':sun((.05,-1,-.52),2.6,(.62,.78,1),.03);sun((.55,.75,-.62),.55,(.45,.62,1),.6);sun((-.7,.5,-.5),.28,(.5,.65,1),.6)
if WHAT!='moon':
    k=1 if WHAT=='fire' else .8;pt((0,Y-.05,.62),260*k,(1,.42,.13),.22);pt((.05,Y,1.15),150*k,(1,.50,.18),.28)
    if WHAT=='front':pt((0,Y-1.7,1.5),14,(1,.55,.25),.5)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.010,.016,.028,1) if WHAT!='fire' else (0,0,0,1)
c=bpy.data.cameras.new('c');c.sensor_width=36;c.lens=F/W*36;c.shift_y=(HZ-H/2)/W;c.clip_end=400;co=bpy.data.objects.new('c',c);co.location=(0,0,CH);co.rotation_euler=(math.pi/2,0,0);S.collection.objects.link(co);S.camera=co
S.render.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=3;S.render.film_transparent=True;S.render.resolution_x=int(W*SC);S.render.resolution_y=int(H*SC);S.view_settings.view_transform='Standard';S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA';S.render.image_settings.color_depth='16';S.render.filepath=OUT
if WHAT=='front':S.render.use_border=False
bpy.ops.render.render(write_still=True)
