# who they are. Sizes are in heads
BG=dict(elder=(84,58,38),guard=(44,54,78),elsbeth=(50,62,44),wren=(82,60,34),odo=(52,58,54),joss=(80,56,38),tobin=(60,70,46),sexton=(26,70,56),brynja=(92,52,32),sigge=(46,58,76),hask=(74,60,48),runa=(40,56,80),eyvind=(44,52,74),inga=(56,66,88))
PALE,FAIR,TAN,RUDDY=(.58,.36,.27),(.53,.31,.21),(.40,.215,.13),(.52,.27,.18)
BLUE,GREEN,BROWN,GREY=(.10,.20,.34),(.10,.20,.11),(.12,.055,.02),(.17,.2,.22)
def base(rnd,tone,iris,flush=.35,look=None,cut=None,rough=.0,**k):
    A=shape(**k);h=Head(A);o=skin(h,tone,flush,k.get('old',0));old=k.get('old',0)
    c=dict(old=old,frown=.6*old+.15);c.update(cut or{});carve(h,o,lines(mz=h.mouth,**c),rough or .0035*old);eyes(h,iris,look or(17,-2));return h
def hm(c,k=.45):return mat('hair',c,rough=.42,vscale=14,col2=[q*k for q in c],spec=.5)
def wool(c,b=.5):return mat('wool',c,rough=.95,bump=(14,b),var=.45)
LEATHER=lambda c=(.10,.055,.03):mat('leather',c,rough=.55,bump=(7,.35),var=.5,spec=.45)
STEEL=lambda:mat('steel',(.42,.43,.46),rough=.34,metal=1,bump=(5,.18),var=.5,vscale=9)
OLDM={'*cheek/cheek-inner-decr':.7,'*cheek/cheek-bones-incr':.5,'*eyes/eye-bag-incr':.6}
# bones that make a man of the road and not a boy: a brow that overhangs, a long face, a real nose
MAN={'forehead/forehead-scale-vert-decr':.55,'forehead/forehead-nubian-decr':.3,'eyebrows/eyebrows-trans-forward':.8,'eyebrows/eyebrows-trans-down':.45,'*eyes/eye-push2-in':.35,'*eyes/eye-push1-in':.35,'nose/nose-scale-vert-incr':.5,'nose/nose-scale-depth-incr':.55,'nose/nose-hump-incr':.5,'chin/chin-height-incr':.45,'chin/chin-prominent-incr':.5,'chin/chin-width-incr':.35,'*cheek/cheek-bones-incr':.7,'*cheek/cheek-inner-decr':.6,'*cheek/cheek-volume-decr':.4,'head/head-rectangular':.55,'head/head-scale-vert-incr':.25,'mouth/mouth-scale-horiz-incr':.3}
WOM={'forehead/forehead-scale-vert-decr':.45,'eyebrows/eyebrows-trans-forward':.25,'*eyes/eye-scale-incr':.25,'*cheek/cheek-bones-incr':.5,'chin/chin-height-incr':.2,'nose/nose-scale-vert-incr':.2,'mouth/mouth-lowerlip-volume-incr':.4}
KID=dict(old=0.,frown=0.,crow=0.,soft=.04)
def man(**k):d=dict(MAN);d.update(k.pop('m',{}));return d
def elder(r):# Father Aldous
    h=base(r,(.47,.27,.185),GREY,.45,old=1.,cut=dict(frown=.85,old=1.2),mods=man(m={'nose/nose-hump-incr':.9,'nose/nose-point-down':.6,'nose/nose-scale-vert-incr':.8,'*eyes/eye-bag-incr':.8,'*cheek/cheek-inner-decr':1.}))
    w=hm((.70,.68,.63),.5);hair(h,dict(len=.62,front=40,bald=1,fall=.55,vol=.6,wild=.3),w,r);beard(h,dict(len=.50,wave=.5),w,r);brows(h,w,r,1.6,.6)
    c=wool((.12,.085,.06));hood(h,c,open_=66,off=.12,fold=.06,peak=.22,fwd=.10);cloth(h,c,.07,fold=.09);collar(h,wool((.19,.13,.09)),.25,.48,-.56,-.86,fold=.08,seed=4,rolls=1.5);shoot(h,'elder',WARM,dy=-.17)
