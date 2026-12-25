# The people you talk to. Real heads (MakeHuman base mesh and targets, CC0) lit and photographed in Blender, then brought
# down to the same coarse, dark pixels as the blacksmith and the merchant.
#   MH=<makehuman checkout>/makehuman/data  OUT=<folder>  python studio.py [name ...]      (needs bpy, numpy, pillow, opencv)
import bpy,os,sys,math,random,json
import numpy as np
from mathutils import Vector,Matrix,noise as MN
from mathutils.bvhtree import BVHTree
MH=os.environ['MH'];OUT=os.environ.get('OUT','.');HI=int(os.environ.get('HI','448'));SPP=int(os.environ.get('SPP','48'))
T=MH+'/targets/'
V=[];G={};cur='';UVF=[]
for l in open(MH+'/3dobjs/base.obj'):
    if l.startswith('v '):V.append([float(a) for a in l.split()[1:4]])
    elif l.startswith('g '):cur=l[2:].strip()
    elif l.startswith('f '):G.setdefault(cur,[]).append([int(a.split('/')[0])-1 for a in l.split()[1:]])
V=np.array(V);BODY=G['body']
def tgt(path,w,A):
    for l in open(T+path+'.target'):
        if l[0]=='#' or not l.strip():continue
        a=l.split();A[int(a[0])]+=w*np.array([float(q) for q in a[1:4]])
def shape(sex='male',old=0.,child=0.,mods={},muscle='average',weight='average'):
    A=V.copy();y=1-old-child
    for age,w in(('young',y),('old',old),('child',child)):
        if w>0:tgt(f'macrodetails/caucasian-{sex}-{age}',w,A);tgt(f'macrodetails/universal-{sex}-{age}-{muscle}muscle-{weight}weight',w,A)
    for k,w in mods.items():
        for s in(('l-','r-') if k.startswith('*') else('',)):
            p,n=k.lstrip('*').split('/');tgt(p+'/'+s+n,w,A)
    return A
def bl(p):return Vector((p[0],-p[2],p[1]))          # y-up to z-up, face looks to -y
def mat(name,col,rough=.7,metal=0,sss=0,bump=None,var=.25,vscale=6,col2=None,spec=.4):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;L=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal;b.inputs['Specular IOR Level'].default_value=spec
    tx=n.new('ShaderNodeTexCoord');nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=vscale;nz.inputs['Detail'].default_value=8;L.new(tx.outputs['Object'],nz.inputs['Vector']);r=n.new('ShaderNodeValToRGB');c=np.array(col);c2=np.array(col2 if col2 else c*(1-var));r.color_ramp.elements[0].position=.35;r.color_ramp.elements[1].position=.65;r.color_ramp.elements[0].color=(*c2,1);r.color_ramp.elements[1].color=(*c,1);L.new(nz.outputs['Fac'],r.inputs['Fac']);L.new(r.outputs['Color'],b.inputs['Base Color'])
    if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(.12,.04,.02);b.inputs['Subsurface Scale'].default_value=1.
    if bump:
        z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=bump[0];z.inputs['Detail'].default_value=6;L.new(tx.outputs['Object'],z.inputs['Vector']);q=n.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump[1];q.inputs['Distance'].default_value=.08;L.new(z.outputs['Fac'],q.inputs['Height']);L.new(q.outputs['Normal'],b.inputs['Normal'])
    return m
def add(name,vs,fs,m,smooth=True,sub=0,thick=0):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(v) for v in vs],[],fs);me.update();o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o);me.materials.append(m)
    if thick:q=o.modifiers.new('s','SOLIDIFY');q.thickness=thick;q.offset=1
    if sub:q=o.modifiers.new('u','SUBSURF');q.levels=q.render_levels=sub
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def strands(name,L,m,r0):
    """L: lists of points. Thin at the tip"""
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r0;c.bevel_resolution=0;c.resolution_u=2;c.use_fill_caps=False
    for P,w in L:
        s=c.splines.new('POLY');s.points.add(len(P)-1);n=len(P)
        for i,p in enumerate(P):s.points[i].co=(*p,1);s.points[i].radius=w*(1-(i/(n-1))**2*.85)
    o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o);c.materials.append(m);return o
