# ---- the gates. Opening 1.3 wide, 1.9 high, its sill at the ground line
def ground(m,W=3.4,n=26,seed=2):
    for i in range(n):
        x=R.uniform(-W/2,W/2)
        if abs(x)<.72:continue
        s=R.uniform(.12,.34);rock(m,(x,R.uniform(-.28,.12),s*.15),(s,s*.8,s*.7),seed+i,(R.random(),R.random(),R.random()))
def voussoirs(m,w,spring,rise,d=.5,t=.26,n=11,point=0.,y=0,key=None):
    """a stone arch: round, or drawn up to a point"""
    P=[]
    for i in range(n+1):
        a=math.pi*i/n;x=-math.cos(a)*w/2;z=math.sin(a)*rise
        if point:u=1-abs(x)/(w/2);z=rise*(1-(1-u)**(1.9))**(.62)
        P.append(Vector((x,y,spring+z)))
    for i in range(n):
        a,b=P[i],P[i+1];mid=(a+b)/2;dr=b-a;ang=math.atan2(dr.z,dr.x);nrm=Vector((-dr.z,0,dr.x)).normalized();L_=dr.length;c=mid+nrm*t/2;box(key if key and i==n//2 else m,c,(L_*1.06,d*(1.18 if i==n//2 else 1),t*(1.3 if i==n//2 else R.uniform(.92,1.1))),(0,-ang,0),j=.05)
def jamb(m,x,h,w=.34,d=.55,rows=6,y=0):
    z=0
    for i in range(rows):q=h/rows*R.uniform(.9,1.1) if i<rows-1 else h-z;box(m,(x+R.uniform(-.012,.012),y,z+q/2),(w*R.uniform(.94,1.08),d*R.uniform(.96,1.06),q*.97),j=.04);z+=q
def wall(m,x0,x1,h,y=.12,d=.4,row=.24,broken=0,hole=None):
    z=0;k=0
    while z<h:
        x=x0-(.2 if k%2 else 0)
        while x<x1:
            L_=R.uniform(.34,.52);a=max(x0,x);b=min(x1,x+L_)
            if b-a>.08 and not(broken and z>h-broken*(1+math.sin(a*5)) ) and not(hole and hole((a+b)/2,z+row/2)):box(m,((a+b)/2,y,z+row/2),(b-a-.012,d*R.uniform(.94,1.06),row*.95),j=.03,bev=.03)
            x+=L_
        z+=row;k+=1
def dark(w,h,col,e=1.6,y=.55,point=0):
    """what waits on the other side: black at the top, light spilling along the floor"""
    m=bpy.data.materials.new('dk');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Roughness'].default_value=1;g=N.new('ShaderNodeNewGeometry');s=N.new('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],s.inputs[0]);r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=h*.78;r.inputs[2].default_value=-.1;r.inputs[3].default_value=0;r.inputs[4].default_value=e;L.new(s.outputs['Z'],r.inputs[0]);pw=N.new('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=2.6;r.inputs[4].default_value=1;L.new(r.outputs[0],pw.inputs[0]);ml=N.new('ShaderNodeMath');ml.operation='MULTIPLY';ml.inputs[1].default_value=e*.62;L.new(pw.outputs[0],ml.inputs[0]);b.inputs['Emission Color'].default_value=(*col,1);L.new(ml.outputs[0],b.inputs['Emission Strength']);mesh([(-w/2-.1,y,-.05),(w/2+.1,y,-.05),(w/2+.1,y,h),(-w/2-.1,y,h)],[(0,1,2,3)],m)
    for i in range(5):box(mat('step',(.10,.09,.085)),(0,.1+.09*i,.02+.05*i),(w,.13,.06),rough=.01)
def leaves(open_,wood,iron,w=1.3,h=1.9,y=.05,arch=1,studs=1):
    """two plank doors with iron straps"""
    for s in(-1,1):
        P=bpy.data.objects.new('hinge',None);bpy.context.collection.objects.link(P);P.location=(s*w/2,y,0);P.rotation_euler=(0,0,-s*math.radians(78 if open_ else 0));K=4
        def put(o):o.parent=P
        for i in range(K):
            pw=w/2/K;cx=-s*(pw*(i+.5));u=1-abs(w/2-pw*(i+.5))/(w/2);hh=h*(1 if not arch else .70+.30*math.sin(min(1,(pw*(i+.7))/(w/2))*math.pi/2));put(box(wood,(cx,0,hh/2),(pw*.95,.1,hh),rough=.02,bev=.012))
        for z in(.32,.95,1.38):
            if z<h:
                put(box(iron,(-s*w/4*.92,-.065,z),(w/2*.86,.035,.085),rough=.008,bev=.01))
                for i in range(4):
                    bpy.ops.mesh.primitive_uv_sphere_add(segments=10,ring_count=6,radius=.028,location=(-s*(w/2)*(.12+.24*i),-.09,z));o=bpy.context.object;o.data.materials.append(iron);put(o)
        o=bpy.ops.mesh.primitive_torus_add(major_radius=.085,minor_radius=.017,location=(-s*w/2*.84,-.1,.8),rotation=(math.radians(90),0,0));o=bpy.context.object;o.data.materials.append(iron);put(o)
def bars(iron,w=1.3,h=1.9,n=7,open_=0,y=.0):
    lift=1.75 if open_ else 0
    for i in range(n):x=-w/2+w*(i+.5)/n;tube(iron,[(x,y,.02+lift),(x,y,.14+lift),(x,y,h+.1)],[.004,.035,.035],seg=8)
    for z in np.arange(.45,h,.42):
        if z+lift<h+.2:tube(iron,[(-w/2,y,z+lift),(w/2,y,z+lift)],.026,seg=8)
def torch(x,z,iron,col=(1,.42,.08),e=9,s=1.):
    tube(iron,[(x,-.36,z-.34*s),(x,-.38,z-.02)],.03*s,.045*s,seg=8);m=mat('fl%.1f%.1f'%(col[0],col[2]),(0,0,0),bump=0,emit=(*col,e))
    for i in range(3):P=[(x+R.uniform(-.03,.03),-.38,z+.02),(x+R.uniform(-.05,.05),-.38,z+.12*s),(x+R.uniform(-.05,.05),-.38,z+R.uniform(.22,.34)*s)];tube(m,P,[.05*s,.042*s,.004],seg=8)
def g_cathedral(o):
    st=mat('st',(.30,.28,.245));dk=mat('st2',(.20,.19,.17));w=mat('oak',(.17,.085,.04),scale=9);ir=mat('ir',(.10,.10,.11),rough=.45,metal=.8,bump=.2);hole=lambda x,z:abs(x)<.72 and z<2.1-abs(x)*.5
    wall(dk,-1.55,1.55,2.2,hole=hole);[jamb(st,s*.84,1.35,.32,.62) for s in(-1,1)];voussoirs(st,1.36,1.35,.86,.62,.3,12,1);voussoirs(dk,1.98,1.35,1.16,.44,.16,14,1,y=.02)
    for s in(-1,1):
        jamb(st,s*1.42,2.3,.36,.7,8);spike(st,(s*1.42,0,2.25),(s*1.42,0,3.),.2,4,disp=.02)
        # a stone watcher on each side
        x=s*1.42;tube(dk,[(x,-.42,.5),(x,-.44,.85),(x,-.42,1.15),(x,-.44,1.3)],[.17,.13,.12,.05],disp=.03);rock(dk,(x,-.46,1.36),(.17,.19,.22),3);box(st,(x,-.42,.42),(.4,.34,.14))
        torch(s*.98,1.18,ir)
    leaves(o,w,ir);dark(1.3,2,(1,.52,.18),1.5 if o else 0);spike(st,(0,0,2.42),(0,0,3.0),.11,4);box(st,(0,0,2.78),(.34,.08,.08));lights(glow=[((-.98,-.8,1.4),9,(1,.45,.12),.1),((.98,-.8,1.4),9,(1,.45,.12),.1)])
def g_bone(o):
    st=mat('b1',(.21,.175,.13));bn=mat('bn',(.52,.44,.31),scale=8);ir=mat('ir',(.11,.09,.08),rough=.5,metal=.8,bump=.2);hole=lambda x,z:abs(x)<.72 and z<2.0;wall(st,-1.5,1.5,2.3,hole=hole,broken=.12);[jamb(st,s*.84,1.2,.3,.56) for s in(-1,1)];voussoirs(st,1.36,1.2,.74,.56,.26,11)
    for i in range(13):
        a=math.pi*i/12;skull(bn,(-math.cos(a)*.98,-.36,1.2+math.sin(a)*.9),.115,(0,-(a-math.pi/2)*.6,0))
    for s in(-1,1):
        for k in range(5):skull(bn,(s*(.98+.03*(k%2)),-.36,.14+.22*k),.115,(0,0,s*.2))
        for k in range(4):tube(bn,[(s*1.25,-.12,.2+k*.45),(s*(1.36+.1*(k%2)),-.2,.45+k*.45)],[.05,.035],disp=.01)
    skull(bn,(0,-.42,2.32),.3);
    for s in(-1,1):tube(bn,[(s*.2,-.36,2.5),(s*.55,-.36,2.72),(s*.72,-.36,3.05)],[.075,.055,.008],disp=.01)
    bars(ir,1.3,2,open_=o);dark(1.3,2,(1,.5,.16),1.3 if o else .12);lights(glow=[((0,-1.4,.5),6,(1,.55,.2),.2)])
def g_volcano(o):
    b=mat('ba',(.085,.075,.075),crack=(1,.23,.02,9,2.1,.05));b2=mat('bb',(.07,.062,.062));ir=mat('ir',(.09,.08,.08),rough=.5,metal=.8,bump=.2)
    for s in(-1,1):
        for i in range(8):
            x=s*(.82+.13*i);h=2.5-.21*i+R.uniform(-.16,.16);y=R.uniform(-.12,.16);tube(b if i%3 else b2,[(x,y,0),(x+R.uniform(-.02,.02),y,h*.5),(x,y,h)],.13,seg=6,sm=0,disp=.03,dsc=5)
    for i in range(5):rock(b,((i-2)*.36,0,2.2+.13*(2-abs(i-2))),(.5,.62,.46),10+i,(.2*i,.1,.3*i))
    for i in range(9):spike(b2,((i-4)*.2,-.02,2.4),((i-4)*.27,-.05,2.95-.06*abs(i-4)+R.uniform(-.1,.1)),.075,5,i)
    bars(ir,1.3,2.1,open_=o);dark(1.3,2.1,(1,.2,.02),2.6 if o else .9);ground(b);lights((1,.7,.5),4,(.8,.3,.2),1.2,[((0,-.8,.3),16,(1,.25,.03),.3)])
def g_forge(o):
    st=mat('fs',(.16,.115,.10));ir=mat('fi',(.20,.18,.17),rough=.42,metal=.9,bump=.35);br=mat('br',(.45,.27,.09),rough=.35,metal=1,bump=.25);hole=lambda x,z:abs(x)<.74 and z<2.05;wall(st,-1.55,1.55,2.35,hole=hole);[jamb(ir,s*.86,2.05,.36,.62,4) for s in(-1,1)];box(ir,(0,0,2.22),(2.12,.7,.36),j=.01)
    for i in range(7):bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=.05,location=((i-3)*.3,-.36,2.22));bpy.context.object.data.materials.append(br)
    # two great wheels that work the door
    for s in(-1,1):
        c=Vector((s*1.28,-.24,1.52));bpy.ops.mesh.primitive_torus_add(major_radius=.3,minor_radius=.07,location=c,rotation=(math.radians(90),0,0));bpy.context.object.data.materials.append(br)
        for k in range(10):a=k*math.pi/5+s*.1;box(br,c+Vector((math.cos(a)*.4,0,math.sin(a)*.4)),(.12,.13,.1),(0,-a,0),rough=.0,bev=.012)
        for k in range(3):a=k*math.pi/3;box(ir,c,(.56,.06,.07),(0,a,0),rough=0)
        for k in range(7):bpy.ops.mesh.primitive_torus_add(major_radius=.05,minor_radius=.015,location=(s*1.0,-.36,2.0-k*.085),rotation=(math.radians(90),0,math.radians(90*(k%2))));bpy.context.object.data.materials.append(ir)
        torch(s*1.3,.72,ir,s=1.2)
    if not o:
        for s in(-1,1):
            box(ir,(s*.33,.02,1.0),(.64,.12,2.0),rough=.01)
            for z in(.3,1.0,1.7):box(br,(s*.33,-.06,z),(.6,.05,.1),rough=0,bev=.01)
        bpy.ops.mesh.primitive_torus_add(major_radius=.2,minor_radius=.05,location=(0,-.12,1.02),rotation=(math.radians(90),0,0));bpy.context.object.data.materials.append(br)
    else:
        for s in(-1,1):box(ir,(s*.6,.1,1.0),(.14,.12,2.0),rough=.01)
    dark(1.3,2.1,(1,.32,.05),2.4 if o else 0);lights((1,.75,.55),4.2,(.5,.4,.6),1.1,[((-1.3,-1,.9),12,(1,.4,.08),.15),((1.3,-1,.9),12,(1,.4,.08),.15)])