def guard(r):# Ser Bram
    h=base(r,TAN,BLUE,old=.45,mods=man(m={'nose/nose-hump-incr':.5,'chin/chin-width-incr':.6,'chin/chin-prominent-incr':.4,'*cheek/cheek-inner-decr':.4,'head/head-square':.5,'*eyes/eye-bag-incr':.4}))
    w=hm((.16,.09,.05));beard(h,dict(len=.13,wave=.25),w,r);brows(h,w,r,1.0,1)
    helm(h);cloth(h,STEEL(),.09,fold=.02);collar(h,mail(),.25,.44,-.42,-.72,fold=.03);cloth(h,wool((.06,.09,.20)),.12,lo=-1.15,fold=.08,seed=3);shoot(h,'guard',WARM,dy=-.1)
def helm(h,nasal=1,brim=22):
    """an open helmet: a dome with a brow band and a nose guard, over mail"""
    H=h.H;vs=[];fs=[];A=60;K=18;m=STEEL();b=mat('band',(.30,.20,.09),rough=.4,metal=1,var=.4)
    def at(az,el,off):
        p,n,d=h.ray(az,el);a=math.radians(az);e=math.radians(el);d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)));R=((p-h.c).length if p else H*.5);return h.c+d*(R+H*off)
    lo=lambda az:np.interp(abs(az),[0,60,95,180],[brim,brim-4,2,-24])
    for k in range(K+1):
        for i in range(A):az=-180+i*360/A;el=lo(az)+(88-lo(az))*k/K;q=at(az,el,.085+.05*smoothstep(50,90,el));vs.append(q)
    for k in range(K):
        for i in range(A):j=(i+1)%A;fs.append([k*A+i,k*A+j,(k+1)*A+j,(k+1)*A+i])
    add('helm',vs,fs,m,sub=1,thick=H*.02)
    vs=[];fs=[]
    for i in range(A):
        az=-180+i*360/A
        for dz,o in((-1.5,.105),(5.5,.105)):vs.append(at(az,lo(az)+dz,o))
    for i in range(A):j=(i+1)%A;fs.append([i*2,j*2,j*2+1,i*2+1])
    add('band',vs,fs,b,sub=1,thick=H*.03)
    vs=[];fs=[]
    for i in range(A*2):# the ridge
        t=i/(A*2-1);el=brim+t*(180-brim-10);az=0 if el<=90 else 180
        for s in(-1,1):q=at(az,el if el<=90 else 180-el,.115+.05*smoothstep(50,90,min(el,180-el)));q.x+=s*H*.018;vs.append(q)
    for i in range(A*2-1):fs.append([i*2,i*2+1,i*2+3,i*2+2])
    add('ridge',vs,fs,b,sub=1,thick=H*.02)
    if nasal:
        n=h.nose;top=at(0,brim+2,.1);P=[(top,.03),(Vector((0,n.y-.02*H,(top.z+n.z)/2+.05*H)),.034),(Vector((0,n.y-.055*H,n.z+.02*H)),.05)];vs=[];fs=[]
        for q,w in P:vs+=[q+Vector((-w*H,.02*H,0)),q+Vector((0,-.012*H,0)),q+Vector((w*H,.02*H,0))]
        for k in(0,1):fs+=[[k*3,k*3+1,k*3+4,k*3+3],[k*3+1,k*3+2,k*3+5,k*3+4]]
        add('nasal',vs,fs,m,sub=1,thick=H*.018)
    hood(h,mail(),open_=54,off=.045,peak=0,fold=.008,fwd=.0)
def mail():
    m=mat('mail',(.30,.31,.34),rough=.42,metal=.9,var=.5);n=m.node_tree.nodes;L=m.node_tree.links;v=n.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=17;tx=n.new('ShaderNodeTexCoord');L.new(tx.outputs['Object'],v.inputs['Vector']);b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=1;b.inputs['Distance'].default_value=.12;b.invert=True;L.new(v.outputs['Distance'],b.inputs['Height']);L.new(b.outputs['Normal'],n['Principled BSDF'].inputs['Normal']);return m
