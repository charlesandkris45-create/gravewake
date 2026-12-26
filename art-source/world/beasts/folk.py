# the people of Quenchwell and Lastlight: they stand where they stand, breathe, and look about. six pictures, eight sides
if WHO.startswith('f_'):
    C_=lambda n,c,**k:mat(n,(tuple(v*.28 for v in c),c),**{**dict(rough=.9,scale=12,bump=1.),**k})
    SKN={'f_marga':(.62,.36,.24),'f_voss':(.50,.31,.22),'f_pim':(.55,.36,.26),'f_senna':(.34,.19,.12),'f_tolly':(.66,.42,.31),'f_ysolde':(.60,.52,.50),'f_oswin':(.42,.50,.62),'f_penny':(.52,.46,.48)}.get(WHO,(.5,.35,.25))
    SK=mat('sk',(tuple(v*.45 for v in SKN),SKN),rough=.6,scale=9,bump=.4,sss=.05);DK=mat('dk',((.004,.003,.004),(.012,.009,.010)));IR=mat('ir',((.045,.040,.040),(.30,.27,.26)),rough=.45,metal=.75,scale=11,bump=1.);WD=mat('wd',((.040,.022,.012),(.20,.115,.060)),scale=11);LE=C_('le',(.21,.105,.055),rough=.7);BO=mat('bo',((.10,.075,.05),(.60,.50,.37)),rough=.6,scale=11,bump=1.2);GL=mat('gl',((1,.5,.12),(1,.7,.25)),emit=(1,.50,.12,6),bump=0);EY=mat('ey',((.5,.8,1),(.6,.9,1)),emit=(.45,.75,1,5),bump=0);WH=mat('wh',((.35,.34,.33),(.70,.68,.64)),scale=9);GD=mat('gd',((.20,.12,.02),(.85,.58,.18)),rough=.35,metal=.8,scale=9)
for n in('marga','voss','pim','senna','tolly','ysolde','nails','oswin','penny','lull'):ANIM['f_'+n]=[('idle',6)];LIGHT['f_'+n]=(((1,.88,.76),4.8),((.55,.60,1),1.6) if n in('ysolde','nails','oswin','penny','lull') else ((1,.44,.20),1.9),None,84,210,240,.13)
def head(M,m,r=1.,beard=None,hair=None,long=0,bun=0,old=0):
    k=r;blob(M,m,(0,.005,.115*k),(.098*k,.118*k,.128*k),1);blob(M,m,(0,.035,.045*k),(.074*k,.082*k,.068*k),2);horn(M,m,(0,.105*k,.105*k),(0,.155*k,.070*k),.026*k,1,s=6,n=4);[blob(M,DK,(x*.040*k,.108*k,.118*k),(.017*k,.012*k,.012*k),3) for x in(-1,1)];limb(M,hair or m,[(-.066*k,.100*k,.142*k),(0,.118*k,.146*k),(.066*k,.100*k,.142*k)],[.012*k]*3,4,s=5);blob(M,DK,(0,.108*k,.040*k),(.030*k,.010*k,.005*k),5);[blob(M,m,(x*.098*k,0,.105*k),(.016*k,.026*k,.034*k),6) for x in(-1,1)]
    if hair:
        blob(M,hair,(0,-.022,.150*k),(.112*k,.120*k,.110*k),7,lump=.14)
        if long:[limb(M,hair,[(x*.08,-.04,.18),(x*.11,-.03,.02),(x*.105,.0,-.12-long)],[.045,.045,.015],8+int(x*3),s=7) for x in(-1,-.5,.5,1)]
        if bun:blob(M,hair,(0,-.145,.17),(.058,.058,.058),9,lump=.1)
    if beard:
        for j in range(9):x=(j-4)*.020;limb(M,beard,[(x,.085-abs(x)*.5,.035),(x*1.1,.115-abs(x)*.5,-.02),(x*.7,.105,-.10-old*.10*(1-abs(j-4)/5))],[.026,.026,.006],j,s=6)
