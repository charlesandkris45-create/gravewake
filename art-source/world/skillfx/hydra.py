# the three hydras, modelled and lit in Blender: three long necks out of one hole in the ground. No body, no belly.
#   OUT=<folder> python hydra.py f|i|l [test]        frames: 6 idle, 1 drawing back, 1 striking; 8 sides
import bpy,os,sys,math,random
import numpy as np
from mathutils import Vector
OUT=os.environ['OUT']+'/';EL=sys.argv[1];TEST=len(sys.argv)>2;PX=62;W,H=256,216;SPP=int(os.environ.get('SPP','14'));pi=math.pi
bpy.ops.wm.read_factory_settings(use_empty=True)
# ---- skin: worked out from where a point sits on the resting beast, so nothing swims when it moves
def mat(n,cols,rough=.6,coat=0,metal=0,crack=None,scale=9,bump=.8,emit=None,cell=0,sss=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Coat Weight'].default_value=coat;b.inputs['Metallic'].default_value=metal;b.inputs['Subsurface Weight'].default_value=sss
    a=N.new('ShaderNodeAttribute');a.attribute_name='rest';z=N.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=scale;z.inputs['Detail'].default_value=8;L.new(a.outputs['Vector'],z.inputs['Vector']);r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.30;e[0].color=(*cols[0],1);e[1].position=.72;e[1].color=(*cols[1],1);L.new(z.outputs['Fac'],r.inputs[0]);src=r.outputs[0];h=z.outputs['Fac']
    if cell:
        v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=cell;L.new(a.outputs['Vector'],v.inputs['Vector']);q=N.new('ShaderNodeMapRange');q.inputs[2].default_value=.10;L.new(v.outputs[0],q.inputs[0]);k=N.new('ShaderNodeMix');k.data_type='RGBA';k.blend_type='MULTIPLY';k.inputs[0].default_value=.8;L.new(src,k.inputs[6]);L.new(q.outputs[0],k.inputs[7]);src=k.outputs[2];h=q.outputs[0]
    ao=N.new('ShaderNodeAmbientOcclusion');ao.samples=4;ao.inputs['Distance'].default_value=.22;k=N.new('ShaderNodeMix');k.data_type='RGBA';k.blend_type='MULTIPLY';k.inputs[0].default_value=.8;L.new(src,k.inputs[6]);L.new(ao.outputs['Color'],k.inputs[7]);L.new(k.outputs[2],b.inputs['Base Color'])
    p=N.new('ShaderNodeBump');p.inputs['Strength'].default_value=bump;p.inputs['Distance'].default_value=.03;L.new(h,p.inputs['Height']);L.new(p.outputs['Normal'],b.inputs['Normal'])
    if emit:b.inputs['Emission Color'].default_value=(*emit[:3],1);b.inputs['Emission Strength'].default_value=emit[3]
    if crack:
        v=N.new('ShaderNodeTexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=crack[4];wn=N.new('ShaderNodeVectorMath');wn.operation='ADD';sc=N.new('ShaderNodeVectorMath');sc.operation='SCALE';sc.inputs[3].default_value=.12;L.new(z.outputs['Color'],sc.inputs[0]);L.new(a.outputs['Vector'],wn.inputs[0]);L.new(sc.outputs[0],wn.inputs[1]);L.new(wn.outputs[0],v.inputs['Vector']);rr=N.new('ShaderNodeValToRGB');k=rr.color_ramp.elements;k[0].color=(1,1,1,1);k[1].position=crack[5];k[1].color=(0,0,0,1);L.new(v.outputs[0],rr.inputs[0])
        n2=N.new('ShaderNodeTexNoise');n2.inputs['Scale'].default_value=2.2;L.new(a.outputs['Vector'],n2.inputs['Vector']);mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=.50;mr.inputs[2].default_value=.62;L.new(n2.outputs['Fac'],mr.inputs[0]);mm=N.new('ShaderNodeMath');mm.operation='MULTIPLY';L.new(rr.outputs[0],mm.inputs[0]);L.new(mr.outputs[0],mm.inputs[1]);m2=N.new('ShaderNodeMath');m2.operation='MULTIPLY';m2.inputs[1].default_value=crack[3];L.new(mm.outputs[0],m2.inputs[0]);b.inputs['Emission Color'].default_value=(*crack[:3],1);L.new(m2.outputs[0],b.inputs['Emission Strength'])
    return m
if EL=='f':
    SK=mat('sk',((.030,.020,.018),(.125,.070,.052)),rough=.62,crack=(1,.17,.015,5.5,3.3,.050),cell=9,bump=1.);BL=mat('bl',((.10,.030,.016),(.25,.085,.035)),rough=.55,emit=(1,.14,.01,.05),scale=6);HN=mat('hn',((.020,.016,.015),(.085,.065,.055)),rough=.35,coat=.4);SP=mat('sp',((.05,.02,.015),(.17,.05,.03)),rough=.5,emit=(1,.14,.01,.12));EY=mat('ey',((1,.6,.1),(1,.7,.2)),emit=(1,.62,.10,7),bump=0);TH=mat('th',((1,.3,.05),(1,.4,.1)),emit=(1,.30,.03,7),bump=0);GR=mat('gr',((.035,.028,.026),(.13,.10,.09)),rough=.9,crack=(1,.20,.02,5,1.7,.05));PO=mat('po',((1,.3,.03),(1,.5,.1)),emit=(1,.20,.015,2.2));TT=mat('tt',((.42,.34,.24),(.72,.62,.46)),rough=.35,bump=.2)
if EL=='i':
    SK=mat('sk',((.055,.13,.24),(.24,.44,.62)),rough=.22,coat=.9,cell=8,bump=.9,emit=(.10,.35,.7,.05),scale=5);BL=mat('bl',((.30,.46,.60),(.58,.74,.85)),rough=.35,coat=.5);HN=mat('hn',((.45,.70,.88),(.88,.96,1.)),rough=.06,coat=1,bump=.3,emit=(.25,.6,1,.12));SP=mat('sp',((.35,.62,.85),(.82,.95,1.)),rough=.06,coat=1,bump=.3,emit=(.25,.6,1,.16));EY=mat('ey',((.7,.95,1),(.9,1,1)),emit=(.45,.90,1,7),bump=0);TH=mat('th',((.3,.7,1),(.5,.8,1)),emit=(.15,.55,1,4),bump=0);GR=mat('gr',((.30,.44,.56),(.74,.86,.94)),rough=.25,coat=.7,cell=3);PO=mat('po',((.2,.5,.8),(.6,.85,1)),emit=(.12,.45,.9,.9));TT=mat('tt',((.7,.85,.95),(.95,1,1)),rough=.1,coat=1,bump=.1)
if EL=='l':
    SK=mat('sk',((.012,.014,.045),(.060,.060,.175)),rough=.30,coat=.6,crack=(.42,.40,1,4.5,2.6,.030),cell=9,bump=1.);BL=mat('bl',((.075,.075,.18),(.19,.19,.36)),rough=.4,coat=.3);HN=mat('hn',((.11,.10,.36),(.36,.34,.78)),rough=.08,coat=1,bump=.3,emit=(.40,.32,1,.16));SP=mat('sp',((.12,.10,.42),(.36,.32,.82)),rough=.1,coat=1,bump=.3,emit=(.40,.32,1,.32));EY=mat('ey',((1,1,1),(1,1,1)),emit=(.80,.85,1,8),bump=0);TH=mat('th',((.5,.4,1),(.7,.7,1)),emit=(.45,.40,1,7),bump=0);GR=mat('gr',((.045,.042,.07),(.17,.16,.24)),rough=.8,crack=(.42,.38,1,4,1.7,.04));PO=mat('po',((.4,.35,1),(.7,.7,1)),emit=(.30,.24,1,.9));TT=mat('tt',((.55,.55,.65),(.85,.85,.95)),rough=.3,bump=.2)
BAG={}
def put(m,V,F,Rst):
    o=BAG.setdefault(m.name,(m,[],[],[]));k=len(o[1]);o[1].extend(V);o[2].extend([tuple(i+k for i in f) for f in F]);o[3].extend(Rst)
nrm=lambda v:v/(np.linalg.norm(v)+1e-9)
def grid(n,s):return [(i*s+k,i*s+(k+1)%s,(i+1)*s+(k+1)%s,(i+1)*s+k) for i in range(n-1) for k in range(s)]
def cone(m,b,t,r,rst,side=None,seg=6,bend=0,n=6):
    b,t=np.array(b,float),np.array(t,float);d=t-b;L=np.linalg.norm(d);d=d/L;s=nrm(np.cross(d,side if side is not None else (0.13,.95,.21)));u=np.cross(d,s);V=[];Q=[]
    for i in range(n):
        q=i/(n-1);c=b+d*L*q+u*bend*L*math.sin(q*pi*.5)**2;rr=r*(1-q)**.75+.003
        for k in range(seg):a=k*2*pi/seg;V.append(c+(s*math.cos(a)+u*math.sin(a))*rr);Q.append(np.array(rst)+np.array([a*.08,q*L,0]))
    put(m,V,grid(n,seg)+[tuple(range(seg))[::-1]],Q)
def ball(m,c,r,rst=(0,0,0),sc=(1,1,1),ax=None):
    V=[];Q=[];n,s=9,14
    for i in range(n):
        th=pi*i/(n-1)
        for k in range(s):
            a=k*2*pi/s;v=np.array([math.sin(th)*math.cos(a)*sc[0],math.sin(th)*math.sin(a)*sc[1],math.cos(th)*sc[2]])*r
            if ax is not None:v=ax@v
            V.append(np.array(c)+v);Q.append(np.array(rst)+v)
    put(m,V,grid(n,s),Q)
def head(pos,fw,up,op,z,sd):
    """a long wedge of a skull. fw: where the snout points; op: how far the jaw hangs"""
    fw=nrm(fw);rt=nrm(np.cross(fw,up));up=np.cross(rt,fw);M=np.stack([rt,fw,up],1);T=lambda v:pos+M@(np.array(v,float)*z)
    # along the head: where, half width, top, bottom
    U=[(-.20,.115,.10,-.13),(-.08,.165,.155,-.13),(.05,.190,.185,-.10),(.16,.180,.175,-.055),(.27,.135,.125,-.035),(.40,.110,.098,-.030),(.52,.100,.092,-.030),(.62,.082,.085,-.032),(.675,.040,.045,-.028)]
    V=[];Q=[];s=22
    for y,w,t,b in U:
        for k in range(s):
            a=k*2*pi/s;c,q=math.cos(a),math.sin(a);X=w*np.sign(c)*abs(c)**.72;Z=(t if q>0 else -b)*np.sign(q)*abs(q)**.80
            if q>.3 and .0<y<.3:Z+=.030*max(0,1-abs(abs(c)-.62)*3)                    # brow
            if q>0 and y>.3:Z+=-.022*(1-abs(c))*(y<.6)+.018*math.exp(-((abs(c)-.5)/.25)**2)*(y>.5)   # bridge and nostrils
            V.append(T((X,y,Z)));Q.append((X+sd*3,y,Z+5))
    put(SK,V,grid(len(U),s)+[tuple(range(s))[::-1],tuple(range((len(U)-1)*s,len(U)*s))],Q)
    # jaw
    ca,sa=math.cos(-op),math.sin(-op);J=lambda v:T((v[0],-.02+(v[1]+.02)*ca-(v[2]+.06)*sa,-.06+(v[1]+.02)*sa+(v[2]+.06)*ca));V=[];Q=[];s=16;D=[(-.06,.130,-.04,-.14),(.06,.140,-.055,-.155),(.20,.115,-.060,-.140),(.34,.090,-.060,-.118),(.48,.074,-.056,-.104),(.575,.040,-.054,-.088)]
    for y,w,t,b in D:
        for k in range(s):a=k*2*pi/s;c,q=math.cos(a),math.sin(a);v=(w*np.sign(c)*abs(c)**.7,y,(t+b)/2+(t-b)/2*np.sign(q)*abs(q)**.7);V.append(J(v));Q.append((v[0]+sd*3,y,v[2]+8))
    put(SK,V,grid(len(D),s)+[tuple(range(s))[::-1],tuple(range((len(D)-1)*s,len(D)*s))],Q)
    ball(TH,T((0,.10,-.075-.05*op)),.082*z,(sd,0,9),(1.0,1.9,.5+op*.7),M)
    # teeth
    for k in(-1,1):
        for i in range(6):y=.20+i*.078;w=.118-.010*i;L=.085 if i in(1,4) else .052;cone(TT,T((k*w,y,-.030)),T((k*(w-.012),y+.012,-.030-L)),.017*z,(sd,i,1),seg=5,n=4)
        for i in range(5):y=.22+i*.075;w=.092-.010*i;L=.075 if i==4 else .046;cone(TT,J((k*w,y,-.062)),J((k*(w+.004),y,-.062+L)),.015*z,(sd,i,2),seg=5,n=4)
        # eye, deep under the brow
        ball(EY,T((k*.150,.165,.080)),.040*z,(sd,1,1),(.8,1.3,.8),M)
        # horns: one great pair swept back, small ones down the cheek
        cone(HN,T((k*.095,-.02,.135)),T((k*(.235 if EL!='l' else .20),-.50,.40 if EL!='l' else .30)),.056*z,(sd,2,k),side=M@np.array([k*.2,0,1.]),seg=8,bend=-.22 if EL!='i' else -.10,n=9)
        cone(HN,T((k*.150,-.05,.04)),T((k*.300,-.34,.10)),.036*z,(sd,3,k),seg=6,bend=-.12)
        cone(HN,T((k*.140,-.04,-.07)),T((k*.250,-.25,-.09)),.028*z,(sd,4,k),seg=6)
        cone(HN,T((k*.085,.20,.165)),T((k*.115,.10,.275)),.020*z,(sd,5,k),seg=5)
    cone(HN,T((0,.50,.085)),T((0,.47,.19)),.026*z,(sd,6,0),seg=6)
    if EL=='i':
        for i in range(5):a=-.9+i*.45;cone(SP,T((.12*math.sin(a),-.10,.10*math.cos(a)+.03)),T((.40*math.sin(a),-.30,.36*math.cos(a)+.06)),.034*z,(sd,7,i),seg=5)
    else:
        for i in range(4):cone(SP,T((0,.12-i*.09,.175-.02*i)),T((0,.0-i*.12,.30-.01*i)),.026*z,(sd,7,i),seg=5)
def neck(bx,by,az,reach,top,sway,ph,z,sd,op,strike):
    # a heavy S: out of the hole, back, up, and the head comes over
    d=np.array([math.sin(az),math.cos(az),0.]);sdv=np.array([math.cos(az),-math.sin(az),0.]);b=np.array([bx,by,-.10]);s1,s2=math.sin(ph)*sway,math.sin(ph+1.3)*sway;st=strike
    C=[b,b+d*(.10-.10*max(0,-st))+np.array([0,0,.42*top])+sdv*s1*.3,b-d*(.14+.16*max(0,-st))+np.array([0,0,.95*top])+sdv*s1*.7,b-d*(.02+.20*max(0,-st)-.34*max(0,st))+np.array([0,0,(1.42-.20*max(0,st))*top])+sdv*(s1*.4+s2*.7),b+d*(reach*.62-.22*max(0,-st)+.55*max(0,st))+np.array([0,0,(1.60+.06*math.sin(ph*1+.6)-.26*max(0,st)+.10*max(0,-st))*top])+sdv*s2,b+d*(reach-.24*max(0,-st)+.95*max(0,st))+np.array([0,0,(1.50+.07*math.sin(ph+.2)-.40*max(0,st)+.12*max(0,-st))*top])+sdv*s2*1.1]
    # smooth curve through them
    P=[];X=[2*C[0]-C[1]]+C+[2*C[-1]-C[-2]]
    for i in range(1,len(X)-2):
        for t in np.linspace(0,1,11)[: (11 if i==len(X)-3 else 10)]:a,b_,c,e=X[i-1:i+3];P.append(.5*((2*b_)+(c-a)*t+(2*a-5*b_+4*c-e)*t*t+(-a+3*b_-3*c+e)*t**3))
    P=np.array(P);n=len(P);s=24;V=[];Q=[];VB=[];up0=-d;ln=0;fr=[]
    for i in range(n):
        t=nrm(P[min(n-1,i+1)]-P[max(0,i-1)]);r_=nrm(np.cross(t,up0));up0=np.cross(r_,t);u=i/(n-1);ln+=np.linalg.norm(P[i]-P[i-1]) if i else 0;R0=z*(.125*(1-u)**1.1+.118+.020*math.sin(u*9+sd));fr.append((P[i],t,r_,up0,R0,ln))
        for k in range(s):
            a=k*2*pi/s;c,q=math.cos(a),math.sin(a);R1=R0*(1+(.20*abs(math.sin(ln*24))**.6-.12 if q<-.45 else .035*math.sin(ln*46+k*pi)))   # belly plates, rough back
            V.append(P[i]+(r_*c+up0*q)*R1);Q.append((c*.2+sd*3,ln,q*.2))
    F=grid(n,s);put(SK,V,[f for f in F if not s*.60<=f[0]%s<s*.90-1],Q);put(BL,V,[f for f in F if s*.60<=f[0]%s<s*.90-1],Q)
    for i in range(3,n-3,3):
        p_,t,r_,u_,R0,l_=fr[i];q=math.sin(i/(n-1)*pi)**.5;L=(.24 if EL!='l' else .20)*z*q*(1.15 if (i//3)%2 else .8);cone(SP,p_+u_*R0*.86,p_+u_*(R0+L)-t*L*.75,.050*z,(sd,l_,3),seg=6,n=5)
        for k in(-1,1):v=nrm(u_*.62+r_*k*.78);cone(SP if EL!='f' else HN,p_+v*R0*.88,p_+v*(R0+L*.52)-t*L*.4,.034*z,(sd+k,l_,4),seg=5,n=4)
    p_,t,r_,u_,R0,_=fr[-1];pi_=.10+.10*max(0,st)-.35*max(0,-st);fw=nrm(d*math.cos(pi_)+np.array([0,0,-math.sin(pi_)])+sdv*s2*.35);head(p_+fw*.10*z,fw,np.array([0,0,1.]),op,z*1.32,sd)
def build(f,yaw):
    BAG.clear();rg=random.Random(4)
    ph=2*pi*f/6 if f<6 else .4;st=0 if f<6 else(-1 if f==6 else 1)
    op=[.24+.10*math.sin(ph+k*2.1) for k in range(3)] if f<6 else([.30]*3 if f==6 else[.74]*3)
    neck(0,.06,0,.34,1.34,.11,ph,1.10,0,op[0],st);neck(-.29,-.02,-.80,.56,.93,.12,ph+2.1,.98,1,op[1],st*.8);neck(.29,-.02,.80,.56,.84,.12,ph+4.0,.96,2,op[2],st*.8)
    # the hole they come out of
    V=[(0,0,.035)];Q=[(0,0,20)];s=26
    for k in range(s):a=k*2*pi/s;V.append((math.cos(a)*.62,math.sin(a)*.62,.02));Q.append((math.cos(a),math.sin(a),20))
    put(PO,[np.array(v) for v in V],[(0,1+k,1+(k+1)%s) for k in range(s)],Q)
    for i in range(24):
        a=i*2*pi/24+rg.uniform(-.1,.1);r=rg.uniform(.60,.84);h=rg.uniform(.10,.30)*(1.25 if EL=='i' else 1);b=np.array([math.cos(a)*r,math.sin(a)*r,-.05])
        if EL=='i' and i%2:cone(HN,b,b+np.array([math.cos(a)*h*.8,math.sin(a)*h*.8,h*1.9]),.085,(i,0,30),seg=5,n=4)
        else:cone(GR,b,b+np.array([math.cos(a)*h*.55+rg.uniform(-.05,.05),math.sin(a)*h*.55,h]),rg.uniform(.10,.17),(i*.7,0,30),seg=6,n=4)
    c,s_=math.cos(yaw),math.sin(yaw);RZ=np.array([[c,-s_,0],[s_,c,0],[0,0,1]])
    for o in list(bpy.data.objects):
        if o.type=='MESH':me=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(me)
    for m,V,F,Q in BAG.values():
        me=bpy.data.meshes.new('m');me.from_pydata([tuple(RZ@np.array(v,float)) for v in V],[],F);a=me.attributes.new('rest','FLOAT_VECTOR','POINT');a.data.foreach_set('vector',np.array(Q,np.float32).ravel());me.materials.append(m);me.polygons.foreach_set('use_smooth',[m.name in('sk','bl','ey','th')]*len(me.polygons));me.update();o=bpy.data.objects.new('o',me);bpy.context.collection.objects.link(o)
# ---- light and lens
s=bpy.context.scene
def sun(rot,e,c,a):l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=c;l.angle=a;o=bpy.data.objects.new('s',l);o.rotation_euler=rot;bpy.context.collection.objects.link(o)
KEY=dict(f=((1,.86,.72),5.2),i=((.92,.96,1),3.4),l=((.86,.88,1),5.6))[EL];sun((math.radians(46),0,math.radians(-40)),KEY[1],KEY[0],.12);sun((math.radians(62),0,math.radians(125)),2.2,dict(f=(1,.35,.12),i=(.35,.60,1),l=(.50,.40,1))[EL],.5)
l=bpy.data.lights.new('p','POINT');l.energy=dict(f=26,i=10,l=20)[EL];l.color=dict(f=(1,.30,.05),i=(.3,.65,1),l=(.48,.38,1))[EL];l.shadow_soft_size=.3;o=bpy.data.objects.new('p',l);o.location=(0,-.25,.12);bpy.context.collection.objects.link(o)
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.07,.08,.12,1)
foot=.13;c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(W,H)/PX;co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);A=math.radians(24);mid=(.5-foot)*H/PX;d=Vector((0,-math.cos(A),math.sin(A)));u=Vector((0,math.sin(A),math.cos(A)));co.location=u*mid+d*20;co.rotation_euler=(pi/2-A,0,0);s.camera=co
s.render.engine='CYCLES';s.cycles.samples=SPP;s.cycles.use_denoising=True;s.cycles.max_bounces=3;s.render.film_transparent=True;s.render.resolution_x=W*3//2;s.render.resolution_y=H*3//2;s.view_settings.view_transform='Standard';s.render.image_settings.color_mode='RGBA';s.render.use_persistent_data=True
import cv2
from PIL import Image
def finish(p,o):
    a=np.array(Image.open(p)).astype(np.float32);q=a[...,3:]/255;r=cv2.resize(a[...,:3]*q,(W,H),interpolation=cv2.INTER_AREA);q=cv2.resize(q,(W,H),interpolation=cv2.INTER_AREA);c=r/np.maximum(q,1e-3)[...,None];m=q>.42
    bl=cv2.GaussianBlur(c*m[...,None],(0,0),1.1)/np.maximum(cv2.GaussianBlur(m.astype(np.float32),(0,0),1.1),1e-3)[...,None];c=np.clip(c+(c-bl)*.9,0,255);c=np.round(c/6)*6;ed=m&~cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool);lum=c.mean(2);c[ed&(lum<190)]*=.45
    Image.fromarray(np.dstack([np.clip(c,0,255),m*255]).astype(np.uint8)).save(o)
J=[(0,0),(2,1),(3,2),(1,6),(6,0),(7,0),(7,1),(7,6)] if TEST else [(f,d) for f in range(8) for d in range(8)]
P=os.environ.get('PART')
if P:a,b=map(int,P.split('/'));J=J[a::b]
for f,k in J:
    n=f'{OUT}hy{EL}_{f}_{k}.png'
    if os.path.exists(n) and not TEST:continue
    build(f,pi+k*pi/4);s.render.filepath=n[:-4]+'_r.png';bpy.ops.render.render(write_still=True);finish(n[:-4]+'_r.png',n);os.remove(n[:-4]+'_r.png')