def crystal(m,p,h,r,lean=(0,0),seed=0):spike(m,p,(p[0]+lean[0]*h,p[1]+lean[1]*h,p[2]+h),r,6,seed,disp=0)
def g_crystal(o):
    st=mat('cs',(.105,.135,.21));a=mat('ca',(.05,.24,.36),rough=.12,bump=.15,emit=(.04,.35,.6,.10),coat=1);v=mat('cv',(.20,.07,.33),rough=.12,bump=.15,emit=(.35,.08,.6,.10),coat=1);k=0
    for s in(-1,1):
        for i in range(7):q=.62-.035*i;rock(st,(s*(1.02+.03*(i%2)+.10*(i<2)),R.uniform(-.05,.1),.22+.34*i),(q+.25*(i<3),.8,.5),20+i+s,(R.random(),R.random(),R.random()))
        for i in range(5):rock(st,(s*(1.5+.05*i),.05,.18+.3*i),(.62-.07*i,.7,.46),40+i+s,(R.random(),0,R.random()))
        for i in range(8):x=s*R.uniform(.82,1.5);z=R.choice([0,0,.5,1.1,1.7]);crystal((a,v)[i%2],(x,-.32,z),R.uniform(.35,.8),R.uniform(.06,.11),(s*R.uniform(-.1,.5),-.25),i)
    for i in range(6):rock(st,((i-2.5)*.34,0,2.32+.1*(2.5-abs(i-2.5))),(.58,.75,.5),60+i,(R.random(),0,R.random()))
    for i in range(9):x=(i-4)*.2;crystal((v,a)[i%2],(x,-.2,2.45),R.uniform(.3,.72)-.05*abs(i-4),.075,(x*.5,-.1),i+9)
    for i in range(7):x=(i-3)*.2;spike((a,v)[i%2],(x,-.1,2.18),(x,-.12,2.18-R.uniform(.15,.4)),.05,6,i,disp=0)
    if not o:
        for i in range(9):x=(i-4)*.155;crystal((a,v)[(i*5)%3%2],(x,R.uniform(-.1,.15),0),R.uniform(1.2,2.),.12,(R.uniform(-.12,.12),0),i+30)
    dark(1.5,2.2,(.45,.2,1),2. if o else .5);ground(st);lights((.75,.85,1),3.6,(.6,.3,.9),1.6,[((-1,-.9,.6),9,(.2,.8,1),.2),((1,-.9,.8),9,(.7,.25,1),.2)])