def smoothstep(a,b,v):t=max(0,min(1,(v-a)/(b-a)));return t*t*(3-2*t)
class Head:
    def __init__(s,A):
        s.A=A;ids=sorted({i for f in BODY for i in f});s.P=[bl(p) for p in A];Y=np.array([A[i][1] for i in ids]);s.top=Y.max()
        e=np.array([A[i] for f in G['helper-l-eye'] for i in f]);e2=np.array([A[i] for f in G['helper-r-eye'] for i in f]);s.el=bl((e.min(0)+e.max(0))/2);s.er=bl((e2.min(0)+e2.max(0))/2);s.erad=float((e.max(0)-e.min(0)).max()/2);s.eye=(s.el+s.er)/2
        mo=np.array([A[i] for f in G['joint-mouth'] for i in f]);s.mouthz=float((mo.min(0)[1]+mo.max(0)[1])/2)
        s.h=s.top-A[:,1][ids].min();s.H=float(s.top-s.eye.z)*2     # head height, chin to crown, roughly
        s.mouth=(s.mouthz-s.eye.z)/s.H;s.c=Vector((0,s.eye.y+s.H*.42,s.eye.z+s.H*.05));s.bvh=BVHTree.FromPolygons(s.P,BODY)
    def ray(s,az,el,c=None):
        a,e=math.radians(az),math.radians(el);d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)));c=c or s.c
        p,n,i,t=s.bvh.ray_cast(c+d*s.H*2.2,-d);return(p,n,d) if p else(None,None,d)
def hair(h,o,m,rnd):
    """o: len, front (lowest hairline angle in front), part, wild, back, bald, curl"""
    L=[];n=o.get('n',5200);H=h.H;tries=0
    while len(L)<n and tries<n*6:
        tries+=1;z=rnd.uniform(-.55,1);el=math.degrees(math.asin(z));az=rnd.uniform(-180,180);a=abs(az);lim=np.interp(a,[0,30,55,78,92,120,180],[o.get('front',50),o.get('front',50)-4,o.get('front',50)-18,8,-8,-26,-34])
        if el<lim+rnd.uniform(-3,3):continue
        if o.get('bald') and el>np.interp(a,[0,80,120,180],[-90,14,34,40]):continue
        p,nn,d=h.ray(az,el)
        if not p:continue
        ln=H*o['len']*rnd.uniform(.7,1.1);wild=o.get('wild',.25);P=[p-nn*.02];side=1 if(p.x>o.get('part',.0)*H) else -1
        back=smoothstep(30,120,a)
        fl=Vector((side*(1-back)*.8+p.x/H*.7,.55+.5*back,.25-.9*back));clump=MN.noise_vector(p*2.6/H*4+Vector((o.get('seed',0),0,0)))*wild*1.3;v=(nn*o.get('lift',.55)+fl).normalized();k=9;q=P[0].copy();st=ln/k
        for i in range(k):
            g=o.get('fall',.38);v=(v+Vector((0,0,-g))+clump*.35+Vector((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1)))*wild*.16);
            if o.get('curl'):v+=Vector((math.sin(i*1.9+p.x*9),math.cos(i*1.7+p.z*9),0))*o['curl']
            v.normalize();q=q+v*st;hit=h.bvh.find_nearest(q)
            if hit[0]:
                off=(q-hit[0]).dot(hit[1]);need=H*(.018+.05*o.get('vol',.6)*rnd.random())
                if off<need:q=q+hit[1]*(need-off)
            P.append(q.copy())
        L.append((P,rnd.uniform(.6,1.2)))
    return strands('hair',L,m,H*o.get('w',.0042))
