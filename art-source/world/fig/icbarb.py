# Leap, Earthsplitter and Berserk buttons, from the same slabs of earth and the same fire the skills throw.
# K9=<k built from k.c> GT=<folder with the pictures from ../../gates/pieces.py and ../skillfx/sky.py> python3 icbarb.py
import os,sys
import numpy as np,cv2
_r=open('r10.py').read();exec(_r[:_r.index('\nHERO=')].replace('/home/claude/fig/k10',os.environ.get('K9','./k')))
src=open('icons.py').read();i=src.index('T=lambda');j=src.index("def save(");exec("from PIL import Image,ImageDraw\nimport io\n"+src[i:j])
G=os.environ['GT']+'/';rd=lambda p:np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)/255
CR=[rd(G+'w_crag%d.png'%i) for i in range(4)];FL=rd(G+'flame.png');RK=[rd(G+'p_rk%d.png'%i) for i in range(4)]
def put(b,o,X,Y,h,rot=0,flip=0,al=1,add_=0,lum=1):
    """o standing with its foot at X,Y and h tall"""
    bb=cv2.boundingRect((o[...,3]*255).astype(np.uint8));o=o[bb[1]:bb[1]+bb[3],bb[0]:bb[0]+bb[2]];o=o[:,::-1] if flip else o;s=h/o.shape[0]
    M=cv2.getRotationMatrix2D((o.shape[1]/2,o.shape[0]),rot,s);M[0,2]+=X-o.shape[1]/2;M[1,2]+=Y-o.shape[0];p=o.copy();p[...,:3]*=p[...,3:]
    p=cv2.warpAffine(p,M,(N,N),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC);a=np.clip(p[...,3:],0,1)*al;c=np.clip(p[...,:3],0,1)*lum*al
    return b+c if add_ else b*(1-a)+c
def crag(b,i,X,Y,h,rot=0,flip=0,lum=1.25):
    a=np.zeros((N,N,3),np.float32);m=put(a,np.dstack([np.ones_like(CR[i][...,:3]),CR[i][...,3]]),X,Y,h,rot,flip)[...,0];b=b*(1-bl(np.roll(m,(5,6),(0,1)),7)[...,None]*.65);return put(b,CR[i],X,Y,h,rot,flip,1,0,lum)
