# monsters that belong to one land each, modelled and lit in Blender the way the hydras are.
#   OUT=<folder> [PART=i/n] python beasts.py golem|imp|scorp|yeti|watcher|hulk|ram [test]
# frames: 4 idle, 6 walk, 3 attack, 2 fallen; 8 sides.   then pack.py lays them on sheets
import bpy,os,sys,math,random
import numpy as np
here=os.path.dirname(os.path.abspath(__file__));_h=open(here+'/../skillfx/hydra.py').read()
from mathutils import Vector
from mathutils import noise as MN
OUT=os.environ['OUT']+'/';WHO=sys.argv[1];TEST=len(sys.argv)>2;SPP=int(os.environ.get('SPP','14'));pi=math.pi
bpy.ops.wm.read_factory_settings(use_empty=True)
exec(_h[_h.index('def mat('):_h.index("if EL=='f':")]);exec(_h[_h.index('BAG={}'):_h.index('def cone(')])
def molten(n,k=1.,scale=6,cols=((.02,.004,.002),(.55,.05,.004),(1,.24,.02),(1,.62,.16))):
    """what is still hot: a dull crust, breaking open to orange and, in places, to yellow"""
    m=mat(n,((.05,.02,.015),(.14,.06,.04)),rough=.7,scale=scale,bump=1.);N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];a=next(x for x in N if x.type=='ATTRIBUTE');z=N.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=scale;z.inputs['Detail'].default_value=6;z.inputs['Distortion'].default_value=.8;L.new(a.outputs['Vector'],z.inputs['Vector']);r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.33;e[0].color=(*cols[0],1);e[1].position=.74;e[1].color=(*cols[3],1)
    for p,c in((.44,cols[1]),(.57,cols[2])):q=r.color_ramp.elements.new(p);q.color=(*c,1)
    L.new(z.outputs['Fac'],r.inputs[0]);L.new(r.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=k;return m
def T(x=0,y=0,z=0):m=np.eye(4);m[:3,3]=(x,y,z);return m
def RX(a):a=math.radians(a);c,s=math.cos(a),math.sin(a);return np.array([[1,0,0,0],[0,c,-s,0],[0,s,c,0],[0,0,0,1.]])
def RY(a):a=math.radians(a);c,s=math.cos(a),math.sin(a);return np.array([[c,0,s,0],[0,1,0,0],[-s,0,c,0],[0,0,0,1.]])
def RZ(a):a=math.radians(a);c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0,0],[s,c,0,0],[0,0,1,0],[0,0,0,1.]])
def add(M,m,V,F,i):V=np.array(V,float);put(m,list(V@M[:3,:3].T+M[:3,3]),F,list(V+np.array([i*3.7,i*1.3,i*.7])))
def caps(n,s):return grid(n,s)+[tuple(range(s))[::-1],tuple(range((n-1)*s,n*s))]
def blob(M,m,c,r,i=0,rot=None,lump=.0,n=11,s=18):
    V=[]
    for a in range(n):
        th=pi*a/(n-1)
        for k in range(s):
            b=k*2*pi/s;v=np.array([math.sin(th)*math.cos(b),math.sin(th)*math.sin(b),math.cos(th)])
            if lump:v=v*(1+lump*MN.noise(Vector(v*2.3)+Vector((i*3.1,i,2))))
            v=v*np.array(r)
            if rot is not None:v=rot[:3,:3]@v
            V.append(v+np.array(c))
    add(M,m,V,grid(n,s),i)