def beard(h,o,m,rnd):
    L=[];H=h.H;e=h.eye.z;mz=h.mouth;n=o.get('n',4200);tries=0
    while len(L)<n and tries<n*9:
        tries+=1;az=rnd.uniform(-82,82);el=rnd.uniform(-75,10);p,nn,d=h.ray(az,el)
        if not p or nn.dot(d)<.02:continue
        a=abs(az);z=(p.z-e)/H;top=np.interp(a,[0,9,16,30,50,70,82],[mz+.052,mz+.05,mz+.03,mz+.012,mz+.055,mz+.17,mz+.24])*1.
        if z>top+rnd.uniform(-.012,.012) or z<mz-.40:continue
        lip=(p.x/H/.085)**2+((z-mz+.004)/.030)**2
        if lip<1.0:continue
        if a<4.5 and z>mz+.0:continue
        if p.z<e-H*.62:continue
        mus=z>mz and a<34;ln=H*(o['len']*(1. if not mus else .42) if not mus else min(.085,o['len']*.6))*np.interp(a,[0,40,82],[1,.72,.3])*rnd.uniform(.65,1.1);sd=1 if p.x>0 else -1;v=(nn*.75+Vector((sd*(1.5 if mus else .1),-.15,-.62 if mus else -.9))).normalized();P=[p-nn*.02];q=P[0].copy();k=8;cl=MN.noise_vector(p*5/H+Vector((3,o.get('seed',0),0)))*o.get('wild',.4)
        for i in range(k):
            v=(v+Vector((-(p.x/H)*.25 if not mus else sd*.05,0,-.42))+cl*.5+Vector((math.sin(i*1.3+p.x*14/H*3),math.cos(i*1.1+p.z*9/H*3),0))*o.get('curl',.12)+Vector((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1)))*.09);v.normalize();q=q+v*ln/k;f=h.bvh.find_nearest(q)
            if f[0]:
                off=(q-f[0]).dot(f[1]);need=H*(.01+.035*rnd.random())
                if off<need:q=q+f[1]*(need-off)
            P.append(q.copy())
        L.append((P,rnd.uniform(.6,1.15)))
    return strands('beard',L,m,H*.0036)
def brows(h,m,rnd,thick=1.,drop=0.):
    L=[];H=h.H
    for s in(-1,1):
        ex=(h.el if h.el.x*s>0 else h.er)
        for _ in range(int(230*thick)):
            u=rnd.random();x=ex.x+s*H*(-.052+.135*u);z=ex.z+H*(.082+.02*math.sin(u*2.4)-.026*max(0,u-.6)*2-drop*.02*(1-u))+rnd.gauss(0,.006)*H*thick;p,n,i,t=h.bvh.ray_cast(Vector((x,h.eye.y-H,z)),Vector((0,1,0)))
            if not p:continue
            v=(Vector((s*(.55+.6*u),-.35,.55-1.*u))).normalized();ln=H*.04*rnd.uniform(.7,1.2)*thick**.5;L.append(([p-n*.01,p+n*.012*H/3+v*ln*.5,p+n*.006+v*ln+Vector((0,0,-.12*ln))],rnd.uniform(.7,1.1)))
    return strands('brow',L,m,H*.0038)
def eyes(h,iris,look=(0,0)):
    for e in(h.el,h.er):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=h.erad*.985,location=e,rotation=(math.radians(90),0,0));o=bpy.context.object;bpy.ops.object.shade_smooth();m=bpy.data.materials.new('eye');m.use_nodes=True;n=m.node_tree.nodes;L=m.node_tree.links;b=n['Principled BSDF'];b.inputs['Roughness'].default_value=.06;b.inputs['Coat Weight'].default_value=.6
        tx=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');mp=n.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(math.radians(look[1]),math.radians(-look[0]),0);L.new(tx.outputs['Object'],mp.inputs['Vector']);L.new(mp.outputs['Vector'],s.inputs['Vector']);d=n.new('ShaderNodeMath');d.operation='DIVIDE';d.inputs[1].default_value=h.erad;L.new(s.outputs['Z'],d.inputs[0]);r=n.new('ShaderNodeValToRGB');c=r.color_ramp;c.elements[0].position=.0;c.elements[0].color=(.42,.36,.33,1);c.elements[1].position=1;c.elements[1].color=(.004,.004,.005,1)
        for p,k in((.80,(.62,.57,.52,1)),(.835,(.03,.03,.035,1)),(.86,(*iris,1)),(.935,(*[q*1.5 for q in iris],1)),(.955,(.004,.004,.005,1))):q=c.elements.new(p);q.color=k
        L.new(d.outputs[0],r.inputs['Fac']);L.new(r.outputs['Color'],b.inputs['Base Color']);o.data.materials.append(m)