def elsbeth(r):# Tobin's mother
    h=base(r,FAIR,GREEN,.5,sex='female',old=.22,cut=dict(frown=.12,soft=.2,old=.3),mods={**WOM,'*eyes/eye-bag-incr':.7,'mouth/mouth-angles-down':.6,'eyebrows/eyebrows-angle-up':.5,'*cheek/cheek-inner-decr':.4})
    w=hm((.20,.085,.035));hair(h,dict(len=.75,front=33,wild=.4,fall=.5,vol=.8,curl=.1),w,r);brows(h,w,r,.7);hood(h,wool((.13,.15,.09)),open_=60,off=.12,fold=.055,fwd=.08);collar(h,wool((.16,.13,.09)),.2,.4,-.46,-.72,fold=.07);cloth(h,wool((.07,.10,.06)),.05);shoot(h,'elsbeth',WARM)
def wren(r):
    h=base(r,RUDDY,BROWN,.6,sex='female',cut=dict(soft=.10,frown=0,crow=0),mods={**WOM,'head/head-round':.4,'mouth/mouth-angles-up':.5,'nose/nose-point-up':.6,'*cheek/cheek-volume-incr':.4})
    w=hm((.42,.22,.07));hair(h,dict(len=.62,front=32,wild=.8,fall=.42,vol=1.1,curl=.35),w,r);brows(h,w,r,.8);collar(h,wool((.26,.17,.08)),.2,.42,-.46,-.74,fold=.07,rolls=1.4);cloth(h,wool((.16,.09,.05)),.05);shoot(h,'wren',WARM)
def odo(r):# gaunt, long-faced
    h=base(r,PALE,GREY,.25,old=.3,weight='min',mods=man(m={'head/head-rectangular':.6,'nose/nose-scale-vert-incr':.6,'*cheek/cheek-inner-decr':.8,'*eyes/eye-bag-incr':.8,'chin/chin-height-incr':.4}))
    w=hm((.05,.04,.035));hair(h,dict(len=.5,front=31,wild=.3,fall=.6,vol=.4),w,r);beard(h,dict(len=.06,stubble=1),w,r);brows(h,w,r,.8);collar(h,wool((.07,.075,.075)),.22,.42,-.44,-.76,fold=.07);cloth(h,wool((.09,.085,.075)),.06);shoot(h,'odo',WARM)
def joss(r):# the carter
    h=base(r,TAN,BROWN,.6,old=.35,weight='max',mods=man(m={'head/head-square':.4,'nose/nose-volume-incr':.6,'nose/nose-scale-horiz-incr':.4,'mouth/mouth-angles-up':.3}))
    w=hm((.17,.08,.03));beard(h,dict(len=.21,wave=.6),w,r);hair(h,dict(len=.34,front=31,wild=.5,vol=.8),w,r);brows(h,w,r,1.0);cap(h,wool((.13,.12,.11)));collar(h,wool((.20,.09,.05)),.22,.42,-.46,-.74,fold=.08,rolls=1.5);cloth(h,LEATHER(),.07);shoot(h,'joss',WARM)
def cap(h,m,off=.1,brim=26,seed=2,fold=.045,slump=.12):
    H=h.H;vs=[];fs=[];A=48;K=14
    for k in range(K+1):
        for i in range(A):
            az=-180+i*360/A;lo=np.interp(abs(az),[0,70,110,180],[brim,brim-8,4,-14]);el=lo+(88-lo)*k/K;p,n,d=h.ray(az,el);u=k/K;c=MN.noise(Vector((d.x*2+seed,d.y*2,d.z*2)));bulge=.05*math.sin(min(1,u*3)*math.pi)*(1 if u<.33 else 0);q=p+d*H*(off+bulge+fold*c+slump*.4*u);q.x+=slump*H*u*u*.7;vs.append(q)
    for k in range(K):
        for i in range(A):j=(i+1)%A;fs.append([k*A+i,k*A+j,(k+1)*A+j,(k+1)*A+i])
    return add('cap',vs,fs,m,sub=1,thick=H*.03)
