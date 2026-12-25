# gates between the lands and the things that come out of the ground when a boss strikes, modelled and lit in Blender
#   OUT=<folder> python forge.py gates|blows [name ...]       (needs bpy, numpy, pillow, opencv, scipy)
import bpy,os,sys,math,random
import numpy as np
from mathutils import Vector,Matrix,Euler,noise as MN
OUT=os.environ.get('OUT','.');SPP=int(os.environ.get('SPP','40'));PX=100      # pixels to one unit
R=random.Random(1)
def clear():bpy.ops.wm.read_factory_settings(use_empty=True);MATS.clear()
MATS={}
def mat(n,col,rough=.85,metal=0,bump=.6,scale=5,dark=.45,emit=None,crack=None,coat=0,sss=0):
    if n in MATS:return MATS[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Coat Weight'].default_value=coat;b.inputs['Subsurface Weight'].default_value=sss
    g=N.new('ShaderNodeNewGeometry');z=N.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=scale;z.inputs['Detail'].default_value=9;z.inputs['Roughness'].default_value=.65;L.new(g.outputs['Position'],z.inputs['Vector']);r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.32;e[1].position=.7;c=np.array(col);e[0].color=(*c*dark,1);e[1].color=(*c,1);L.new(z.outputs['Fac'],r.inputs['Fac']);src=r.outputs['Color']
    # grime gathers where edges meet
    ao=N.new('ShaderNodeAmbientOcclusion');ao.inputs['Distance'].default_value=.25;mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.85;L.new(src,mx.inputs[6]);L.new(ao.outputs['Color'],mx.inputs[7]);L.new(mx.outputs[2],b.inputs['Base Color'])
    q=N.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump;q.inputs['Distance'].default_value=.05;L.new(z.outputs['Fac'],q.inputs['Height']);L.new(q.outputs['Normal'],b.inputs['Normal'])
    if emit:b.inputs['Emission Color'].default_value=(*emit[:3],1);b.inputs['Emission Strength'].default_value=emit[3]
    if crack:
        v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=crack[4];L.new(g.outputs['Position'],v.inputs['Vector']);rr=N.new('ShaderNodeValToRGB');k=rr.color_ramp.elements;k[0].position=0;k[0].color=(1,1,1,1);k[1].position=crack[5];k[1].color=(0,0,0,1);L.new(v.outputs['Distance'],rr.inputs['Fac']);z2=N.new('ShaderNodeMath');z2.operation='MULTIPLY';z3=N.new('ShaderNodeMapRange');z3.inputs[1].default_value=.46;z3.inputs[2].default_value=.62;L.new(z.outputs['Fac'],z3.inputs[0]);L.new(rr.outputs['Color'],z2.inputs[0]);L.new(z3.outputs[0],z2.inputs[1]);w=N.new('ShaderNodeMath');w.operation='MULTIPLY';w.inputs[1].default_value=crack[3];L.new(z2.outputs[0],w.inputs[0]);b.inputs['Emission Color'].default_value=(*crack[:3],1);L.new(w.outputs[0],b.inputs['Emission Strength'])
    MATS[n]=m;return m
def mesh(vs,fs,m,smooth=0,loc=(0,0,0),rot=(0,0,0),sc=(1,1,1),bev=0,sub=0,disp=0,dsc=2.):
    me=bpy.data.meshes.new('m');me.from_pydata([tuple(v) for v in vs],[],fs);me.update();o=bpy.data.objects.new('o',me);bpy.context.collection.objects.link(o);me.materials.append(m);o.location=loc;o.rotation_euler=rot;o.scale=sc
    if bev:q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=2
    if sub:q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=sub;q.subdivision_type='SIMPLE' if not smooth else 'CATMULL_CLARK'
    if disp:
        t=bpy.data.textures.new('t','CLOUDS');t.noise_scale=1/dsc;t.noise_depth=3;q=o.modifiers.new('d','DISPLACE');q.texture=t;q.strength=disp;q.mid_level=.5;q.texture_coords='GLOBAL'
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
CV=[(-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1),(-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)];CF=[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def box(m,loc,size,rot=(0,0,0),bev=.025,rough=.03,j=.0):
    vs=[(a*size[0]/2*(1+R.uniform(-j,j)),b*size[1]/2*(1+R.uniform(-j,j)),c*size[2]/2*(1+R.uniform(-j,j))) for a,b,c in CV];return mesh(vs,CF,m,0,loc,rot,bev=bev,sub=2 if rough else 0,disp=rough,dsc=5)
def tube(m,P,r0,r1=None,seg=14,sm=1,disp=0,dsc=3,flat=1.):
    """a swept tube through points, radius from r0 to r1 (or a list)"""
    P=[Vector(p) for p in P];n=len(P);rs=r0 if isinstance(r0,list) else [r0+(((r1 if r1 is not None else r0)-r0)*i/(n-1)) for i in range(n)];vs=[];fs=[];up=Vector((0,1,0))
    for i,p in enumerate(P):
        t=(P[min(n-1,i+1)]-P[max(0,i-1)]).normalized();a=t.cross(up);a=a.normalized() if a.length>1e-3 else Vector((1,0,0));b=a.cross(t).normalized()
        for k in range(seg):q=k*2*math.pi/seg;vs.append(p+(a*math.cos(q)+b*math.sin(q)*flat)*rs[i])
    for i in range(n-1):
        for k in range(seg):fs.append((i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k))
    fs+=[tuple(range(seg))[::-1],tuple(range((n-1)*seg,n*seg))];return mesh(vs,fs,m,sm,disp=disp,dsc=dsc,sub=1 if disp else 0)
def rock(m,loc,size,seed=0,rot=(0,0,0),sharp=1):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1,location=loc,rotation=rot);o=bpy.context.object;o.data.materials.append(m);N_=[Vector((MN.noise(Vector((seed,i,1.3)))*1,MN.noise(Vector((i,seed,7.1))),MN.noise(Vector((3.3,i,seed))))).normalized() for i in range(1,15)]
    for v in o.data.vertices:
        p=v.co.copy()
        for n in N_:
            d=p.dot(n)
            if d>.62:p-=n*(d-.62)
        v.co=(p.x*size[0]/2/.75,p.y*size[1]/2/.75,p.z*size[2]/2/.75)
    q=o.modifiers.new('d','DISPLACE');t=bpy.data.textures.new('t','CLOUDS');t.noise_scale=.22;t.noise_depth=4;q.texture=t;q.strength=.07;q.texture_coords='GLOBAL';return o
def spike(m,base,tip,r,sides=6,seed=0,disp=.03,bend=.0):
    """a jagged point: a tapering prism that leans and chips"""
    b,t=Vector(base),Vector(tip);d=t-b;n=7;P=[];rs=[]
    s=d.normalized().cross(Vector((0,1,.3))).normalized()
    for i in range(n):u=i/(n-1);P.append(b+d*u+s*bend*math.sin(u*math.pi)*d.length);rs.append(r*(1-u)**.8*(1+.22*MN.noise(Vector((seed,u*4,2))))+.004)
    return tube(m,P,rs,seg=sides,sm=0,disp=disp,dsc=5)
def skull(m,loc,s=.12,rot=(0,0,0)):
    root=Matrix.Translation(loc)@Euler(rot).to_matrix().to_4x4()@Matrix.Scale(s,4);ink=mat('ink',(.004,.003,.003),bump=0)
    def ball(p,sc,m_):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16);o=bpy.context.object;o.matrix_world=root@Matrix.Translation(p)@Matrix.Diagonal((*sc,1));o.data.materials.append(m_);bpy.ops.object.shade_smooth()
    ball((0,.12,.18),(.8,.95,.85),m);ball((0,-.42,-.42),(.52,.48,.42),m);ball((-.42,-.45,-.12),(.28,.3,.2),m);ball((.42,-.45,-.12),(.28,.3,.2),m)
    for k in(-1,1):ball((k*.32,-.72,.1),(.24,.2,.24),ink)
    ball((0,-.86,-.2),(.1,.12,.17),ink)
    for i in range(6):
        o=box(m,(0,0,0),(.13,.12,.26),bev=.03,rough=0);o.matrix_world=root@Matrix.Translation(((i-2.5)*.14,-.8,-.72))