def skin(h,tone,flush=.35,old=0.):
    m=mat('skin',tone,rough=.52,sss=.22,bump=(9+old*4,.12+.3*old),var=.22,vscale=2.2,spec=.35);n=m.node_tree.nodes;L=m.node_tree.links;b=n['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket
    at=n.new('ShaderNodeAttribute');at.attribute_name='flush';mx=n.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[0].default_value=0;L.new(at.outputs['Fac'],mx.inputs[0]);L.new(src,mx.inputs[6]);t=np.array(tone);mx.inputs[7].default_value=(min(1,t[0]*.86),t[1]*.42,t[2]*.4,1);L.new(mx.outputs[2],b.inputs['Base Color'])
    ids=sorted({i for f in BODY for i in f});mp={i:j for j,i in enumerate(ids)};o=add('body',[h.P[i] for i in ids],[[mp[i] for i in f] for f in BODY],m,sub=2);a=o.data.attributes.new('flush','FLOAT','POINT');H=h.H;w=[]
    nose=min((h.P[i] for i in ids if abs(h.P[i].x)<.05*H and h.eye.z-.3*H<h.P[i].z<h.eye.z),key=lambda p:p.y);h.nose=nose
    for i in ids:
        p=h.P[i];d=lambda c,r:math.exp(-((p-c).length/(r*H))**2);ch=d(Vector((h.el.x*1.25,nose.y+.1*H,nose.z+.01*H)),.1)+d(Vector((h.er.x*1.25,nose.y+.1*H,nose.z+.01*H)),.1);w.append(min(.95,flush*(d(nose,.075)*1.1+ch*.8)+h.lipw(p)*.62+ (.3 if abs(p.x)>.27*H and p.z>nose.z-.1*H else 0)*flush))
    a.data.foreach_set('value',w);return o
def lipw(s,p):
    z=(p.z-s.eye.z)/s.H-s.mouth;return max(0,1-((p.x/s.H/.072)**2+(z/.021)**2)) if p.y<s.eye.y+.02*s.H else 0
Head.lipw=lipw
def cloth(h,m,off=.05,lo=-.62,hi=None,fold=.05,seed=0,neck=.0,sub=1,open_=0.):
    """a garment is the body itself, pushed outwards and creased"""
    H=h.H;zt=h.eye.z+H*lo;ids={};fs=[];vs=[];neckc=Vector((0,h.c.y+.02*H,0))
    nrm={}
    for f in BODY:
        n=(h.P[f[1]]-h.P[f[0]]).cross(h.P[f[2]]-h.P[f[0]])
        for i in f:nrm[i]=nrm.get(i,Vector())+n
    def lim(p):a=math.atan2(p.x,-(p.y-neckc.y));return zt-H*neck*max(0,math.cos(a))**3
    for f in BODY:
        if all(h.P[i].z<lim(h.P[i]) and h.P[i].z>h.eye.z-H*3 and abs(h.P[i].x)<H*1.7 for i in f):
            for i in f:
                if i not in ids:
                    p=h.P[i];n=nrm[i].normalized();c=MN.noise(Vector((p.x*2.2/H*2+seed,p.y*2/H,p.z*.7/H)))+.5*MN.noise(p*6/H);q=p+n*H*(off+fold*c)+Vector((0,0,-.0));ids[i]=len(vs);vs.append(q)
            fs.append([ids[i] for i in f])
    return add('cloth',vs,fs,m,sub=sub,thick=H*.03)
def collar(h,m,r0=.2,r1=.3,z0=-.42,z1=-.66,fold=.05,seed=0,tilt=.1,rolls=1,thick=.03):
    """wrapped cloth round the neck: rings between two heights"""
    H=h.H;vs=[];fs=[];A=72;K=14
    for k in range(K):
        u=k/(K-1);r=r0+(r1-r0)*u+.03*math.sin(u*math.pi*rolls*2);z=z0+(z1-z0)*u
        for i in range(A):
            a=i*2*math.pi/A;c=MN.noise(Vector((math.cos(a)*1.8+seed,math.sin(a)*1.8,u*2.2)))*fold+math.sin(a*9+seed+3*u+2*MN.noise(Vector((math.cos(a),math.sin(a),seed))))*fold*.28;R=r+c;vs.append(Vector((math.sin(a)*R*H*1.08,h.c.y+.05*H-math.cos(a)*R*H,h.eye.z+H*(z-tilt*math.cos(a)*(.4+.6*u)+c*.4))))
    for k in range(K-1):
        for i in range(A):j=(i+1)%A;fs.append([k*A+i,k*A+j,(k+1)*A+j,(k+1)*A+i])
    return add('collar',vs,fs,m,sub=1,thick=H*thick)
def hood(h,m,open_=62,off=.09,peak=.16,seed=0,fold=.035,drop=-.75,fwd=.1):
    """a deep hood: a shell round the head with a face-shaped opening"""
    H=h.H;vs=[];fs=[];A=56;K=30
    for k in range(K+1):
        el=88-k/K*150
        for i in range(A+1):
            t=i/A;w=np.interp(el,[-62,-30,0,30,55,88],[open_*.75,open_*.8,open_,open_*.92,open_*.55,0]);az=w+(360-2*w)*t;p,n,d=h.ray(az if az<180 else az-360,max(el,-28));fr=smoothstep(.12,0,min(t,1-t));base=(p-h.c).length if p else H*.5
            if el<-20:base=max(base,H*.40+(-20-el)*.0045*H)
            a=math.radians(az);e=math.radians(el);dd=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)));c=MN.noise(Vector((dd.x*2+seed,dd.y*2,dd.z*3)))+.6*MN.noise(dd*5+Vector((seed,0,0)));R=base+H*(off+fold*c+.03*fr);q=h.c+dd*R
            q.y-=H*fwd*fr*(.4+.6*max(0,math.sin(e)));q.z+=H*peak*max(0,math.cos(a/1))*max(0,math.sin(e))*.0;q.y+=H*peak*smoothstep(.2,.9,math.sin(e))*(.5-.5*math.cos(a))
            vs.append(q)
    for k in range(K):
        for i in range(A):a=k*(A+1)+i;fs.append([a,a+1,a+A+2,a+A+1])
    return add('hood',vs,fs,m,sub=2,thick=H*.035)