def furcap(h,m,r,brim=30,n=7000,ln=.11):
    H=h.H;L=[];under=mat('u',(.05,.035,.025),rough=1);cap(h,under,off=.06,brim=brim,slump=0,fold=.02)
    for _ in range(n):
        az=r.uniform(-180,180);lo=np.interp(abs(az),[0,70,110,180],[brim-2,brim-10,-4,-22]);el=math.degrees(math.asin(r.uniform(math.sin(math.radians(lo)),1)));p,nn,d=h.ray(az,el)
        if not p:continue
        cl=MN.noise_vector(p*6/H)*.8;v=(d+cl+Vector((0,0,.35 if el<lo+16 else -.2))).normalized();q=p+d*H*.07;P=[q.copy()]
        for i in range(5):v=(v+Vector((0,0,-.2))+cl*.1);v.normalize();q=q+v*H*ln*r.uniform(.8,1.1)/5;P.append(q.copy())
        L.append((P,r.uniform(.6,1.2)))
    strands('furcap',L,m,H*.0046)
def tobin(r):# a boy of nine
    h=base(r,FAIR,BLUE,.6,child=.9,cut=KID,mods={'mouth/mouth-angles-up':.4,'nose/nose-point-up':.4})
    w=hm((.30,.14,.05));hair(h,dict(len=.34,front=30,wild=.95,vol=1.1,curl=.2,fall=.3),w,r);brows(h,w,r,.6);collar(h,wool((.12,.14,.08)),.2,.4,-.44,-.7,fold=.07);cloth(h,wool((.10,.08,.05)),.05);shoot(h,'tobin',WARM)
def pelt(h,c,r,**k):furry(h,hm(c,.35),r,**k)
FURB,FURG,FURW=(.17,.105,.06),(.24,.22,.20),(.46,.40,.32)
def brynja(r):# the smith
    h=base(r,FAIR,BLUE,.55,sex='female',old=.05,cut=dict(soft=.10,frown=.12),muscle='average',mods={**WOM,'head/head-oval':.4,'chin/chin-width-decr':.3,'eyebrows/eyebrows-angle-down':.35,'mouth/mouth-upperlip-volume-incr':.4,'*cheek/cheek-bones-incr':.6})
    w=hm((.62,.15,.035));hair(h,dict(len=.85,front=33,wild=.45,fall=.5,vol=.8,curl=.18),w,r);brows(h,w,r,1.);pelt(h,FURB,r);cloth(h,LEATHER(),.05);shoot(h,'brynja',WARM)
def sigge(r):# one eye, a long white beard
    h=base(r,RUDDY,BLUE,.6,old=.95,mods=man(m={'forehead/forehead-scale-vert-decr':.12,**OLDM,'nose/nose-hump-incr':.8,'nose/nose-volume-incr':.4,'head/head-square':.4}))
    w=hm((.70,.69,.68),.5);hair(h,dict(len=.72,bald=1,front=44,vol=.9,wild=.5),w,r);beard(h,dict(len=.54,wave=.6,part=.25),w,r);brows(h,w,r,1.7);patch(h);pelt(h,FURG,r);cloth(h,LEATHER(),.05);shoot(h,'sigge',COLD,dy=-.15)
def patch(h):
    H=h.H;m=mat('patch',(.018,.014,.012),rough=.6);e=h.er if h.er.x<h.el.x else h.el;e=h.el if h.el.x>0 else h.er
    vs=[];fs=[];A=20
    for k in range(5):
        for i in range(A):a=i*2*math.pi/A;q=Vector((e.x+math.cos(a)*H*.105*k/4,h.eye.y-H,e.z+.012*H+math.sin(a)*H*.085*k/4));p,n,j,t=h.bvh.ray_cast(q,Vector((0,1,0)));y=min(p.y if p else e.y,e.y-h.erad*.9+ .1*H*(k/4)**2*.55);vs.append(Vector((q.x,y-H*.03,q.z)))
    for k in range(4):
        for i in range(A):j=(i+1)%A;fs.append([k*A+i,k*A+j,(k+1)*A+j,(k+1)*A+i])
    add('patch',vs,fs,m,sub=1,thick=H*.012)
    vs=[];fs=[];N=64
    for i in range(N):# the strap goes right round, higher on the far side
        az=-180+i*360/N;el=8+16*math.cos(math.radians(az+70))
        for d_ in(-1.6,1.6):
            p,n,d=h.ray(az,el+d_);vs.append(p+d*H*.018)
    for i in range(N):j=(i+1)%N;fs.append([i*2,j*2,j*2+1,i*2+1])
    add('strap',vs,fs,m,sub=1,thick=H*.012)