def folk(f):
    w=2*pi*f/6;s,c=math.sin(w),math.cos(w);E=np.eye(4);N=WHO[2:];lk=dict(marga=8,voss=5,pim=14,senna=6,tolly=16,ysolde=5,nails=10,oswin=4,penny=7,lull=11)[N];small={'tolly':.76,'pim':.90,'penny':.95,'voss':1.06,'nails':1.03,'lull':1.12}.get(N,1.)
    D=dict(neck=.60,ny=.03,shw=.205,shz=.53,ua=.31,fa=.29,abd=9,elb=16,hw=.09,th=.42,sh=.44,spr=4,hf=2,kn=4,lean={'pim':20,'nails':10,'penny':6}.get(N,2),ank=.05);q=dict(bob=-.006*s,lean=1.4*s,look=lk*math.sin(w+.6),nod=2*c,arr=2*s,arl=-2*s)
    P=dict(marga=dict(arr=26,elr=52,arl=-6),voss=dict(arr=40,elr=34,abr=10),pim=dict(arr=34,elr=44,arl=24,ell=40),senna=dict(arr=34,elr=70,arl=34,ell=70,abr=-8,abl=-8),tolly=dict(arr=16,arl=16,elr=8,ell=8,abr=-4),ysolde=dict(arr=52,elr=44,abr=6,arl=8),nails=dict(arr=22,elr=60,arl=6),oswin=dict(arr=40,elr=62,arl=40,ell=62,abr=-14,abl=-14),penny=dict(arr=36,elr=66,arl=20,ell=50),lull=dict(arr=30,elr=62,arl=12,ell=30))[N]
    for k,v in P.items():q[k]=q.get(k,0)+v
    B=rig(q,D);B={k:np.diag([small]*3+[1])@v for k,v in B.items()};S=B['tor'];H=B['hip'];M=B['head'];bone=N=='nails'
    col=dict(marga=((.10,.125,.16),(.26,.13,.07)),voss=((.10,.035,.03),(.16,.15,.15)),pim=((.24,.17,.09),(.16,.11,.07)),senna=((.12,.17,.13),(.30,.24,.15)),tolly=((.30,.22,.13),(.18,.12,.08)),ysolde=((.50,.47,.52),(.26,.22,.36)),nails=((.09,.08,.10),(.13,.075,.05)),oswin=((.20,.26,.40),(.36,.42,.52)),penny=((.10,.05,.14),(.05,.035,.06)),lull=((.055,.05,.065),(.13,.11,.09)))[N];A1=C_('a1',col[0]);A2_=C_('a2',col[1]);HR=C_('hr',dict(marga=(.34,.12,.04),voss=(.42,.41,.39),pim=(.40,.36,.30),senna=(.03,.025,.022),tolly=(.45,.30,.12),ysolde=(.66,.64,.62),oswin=(.45,.52,.62),penny=(.05,.04,.05)).get(N,(.1,.1,.1)),scale=22,bump=1.4)
    gown=N in('senna','ysolde','penny','lull','tolly');fat=1.45 if N=='penny' else 1.
    # legs
    for k,x in(('r',1),('l',-1)):
        t,n,ft=B['th'+k],B['sh'+k],B['ft'+k];lg=BO if bone else A2_;z=.45 if bone else 1.;limb(t,lg,[(0,0,.02),(0,0,-.20),(0,0,-.42)],[.092*z,.082*z,.066*z],20,s=9);limb(n,lg,[(0,0,0),(0,-.01,-.15),(0,0,-.44)],[.066*z,.068*z,.050*z],21,s=9);limb(n,LE,[(0,0,-.20),(0,-.005,-.32),(0,0,-.44)],[.074,.072,.064],22,s=9);limb(ft,LE,[(0,-.05,-.005),(0,.05,.0),(0,.145,-.02)],[.056,.060,.036],23,s=8)
    # body
    if bone:limb(S,BO,[(0,-.04,-.05),(0,-.05,.25),(0,-.02,.62)],[.036,.036,.030],1,s=7);[limb(S,BO,[(x*.03,-.05,.46-.07*k),(x*.15,-.03,.46-.07*k),(x*.14,.08,.42-.07*k),(x*.02,.115,.41-.07*k)],[.016,.019,.018,.012],2+k,s=6,n=4) for k in range(5) for x in(-1,1)]
    else:limb(S,A1,[(0,0,-.08),(0,.0,.10),(0,.0,.32),(0,-.005,.50),(0,.01,.60)],[.135*fat,.130*fat,.165*fat,.155,.07],1,s=16,flat=.78);limb(S,SK,[(0,.01,.55),(0,.02,.66)],[.052,.048],2,s=9)
    if gown:robe(H,A1,f,w,.145*fat,.29*fat,.06,-.80,.07 if N!='lull' else .16,0,0,i=1);robe(H,A2_,f,w+1,.150*fat,.24*fat,.07,-.42,.14,0,0,i=2) if N!='ysolde' else None
    elif not bone:robe(H,A1,f,w,.140,.205,.05,-.30,.05,0,0,i=1)
    limb(H,LE,[(math.sin(g)*.150*fat,math.cos(g)*.122*fat,.055) for g in [j*pi/8 for j in range(17)]],[.022]*17,3,s=5,n=2);blob(H,GD,(0,.125*fat,.055),(.028,.012,.024),4)
    for k,x in(('r',1),('l',-1)):
        a,b,h=B['ua'+k],B['fa'+k],B['ha'+k];z=.5 if bone else 1.;sl=BO if bone else A1;limb(a,sl,[(0,0,.03),(0,0,-.13),(0,0,-.31)],[.074*z,.064*z,.052*z],30,s=9);fm=SK if N in('marga','tolly') else sl;limb(b,fm,[(0,0,0),(0,0,-.13),(0,0,-.28)],[.050*z,.049*z,(.040 if not gown or N=='tolly' else .075)*z],31,s=9);blob(h,BO if bone else SK if N not in('lull','oswin') else LE,(0,.01,-.045),(.034,.028,.050),32);[limb(h,BO if bone else SK if N not in('lull','oswin') else LE,[((j-1.5)*.016,.01,-.075),((j-1.5)*.018,.035,-.115)],[.0115,.008],33+j,s=5,n=2) for j in range(4)]
    hr=B['har'];hl=B['hal']
    if N=='marga':
        V=[(x*(.13+.03*z),.150+.02*z,.42-.92*z) for z in [i/8 for i in range(9)] for x in [j/6*2-1 for j in range(7)]];cloth(S,LE,V,9,7,40);head(M,SK,1.,hair=HR,bun=1);limb(M,A2_,[(-.115,.02,.17),(0,.125,.185),(.115,.02,.17)],[.018]*3,41,s=5)
        G=hr@T(0,.02,-.06)@RX(100);limb(G,WD,[(0,0,-.10),(0,0,.32)],[.016,.018],42,s=6);limb(G,IR,[(-.10,0,.33),(.09,0,.33)],[.050,.055],43,s=6);[limb(B['fa'+k],LE,[(0,0,-.14),(0,0,-.28)],[.060,.054],44,s=9) for k in 'rl']
    if N=='voss':
        for x in(-1,1):rock(B['ua'+('r' if x>0 else 'l')],IR,(x*.02,0,.02),(.20,.21,.13),5+x,RY(x*18))
        limb(S,IR,[(0,.0,.08),(0,.005,.30),(0,.0,.48)],[.150,.182,.165],45,s=16,flat=.80);cape(S@T(0,0,.46),A1,w,.23,1.10,.03,3,.20);head(M,SK,1.,beard=HR,hair=HR,old=.5);[limb(M,DK,[(.03,.118,.16),(.045,.112,.115),(.06,.095,.06)],[.006]*3,46,s=4)]
        G=hr@T(0,.03,-.06);G=E@T(*G[:3,3]);limb(G,WD,[(0,0,-.98*small),(0,0,.95)],[.018,.018],47,s=6);horn(G,IR,(0,0,.92),(0,0,1.24),.030,1,s=4,n=4);V=[(-.02,0,.74),(.20,0,.70),(.24,0,.86),(.20,0,1.0),(-.02,0,.94),(-.10,0,.84)];add(G,IR,V+[(a,b+.02,c_) for a,b,c_ in V],[tuple(range(6)),tuple(range(6,12))[::-1]]+[(i,(i+1)%6,(i+1)%6+6,i+6) for i in range(6)],48)
    if N=='pim':
        head(M,SK,1.02,beard=HR,hair=HR,old=.2);limb(M,A2_,[(math.sin(g)*.20,math.cos(g)*.21,.185) for g in [j*pi/9 for j in range(19)]],[.022]*19,40,s=5,n=2);blob(M,A2_,(0,0,.185),(.195,.205,.018),41);limb(M,A2_,[(0,0,.18),(0,-.01,.28),(.02,-.03,.34)],[.115,.100,.04],42,s=10)
        P_=S@T(0,-.27,.30);rock(P_,LE,(0,0,.06),(.46,.32,.66),3);limb(P_,C_('bl',(.33,.12,.07)),[(-.30,0,.44),(.30,0,.44)],[.085,.085],43,s=9);limb(P_,WD,[(-.20,.0,.52),(.05,.05,.86)],[.016,.014],44,s=5);limb(P_,IR,[(.16,-.02,.45),(.18,-.02,.80)],[.05,.07],45,s=8);[limb(S,LE,[(x*.13,-.12,.50),(x*.14,.10,.46),(x*.15,.05,.10)],[.018]*3,46,s=5) for x in(-1,1)];blob(P_,GD,(-.25,-.02,.05),(.07,.05,.09),47)
    if N=='senna':
        head(M,SK,.98,hair=HR,long=.10);limb(M,WH,[(-.112,.03,.150),(-.045,.112,.130),(.03,.118,.118),(.110,.02,.090)],[.020,.022,.022,.018],40,s=6,flat=.6);G=E@T(*(hr@np.array([-.06,.06,-.08,1]))[:3]);limb(G,mat('fl',((.02,.16,.07),(.06,.5,.22)),emit=(.1,.9,.35,1.4),rough=.1,bump=0),[(0,0,-.05),(0,0,.02),(0,0,.08),(0,0,.13)],[.030,.052,.034,.012],41,s=9)
        limb(S,A2_,[(-.16,.02,.54),(0,.12,.47),(.16,.02,.54)],[.05,.055,.05],42,s=8);[limb(H,GL if j%3==0 else A2_,[((j-3)*.05,.135,.02),((j-3)*.05,.150,-.10)],[.014,.018],43+j,s=6) for j in range(7)]
    if N=='tolly':
        head(M,SK,1.18,hair=HR,long=.02,bun=1)
        for h in(hr,hl):
            G=E@T(*(h@np.array([0,0,-.10,1]))[:3]);limb(G,IR,[(-.11,0,-.16),(-.07,0,-.03),(0,0,0),(.07,0,-.03),(.11,0,-.16)],[.007]*5,40,s=4);limb(G,WD,[(0,0,-.36),(0,0,-.26),(0,0,-.15)],[.085,.100,.112],41,s=12);blob(G,mat('wa',((.02,.08,.10),(.05,.18,.22)),rough=.05,bump=0),(0,0,-.16),(.10,.10,.012),42)
    if N=='ysolde':
        head(M,SK,1.,hair=HR,long=.24);cape(S@T(0,0,.48),A2_,w,.21,1.14,.02,3,.05,.4);limb(S,A2_,[(-.17,.0,.56),(0,.11,.50),(.17,.0,.56)],[.048,.05,.048],40,s=8);G=E@T(*(hr@np.array([0,.02,-.06,1]))[:3]);limb(G,WD,[(0,0,-1.02),(0,0,.70)],[.017,.017],41,s=6);limb(G,IR,[(0,0,.70),(.0,.06,.82),(0,.16,.84),(0,.22,.76)],[.014]*4,42,s=5);G=G@T(0,.22,.56);blob(G,GL,(0,0,.05),(.045,.045,.065),43);[limb(G,IR,[(math.cos(g)*.07,math.sin(g)*.07,-.05),(math.cos(g)*.07,math.sin(g)*.07,.15)],[.008,.008],44,s=4) for g in(0,1.57,3.14,4.71)];limb(G,IR,[(0,0,-.05),(0,0,-.07)],[.085,.08],45,s=8);limb(G,IR,[(0,0,.15),(0,0,.20)],[.085,.02],46,s=8)
    if bone:
        V=[(x*(.13+.03*z),.140+.02*z,.40-.90*z) for z in [i/8 for i in range(9)] for x in [j/6*2-1 for j in range(7)]];cloth(S,LE,V,9,7,40);skullhead(M,.2+.2*abs(s),41,1.);limb(M,A1,[(math.sin(g)*.122,math.cos(g)*.145,.195) for g in [j*pi/9 for j in range(19)]],[.020]*19,42,s=5,n=2);G=hr@T(0,.02,-.06)@RX(100);limb(G,WD,[(0,0,-.10),(0,0,.34)],[.016,.018],43,s=6);limb(G,IR,[(-.12,0,.35),(.12,0,.35)],[.055,.055],44,s=6);[horn(B['ua'+k],IR,(0,0,.05),(x*.05,0,.22),.02,1,s=4,n=3) for k,x in(('r',1),('l',-1))]
    if N=='oswin':
        limb(S,IR,[(0,.0,.06),(0,.005,.30),(0,.0,.49)],[.150,.184,.165],45,s=16,flat=.80);[rock(B['ua'+('r' if x>0 else 'l')],IR,(x*.02,0,.02),(.21,.22,.15),5+x,RY(x*18)) for x in(-1,1)];cape(S@T(0,0,.46),A1,w,.23,1.10,.03,3,.24);head(M,SK,1.,beard=HR,hair=HR,long=.06);[blob(M,EY,(x*.040,.115,.118),(.013,.008,.010),46) for x in(-1,1)];limb(B['hip'],A1,[(0,.15,.0),(0,.17,-.30),(0,.18,-.56)],[.09,.10,.10],47,s=8,flat=.2)
        G=E@T(*((hr[:3,3]+hl[:3,3])/2));limb(G,LE,[(0,.03,.02),(0,.03,-.14)],[.018,.018],48,s=6);blob(G,GD,(0,.03,.05),(.03,.03,.03),49);limb(G,IR,[(-.13,.03,-.15),(.13,.03,-.15)],[.017,.017],50,s=5);limb(G,IR,[(0,.03,-.15),(0,.035,-.60),(0,.04,-.98)],[.042,.036,.008],51,s=4,flat=.4)
    if N=='penny':
        head(M,SK,1.06);k_=15;n_=8;V=[]
        for r_ in range(n_):
            v=r_/(n_-1)
            for b_ in range(k_):g=-pi*.14+(b_/(k_-1))*pi*1.28+pi;R_=.128+.16*v**1.5;V.append((math.cos(g)*R_,math.sin(g)*(R_+.02)-.01,.255*(1-v**2)-.30*v))
        cloth(M,A1,V,n_,k_,40);[limb(S,GD,[(-.13+.0*j,.07,.50-.02*j),(0,.17+.012*j,.40-.09*j),(.13,.07,.50-.02*j)],[.010]*3,41+j,s=5) for j in range(3)];[blob(S,GD,(-.10+.05*j,.165+.02*math.sin(j),.36-.05*(2-abs(j-2))),(.022,.008,.024),44+j) for j in range(5)];G=hr@T(-.03,.05,-.08);blob(G,GD,(0,0,0),(.034,.034,.012),50);blob(G,GD,(.01,.02,.02),(.030,.030,.010),51)
    if N=='lull':
        blob(M,LE,(0,.0,.11),(.108,.122,.135),40);horn(M,LE,(0,.08,.09),(0,.40,-.03),.070,1,bend=-.12,s=9,n=8);[blob(M,mat('gz',((.05,.25,.2),(.2,.8,.6)),emit=(.2,.9,.6,2.),rough=.1,bump=0),(x*.052,.100,.128),(.028,.018,.028),41) for x in(-1,1)];limb(M,A1,[(math.sin(g)*.215,math.cos(g)*.215,.20) for g in [j*pi/9 for j in range(19)]],[.020]*19,42,s=5,n=2);blob(M,A1,(0,0,.20),(.21,.21,.016),43);limb(M,A1,[(0,0,.20),(0,0,.34)],[.112,.100],44,s=12);cape(S@T(0,0,.50),A1,w,.24,1.22,.03,3,.20,.5)
        G=E@T(*(hl@np.array([0,.0,-.10,1]))[:3]);limb(G,IR,[(-.05,0,0),(0,0,.03),(.05,0,0)],[.007]*3,45,s=4);rock(G,LE,(0,0,-.10),(.26,.15,.18),4);G=E@T(*(hr@np.array([0,.03,-.07,1]))[:3]);limb(G,IR,[(0,0,-.10),(0,.05,.16)],[.008,.005],46,s=5)
for n in('marga','voss','pim','senna','tolly','ysolde','nails','oswin','penny','lull'):MAKE['f_'+n]=folk