def g_abyss(o):
    f=mat('fl',(.17,.045,.085),rough=.35,bump=.8,coat=.5,scale=4);f2=mat('f2',(.09,.03,.07),rough=.4,coat=.4);t=mat('to',(.55,.47,.36),rough=.4,scale=9);ey=mat('ey',(.75,.68,.5),rough=.08,bump=.05,coat=1);ir=mat('irs',(.9,.35,.02),rough=.1,bump=0,emit=(1,.3,.02,1.2));ink=mat('ink',(.004,.003,.003),bump=0)
    for s in(-1,1):
        tube(f,[(s*1.1,0,-.05),(s*1.02,0,.5),(s*.95,0,1.1),(s*.86,0,1.7),(s*.52,0,2.16),(0,0,2.32)],[.42,.33,.29,.29,.3,.31],20,disp=.14,dsc=3.5);tube(f2,[(s*1.55,.1,0),(s*1.42,.05,.7),(s*1.26,.05,1.4),(s*.9,.05,2.15),(s*.35,.05,2.62)],[.32,.25,.2,.16,.05],16,disp=.1)
        for i in range(8):a=.1+i*.3;x=s*(.73-.02*i*(i>4));z=.2+i*.23;spike(t,(s*(.86-.055*max(0,i-4)**1.2),-.16,z),(s*(.42-.02*i),-.24,z-.05+R.uniform(-.06,.06)),.062,7,i,disp=.01)
        for i in range(3):tube(f2,[(s*(1.2+.2*i),-.2,0),(s*(1.35+.2*i),-.34,.35+.1*i),(s*(1.25+.24*i),-.3,.75+.16*i),(s*(1.42+.2*i),-.3,1.05+.2*i)],[.1,.075,.05,.006],12)
    for x,z,q in((0,2.4,.23),(-1.02,1.42,.12),(1.04,1.05,.13),(.98,1.95,.09),(-1.2,.66,.1)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,radius=q,location=(x,-.27,z));bpy.context.object.data.materials.append(ey);bpy.ops.object.shade_smooth()
        for rr,m_,dy in((.55,ir,.83),(.24,ink,.94)):bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=q*rr,location=(x,-.27-q*dy*.88,z+q*.22));u=bpy.context.object;u.scale=(1 if rr>.3 else .5,.45,1);u.data.materials.append(m_)
    if not o:
        for i in range(7):x=(i-3)*.2;tube(f,[(x,.05,-.05),(x+.1*math.sin(i*2),.02,.7),(x-.1*math.sin(i*2),.05,1.4),(x*.8,.05,2.15)],[.12,.075,.075,.13],12,disp=.05)
    dark(1.5,2.2,(.75,.08,.45),1.8 if o else .3);lights((1,.8,.75),3.8,(.5,.3,.9),1.5,[((0,-1.3,.4),8,(1,.15,.4),.3)])
def g_hell(o):
    b=mat('hb',(.115,.05,.04),crack=(1,.17,.01,10,2.6,.045));b2=mat('h2',(.09,.045,.04));bn=mat('bn',(.42,.33,.23),scale=8);ir=mat('ir',(.10,.085,.08),rough=.45,metal=.85,bump=.25);[jamb(b,s*.92,1.9,.5,.8,5) for s in(-1,1)];voussoirs(b,1.4,1.5,.72,.8,.4,9)
    for s in(-1,1):
        tube(bn,[(s*.55,-.1,2.35),(s*1.15,-.12,2.62),(s*1.55,-.14,3.05),(s*1.42,-.14,3.55)],[.2,.17,.11,.01],16,disp=.03)
        for i in range(5):spike(b2,(s*(1.12+.12*i),0,0),(s*(1.3+.17*i),-.1,1.5-.22*i),.12,5,i)
        for i in range(6):skull(bn,(s*(.86+.17*(i%2)),-.46,.15+.27*i),.12)
        torch(s*1.28,1.75,ir,(1,.16,.02),12,1.3)
    skull(bn,(0,-.5,2.42),.4)
    for i in range(6):x=(i-2.5)*.22;spike(bn,(x,-.32,2.12),(x,-.36,1.86),.05,7,i,disp=0)
    bars(ir,1.4,2.1,open_=o);dark(1.4,2.1,(1,.1,.01),3. if o else 1.);ground(b2);lights((1,.6,.45),4,(.9,.2,.15),1.4,[((0,-1,.4),16,(1,.14,.02),.3)])
def g_frost(o):
    st=mat('fr',(.27,.31,.38));dk=mat('fd',(.17,.20,.26));sn=mat('sn',(.80,.86,.95),bump=.25,dark=.8,rough=.9,sss=.2);ic=mat('ic',(.35,.62,.80),rough=.08,bump=.1,coat=1,emit=(.2,.5,.8,.18));w=mat('ok',(.13,.10,.085),scale=9);ir=mat('ir',(.13,.14,.17),rough=.4,metal=.85,bump=.2);hole=lambda x,z:abs(x)<.72 and z<2.1-abs(x)*.5;wall(dk,-1.55,1.55,2.15,hole=hole,broken=.1);[jamb(st,s*.84,1.35,.32,.62) for s in(-1,1)];voussoirs(st,1.36,1.35,.86,.62,.3,12,1)
    for s in(-1,1):
        jamb(st,s*1.42,2.25,.36,.7,8);rock(sn,(s*1.42,-.02,2.36),(.5,.78,.3),4)
        for i in range(6):rock(sn,(s*(.95+.13*i),-.38+.04*i,.06),(.5,.5,.3),i+7)
        for i in range(5):x=s*(.9+.15*i);spike(ic,(x,-.3,2.1),(x,-.32,2.1-R.uniform(.2,.6)),.05,7,i,disp=0)
        torch(s*1.02,1.15,ir,(.25,.6,1),8)
    for i in range(12):a=math.pi*(i+.5)/12;x=-math.cos(a)*.86;z=1.35+.86*(1-(abs(x)/.86)**1.9)**.62;rock(sn,(x,-.08,z+.30),(.36,.7,.16),30+i,(0,0,R.random()))
    for i in range(9):x=(i-4)*.15;z=1.35+.83*(1-(abs(x)/.72)**1.9)**.62;spike(ic,(x,-.24,z),(x,-.25,z-R.uniform(.15,.5)),.035,7,i,disp=0)
    leaves(o,w,ir)
    if not o:
        for i in range(7):x=(i-3)*.19;crystal(ic,(x,-.18,0),R.uniform(.35,1.),.09,(R.uniform(-.2,.2),-.1),i)
    dark(1.3,2,(.35,.65,1),1.6 if o else 0);lights((.85,.92,1),4.6,(.35,.55,1),1.6,[((-1,-.9,1.3),7,(.3,.65,1),.1),((1,-.9,1.3),7,(.3,.65,1),.1)])