def hask(r):# the trapper
    h=base(r,TAN,BROWN,.55,old=.2,muscle='max',weight='max',mods=man(m={'head/head-square':.6,'nose/nose-hump-incr':.4,'nose/nose-scale-horiz-incr':.5,'eyebrows/eyebrows-angle-down':.4}))
    w=hm((.055,.032,.02));hair(h,dict(len=.5,front=28,wild=.5,vol=.7),w,r);beard(h,dict(len=.32,wave=.7),w,r);brows(h,w,r,1.15,1);furcap(h,hm(FURB,.35),r);pelt(h,FURB,r);cloth(h,LEATHER(),.05);shoot(h,'hask',COLD)
def runa(r):# the bone-reader
    h=base(r,PALE,(.30,.38,.44),.2,sex='female',old=.75,mods={**WOM,'*cheek/cheek-bones-incr':.8,'*cheek/cheek-inner-decr':.6,'nose/nose-hump-incr':.5,'nose/nose-point-down':.4})
    w=hm((.55,.54,.55),.45);hair(h,dict(len=.95,front=44,wild=.35,fall=.6,vol=.5),w,r);brows(h,w,r,.7);marks(h);c=wool((.17,.045,.05));hood(h,c,open_=56,off=.13,fold=.06,peak=.24,fwd=.14);antlers(h);collar(h,c,.24,.5,-.5,-.85,fold=.08,rolls=1.4);cloth(h,wool((.10,.03,.035)),.06);shoot(h,'runa',COLD,zoom=.86,dy=.06)
def marks(h):
    """three lines of ash from lip to chin and one across the eyes"""
    H=h.H;m=mat('ash',(.02,.025,.045),rough=.9);L=[]
    for x in(-.045,0,.045):
        P=[]
        for i in range(8):
            z=h.eye.z+H*(h.mouth-.035-.105*i/7);p,n,j,t=h.bvh.ray_cast(Vector((x*H,h.eye.y-H,z)),Vector((0,1,0)))
            if p:P.append(p+n*.004)
        L.append((P,1))
    strands('ash',L,m,H*.007)
def antlers(h):
    H=h.H;m=mat('horn',(.50,.42,.30),rough=.6,bump=(8,.4),var=.5);L=[]
    for s in(-1,1):
        b=h.c+Vector((s*.27*H,.02*H,.5*H));main=[b+Vector((s*H*.42*math.sin(t*1.5),.05*H*t,H*.62*t)) for t in np.linspace(0,1,10)];L.append((main,1.))
        for k,q,l in((3,.24,.2),(5,.32,.24),(7,.2,.2)):p=main[k];L.append(([p,p+Vector((-s*.03*H,-.1*H,l*.5*H)),p+Vector((-s*.02*H*0,-.12*H,l*H))],.7))
    c=strands('antler',L,m,H*.03);c.data.bevel_resolution=3
def eyvind(r):# the northern watchman
    h=base(r,RUDDY,GREY,.6,old=.7,mods=man(m={**OLDM,'nose/nose-scale-vert-incr':.4,'head/head-rectangular':.4}))
    w=hm((.42,.40,.38),.45);beard(h,dict(len=.30,wave=.5,part=.3),w,r);brows(h,w,r,1.6,1);helm(h);pelt(h,FURW,r);cloth(h,mail(),.05,fold=.02);shoot(h,'eyvind',COLD,dy=-.12)
def inga(r):# a girl of ten
    h=base(r,PALE,BLUE,.9,sex='female',child=.85,cut=KID,mods={'mouth/mouth-angles-up':.7,'*cheek/cheek-volume-incr':.4,'nose/nose-point-up':.5})
    w=hm((.70,.50,.22),.5);hair(h,dict(len=.8,front=30,wild=.35,fall=.6,vol=.6),w,r);brows(h,w,r,.6);furcap(h,hm(FURW,.4),r,brim=30);pelt(h,FURW,r);cloth(h,wool((.10,.13,.2)),.05);shoot(h,'inga',COLD)
