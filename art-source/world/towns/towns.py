# the two last towns, each modelled whole and photographed once.   OUT=<folder> SPP=.. SC=.. python towns.py quench|light
#   everything is put down in the game's own numbers: g(px,py) is the point on the ground under that spot of the 2048x1024 picture
import os,sys
here=os.path.dirname(os.path.abspath(__file__));WHO=sys.argv[1];sys.argv=['x','none'];__file__=here+'/../../gates/forge.py';exec(open(__file__).read())
U=34.;EL=math.radians(42);SN,CS=math.sin(EL),math.cos(EL);SC=float(os.environ.get('SC','1'))
g=lambda px,py,z=0:((px-1024)/U,(512-py)/(U*SN),z)
def ground(col,pav,hf,mask,sub=(260,190),W=66,D=52,cen=(0,0),wet=0,flag=1.15):
    nx,ny=sub;vs=[];P=[]
    for j in range(ny):
        for i in range(nx):
            X=(i/(nx-1)-.5)*W+cen[0];Y=(j/(ny-1)-.5)*D+cen[1];px,py=X*U+1024,512-Y*U*SN;vs.append((X,Y,hf(px,py)+.10*MN.noise(Vector((X*.5,Y*.5,1)))+.04*MN.noise(Vector((X*2.1,Y*2.1,4)))));P.append(mask(px,py))
    me=bpy.data.meshes.new('g');me.from_pydata(vs,[],[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1) if vs[j*nx+i][2]>-5]);a=me.attributes.new('pave','FLOAT','POINT');a.data.foreach_set('value',P);me.update();o=bpy.data.objects.new('g',me);bpy.context.collection.objects.link(o);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    m=bpy.data.materials.new('gr');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];q=N.new('ShaderNodeNewGeometry')
    def noise(s,d=9,r=.62):z=N.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=s;z.inputs['Detail'].default_value=d;z.inputs['Roughness'].default_value=r;L.new(q.outputs['Position'],z.inputs['Vector']);return z.outputs['Fac']
    def ramp(f,p0,c0,p1,c1):r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=p0;e[0].color=(*c0,1);e[1].position=p1;e[1].color=(*c1,1);L.new(f,r.inputs[0]);return r.outputs[0]
    def math_(op,x,y):k=N.new('ShaderNodeMath');k.operation=op;(L.new(x,k.inputs[0]) if not isinstance(x,float) else setattr(k.inputs[0],'default_value',x));(L.new(y,k.inputs[1]) if not isinstance(y,float) else setattr(k.inputs[1],'default_value',y));return k.outputs[0]
    def mix(f,A,B,mode='MIX'):k=N.new('ShaderNodeMix');k.data_type='RGBA';k.blend_type=mode;(L.new(f,k.inputs[0]) if not isinstance(f,float) else setattr(k.inputs[0],'default_value',f));L.new(A,k.inputs[6]);L.new(B,k.inputs[7]);return k.outputs[2]
    n1=noise(1.1);n2=noise(7);n3=noise(.28,4);C=np.array(col);S_=np.array(pav);dirt=mix(.55,ramp(n1,.30,C*.35,.72,C*1.15),ramp(n2,.3,C*.3,.7,C*1.3));v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=flag
    ws=N.new('ShaderNodeVectorMath');ws.operation='SCALE';ws.inputs[3].default_value=.35;zz=N.new('ShaderNodeTexNoise');zz.inputs['Scale'].default_value=1.7;L.new(q.outputs['Position'],zz.inputs['Vector']);L.new(zz.outputs['Color'],ws.inputs[0]);wa=N.new('ShaderNodeVectorMath');L.new(q.outputs['Position'],wa.inputs[0]);L.new(ws.outputs[0],wa.inputs[1]);L.new(wa.outputs[0],v.inputs['Vector']);v2=N.new('ShaderNodeTexVoronoi');v2.inputs['Scale'].default_value=flag;L.new(wa.outputs[0],v2.inputs['Vector']);sep=N.new('ShaderNodeSeparateColor');L.new(v2.outputs['Color'],sep.inputs[0])
    edge=ramp(v.outputs['Distance'],.015,(.10,.10,.10),.085,(1,1,1));tone=ramp(sep.outputs[0],0.,(.55,.55,.55),1.,(1.15,1.1,1.05));stone=mix(1.,mix(1.,ramp(n2,.28,S_*.45,.72,S_*1.2),tone,'MULTIPLY'),edge,'MULTIPLY');at=N.new('ShaderNodeAttribute');at.attribute_name='pave';mk=math_('MULTIPLY_ADD' if 0 else 'ADD',at.outputs['Fac'],math_('MULTIPLY',math_('SUBTRACT',n1,.5),1.5));mk=ramp(mk,.42,(0,0,0),.58,(1,1,1));sm=N.new('ShaderNodeSeparateColor');L.new(mk,sm.inputs[0])
    ao=N.new('ShaderNodeAmbientOcclusion');ao.inputs['Distance'].default_value=.6;L.new(mix(.75,mix(sm.outputs[0],dirt,stone),ao.outputs['Color'],'MULTIPLY'),b.inputs['Base Color']);b.inputs['Roughness'].default_value=.55 if wet else .92
    h=math_('ADD',math_('MULTIPLY',n2,.55),math_('MULTIPLY',math_('MULTIPLY',edge,sm.outputs[0]),.55));bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=1.;bp.inputs['Distance'].default_value=.16;L.new(h,bp.inputs['Height']);L.new(bp.outputs['Normal'],b.inputs['Normal']);me.materials.append(m);return o