def furry(h,m,rnd,z0=-.42,z1=-.95,r0=.24,r1=.62,n=9000,ln=.16,w=.0046):
    """a pelt over the shoulders"""
    L=[];H=h.H
    for _ in range(n):
        u=rnd.random();a=rnd.uniform(0,2*math.pi);R=r0+(r1-r0)*u**.8;p=Vector((math.sin(a)*R*H*1.25,h.c.y+.08*H-math.cos(a)*R*H*.86,h.eye.z+H*(z0+(z1-z0)*u**1.4+.03*MN.noise(Vector((a*3,u*4,0)))-.07*math.cos(a))));nn=Vector((math.sin(a)*(.5+.5*u),-math.cos(a)*(.5+.5*u),.8-.5*u)).normalized();cl=MN.noise_vector(p*5/H)*.8;v=(nn*.8+Vector((math.sin(a),-math.cos(a),-.7))*.6+cl).normalized();q=p.copy();P=[q.copy()]
        for i in range(5):v=(v+Vector((0,0,-.28))+cl*.12);v.normalize();q=q+v*H*ln*rnd.uniform(.8,1.1)/5;P.append(q.copy())
        L.append((P,rnd.uniform(.6,1.2)))
    return strands('fur',L,m,H*w)
def lamp(loc,power,col,size):
    d=bpy.data.lights.new('l','AREA');d.energy=power;d.color=col;d.size=size;o=bpy.data.objects.new('l',d);bpy.context.collection.objects.link(o);o.location=loc;return o