def floor(b,Y,seed,hot='#ff6a1a',k=1.,cent=None):
    """broken ground, lit from underneath through its cracks"""
    g=np.random.default_rng(seed);n=sum(cv2.resize(g.random((s,s)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC)*w for s,w in((9,.4),(26,.35),(70,.25)));X0=cent or cx
    m=np.clip((yy-Y-6*np.sin(xx/17))/5,0,1)[...,None];c=(H('#3a2e26')*(.45+n[...,None]*1.05))*np.clip(1.35-np.abs(xx-X0)/150,0,1)[...,None];b=b*(1-m)+c*m
    def f(d):
        for i in range(11):
            a=np.pi*(.04+.092*i)+g.random()*.12;p=[(X0,Y+16)];r=0
            while r<150:r+=16+g.random()*12;a+=(g.random()-.5)*.5;p.append((X0+np.cos(a)*r,Y+16+np.sin(a)*r*.55))
            d.line([(q[0]*2,q[1]*2) for q in p],fill=255,width=7)
    q=draw(f)*m[...,0];b=b*(1-np.clip(bl(q,2)*1.3,0,1)[...,None]*.8);b=add(b,bl(q,6),hot,1.0*k);return add(b,q,'#ffc060',.75*k)
def dust(b,X,Y,r,c='#c89a6a',k=.5,seed=1):
    g=np.random.default_rng(seed)
    for _ in range(9):a=g.random()*6.3;q=g.random();x0=X+np.cos(a)*r*q;y0=Y+np.sin(a)*r*.4*q;s=r*(.25+.3*g.random());m=np.exp(-((xx-x0)**2+(yy-y0)**2)/(2*s*s*.4))*k*.45;b=b*(1-m[...,None])+H(c)*.75*m[...,None]
    return b
def bits(b,n,seed,Y=128,sp=1.):
    g=np.random.default_rng(seed)
    for _ in range(n):X=20+g.random()*216;y=Y-g.random()*90*sp;b=put(b,RK[g.integers(0,4)],X,y,8+g.random()*12,g.random()*360,0,1,0,1.5)
    return b
def man(p,yaw,S,pitch=8):return many([(p,yaw,pitch,12,560,560,S,2)])[0].astype(np.float32)/255
def fire(b,X,Y,h,f,v=0,al=1.,flip=0):o=FL[v*126:v*126+126,f*80:f*80+80];return put(b,o,X,Y,h,0,flip,al,0,1.15)
O={}
def save(n,b):
    b=np.clip(b,0,1);v=np.clip(1.30-R/(N*.56),0,1)[...,None];b=b*np.minimum(1,v*1.7);O[n]=Image.fromarray((b*255).astype(np.uint8)).resize((128,128),Image.LANCZOS)
# Leap: coming down with the axe over his head, the ground already standing up around him
b=bg('#8a3c10',y=.6);b=floor(b,196,3);b=add(b,np.exp(-((xx-cx)/70)**2-((yy-206)/22)**2),'#ff7a20',1.0)
for X,h,r,i in((62,96,16,0),(196,100,-15,2)):b=crag(b,i,X,206,h,r,i&1)
m=man(bp(lean=16,twist=6,srp=150,srr=10,er=40,slp=140,slr=4,el=44,hl=64,hr=-6,kl=88,kr=66,sw=.6,bob=0,wp=-20),28,190);b=glow(b,fit(m,176,2,-28),'#ff9a40',12,.7);b=over(b,fit(m,176,2,-28),1.)
for X,h,r,i in((26,74,30,1),(232,78,-32,3),(92,50,10,3),(164,54,-12,1)):b=crag(b,i,X,230,h,r,i&1)
b=dust(b,cx,226,96,seed=4);save('leap',sparks(bits(b,8,5,190),'#ff9a40',12,51))
# Earthsplitter: the line of slabs coming at you, each bigger than the last
b=bg('#a84a12',y=.35,r=.75);b=floor(b,84,8,k=.9,cent=196)
def rip(d):d.polygon([(206*2,84*2),(190*2,112*2),(160*2,150*2),(120*2,196*2),(60*2,256*2),(170*2,256*2),(186*2,200*2),(206*2,150*2),(214*2,110*2)],fill=255)
q=draw(rip);b=b*(1-bl(q,5)[...,None]*.75);b=add(b,bl(q,9),'#ff5a10',.95);b=add(b,bl(draw(lambda d:d.line([(206*2,88*2),(190*2,130*2),(160*2,180*2),(112*2,250*2)],fill=255,width=22)),4),'#ffc050',1.0)
for X,Y,h,r,i,f in((208,96,34,-10,1,0),(192,114,46,10,0,1),(206,138,62,-14,2,0),(150,150,72,12,3,1),(192,186,92,-18,0,0),(78,222,150,10,0,0),(182,244,112,-22,1,1),(26,246,70,28,3,1)):b=crag(b,i,X,Y,h,r,f,1.3);b=dust(b,X,Y,h*.35,k=.3,seed=i+X)
save('split',sparks(bits(b,12,14,170),'#ff9a40',14,52))
# Berserk: him, roaring, in the middle of the fire with the ground broken round his feet
b=bg('#8a1408',y=.6);b=floor(b,196,12,'#ff3a10',1.2)
for X,h,f,v in((44,150,2,0),(84,190,7,1),(128,214,12,2),(172,192,16,0),(214,152,5,1)):b=add(b,np.exp(-((xx-X)/40)**2-((yy-190)/60)**2),'#ff3a10',.35);b=fire(b,X,222,h,f,v,.95)
m=man(bp(lean=-9,twist=0,srp=40,srr=66,er=48,slp=40,slr=66,el=50,wp=62,hl=16,hr=-14,head=-8,sw=.4),12,190);o=fit(m,186,0,4);b=shadow(b,o,.9);b=glow(b,o,'#ff5a20',7,.7);b=over(b,o)
for X,h,r,i in((38,82,24,0),(218,84,-24,2),(84,44,12,3),(174,46,-14,1)):b=crag(b,i,X,236,h,r,i&1)
for X,h,f in((60,70,9),(196,74,3)):b=fire(b,X,244,h,f,1,.8)
save('zerk',sparks(b,'#ff6a2a',18,53))
# Heaven's Fist: the same gauntlet, in the same shaft of light
b=bg('#8a5a10',y=.55,r=.7);u=np.abs(xx-cx)/70;ry=np.clip(1-u*u,0,1)**1.6*np.clip((214-yy)/20,0,1);st=.55+.45*np.sin(xx*.55)*np.sin(xx*.21+1);b=add(b,ry*st,'#ffb440',.75);b=add(b,np.exp(-(u*2.2)**2)*np.clip((214-yy)/20,0,1),'#fff0c0',.35);b=floor(b,196,21,'#ffb030',1.1)
for X,Y,h,r,i in((40,214,64,26,0),(216,214,66,-26,2),(74,204,48,14,1),(184,204,46,-14,3)):b=crag(b,i,X,Y,h,r,i&1)
b=add(b,np.exp(-((xx-cx)/80)**2-((yy-208)/20)**2),'#ffc050',1.3);F1=rd(G+'w_fist.png');o=np.zeros((N,N,4),np.float32);m=put(np.zeros((N,N,3),np.float32),np.dstack([np.ones_like(F1[...,:3]),F1[...,3]]),cx,214,206)[...,0];b=b*(1-bl(m,8)[...,None]*.5);b=add(b,bl(m,12),'#ffb030',.7);b=put(b,F1,cx,214,206,0,0,1,0,1.3)
for X,h,r,i in((92,34,16,3),(166,34,-16,0)):b=crag(b,i,X,238,h,r,i&1)
save('fist',sparks(b,'#ffd060',18,54))
# Judgment: the sword, standing in the ground it broke, in its own light
b=bg('#8a5a10',y=.5,r=.72);u=np.abs(xx-cx)/60;b=add(b,np.clip(1-u*u,0,1)**1.6*(.6+.4*np.sin(xx*.5)*np.sin(xx*.23+1)),'#ffb440',.6);b=floor(b,196,33,'#ffb030',1.1);b=ring(b,'#ffb030',y=.84,r=.36)
for X,Y,h,r,i in((52,216,52,28,0),(206,216,54,-28,2)):b=crag(b,i,X,Y,h,r,i&1)
B1=rd(G+'w_judge.png');m=put(np.zeros((N,N,3),np.float32),np.dstack([np.ones_like(B1[...,:3]),B1[...,3]]),cx,232,222)[...,0];b=b*(1-bl(m,7)[...,None]*.6);b=add(b,bl(m,10),'#ffb030',.9);b=put(b,B1,cx,232,222,0,0,1,0,1.3);save('judge',sparks(b,'#ffd060',18,55))
# Earthshaker, the set's own power: he brings it down and the ground goes away from him on every side
b=bg('#7a3c10',y=.62,r=.75);b=floor(b,150,41,k=1.25);b=add(b,np.exp(-((xx-cx)/86)**2-((yy-206)/30)**2),'#ff8a2a',1.25)
for rx,al in((118,.55),(92,.8),(64,1.)):e_=np.abs(np.hypot((xx-cx)/rx,(yy-204)/(rx*.34))-1)*rx;b=add(b,np.exp(-(e_/5)**2),'#ffb050',.75*al);b=add(b,np.exp(-(e_/14)**2),'#ff6a14',.40*al)
for X,Y,h,r,i in((40,176,66,20,0),(88,164,54,8,1),(168,164,56,-9,2),(216,176,68,-21,3)):b=crag(b,i,X,Y,h,r,i&1)
m=man(bp(lean=30,twist=0,srp=74,srr=-2,er=26,slp=74,slr=-6,el=26,hl=40,hr=-24,kl=58,kr=40,sw=.4,bob=-.10,head=-12,wp=10),6,190);o=fit(m,158,0,-14);b=shadow(b,o,.9);b=glow(b,o,'#ff9a40',9,.6);b=over(b,o)
for X,Y,h,r,i in((16,236,62,34,1),(66,248,50,20,2),(190,248,52,-20,0),(240,236,62,-34,1)):b=crag(b,i,X,Y,h,r,i&1)
b=dust(b,cx,232,110,seed=12);save('shaker',sparks(bits(b,10,8,170),'#ff9a40',14,56))
# the other three set powers: a storm, a harvest of souls, and heaven looking down
def zig(X,Y0,Y1,sd,w=5):
    g=np.random.default_rng(sd);P=[(X,Y0)];y=Y0
    while y<Y1:y+=14+g.random()*12;X+=(g.random()-.5)*34;P.append((X,min(y,Y1)))
    return draw(lambda d:d.line([(q[0]*2,q[1]*2) for q in P],fill=255,width=w))
b=bg('#33208a',y=.35,r=.75);b=floor(b,206,61,'#8a6aff',.9);CLD=rd(G+'cloud.png')
for X,sd,w in((78,1,6),(134,2,9),(186,3,6)):z_=zig(X,70,214,sd,w);b=add(b,bl(z_,9),'#6a5aff',1.3);b=add(b,bl(z_,3),'#a8a0ff',1.);b=add(b,z_,'#ffffff',1.);b=add(b,np.exp(-((xx-X)/22)**2-((yy-212)/8)**2),'#a8a0ff',.9)
cw=CLD.shape[1]//8;b=put(b,CLD[:96,:cw],128,116,102,0,0,1,0,1.5);b=put(b,CLD[96:192,cw*2:cw*3],128,116,102,0,0,.8,1,.9);save('tempest',sparks(b,'#b9a0ff',14,57))
b=bg('#0c5a3c',y=.5,r=.72);SKL=rd(G+'p_skl.png')
for X,Y,h,r,sd in((58,120,48,-18,1),(200,112,46,18,2),(38,196,36,-28,3),(220,190,36,28,4),(128,66,42,0,5)):
    for i in range(7):u=i/6;m=np.exp(-((xx-(X+(128-X)*u*.8+8*np.sin(u*6+sd)))**2+(yy-(Y-14+(170-Y)*u*.8))**2)/(2*(13-8*u)**2));b=add(b,m,'#2fd890',.34*(1-u*.5))
    b=put(b,tint(SKL.copy(),'#7dffc4',.45) if 'tint' in globals() else SKL,X,Y,h,r,0,.85,0,1.3)
b=add(b,np.exp(-((xx-128)**2+(yy-176)**2)/(2*34**2)),'#3affb0',.9);b=put(b,SKL,128,232,112,0,0,1,0,1.5);save('harvest',sparks(b,'#7dffc4',18,58))
b=bg('#8a5c12',y=.4,r=.78);b=add(b,rays(22,40,160,.06),'#ffc040',.7);b=add(b,bl(rays(22,40,160,.06),7),'#ff9a20',.6);b=ring(b,'#ffb030',y=.82,r=.42);KT=rd(G+'p_kt00.png')
for X,Y,h,r in((58,206,86,-16),(198,206,86,16)):b=put(b,KT,X,Y,h,r,0,.95,0,1.1)
m=put(np.zeros((N,N,3),np.float32),np.dstack([np.ones_like(KT[...,:3]),KT[...,3]]),128,232,184)[...,0];b=b*(1-bl(m,8)[...,None]*.6);b=add(b,bl(m,12),'#ffb030',.9);b=put(b,KT,128,232,184,0,0,1,0,1.35);save('divine',sparks(b,'#ffe08a',20,59))
for n,im in O.items():im.save('ic_'+n+'.webp',quality=90,method=6)
c=Image.new('RGB',(9*400,400))
for i,n in enumerate(O):c.paste(O[n].resize((390,390),Image.LANCZOS),(i*400,0))
c.save(os.environ.get('OUT','/tmp')+'/icbarb.png')