def put(fn,px,py,rot=0,s=1.,z=0):
    """build it at the middle of the world, then carry it to where it belongs"""
    o0=set(bpy.context.scene.objects);fn();bpy.context.view_layer.update();M=Matrix.Translation(g(px,py,z))@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Scale(s,4)
    for o in set(bpy.context.scene.objects)-o0:
        if o.parent is None:o.matrix_world=M@o.matrix_world
def light(px,py,z,c,e,r=.25):l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=c;l.shadow_soft_size=r;o=bpy.data.objects.new('p',l);o.location=g(px,py,z);bpy.context.collection.objects.link(o)
WD=lambda:mat('wd',(.150,.092,.055),rough=.9,scale=7,bump=1.,dark=.32);WK=lambda:mat('wk',(.060,.042,.034),rough=.9,scale=7,bump=1.,dark=.3);IR=lambda:mat('ir',(.17,.155,.15),rough=.5,metal=.7,scale=8,bump=.9,dark=.3);RU=lambda:mat('ru',(.24,.105,.055),rough=.8,metal=.25,scale=9,bump=1.,dark=.3);BO=lambda:mat('bo',(.50,.41,.29),scale=9,bump=.8,dark=.32);WX=lambda:mat('wx',(.62,.52,.36),rough=.5,bump=.2,sss=.2)
FI=lambda c=(1,.36,.07),e=16:mat('fi%.2f'%c[1],c,bump=0,emit=(*c,e))
def beam(m,a,b,w=.10):tube(m,[a,((a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2),b],w,seg=6,sm=0,disp=.03,dsc=5)
def crate(s=.55):box(WD(),(0,0,s/2),(s,s,s),j=.04);[box(WK(),(0,-s/2-.01,z),(s*1.03,.04,.09)) for z in(.10,s-.09)];[box(WK(),(x,-s/2-.02,s/2),(.08,.04,s)) for x in(-s*.42,s*.42)]
def barrel(h=.8):tube(WD(),[(0,0,h*k/6) for k in range(7)],[.24,.28,.31,.32,.31,.28,.24],seg=14,sm=0,disp=.01);[tube(IR(),[(math.cos(a)*r,math.sin(a)*r,z) for a in [i*math.pi/8 for i in range(17)]],.022,seg=5) for z,r in((.16,.29),(.62,.30))]
def candles(n,r,sd=0,e=10):
    R.seed(sd)
    for i in range(n):a=R.uniform(0,6.28);q=r*math.sqrt(R.random());h=R.uniform(.10,.42);x,y=math.cos(a)*q,math.sin(a)*q*.8;tube(WX(),[(x,y,0),(x,y,h)],.045,.040,seg=8,disp=.01);tube(FI((1,.62,.22),e),[(x,y,h+.01),(x,y,h+.06),(x,y,h+.15)],[.012,.030,.004],seg=6)
def bowl(c=(1,.36,.07),h=1.1):
    i=IR();[beam(i,(math.cos(a)*.34,math.sin(a)*.34,0),(math.cos(a)*.13,math.sin(a)*.13,h),.035) for a in(.5,2.6,4.7)];tube(i,[(0,0,h-.12),(0,0,h),(0,0,h+.14),(0,0,h+.24)],[.10,.26,.37,.40],seg=14,sm=0)
    for k in range(9):a=k*.7;tube(FI(c),[(math.cos(a)*.17,math.sin(a)*.17,h+.2),(math.cos(a)*.12,math.sin(a)*.12,h+.42),(math.cos(a+.6)*.06,math.sin(a+.6)*.06,h+.50+.30*((k*7)%5)/5)],[.09,.07,.008],seg=6)
def rag(m,P,sag=.25,n=12,holes=.32,sd=0):
    """a cloth between four corners, hanging in the middle, torn"""
    P=[Vector(p) for p in P];vs=[];fs=[]
    for a in range(n+1):
        for b in range(n+1):u,v=a/n,b/n;p=(P[0]*(1-u)+P[1]*u)*(1-v)+(P[3]*(1-u)+P[2]*u)*v;p.z-=sag*4*u*(1-u)*(1-(1-v)**2*.3)*(.5+.5*v)+.05*MN.noise(Vector((u*6+sd,v*6,1)));vs.append(p)
    for a in range(n):
        for b in range(n):
            if MN.noise(Vector((a*.6+sd,b*.6,3)))<holes+.25*(1-b/n):k=n+1;fs.append((a*k+b,(a+1)*k+b,(a+1)*k+b+1,a*k+b+1))
    mesh(vs,fs,m,1)
def stonewall(m,L,H,T=.5,sd=0,broken=0):
    R.seed(sd);z=0;r=0
    while z<H:
        h=R.uniform(.30,.42);x=-L/2-(.3 if r%2 else 0)
        while x<L/2:
            w=R.uniform(.5,.95);top=H-(broken*(.5+.5*MN.noise(Vector((x*.5+sd,1,1))))*H if broken else 0)
            if z<top:box(m,(min(L/2-.1,x+w/2),R.uniform(-.03,.03),z+h/2),(w*.97,T,h*.96),(0,0,R.uniform(-.02,.02)),bev=.04,rough=.04,j=.03)
            x+=w
        z+=h;r+=1
def hut(m,roof,W=4.2,D=3.2,H=1.9,sd=0,sheet=1,door=1,win=(1,.42,.10)):
    """walls of whatever would stand, a roof of whatever would lie flat"""
    o0=set(bpy.context.scene.objects);R.seed(sd)
    for y,s in((-D/2,1),(D/2,1)):
        o1=set(bpy.context.scene.objects);stonewall(m,W,H,.45,sd+int(s*3))
        for o in set(bpy.context.scene.objects)-o1:o.location.y+=y
    for x in(-W/2,W/2):
        o1=set(bpy.context.scene.objects);stonewall(m,D,H,.45,sd+9);bpy.context.view_layer.update();M=Matrix.Translation((x,0,0))@Matrix.Rotation(math.pi/2,4,'Z')
        for o in set(bpy.context.scene.objects)-o1:o.matrix_world=M@o.matrix_world
    k=mat('ink',(.004,.003,.003),bump=0)
    if door:box(k,(-W*.16,-D/2-.12,.72),(.95,.42,1.45));box(WK(),(-W*.16,-D/2-.24,1.52),(1.35,.30,.20));[box(WK(),(-W*.16+x,-D/2-.24,.72),(.17,.28,1.5)) for x in(-.55,.55)];box(FI(win,3.4),(-W*.16+.1,-D/2-.30,.70),(.55,.05,1.15)) if door==2 else None
    if win:box(FI(win,7),(W*.24,-D/2-.20,1.08),(.62,.20,.52));[box(IR(),(W*.24+x,-D/2-.33,1.08),(.05,.05,.60)) for x in(-.18,0,.18)];box(WK(),(W*.24,-D/2-.26,1.42),(.95,.22,.13))
    n=9
    for s in(-1,1):
        for i in range(n):
            x=(i+.5)/n*(W+.9)-(W+.9)/2
            if sheet:box(roof,(x+R.uniform(-.04,.04),s*D*.30,H+.42+R.uniform(-.03,.03)),((W+1)/n*1.10,D*.72,.07),(-s*.46+R.uniform(-.03,.03),R.uniform(-.05,.05),R.uniform(-.05,.05)),bev=.01,rough=.05)
            else:
                for j in range(5):box(roof,(x+R.uniform(-.05,.05),s*(D*.02+D*.125*j+.1),H+.80-.165*j),((W+1)/n*1.06,D*.20,.07),(-s*.46+R.uniform(-.08,.08),0,R.uniform(-.09,.09)),bev=.01,rough=.03)
    beam(WK(),(-W/2-.5,0,H+.86),(W/2+.5,0,H+.86),.13);[rock(m,(R.uniform(-W/2,W/2),R.choice([-1,1])*D*.3,H+.62),(.35,.3,.22),i+sd) for i in range(4)]
def grave(m,h=1.1,t=0):V=[(p[0]*.36,d,p[1]*h) for d in(-.09,.09) for p in [(-1,0),(-1,.66),(-.72,.90),(0,1.04),(.72,.90),(1,.66),(1,0)]];mesh(V,[tuple(range(7)),tuple(range(7,14))[::-1]]+[(i,(i+1)%7,(i+1)%7+7,i+7) for i in range(7)],m,rot=(-.06,t,0),bev=.02,sub=2,disp=.03,dsc=5)
def render(n,key,fill,sky,exp=0,rot=-42):
    s=bpy.context.scene
    def sun(r,e,c,a):l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=c;l.angle=a;o=bpy.data.objects.new('s',l);o.rotation_euler=r;bpy.context.collection.objects.link(o)
    sun((math.radians(50),0,math.radians(rot)),key[1],key[0],.06);sun((math.radians(60),0,math.radians(130)),fill[1],fill[0],.6);w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(*sky,1);c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=2048/U;c.clip_end=300;co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);co.location=(0,-math.cos(EL)*90,math.sin(EL)*90);co.rotation_euler=(math.pi/2-EL,0,0);s.camera=co
    s.render.engine='CYCLES';s.cycles.samples=SPP;s.cycles.use_denoising=True;s.cycles.max_bounces=4;s.render.resolution_x=int(2048*SC);s.render.resolution_y=int(1024*SC);s.view_settings.view_transform='Standard';s.view_settings.exposure=exp;s.render.filepath=OUT+'/town_'+n+'.png';s.render.threads_mode='FIXED';s.render.threads=int(os.environ.get('THR','2'));bpy.ops.render.render(write_still=True)
def sd_poly(P,x,y):
    """how far inside (+) or outside (-) of this outline a spot of the picture is"""
    d=1e9;ins=False
    for(a,b),(c,e) in zip(P,P[1:]+P[:1]):
        k=max(0,min(1,((x-a)*(c-a)+(y-b)*(e-b))/((c-a)**2+(e-b)**2+1e-9)));d=min(d,math.hypot(x-a-k*(c-a),y-b-k*(e-b)))
        if (b>y)!=(e>y) and x<(c-a)*(y-b)/(e-b)+a:ins=not ins
    return d if ins else -d
def edge(P,step):
    """points along an outline"""
    o=[]
    for(a,b),(c,e) in zip(P,P[1:]+P[:1]):
        L=math.hypot(c-a,e-b)
        for i in range(max(1,int(L/step))):k=i/max(1,int(L/step));o.append((a+k*(c-a),b+k*(e-b)))
    return o
exec(open(here+'/'+WHO+'.py').read())