# ---- what comes out of the ground. The foot is at the ground line
BNE=lambda:mat('bone',(.50,.42,.29),scale=8,bump=.7)
def hand(grip):
    """a dead giant's hand, clawing up through the floor"""
    b=BNE();d=mat('dirt',(.10,.075,.055));tube(b,[(-.10,0,-.1),(-.09,0,.55),(-.08,-.02,.8)],[.085,.07,.10],disp=.015);tube(b,[(.10,0,-.1),(.085,0,.55),(.08,-.02,.8)],[.075,.06,.09],disp=.015)
    for i in range(6):rock(b,((i%3-1)*.10,-.02,.86+.10*(i//3)),(.13,.13,.12),i)
    for i in range(5):
        x=(i-1.8)*.115;a=(i-2)*.16 if i else -.95;L=[.42,.30,.24,.17] if i else [.30,.24,.18,.1];p=Vector((x,-.02,1.02)) if i else Vector((-.17,-.04,.90));ang=a;curl=0;fw=0
        for k,l in enumerate(L):
            fw=grip*(.25+.62*k);dv=Vector((math.sin(ang)*math.cos(fw*.8),-math.sin(fw),math.cos(ang)*math.cos(fw))).normalized();q=p+dv*l;r=.052-.007*k;tube(b,[p,p+dv*l*.12,p+dv*l*.5,q-dv*l*.12,q] if k<3 else [p,p+dv*l*.4,q],[r*1.2,r*1.05,r*.72,r*1.0,r*1.15] if k<3 else [r,r*.7,.004],seg=10,disp=.006);p=q;ang*=1-.25*grip
    for i in range(16):a=R.uniform(0,6.28);r=R.uniform(.22,.42);s=R.uniform(.08,.2);rock(d,(math.cos(a)*r,math.sin(a)*r*.6,s*.2),(s,s,s*.8),i)
def cluster(m,n,h,w,seed,dirt,r=.085,sides=6):
    R.seed(seed)
    for i in range(n):a=i*2.4;q=math.sqrt(i/n)*w;x=math.cos(a)*q;y=math.sin(a)*q*.55;hh=h*(1-.62*(i/n)**.8)*R.uniform(.85,1.1);spike(m,(x,y,-.05),(x*2.1+R.uniform(-.06,.06),y*1.4,hh),r*(1-.4*i/n)*R.uniform(.9,1.3),sides,seed+i,disp=.012)
    for i in range(14):a=R.uniform(0,6.28);q=w*R.uniform(.8,1.5);s=R.uniform(.06,.17);rock(dirt,(math.cos(a)*q,math.sin(a)*q*.6,s*.2),(s,s,s*.8),i)
def slabs(m,n,h,w,seed,dirt):
    """the floor itself, broken and thrown up on edge"""
    R.seed(seed)
    for i in range(n):a=i*2*math.pi/n+R.uniform(-.3,.3);q=w*R.uniform(.5,1);x=math.cos(a)*q;y=math.sin(a)*q*.6;hh=h*R.uniform(.55,1.1)*(1 if y>0 else .7);o=rock(m,(x,y,hh*.36),(R.uniform(.2,.34),R.uniform(.10,.16),hh),seed*7+i,(math.sin(a)*-.35,math.cos(a)*.5,R.uniform(-.5,.5)))
    for i in range(18):a=R.uniform(0,6.28);q=w*R.uniform(.3,1.6);s=R.uniform(.05,.16);rock(dirt,(math.cos(a)*q,math.sin(a)*q*.6,s*.2),(s,s,s*.8),i)
def tentacle(seed):
    R.seed(seed);f=mat('tf',(.15,.035,.10),rough=.25,bump=.8,coat=.8,scale=5);u=mat('tu',(.42,.26,.26),rough=.3,coat=.6);s=1 if seed%2 else -1;P=[];rs=[]
    for i in range(16):t=i/15;P.append(Vector((s*(.12*math.sin(t*3)+.42*t**3),-.12*t,1.5*math.sin(t*1.75)/1.0-(.35*max(0,t-.75)*2))));rs.append(.21*(1-t)**.75+.012)
    tube(f,P,rs,18,disp=.025,dsc=6)
    for i in range(1,14):
        d=(P[i+1]-P[i-1]).normalized();n=Vector((-d.z*s,-.7,d.x*s)).normalized()
        for k in(-1,1):bpy.ops.mesh.primitive_torus_add(major_radius=rs[i]*.30,minor_radius=rs[i]*.12,location=P[i]+n*rs[i]*.93+d.cross(n)*k*rs[i]*.42,rotation=n.to_track_quat('Z','Y').to_euler());bpy.context.object.data.materials.append(u)
    e=mat('gore',(.10,.015,.04),rough=.2,coat=.8)
    for i in range(16):a=R.uniform(0,6.28);q=R.uniform(.18,.36);z=R.uniform(.08,.2);rock(e,(math.cos(a)*q,math.sin(a)*q*.6,z*.2),(z,z,z*.8),i)
def leg(seed):
    """one spider leg, stabbed down"""
    c=mat('ch',(.075,.055,.085),rough=.28,bump=.5,coat=.7);h=mat('hr',(.03,.025,.03));P=[(.62,.1,1.62),(.50,.05,1.95),(.22,-.02,1.30),(.05,-.04,.55),(0,-.05,-.04)];tube(c,P,[.10,.085,.075,.045,.006],12,disp=.02)
    for p in P[1:4]:rock(c,p,(.19,.19,.19),3)
    for i in range(22):t=R.random()*3.6+.2;k=int(t);a,b=Vector(P[k]),Vector(P[k+1]);q=a.lerp(b,t-k);spike(h,q,q+Vector((R.uniform(-.13,.13),-.05,R.uniform(.0,.13))),.010,4,i,disp=0)
    d=mat('dirt',(.10,.09,.10))
    for i in range(12):a=R.uniform(0,6.28);q=R.uniform(.08,.26);s=R.uniform(.05,.13);rock(d,(math.cos(a)*q,math.sin(a)*q*.6,s*.2),(s,s,s*.8),i)
def jaws(shut):
    b=mat('tooth',(.55,.47,.34),rough=.35,scale=9);g=mat('gum',(.20,.035,.06),rough=.25,bump=.8,coat=.7);n=16
    for i in range(n):
        a=i*2*math.pi/n;x=math.cos(a)*.62;y=math.sin(a)*.62*.8;h=.62*(1 if i%2 else .75);q=.18 if shut else 1.12;spike(b,(x,y,0),(x*q,y*q,h),.095,7,i,disp=.01);rock(g,(x*1.03,y*1.03,.02),(.30,.26,.24),i)
def ax():
    """a cleaver the size of a door"""
    s=mat('cs',(.23,.22,.22),rough=.45,metal=.85,bump=.6);w=mat('hw',(.10,.06,.035));e=mat('ed',(.55,.54,.52),rough=.25,metal=1,bump=.3);vs=[];pr=[(-.06,1.42),(-.62,1.55),(-.74,.95),(-.62,.52),(-.06,.80)]
    for y in(-.05,.05):vs+=[(x,y*(1 if x>-.5 else .12),z) for x,z in pr]
    mesh(vs,[(0,1,2,3,4),(9,8,7,6,5)]+[(i,(i+1)%5+0 if 0 else i+5,(i+1)%5+5,(i+1)%5) for i in range(5)],s,sub=2,disp=.02,dsc=5);tube(w,[(-.10,0,-.1),(-.10,0,1.65)],.055,disp=.01)
def tomb():
    s=mat('ts',(.23,.235,.225),scale=4);d=mat('dirt',(.09,.07,.05));box(s,(0,0,.62),(.82,.22,1.24),rough=.04,j=.04);voussoirs(s,.82,1.2,.36,.22,.02,8);rock(s,(0,0,1.26),(.84,.24,.66),4);box(s,(0,.02,.08),(1.0,.36,.18));k=mat('cut',(.05,.05,.05));box(k,(0,-.125,.95),(.07,.03,.5),rough=0);box(k,(0,-.125,1.05),(.3,.03,.07),rough=0)
    for i in range(3):box(k,(R.uniform(-.05,.05),-.125,.5-.1*i),(.46-.1*i,.02,.025),rough=0)
    for i in range(16):a=R.uniform(0,6.28);q=R.uniform(.35,.6);z=R.uniform(.07,.2);rock(d,(math.cos(a)*q,math.sin(a)*q*.5,z*.2),(z,z,z*.8),i)
def splash(seed):
    R.seed(seed);m=mat('bile',(.20,.24,.035),rough=.12,bump=.5,coat=1,sss=.2)
    for i in range(15):a=i*2*math.pi/15+R.uniform(-.1,.1);x,y=math.cos(a),math.sin(a)*.6;h=R.uniform(.55,1.25);tube(m,[(x*.22,y*.22,-.03),(x*.34,y*.34,h*.5),(x*.52,y*.52,h*.88),(x*.60,y*.60,h*.80)],[.10,.055,.045,.03],10,disp=.02);rock(m,(x*.62,y*.62,h*.82),(.13,.13,.13),i)
    for i in range(12):a=R.uniform(0,6.28);q=R.uniform(.3,.8);z=R.uniform(.05,.12);rock(m,(math.cos(a)*q,math.sin(a)*q*.6,R.uniform(0,1.1)),(z,z,z),i)
def L_(k):lights(*k)
W_=((1,.84,.66),4.6,(.4,.45,.7),1.2);C_=((.85,.92,1),4.8,(.3,.5,1),1.5)
def ice():return mat('ice',(.16,.33,.46),rough=.07,bump=.35,coat=1,scale=4,emit=(.1,.35,.6,.06))
BLOWS=dict(
 hand0=(lambda:hand(.25),W_,170,230),hand1=(lambda:hand(.95),W_,170,230),
 spire0=(lambda:cluster(BNE(),9,1.35,.26,1,mat('dirt',(.10,.075,.055))),W_,190,190),spire1=(lambda:cluster(BNE(),7,1.05,.24,5,mat('dirt',(.10,.075,.055))),W_,170,160),
 slab0=(lambda:slabs(mat('sl',(.22,.20,.18)),7,.85,.34,1,mat('dirt',(.10,.08,.065))),W_,200,150),slab1=(lambda:slabs(mat('sl',(.22,.20,.18)),6,.7,.3,2,mat('dirt',(.10,.08,.065))),W_,190,140),
 lava0=(lambda:slabs(mat('lv',(.09,.07,.065),crack=(1,.22,.02,12,3.,.07)),8,.95,.34,3,mat('d2',(.07,.05,.045))),((1,.7,.5),3.6,(.8,.3,.2),1.2,[((0,0,.3),14,(1,.25,.03),.2)]),200,160),
 ice0=(lambda:cluster(ice(),10,1.45,.27,1,mat('snow',(.62,.70,.80),dark=.75),.10,5),C_,200,200),ice1=(lambda:cluster(ice(),8,1.1,.26,4,mat('snow',(.62,.70,.80),dark=.75),.10,5),C_,190,170),ice2=(lambda:cluster(ice(),6,.75,.2,9,mat('snow',(.62,.70,.80),dark=.75),.085,5),C_,150,120),
 tent0=(lambda:tentacle(1),W_,190,210),tent1=(lambda:tentacle(2),W_,190,210),leg=(lambda:leg(1),W_,190,260),jaw0=(lambda:jaws(0),W_,200,190),jaw1=(lambda:jaws(1),W_,200,190),
 axe=(ax,W_,170,210),tomb=(tomb,W_,170,210))
def g_rift(o):
    # not a door: a hole torn in the air, and the broken ring of black stone that still hangs around it
    b=mat('obs',(.11,.095,.14),rough=.28,bump=.5,coat=.5,crack=(.62,.16,1.,16 if o else 1.2,3.2,.075));st=mat('ost',(.20,.18,.21),rough=.8,bump=.8);bn=BNE();ir=mat('oir',(.05,.045,.045),rough=.45,metal=.9)
    r_=random.Random(5);cz=1.52
    for i in range(24):
        a=i*2*math.pi/24+r_.uniform(-.07,.07);rr=1.30+r_.uniform(-.05,.16);x,z=math.cos(a)*rr,cz+math.sin(a)*rr
        if z<.12:continue
        s=r_.uniform(.30,.50);rock(b,(x,r_.uniform(-.1,.15),z),(s,.42,s*r_.uniform(.7,1.05)),i+3,(0,r_.uniform(0,3),0))
    for i in range(15):      # teeth pointing in
        a=i*2*math.pi/15+.2;z=cz+math.sin(a)*1.18
        if z<.45:continue
        l=r_.uniform(.22,.46);spike(b,(math.cos(a)*1.24,-.08,cz+math.sin(a)*1.24),(math.cos(a+.16)*(1.18-l),-.12,cz+math.sin(a+.16)*(1.18-l)),.11,5,i,.02)
    for i in range(11):      # outer blades, longest at the top
        a=math.pi*(-.06+1.12*i/10);l=r_.uniform(.35,.6)+.55*max(0,math.sin(a))**3;spike(b,(math.cos(a)*1.42,.1,cz+math.sin(a)*1.42),(math.cos(a)*(1.42+l),.1,cz+math.sin(a)*(1.42+l*.9)),.17,5,i+40,.03)
    for i in range(16):      # pieces that never came down
        a=r_.uniform(-.2,math.pi+.2);q=r_.uniform(1.75,2.15);s=r_.uniform(.06,.16);rock(b,(math.cos(a)*q*.92,.2,cz+math.sin(a)*q*.72),(s,s,s*1.3),i+60,(0,r_.uniform(0,3),0))
    for k in(-1,1):          # two dead men of stone holding it open
        tube(bn,[(k*1.66,-.45,.02),(k*1.72,-.45,.42),(k*1.62,-.45,.86),(k*1.36,-.42,1.16)],[.13,.10,.10,.075],12,disp=.02)
        for j in range(4):tube(bn,[(k*1.36,-.45,1.10+j*.07),(k*1.18,-.52,1.15+j*.10),(k*1.0,-.45,1.12+j*.11)],[.04,.034,.012],8)
        skull(bn,(k*1.62,-.6,.42),.21,(.15,0,-k*.5))
        for j in range(3):spike(bn,(k*(1.45+j*.16),-.5,.0),(k*(1.45+j*.18),-.6,.24+.06*j),.05,6,j)
        for j in range(7):   # chains to the floor
            bpy.ops.mesh.primitive_torus_add(major_radius=.075,minor_radius=.02,location=(k*(1.18+j*.085),-.38,.62-j*.085),rotation=(1.57*(j%2),.6*k,0));bpy.context.object.data.materials.append(ir)
    for i in range(4):box(st,(0,-.1-.24*(3-i)+.35,.05+i*.055),(2.5-i*.24,.26,.12),(0,0,R.uniform(-.02,.02)),rough=.05)
    lights((1,.88,.95),6.5,(.5,.35,1),3.2,[((0,-1.6,1.5),46 if o else 10,(.6,.2,1),.5)])
GATES=dict(rift=g_rift,cathedral=g_cathedral,bone=g_bone,volcano=g_volcano,forge=g_forge,crystal=g_crystal,abyss=g_abyss,hell=g_hell,frost=g_frost)
if sys.argv[1]=='gates':
    for n in sys.argv[2:] or GATES:
        for o in(0,1):R.seed(sum(map(ord,n)));clear();GATES[n](o);shoot(f'g_{n}{o}',380,400,.09,24)

if sys.argv[1]=='blows':
    for n in sys.argv[2:] or BLOWS:R.seed(sum(map(ord,n)));clear();fn,l,w,h=BLOWS[n];fn();lights(*l);shoot('w_'+n,w,h,.3 if n[:3]=='jaw' else .14,30)

# ---- what they throw, lying along x, seen from the side
def p_rib():b=BNE();tube(b,[(-.26,0,-.10),(-.14,0,.08),(.02,0,.13),(.17,0,.07),(.28,0,-.12)],[.05,.048,.046,.042,.012],10,disp=.01)
def p_skull():skull(BNE(),(0,0,0),.24,(0,0,.5))
def p_ice():
    m=ice()
    for i in range(5):spike(m,(-.30+.05*i,0,(i-2)*.05),(.36-.10*abs(i-2),-.02,(i-2)*.035),.075,5,i,disp=0)
def p_magma():rock(mat('mg',(.10,.07,.06),crack=(1,.26,.03,14,4.,.10)),(0,0,0),(.42,.42,.42),5)
def p_glob():
    m=mat('gl',(.22,.30,.03),rough=.08,bump=.4,coat=1,sss=.3);rock(m,(.05,0,0),(.34,.34,.32),2)
    for i in range(5):rock(m,(-.10-.07*i,0,.03*math.sin(i*2)),(.2-.03*i,.2,.17-.025*i),i)
def p_eye():
    e=mat('ey2',(.62,.55,.42),rough=.06,bump=.25,coat=1);ir=mat('ir2',(.55,.16,.02),rough=.1,bump=.3);k=mat('ink',(.004,.003,.003),bump=0);v=mat('vn',(.32,.03,.04),rough=.3)
    for r_,m,dx,sx in((.22,e,0,1),(.13,ir,.175,.55),(.07,k,.225,.4)):bpy.ops.mesh.primitive_uv_sphere_add(segments=28,ring_count=18,radius=r_,location=(dx,-.02,0));bpy.context.object.scale=(sx,1,1);bpy.context.object.data.materials.append(m)
    for i in range(7):a=i*.9;tube(v,[(-.16,math.sin(a)*.08,math.cos(a)*.08),(-.32,math.sin(a)*.10,math.cos(a+.4)*.11),(-.44-.03*(i%3),math.sin(a)*.05,math.cos(a+.8)*.13)],[.030,.02,.004],8)
def p_web():
    m=mat('wb',(.62,.60,.62),rough=.6,bump=.1)
    for i in range(16):a=R.uniform(0,6.28);b=a+R.uniform(1.8,4.);tube(m,[(math.cos(a)*.20,math.sin(a)*.1,math.sin(a)*.19),(0,-.12,0),(math.cos(b)*.20,-.05,math.sin(b)*.19)],[.014,.012,.012],6)
    for i in range(6):tube(m,[(-.1,0,(i-2.5)*.05),(-.34,0,(i-2.5)*.07),(-.5,0,(i-2.5)*.05)],[.012,.008,.002],6)
PR=dict(rib=(p_rib,W_),skl=(p_skull,W_),ice=(p_ice,C_),magma=(p_magma,((1,.7,.5),3.6,(.8,.3,.2),1.2)),glob=(p_glob,W_),eye=(p_eye,W_),web=(p_web,C_))
if sys.argv[1]=='shots':
    for n in sys.argv[2:] or PR:R.seed(4);clear();PR[n][0]();lights(*PR[n][1]);shoot('p_'+n,120,80,.5,12)

# ---- the heroes' skills: broken ground, falling stones, the frozen orb
def turned(fn,q):
    """build once, then turn the whole thing"""
    fn();T=Matrix.Rotation(q*.9,4,'X')@Matrix.Rotation(q,4,Vector((.35,.2,1)).normalized())
    for o in list(bpy.context.scene.objects):
        if o.type=='MESH':o.matrix_world=T@o.matrix_world
EARTH=lambda:mat('earth',(.30,.225,.165),rough=.92,bump=1.1,scale=7,dark=.30)
def crag(sd):
    m=EARTH();d=mat('soil',(.115,.078,.052),rough=1,bump=1,scale=12);r=random.Random(sd)
    n=[1,2,3,2][sd%4]
    for i in range(n):
        h=[1.35,1.15,.95][i]*(.92+r.random()*.2);x=[0,.26,-.27][i] if n>1 else 0;le=(x*1.3+r.uniform(-.10,.10));w=.36-.06*i;y=-.05*i;dy=r.uniform(-.05,.12)
        # a slab, wide at the foot, snapped off at a slant
        a=r.uniform(.2,.75);V=[(-w,-.17,-.1),(w,-.15,-.1),(w*.92,.17,-.1),(-w*.9,.16,-.1),(-w*.80+le*.45,-.15,h*.55),(w*.74+le*.45,-.13,h*.52),(w*.66+le*.45,.12,h*.5),(-w*.72+le*.45,.13,h*.56),(-w*.50+le,-.07,h*(.80 if a>.5 else 1.0)),(w*.34+le,-.06,h*(1.0 if a>.5 else .74)),(w*.28+le,.06,h*(.96 if a>.5 else .72)),(-w*.44+le,.07,h*(.78 if a>.5 else .97))]
        V=[(X+r.uniform(-.045,.045)+x,Y+r.uniform(-.03,.03)+y+dy*Z,Z) for X,Y,Z in V];F=[(0,3,2,1),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,9,8),(5,6,10,9),(6,7,11,10),(7,4,8,11),(8,9,10,11)]
        mesh(V,F,m,0,bev=.018,sub=3,disp=.075,dsc=4.5)
        for k in range(2):s=r.uniform(.10,.17);rock(m,(x+le*.5+r.uniform(-w,w)*.8,-.16,h*r.uniform(.2,.6)),(s*1.5,s,s*1.2),sd*7+k+i,(r.random()*3,r.random()*3,0))
    for i in range(13):a=i*.483+r.random()*.3;s=r.uniform(.09,.24);rock(d if i%3 else m,(math.cos(a)*r.uniform(.30,.56),math.sin(a)*.24-.04,s*.12),(s,s*.8,s*.8),sd*20+i,(r.random()*3,r.random()*3,r.random()*3))
def stone(sd):r=random.Random(sd);rock(EARTH(),(0,0,0),(.27+r.random()*.08,.22,.20+r.random()*.09),sd*5+1,(sd,sd*2,sd*3))
def meteor():
    m=mat('met',(.13,.085,.065),rough=.8,bump=1.2,scale=6,crack=(1,.20,.015,5.5,2.9,.062));rock(m,(0,0,0),(1.02,.92,.88),11)
    for i in range(9):a=i*2.4;z=1-2*(i+.5)/9;q=math.sqrt(1-z*z);rock(m,(math.cos(a)*q*.43,math.sin(a)*q*.40,z*.40),(.34,.30,.30),30+i,(i,i*2,i*3))
def orbs():
    c=mat('orbc',(.30,.55,.82),rough=.05,bump=.4,coat=1,scale=3,emit=(.12,.45,1,1.1));s_=mat('orbs',(.55,.82,1.),rough=.05,bump=.25,coat=1,emit=(.18,.55,1,.42))
    rock(c,(0,0,0),(.56,.56,.56),4)
    for i in range(26):
        z=1-2*(i+.5)/26;a=i*2.39996;q=math.sqrt(1-z*z);d=Vector((math.cos(a)*q,math.sin(a)*q,z));l=.42+.16*((i*7)%5)/4*(1 if i%3 else 1.7);spike(s_,d*.18,d*l,.085 if i%3 else .10,6,i,0)
def kite(q):
    """a shield of light: gold rim, pale face, a cross. q: the way it faces"""
    g=mat('kg',(.95,.62,.18),rough=.25,bump=.2,scale=3,dark=.75,metal=.3,coat=.6,emit=(1,.58,.10,.7));w=mat('kw',(.95,.88,.66),rough=.3,bump=.15,scale=2,dark=.8,coat=.8,emit=(1,.78,.36,.45));O=[(0,-.60),(.20,-.40),(.33,-.10),(.37,.22),(.35,.46),(.18,.53),(0,.56),(-.18,.53),(-.35,.46),(-.37,.22),(-.33,-.10),(-.20,-.40)]
    f=lambda X,Z,k,y:(X*k,y+X*X*.9,Z*k);n=len(O);V=[f(X,Z,1,0) for X,Z in O]+[f(X,Z,.84,-.05) for X,Z in O]+[f(X,Z,1,.08) for X,Z in O];F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[(i,2*n+i,2*n+(i+1)%n,(i+1)%n) for i in range(n)]+[tuple(2*n+i for i in range(n))];mesh(V,F,g,0,bev=.012)
    c=[f(X,Z,.84,-.035) for X,Z in O]+[(0,-.075,.0)];mesh(c,[(i,(i+1)%n,n) for i in range(n)],w,0);box(g,(0,-.13,.02),(.085,.07,.86),bev=.012,rough=0);box(g,(0,-.115,.17),(.56,.08,.085),bev=.012,rough=0)
    M=Matrix.Rotation(q,4,'Z')
    for o in list(bpy.context.scene.objects):
        if o.type=='MESH':o.matrix_world=M@o.matrix_world
FIR=((1,.84,.68),5.2,(1,.42,.16),2.4,[((.9,-1.2,.9),40,(1,.36,.08),.4)]);ICE_=((.94,.97,1),4.2,(.35,.62,1),2.6,None)
if sys.argv[1]=='skills':
  if len(sys.argv)<3:
    for i in range(4):R.seed(i);clear();crag(i);lights((1,.88,.74),5.4,(.35,.45,.75),1.2,None);shoot(f'w_crag{i}',170,190,.17,28)
    for i in range(4):R.seed(i);clear();stone(i);lights((1,.88,.74),5.6,(.35,.45,.75),1.2,None);shoot(f'p_rk{i}',60,60,.5,28)
    for i in range(8):R.seed(1);clear();turned(meteor,i*math.pi/4);lights(*FIR);shoot(f'p_met{i}',150,150,.5,20)
    for i in range(8):R.seed(1);clear();turned(orbs,i*math.pi/4);lights(*ICE_);shoot(f'p_orb{i}',150,150,.5,20)
  R.seed(1);clear();turned(meteor,.8)
  for o in list(bpy.context.scene.objects):
      if o.type=='MESH':o.matrix_world=Matrix.Scale(2.7,4)@o.matrix_world
  lights((1,.84,.68),5.2,(1,.42,.16),2.4,[((2.4,-3.2,2.4),290,(1,.36,.08),1.)]);shoot('p_metb',400,400,.5,20)
  for i in range(16):R.seed(1);clear();kite(i*math.pi/8);lights((1,.94,.80),4.4,(1,.62,.22),2.6,None);shoot(f'p_kt{i:02d}',90,130,.5,18)
def gauntlet():
    """the hand of heaven, coming down knuckles first"""
    s=mat('gs',(.80,.80,.84),rough=.34,metal=.30,bump=.35,scale=4,dark=.6,coat=.3);g=mat('gg',(.95,.60,.17),rough=.25,bump=.25,scale=3,dark=.7,metal=.45,coat=.5,emit=(1,.55,.10,.35));h=mat('gh',(.5,.2,.03),bump=0,emit=(1,.50,.09,1.5));d=mat('gd',(.07,.065,.07),rough=.6)
    box(d,(0,.02,.98),(1.36,.74,.86),bev=.16);box(s,(0,.18,1.02),(1.50,.72,.98),bev=.2,rough=.015)
    for i in range(4):
        x=(i-1.5)*.375;k=1-.07*abs(i-1.3);P=[Vector((x,.10,.30)),Vector((x,-.34,.16)),Vector((x,-.64,.34)),Vector((x,-.68,.66*k+.02)),Vector((x,-.46,.90*k)),Vector((x,-.2,.92*k))];tube(d,P,.155,seg=16)
        for a,b,r in((0,1,.205),(2,3,.20),(3,4,.182)):
            A,B=P[a],P[b];q=(B-A);tube(s,[A+q*.02,A+q*.12,A+q*.5,A+q*.9,A+q*1.02],[r*.9,r,r*1.03,r*.97,r*.86],seg=18,disp=.008)
        A,B=P[1],P[2];q=B-A;tube(g,[A+q*.05,A+q*.3,A+q*.7,A+q*.95],[.195,.222,.222,.195],seg=18);spike(g,A+q*.5+Vector((0,-.10,-.10)),A+q*.5+Vector((0,-.34,-.34)),.10,4,i,0)
        A,B=P[3],P[4];tube(g,[A+(B-A)*-.10,A+(B-A)*.10],[.208,.208],seg=18)
    T=[Vector((-.60,-.06,1.44)),Vector((-.72,-.46,1.26)),Vector((-.56,-.80,1.06)),Vector((-.20,-.96,.92)),Vector((.10,-.93,.88))];tube(d,T,.16,seg=16)
    for a,b,r in((0,1,.23),(1,2,.215),(2,3,.205)):A,B=T[a],T[b];q=B-A;tube(s,[A+q*.05,A+q*.2,A+q*.5,A+q*.85,A+q*1.0],[r*.88,r,r*1.03,r,r*.88],seg=18,disp=.008)
    A,B=T[3],T[4];tube(s,[A,A+(B-A)*.5,B,B+(B-A)*.18],[.20,.195,.16,.06],seg=18);tube(g,[A+(B-A)*-.1,A+(B-A)*.12],[.222,.222],seg=18)
    # the wrist and the flared cuff
    tube(d,[(0,.1,1.3),(0,.1,1.8)],.60,seg=32,flat=.72)
    for i,(z,r) in enumerate(((1.46,.70),(1.62,.665),(1.78,.65))):tube(s,[(0,.1,z-.07),(0,.1,z),(0,.1,z+.10)],[r*.95,r,r*.93],seg=36,flat=.74)
    tube(g,[(0,.1,1.84),(0,.1,1.90),(0,.1,1.98)],[.67,.71,.68],seg=36,flat=.76);tube(s,[(0,.1,1.94),(0,.1,2.2),(0,.1,2.6),(0,.1,2.95)],[.64,.72,.88,1.02],seg=40,flat=.80,disp=.012);tube(g,[(0,.1,2.88),(0,.1,2.95),(0,.1,3.04),(0,.1,3.08)],[1.02,1.07,1.07,1.02],seg=40,flat=.80);tube(h,[(0,.1,3.07),(0,.1,3.10)],[.93,.93],seg=40,flat=.80)
    for i in range(9):
        a=math.pi*(1.06+.11*i);f=lambda z,r:(math.cos(a)*r,.1+math.sin(a)*r*.80,z)
        if i!=4:tube(g,[f(1.98,.67),f(2.2,.74),f(2.6,.895),f(2.92,1.03)],.026,seg=8)
        rock(g,f(2.98,1.07),(.09,.09,.09),i)
    # the cross on it, burning
    f=lambda x,z,r:(x,.1-.80*math.sqrt(max(0,r*r-x*x))-.03,z)
    box(g,(0,-.62,2.46),(.20,.12,.80),(-.22,0,0),bev=.03,rough=0);box(g,(0,-.64,2.58),(.60,.12,.20),(-.22,0,0),bev=.03,rough=0);box(h,(0,-.69,2.46),(.09,.10,.68),(-.22,0,0),bev=.02,rough=0);box(h,(0,-.71,2.58),(.48,.10,.09),(-.22,0,0),bev=.02,rough=0)
if sys.argv[1]=='fist':clear();gauntlet();lights((1,.94,.82),4.6,(1,.62,.22),2.2,[((-1.6,-2.2,.2),60,(1,.6,.2),.6)]);shoot('w_fist',250,400,.14,14)
def brand():
    """the mark of Judgment: a sword of gold laid over a halo, with wings"""
    g=mat('gg',(.95,.60,.17),rough=.25,bump=.25,scale=3,dark=.7,metal=.45,coat=.5,emit=(1,.50,.09,.55));h=mat('gh',(.6,.24,.03),bump=0,emit=(1,.40,.05,1.3));w=mat('gw',(.88,.82,.66),rough=.45,bump=.4,emit=(1,.6,.2,.12))
    P=[(.34*math.cos(i*math.pi/14),.03,.12+.34*math.sin(i*math.pi/14)) for i in range(29)];tube(g,P,.032,seg=10)
    for i in range(12):a=i*math.pi/6;spike(g,(.36*math.cos(a),.03,.12+.36*math.sin(a)),(.36*math.cos(a)*(1.42 if i%3 else 1.62),.03,.12+.36*math.sin(a)*(1.42 if i%3 else 1.62)),.035,4,i,0)
    vs=[(-.075,0,.12),(0,-.05,.12),(.075,0,.12),(0,.05,.12),(-.06,0,-.52),(0,-.045,-.52),(.06,0,-.52),(0,.045,-.52),(0,0,-.80)];mesh(vs,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,8),(5,6,8),(6,7,8),(7,4,8),(0,3,2,1)],h);tube(g,[(-.24,-.03,.16),(0,-.05,.13),(.24,-.03,.16)],[.03,.045,.03],seg=10);tube(g,[(0,-.03,.14),(0,-.03,.42)],.032,seg=10);rock(g,(0,-.03,.47),(.11,.11,.11),2)
    for k in(-1,1):
        for i in range(6):a=.10+i*.20;l=.62-.055*i;b=Vector((k*.10,-.01,.16+.02*i));t=b+Vector((k*math.cos(a)*l,.05,math.sin(a)*l));m=(b+t)/2+Vector((k*.03,-.02,-.07));tube(w,[b,m,t],[.03,.055,.006],seg=8,flat=.35)