def shoot(h,name,light,cam=(26,6),zoom=1.,dy=-.1,turn=0):
    H=h.H;t=h.eye+Vector((0,H*.25,H*dy));a,e=math.radians(cam[0]),math.radians(cam[1]);D=H*7;c=bpy.data.cameras.new('c');c.lens=85;c.sensor_width=36;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=t+Vector((math.sin(a)*math.cos(e)*D,-math.cos(a)*math.cos(e)*D,math.sin(e)*D));o.rotation_euler=(t-o.location).to_track_quat('-Z','Y').to_euler();c.lens=36*7/(1.75/zoom);s=bpy.context.scene;s.camera=o
    for loc,pw,col,sz in light:
        l=lamp(h.c+Vector(loc)*H,pw*H*H,col,sz*H);l.rotation_euler=(h.eye+Vector((0,.1*H,-.1*H))-l.location).to_track_quat('-Z','Y').to_euler()
    w=bpy.data.worlds.new('w') if not s.world else s.world;s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.012,.014,.022,1);w.node_tree.nodes['Background'].inputs[1].default_value=1
    s.render.engine='CYCLES';s.cycles.samples=SPP;s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.render.threads_mode='FIXED';s.render.threads=2;s.render.film_transparent=True;s.render.resolution_x=s.render.resolution_y=HI;s.view_settings.view_transform='Standard';s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';s.render.filepath=f'{OUT}/raw_{name}.png';bpy.ops.render.render(write_still=True)
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)
WARM=[((1.9,-1.35,.75),58,(1,.60,.30),.55),((-1.8,1.0,1.1),70,(.42,.55,1),.9),((-1.2,-2.2,.1),2.6,(.6,.65,1),1.5)]
COLD=[((1.8,-1.4,.8),46,(1,.66,.38),.55),((-1.8,1.0,1.1),110,(.45,.68,1),.9),((-1.2,-2.2,.1),4,(.55,.72,1),1.5)]
def finish(name,bg,px=112):
    # brought down to coarse pixels: few colours, hard light, a dark line round the figure, and stone in the dark behind
    import cv2
    from PIL import Image
    a=np.array(Image.open(f'{OUT}/raw_{name}.png').convert('RGBA')).astype(np.float32)/255;al=a[...,3:];g=cv2.resize(a[...,:3]*al,(px,px),interpolation=cv2.INTER_AREA);q=cv2.resize(al,(px,px),interpolation=cv2.INTER_AREA);c=g/np.maximum(q,1e-3)[...,None]
    c=np.clip(c,0,1);lum=c@np.array([.3,.59,.11],np.float32);t=np.clip((lum-.03)/.78,0,1);t=(t*t*(3-2*t)*.6+t*.4)*.97;c=c*(t/np.maximum(lum,1e-3))[...,None];c=np.clip(c,0,1);bl=cv2.GaussianBlur(c*(q>.5)[...,None],(0,0),1.1)/np.maximum(cv2.GaussianBlur((q>.5).astype(np.float32),(0,0),1.1),1e-3)[...,None];c=np.clip(c+(c-bl)*.9,0,1)
    r=np.random.default_rng(sum(map(ord,name)));y,x=np.mgrid[0:px,0:px].astype(np.float32);B=np.zeros((px,px,3),np.float32);b=np.array(bg,np.float32)/255
    for j in range(0,px,9):
        o=int(r.integers(0,8));i=-o
        while i<px:
            w=int(r.integers(10,18));k=r.uniform(.55,1.05);B[j:j+8,max(0,i):max(0,i+w-1)]=b*k;B[j:j+1,max(0,i):max(0,i+w-1)]*=1.35;i+=w
    B*=(np.clip(1.25-np.hypot((x-px*.72)/px,(y-px*.36)/px)*1.5,.1,1)+r.normal(0,.05,(px,px)))[...,None]
    m=q>.5;o=np.where(m[...,None],c,B);d=cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool)&~m;o[d]*=.12;e=m&~cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8),borderValue=1).astype(bool);o[e]*=.55
    by=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]],np.float32)/16-.5;o=o*255+np.tile(by,(px//4+1,px//4+1))[:px,:px,None]*5;im=Image.fromarray(o.clip(0,255).astype(np.uint8)).quantize(56,dither=0).convert('RGB').resize((px*2,px*2),Image.NEAREST);im.save(f'{OUT}/face_{name}.png');im.save(f'{DEST}/face_{name}.webp',lossless=True)
DEST=os.environ.get('DEST',OUT)
exec(open(os.path.dirname(os.path.abspath(__file__))+'/people.py').read())
if __name__=='__main__':
    for n in sys.argv[1:] or PEOPLE:
        clear();
        if 'POST' not in os.environ:PEOPLE[n](random.Random(sum(map(ord,n))))
        finish(n,BG.get(n,(74,52,36)));print('shot',n,flush=True)