def limb(M,m,P,R,i=0,s=14,flat=1.,n=5):
    """through these points, this thick; rounded over between them"""
    P=[np.array(p,float) for p in P];X=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]];Y=[R[0]]+list(R)+[R[-1]];Q=[];W=[]
    for a in range(1,len(X)-2):
        last=a==len(X)-3
        for t in np.linspace(0,1,n+1)[:(n+1 if last else n)]:
            f=lambda e,b,c,d:.5*((2*b)+(c-e)*t+(2*e-5*b+4*c-d)*t*t+(-e+3*b-3*c+d)*t**3);Q.append(f(*X[a-1:a+3]));W.append(max(.004,f(*Y[a-1:a+3])))
    V=[];up=np.array([.05,1,.02])
    for a in range(len(Q)):
        t=nrm(Q[min(len(Q)-1,a+1)]-Q[max(0,a-1)]);r=nrm(np.cross(t,up));u=np.cross(r,t)
        for k in range(s):b=k*2*pi/s;V.append(Q[a]+(r*math.cos(b)+u*math.sin(b)*flat)*W[a])
    add(M,m,V,caps(len(Q),s),i)
def horn(M,m,b,t,r,i=0,bend=0,side=(0,1,.2),s=7,n=7,rings=0):
    b,t=np.array(b,float),np.array(t,float);d=t-b;L=np.linalg.norm(d);d=d/L;e=nrm(np.cross(d,np.array(side)+1e-4));u=np.cross(d,e);V=[]
    for a in range(n):
        q=a/(n-1);c=b+d*L*q+u*bend*L*math.sin(q*pi*.5)**2;w=r*(1-q)**.75*(1+rings*(a%2))+.003
        for k in range(s):f=k*2*pi/s;V.append(c+(e*math.cos(f)+u*math.sin(f))*w)
    add(M,m,V,grid(n,s)+[tuple(range(s))[::-1]],i)
_R={}
def rock(M,m,c,size,sd=0,rot=None,cut=.66):
    if sd not in _R:
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1);o=bpy.context.object;V=np.array([v.co[:] for v in o.data.vertices]);F=[tuple(p.vertices) for p in o.data.polygons];bpy.data.objects.remove(o);g=random.Random(sd*7+3)
        for _ in range(16):
            n=nrm(np.array([g.gauss(0,1) for _ in range(3)]));q=V@n;V=V-np.outer(np.maximum(0,q-cut*g.uniform(.86,1.1)),n)
        V=np.array([v*(1+.10*MN.noise(Vector(v*2.6)+Vector((sd,0,0)))+.05*MN.noise(Vector(v*7)+Vector((sd,3,0)))) for v in V]);_R[sd]=(V/.80,F)
    V,F=_R[sd];V=V*np.array(size)/2
    if rot is not None:V=V@rot[:3,:3].T
    add(M,m,V+np.array(c),F,sd)
def rig(q,D):
    """hip, torso, head, then left and right arm, forearm, hand, thigh, shin, foot. D: the lengths of this body"""
    g=lambda k:q.get(k,0);B={}
    def make(z):
        H=T(0,g('fwd'),z)@RZ(g('yaw'))@RX(-g('root'))@RY(g('roll'));B['hip']=H;S=H@RZ(g('twist'))@RX(-D.get('lean',0)-g('lean'))@RY(g('sway'));B['tor']=S;B['head']=S@T(0,D.get('ny',.1),D['neck'])@RZ(-g('twist')*.6+g('look'))@RX(D.get('lean',0)*.8+g('lean')*.6-g('nod'))
        for s,k in((1,'r'),(-1,'l')):
            a=S@T(s*D['shw'],D.get('shy',0),D['shz'])@RY(-s*(D.get('abd',14)+g('ab'+k)))@RX(g('ar'+k)+D.get('lean',0)*.7);B['ua'+k]=a;f=a@T(0,0,-D['ua'])@RX(D.get('elb',22)+g('el'+k));B['fa'+k]=f;B['ha'+k]=f@T(0,0,-D['fa'])
            l=H@T(s*D['hw'],0,0)@RY(-s*D.get('spr',6))@RX(D.get('hf',8)+g('hl'+k));B['th'+k]=l;n=l@T(0,0,-D['th'])@RX(-(D.get('kn',16)+g('kn'+k)));B['sh'+k]=n;B['ft'+k]=n@T(0,0,-D['sh'])@RX((D.get('kn',16)+g('kn'+k))-(D.get('hf',8)+g('hl'+k))+g('root')+g('fp'+k))
    make(0);z=-min(B['ftr'][2,3],B['ftl'][2,3])+D.get('ank',.05);make(z+g('bob') if 'hipz' not in q else q['hipz']);return B