if sys.argv[1]=='brand':clear();brand();lights((1,.94,.82),4.6,(1,.62,.22),2.2,None);shoot('p_brand',190,190,.5,6)
def judge():
    """the sword of Judgment, standing where it fell: a blade of light, a hilt of gold"""
    g=mat('gg',(.95,.60,.17),rough=.25,bump=.25,scale=3,dark=.7,metal=.45,coat=.5,emit=(1,.50,.09,.45));h=mat('gh',(.85,.72,.48),rough=.15,bump=.15,scale=3,dark=.7,coat=1,emit=(1,.62,.22,.75));c=mat('gc',(.6,.24,.03),bump=0,emit=(1,.42,.05,1.5));w=mat('gw',(.88,.82,.66),rough=.45,bump=.4,emit=(1,.6,.2,.12));l=mat('gl',(.10,.05,.03));d=mat('dirt',(.12,.095,.07))
    vs=[(-.17,0,1.72),(0,-.075,1.72),(.17,0,1.72),(0,.075,1.72),(-.135,0,.10),(0,-.062,.10),(.135,0,.10),(0,.062,.10),(0,0,-.35)];mesh(vs,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,8),(5,6,8),(6,7,8),(7,4,8),(0,3,2,1)],h)
    box(c,(0,-.075,1.05),(.050,.03,1.05),bev=.01,rough=0);tube(g,[(-.52,-.02,1.86),(-.28,-.03,1.74),(0,-.03,1.76),(.28,-.03,1.74),(.52,-.02,1.86)],[.045,.062,.10,.062,.045],seg=12);rock(c,(0,-.12,1.77),(.13,.09,.13),2)
    for k in(-1,1):
        rock(g,(k*.54,-.02,1.88),(.13,.13,.13),3)
        for i in range(5):a=.35+i*.22;L=.62-.07*i;b=Vector((k*.12,.01,1.80+.03*i));t=b+Vector((k*math.cos(a)*L,.06,math.sin(a)*L));tube(w,[b,(b+t)/2+Vector((k*.03,-.02,-.07)),t],[.035,.062,.006],seg=8,flat=.35)
    tube(l,[(0,-.02,1.80),(0,-.02,2.22)],.052,seg=12)
    for i in range(5):tube(g,[(0,-.02,1.86+.08*i),(0,-.02,1.875+.08*i)],[.060,.060],seg=12)
    rock(g,(0,-.02,2.30),(.20,.18,.20),5);rock(c,(0,-.11,2.30),(.08,.06,.08),6)
    for i in range(17):a=i*2.4;q=.20+.022*(i%9);s=.10+.014*(i*7%9);rock(d,(math.cos(a)*q*1.35,math.sin(a)*q*.8,s*.25),(s,s,s*.85),i)
if sys.argv[1]=='judge':clear();judge();lights((1,.94,.82),4.6,(1,.62,.22),2.2,None);shoot('w_judge',170,310,.14,16)