def lights(key=(1,.86,.7),k=5.,fill=(.35,.45,.75),f=1.1,glow=None):
    def sun(rot,e,c,a):l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=c;l.angle=a;o=bpy.data.objects.new('s',l);o.rotation_euler=rot;bpy.context.collection.objects.link(o)
    sun((math.radians(48),0,math.radians(-42)),k,key,.15);sun((math.radians(60),0,math.radians(120)),f,fill,.6)
    if glow:
        for p,e,c,s in glow:l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=c;l.shadow_soft_size=s;o=bpy.data.objects.new('p',l);o.location=p;bpy.context.collection.objects.link(o)
    s=bpy.context.scene;w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.06,.09,1)
def shoot(name,W,H,foot=.12,pitch=30,cx=0.):
    """straight on, from a little above. The ground line sits `foot` of the way up"""
    import cv2
    from PIL import Image
    s=bpy.context.scene;c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(W,H)/PX;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);a=math.radians(pitch);mid=(.5-foot)*H/PX;d=Vector((0,-math.cos(a),math.sin(a)));u=Vector((0,math.sin(a),math.cos(a)));o.location=Vector((cx,0,0))+d*20+u*mid;o.rotation_euler=(math.radians(90)-a,0,0);s.camera=o
    s.render.engine='CYCLES';s.cycles.samples=SPP;s.cycles.use_denoising=True;s.cycles.max_bounces=4;s.render.film_transparent=True;s.render.resolution_x=W;s.render.resolution_y=H;s.view_settings.view_transform='Standard';s.render.image_settings.color_mode='RGBA';s.render.filepath=f'{OUT}/r_{name}.png';s.render.threads_mode='FIXED';s.render.threads=2;bpy.ops.render.render(write_still=True)
    a=np.array(Image.open(f'{OUT}/r_{name}.png')).astype(np.float32);q=a[...,3]/255;c=a[...,:3];m=q>.45;bl=cv2.GaussianBlur(c*m[...,None],(0,0),1.3)/np.maximum(cv2.GaussianBlur(m.astype(np.float32),(0,0),1.3),1e-3)[...,None];c=c+(c-bl)*1.25
    # grit: worn, stained and dark, brighter only where fire or ice really shines
    rg=np.random.default_rng(sum(map(ord,name)));nz=lambda k:cv2.resize(rg.standard_normal((H//k+3,W//k+3)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);v=nz(38)*.5+nz(13)*.4+nz(4)*.35+rg.standard_normal((H,W))*.12;lum=c@np.array([.3,.59,.11]);hot=np.clip((c.max(-1)-c.min(-1)-95)/90,0,1)*np.clip((lum-70)/70,0,1);st=np.clip(.80+.20*v,.38,1.15);st=st*(1-hot)+hot;c=c*st[...,None];g=c@np.array([.3,.59,.11]);c=g[...,None]+(c-g[...,None])*(.72+.28*hot)[...,None];c=255*np.clip(c/255,0,1)**1.22*(.90+.12*hot)[...,None];c=np.round(c/6)*6;e=m&~cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8),borderValue=1).astype(bool);c[e]*=.4;o=np.dstack([c.clip(0,255),m*255]).astype(np.uint8);o[~m]=0;Image.fromarray(o).save(f'{OUT}/{name}.png');print(name,flush=True)
exec(open(os.path.dirname(os.path.abspath(__file__))+'/pieces.py').read())