def gait(i,n=6,st=26,arm=20,kn=34,bob=.03,tw=8,sway=4):
    a=2*pi*i/n;s,c=math.sin(a),math.cos(a);return dict(hlr=st*s,hll=-st*s,knr=kn*max(0,c),knl=kn*max(0,-c),arr=-arm*s,arl=arm*s,twist=tw*s,sway=sway*c,bob=bob*abs(c)*.6,lean=4)
IDLE=lambda i,k=1.:dict(bob=-.012*k*math.sin(i*pi/2),lean=2*k*math.sin(i*pi/2),arr=3*k*math.sin(i*pi/2+.6),arl=3*k*math.sin(i*pi/2),nod=3*k*math.sin(i*pi/2+1))
def claws(M,m,mc,s,n=4,L=.13,r=.026,w=.07,i=0,cur=30):
    for k in range(n):x=(k-(n-1)/2)*w*2/(n-1) if n>1 else 0;limb(M,m,[(x*.6,0,0),(x*1.2,.03,-L*.55),(x*1.35,.045,-L)],[r*1.15,r*1.05,r*.8],i+k,s=8);horn(M,mc,(x*1.35,.045,-L*.95),(x*1.3,.10,-L*1.85),r*.85,i+k,bend=.2,s=5,n=5)
def keys(t,K_):
    """poses at times 0..1, eased from one to the next, so a blow has a slow draw, a fast fall and a heavy end"""
    for(a,A),(b,B) in zip(K_,K_[1:]):
        if t<=b:u=(t-a)/(b-a);u=u*u*(3-2*u);return {k:A.get(k,0)*(1-u)+B.get(k,0)*u for k in set(A)|set(B)}
    return dict(K_[-1][1])
ANIM={}
exec(open(here+'/bodies.py').read());exec(open(here+'/bosses.py').read());exec(open(here+'/folk.py').read());exec(open(here+'/allies.py').read())
KEY,FILL,PT,PX,W,H,foot=LIGHT[WHO];HANG=None
FACE=os.environ.get('FACE')# only the head, large, for the picture beside what he says
if FACE:PX,W,H,foot=float(FACE.split(',')[0]),426,426,-float(FACE.split(',')[1]);KEY,FILL=((1,.72,.45),4.6),((.52,.40,1),4.2)
def scene():
    s=bpy.context.scene
    def sun(rot,e,c,a):l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=c;l.angle=a;o=bpy.data.objects.new('s',l);o.rotation_euler=rot;bpy.context.collection.objects.link(o)
    sun((math.radians(46),0,math.radians(-40)),KEY[1],KEY[0],.12);sun((math.radians(62),0,math.radians(125)),FILL[1],FILL[0],.5)
    if PT:l=bpy.data.lights.new('p','POINT');l.energy=PT[1];l.color=PT[0];l.shadow_soft_size=.3;o=bpy.data.objects.new('p',l);o.location=PT[2];bpy.context.collection.objects.link(o)
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.09,.10,.14,1)
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(W,H)/PX;co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);A=math.radians(24);mid=(.5-foot)*H/PX;d=Vector((0,-math.cos(A),math.sin(A)));u=Vector((0,math.sin(A),math.cos(A)));co.location=u*mid+d*20;co.rotation_euler=(pi/2-A,0,0);s.camera=co
    s.render.engine='CYCLES';s.cycles.samples=SPP;s.cycles.use_denoising=True;s.cycles.max_bounces=3;s.render.film_transparent=True;s.render.resolution_x=W*3//2;s.render.resolution_y=H*3//2;s.view_settings.view_transform='Standard';s.render.image_settings.color_mode='RGBA';s.render.use_persistent_data=True;s.render.threads_mode='FIXED';s.render.threads=int(os.environ.get('THR','2'));return s