def sexton(r):# Malgrim: a priest with the eyes of what he dug up
    h=base(r,(.33,.33,.27),(.10,.75,.50),.1,old=1.,weight='min',mods=man(m={**OLDM,'*cheek/cheek-inner-decr':1.2,'*cheek/cheek-bones-incr':1.,'nose/nose-hump-incr':.8,'nose/nose-scale-vert-incr':.5,'eyebrows/eyebrows-angle-down':.8,'mouth/mouth-angles-down':.8}))
    w=hm((.30,.30,.26),.35);hair(h,dict(len=.9,bald=1,front=44,vol=.3,fall=.7,wild=.4,n=2600),w,r);beard(h,dict(len=.44,wave=.35,hairs=22),w,r);brows(h,w,r,.8,1);c=wool((.05,.042,.038));hood(h,c,open_=52,off=.14,fold=.07,peak=.34,fwd=.22);collar(h,wool((.10,.02,.022)),.24,.5,-.5,-.85,fold=.08);cloth(h,c,.06)
    shoot(h,'sexton',[((1.2,-1.7,-1.1),26,(.35,1,.72),.6),((-1.9,.9,1.2),50,(.5,.62,1),1.1),((1.7,-1.3,.6),24,(1,.78,.55),.8)])
PEOPLE=dict(elder=elder,guard=guard,elsbeth=elsbeth,wren=wren,odo=odo,joss=joss,tobin=tobin,sexton=sexton,brynja=brynja,sigge=sigge,hask=hask,runa=runa,eyvind=eyvind,inga=inga)
def alch(r):# Doctor Quill
    h=base(r,PALE,GREEN,.5,old=.85,weight='min',mods=man(m={'forehead/forehead-scale-vert-decr':.12,'chin/chin-width-incr':0.,**OLDM,'nose/nose-point-up':.4,'nose/nose-scale-vert-incr':.5,'mouth/mouth-angles-up':.8,'eyebrows/eyebrows-angle-up':.7,'chin/chin-prominent-incr':.4}))
    w=hm((.72,.71,.68),.5);hair(h,dict(len=.40,front=42,wild=.75,vol=1.5,lift=1.1,fall=.12,curl=.12,bald=1,w=.0050),w,r);beard(h,dict(len=.17,wave=.3,width=.72,curl=.25),w,r);brows(h,w,r,1.5);specs(h);c=wool((.13,.05,.16));collar(h,wool((.08,.13,.05)),.23,.42,-.44,-.72,fold=.08,rolls=1.6);cloth(h,c,.07,fold=.08)
    shoot(h,'alch',[((1.6,-1.5,-.7),13,(.45,1,.25),.6),((1.9,-1.2,.9),50,(1,.66,.4),.6),((-1.8,1.,1.1),70,(.6,.45,1),.9)])
def specs(h):
    H=h.H;m=mat('rim',(.45,.30,.10),rough=.3,metal=1);L=[];y=h.nose.y+.02*H
    for e in(h.el,h.er):L.append(([Vector((e.x*1.06+math.cos(t)*.105*H,y+.03*H,e.z-.01*H+math.sin(t)*.10*H)) for t in np.linspace(0,6.283,33)],1))
    a,b=sorted((h.el,h.er),key=lambda e:e.x);L.append(([Vector((a.x*1.06+.105*H,y+.03*H,a.z)),Vector((0,y,a.z+.02*H)),Vector((b.x*1.06-.105*H,y+.03*H,b.z))],1))
    c=strands('rim',L,m,H*.012);c.data.bevel_resolution=2
    for s in c.data.splines:
        for q in s.points:q.radius=1
    g=bpy.data.materials.new('glass');g.use_nodes=True;b=g.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(.5,1,.45,1);b.inputs['Alpha'].default_value=.12;b.inputs['Roughness'].default_value=.05
    for e in(h.el,h.er):vs=[Vector((e.x*1.06+math.cos(t)*.10*H,y+.03*H,e.z-.01*H+math.sin(t)*.095*H)) for t in np.linspace(0,6.283,24,endpoint=False)];add('glass',vs,[list(range(24))],g)
PEOPLE['alch']=alch;BG['alch']=(52,74,40)