def build(f,yaw):
    BAG.clear();MAKE[WHO](f);RZ_=RZ(math.degrees(yaw))[:3,:3]
    for o in list(bpy.data.objects):
        if o.type=='MESH':me=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(me)
    for m,V,F,Q in BAG.values():
        me=bpy.data.meshes.new('m');me.from_pydata([tuple(RZ_@np.array(v,float)) for v in V],[],F);a=me.attributes.new('rest','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.array(Q,np.float32).ravel());me.materials.append(m);me.polygons.foreach_set('use_smooth',[m.name[0]!='_']*len(me.polygons));me.update();o=bpy.data.objects.new('o',me);bpy.context.collection.objects.link(o)
import cv2
def TESTJ():
    """twelve looks at a boss: four sides standing, then the middle of each thing it does"""
    if len(sys.argv)>3:return [tuple(map(int,q.split(':'))) for q in sys.argv[3].split(',')]
    J=[(0,0),(0,1),(0,2),(0,4)];f=0
    for a,n in ANIM[WHO]:
        if a!='idle':J+=[(f+int(n*u),1) for u in((.3,.6) if a not in('walk','die') else (.2,) if a=='walk' else (.9,))]
        f+=n
    return J[:12]
from PIL import Image
exec(_h[_h.index('def finish('):_h.index("J=[(0,0)")])
s=scene();N=sum(n for _,n in ANIM[WHO]) if WHO in ANIM else 15
if FACE:build(0,pi+.32);s.render.filepath=OUT+'raw_'+WHO[2:]+'.png';bpy.ops.render.render(write_still=True);sys.exit()
J=[(0,0),(0,1),(0,2),(0,4),(4,1),(6,2),(7,7),(10,1),(11,0),(11,1),(13,1),(14,1)] if TEST and WHO not in ANIM else TESTJ() if TEST else [(f,d) for f in range(N) for d in range(1 if WHO in('x_bits','x_ice','x_iron','x_wall','x_gib','x_frost','x_tent') else 5 if WHO in('waker2','waker3') else 8)]# the last two are the same on both sides: the other three are these, turned over
MORE=[0,1,2,3]+[4+.5*j for j in range(12)]+[10,10.5,11,11.5,12]+[13,13.35,13.7,14] if WHO in('golem','imp','scorp','yeti','watcher','hulk','ram','ash','hound') else None# twice the steps, and what lies between the poses
if MORE:J=[(4,1),(5,1),(6,2),(9,1),(17,1),(18,1),(19,2),(21,1),(22,1),(24,1),(0,0),(0,2)] if TEST else [(f,d) for f in range(len(MORE)) for d in range(8)]
P=os.environ.get('PART')
if P:a,b=map(int,P.split('/'));J=J[a::b]
for f,k in J:
    n=f'{OUT}{WHO}_{f:02d}_{k}.png'
    if os.path.exists(n) and not TEST:continue
    build(MORE[f] if MORE else f,pi+k*pi/4);s.render.filepath=n[:-4]+'_r.png';bpy.ops.render.render(write_still=True);finish(n[:-4]+'_r.png',n);os.remove(n[:-4]+'_r.png')
if TEST:
    o=Image.new('RGB',(W*6,H*2),(62,58,56))
    for j,(f,k) in enumerate(J):im=Image.open(f'{OUT}{WHO}_{f:02d}_{k}.png');o.paste(im,(j%6*W,j//6*H),im)
    o.save(f'{OUT}look_{WHO}.png')
    for f,k in J:os.remove(f'{OUT}{WHO}_{f:02d}_{k}.png')
