# The Frozen Star and The Stand, put together out of Grok's pieces (31 December 2026). Writes morveth.webp, hroth.webp and their passages.
# The shape of the floor, the doors and the fight are the game's own: see ARENAS in the page.
import numpy as np,base64,io,re,os,sys,json
from PIL import Image,ImageFilter,ImageEnhance
from scipy import ndimage as N
H=os.path.dirname(os.path.abspath(__file__))+'/';S=1400;C=700;R=640
im=lambda f:np.asarray(Image.open(H+f).convert('RGB'),float)
def seamless(a,m=90):
    """the last strip of each side melts into the first"""
    for ax in(0,1):
        a=np.moveaxis(a,ax,0);n=len(a)-m;t=np.linspace(0,1,m)[:,None,None];t=t*t*(3-2*t);b=a[:n].copy();b[:m]=a[n:]*(1-t)+a[:m]*t;a=np.moveaxis(b,0,ax)
    return a
def tile(a,z,ox=0,oy=0,flip=0):
    i=Image.fromarray(a.clip(0,255).astype('uint8'));i=i.resize((int(i.width*z),int(i.height*z)),Image.LANCZOS);a=np.asarray(i,float)
    if flip:a=a[:,::-1].transpose(1,0,2)
    y,x=np.mgrid[0:S,0:S];return a[(y+oy)%a.shape[0],(x+ox)%a.shape[1]]
def noise(seed,s):
    r=np.random.default_rng(seed).random((S,S));n=N.gaussian_filter(r,s,mode='wrap');return (n-n.min())/(n.max()-n.min())
ys,xs=np.mgrid[0:S,0:S].astype(float);ang=np.arctan2(ys-C,xs-C);rad=np.hypot(xs-C,ys-C)
m1=lambda a,n:np.mod(a/(2*np.pi)*n,1)
SH={'morveth':lambda a:.66+.34*np.power(1-np.abs(m1(a+1.5708+.5236,6)*2-1),1.15),'hroth':lambda a:.82+.057*np.sin(a*2+.5)+.043*np.sin(a*5+1)+.019*np.sin(a*9)}
sm=lambda v,a,b:np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1))
mix=lambda a,b,t:a*(1-t[...,None])+b*t[...,None]
def put(cv,n,x,y,w,flip=0,dark=1,tint=None,shade=.6):
    """stand a piece with the middle of its foot at x,y"""
    i=Image.open(H+'pieces/'+n+'.png').convert('RGBA');h=int(i.height*w/i.width);i=i.resize((int(w),h),Image.LANCZOS)
    if flip:i=i.transpose(Image.FLIP_LEFT_RIGHT)
    a=np.asarray(i,float).copy();a[...,:3]*=dark
    if tint is not None:a[...,:3]=a[...,:3]*(1-tint[3])+np.array(tint[:3])*tint[3]
    i=Image.fromarray(a.clip(0,255).astype('uint8'),'RGBA')
    if shade:
        q=Image.new('L',cv.size,0);e=Image.new('L',(int(w*1.02),max(8,int(w*.26))),0);from PIL import ImageDraw;ImageDraw.Draw(e).ellipse([0,0,e.width-1,e.height-1],fill=int(255*shade));q.paste(e,(int(x-e.width/2+w*.05),int(y-e.height*.68)));q=q.filter(ImageFilter.GaussianBlur(max(4,w*.05)));cv.paste(Image.new('RGB',cv.size,(2,4,8)),(0,0),q)
    cv.paste(i,(int(x-w/2),int(y-h)),i)
def ring(k,f,o=0):r=float(SH[k](np.array(f)))*R+o;return C+np.cos(f)*r,C+np.sin(f)*r
def finish(k,cv,hall):
    cv.save(H+k+'.webp',quality=86,method=6);hall.save(H+k+'_hall.webp',quality=86,method=6);print(k,os.path.getsize(H+k+'.webp'),os.path.getsize(H+k+'_hall.webp'))
def passage(fl,wall,void):
    """the way through a door: 220 wide, the middle 124 of it floor"""
    h=230;x=np.abs(np.arange(220)-109.5)[None,:].repeat(h,0)+(noise(5,5)[:h,:220]-.5)*10;f=fl[:h,590:810];w=wall[:h,590:810]
    c=mix(f*(1-.5*sm(x,40,64))[...,None],w*.55,sm(x,60,66));al=1-sm(x,84,106);al*=sm(h-np.arange(h)[:,None]+0*x,0,46)
    return Image.fromarray(np.dstack([c,al*255]).clip(0,255).astype('uint8'),'RGBA')
# ------------------------------------------------------------------ the Frozen Star
def star():
    k='morveth';ice=seamless(im('frozen_star_01_black_ice.jpg'));vein=im('frozen_star_02_veined_rock.jpg');edge=SH[k](ang)*R
    n1,n2,n3=noise(1,38),noise(2,7),noise(3,70)
    a=tile(ice,.62)*np.array([.86,1.04,1.20])+np.array([0,4,9]);b=tile(vein,.58,310,120)*np.array([.95,1.12,1.3])+np.array([0,4,9]);b2=tile(vein,.5,90,400,1)*np.array([.95,1.12,1.3])+np.array([0,4,9])
    fl=mix(a,mix(b,b2,sm(n3,.45,.55)),sm(n1,.46,.60))
    # a cold light that lies deep in the ice, brightest in the middle and out along the six arms
    arm=np.power(np.abs(np.cos((ang+np.pi/2)*3)),7)*np.exp(-rad/560);deep=np.exp(-(rad/300)**2)*.55+arm*.30
    fl=fl*(.98+.42*deep)[...,None]+deep[...,None]*np.array([5,20,33])*(.45+.9*n1)[...,None]
    fl+=(sm(n2,.62,.9)*sm(n1,.2,.5))[...,None]*np.array([26,34,42])# frost
    d=edge+(n2-.5)*22-rad                                # how far in from the edge
    fl*=(.42+.58*sm(d,0,95))[...,None]
    frost=sm(60-d,0,60)*sm(n2,.40,.62);fl+=frost[...,None]*np.array([40,54,66])
    rock=tile(vein,.42,40,900)*np.array([.5,.62,.78]);void=np.array([4,8,13.]);out=np.ones((S,S,3))*void
    wall=mix(rock*.62,out,sm(-d+(n1-.5)*90,70,230));pic=mix(wall,fl,sm(d,-3,4));lip=np.exp(-((d+2)/3.2)**2);pic+=(lip*sm(n2,.35,.7))[...,None]*np.array([22,30,38])
    hall=passage(fl*1.05,rock*1.3,void);cv=Image.fromarray(pic.clip(0,255).astype('uint8'))
    D=np.pi/180;P=[];far=(6,14,24,.45)
    def stand(n,deg,w,o=0,dx=0,dy=0,flip=0,dark=1,tint=None):
        x,y=ring(k,deg*D,o);P.append((y+dy,n,x+dx,w,flip,dark,tint))
    # the far wall, half lost in the dark
    for deg,n,w,o,f in[(-143,'wallA',200,74,0),(-128,'wallB',190,120,1),(-112,'wallA',190,70,1),(-68,'wallB',190,70,0),(-52,'wallA',200,120,0),(-37,'wallB',200,74,1)]:stand(n,deg,w,o,0,10,f,.62,far)
    # back of the room: his throne on one side of the way out, the old king in the ice on the other
    stand('throne',-120,232,4,0,16);stand('iceman',-60,176,6,0,16)
    stand('crysA',-136,120,10,0,8);stand('crysA',-44,120,10,0,8,1);stand('wallB',-104,112,4,-26,0);stand('wallA',-76,112,4,26,0,1)
    stand('pillar',-142.5,120,14,-20,4);stand('ice',-37.5,120,14,20,4)
    stand('crysA',-163,92,26,-14,44);stand('ice',-17,92,26,14,44,1)
    # the sides
    stand('pillar',180,170,52,-34,40,1);stand('pillar',0,170,52,34,40);stand('crysA',196,92,20,-16,8);stand('ice',-15,110,22,16,10);stand('bones',168,96,26,-8,24);stand('crysA',13,110,26,12,26)
    # the front stays low, so nothing hides the fight
    for deg,n,w,o,dy,f in[(38,'crysA',96,16,70,0),(48,'ice',104,18,66,0),(58,'bones',92,20,60,0),(66,'crysA',88,18,66,1),(74,'ice',84,18,58,1),(82,'crysA',70,10,58,0),(98,'ice',78,10,50,0),(106,'crysA',84,18,62,0),(114,'bones',90,20,58,1),(122,'ice',100,20,64,1),(132,'crysA',98,18,70,1),(142,'ice',92,16,60,0),(22,'ice',80,22,40,1),(158,'crysA',84,22,46,0)]:stand(n,deg,w,o,0,dy,f,.86)
    for p_ in sorted(P,key=lambda q:q[0]):put(cv,p_[1],p_[2],p_[0],p_[3],p_[4],p_[5],p_[6])
    for x,y,w in[(520,985,64),(905,1010,58),(330,560,54),(1060,520,54)]:put(cv,'bones',x,y,w,x>700,.8,None,.45)
    finish(k,cv,hall)
# ------------------------------------------------------------------ The Stand
def stand_():
    k='hroth';g=im('ground_sheet.jpg');q=704;snow=seamless(g[8:q-10,8:q-10],80);blood=g[8:q-10,q+10:-8];edge=SH[k](ang)*R
    n1,n2,n3=noise(11,42),noise(12,7),noise(13,80)
    soft=lambda a,c:(a-a.mean((0,1)))*c+a.mean((0,1))    # the snow is calmer than it was painted, so a fight can be read on it
    a=tile(soft(snow,.36),.72)*np.array([.98,1.05,1.20]);b=tile(soft(snow,.30),.95,260,90,1)*np.array([.93,1.02,1.20]);fl=mix(a,b,sm(n1,.42,.58))
    low=N.gaussian_filter(n3,30);fl*=(.86+.24*sm(low,.3,.7))[...,None]
    worn=np.exp(-((rad-205+(n1-.5)*120)/90)**2);dirt=np.array([74,72,78.]);fl=mix(fl,fl*.55+dirt*.32,worn*.55*sm(n2,.3,.6))      # he has walked the same ring for years
    def stain(x,y,w,rot,al):
        nonlocal fl
        i=Image.fromarray(blood.clip(0,255).astype('uint8')).resize((w,w),Image.LANCZOS).rotate(rot);p_=np.asarray(i,float);yy,xx=np.mgrid[0:w,0:w];r=np.hypot(xx-w/2,yy-w/2)/(w/2);red=sm(p_[...,0]-p_[...,1],8,60)*(1-sm(r,.55,.92))*al
        sl=(slice(y-w//2,y-w//2+w),slice(x-w//2,x-w//2+w));z=fl[sl];fl[sl]=mix(z,z*np.array([.62,.24,.24])+np.array([26,2,4]),red)
    for s in[(520,560,300,20,.8),(930,640,260,120,.75),(640,960,300,200,.8),(880,930,220,70,.7),(430,800,220,300,.7),(1010,820,190,10,.6),(760,520,200,250,.6)]:stain(*s)
    # the prints that melted their way in from the north, out of the old picture of this room
    o=np.asarray(Image.open(H+'../world/fig/old_lair_hroth.webp').convert('RGB').resize((S,S)),float)
    for i in range(6):
        Y=int(C-R*(.74-.105*i));X=C+(26 if i%2 else -26);w=46;sl=(slice(Y-w,Y+w),slice(X-w,X+w));yy,xx=np.mgrid[-w:w,-w:w];m=1-sm(np.hypot(xx,yy),24,42);lum=o[sl].mean(-1);m*=sm(150-lum,0,60);fl[sl]=mix(fl[sl],o[sl]*.9,m)
    d=edge+(n2-.5)*26-rad;fl*=(.60+.40*sm(d,0,110))[...,None];drift=sm(70-d,0,70)*sm(n2,.35,.6);fl+=drift[...,None]*np.array([22,26,34])
    void=np.array([6,10,18.]);bank=tile(soft(snow,.7),.6,50,10)*np.array([.34,.40,.54]);wall=mix(bank,np.ones((S,S,3))*void,sm(-d+(n1-.5)*90,80,260));pic=mix(wall,fl,sm(d,-6,8))
    hall=passage(fl*1.02,bank*1.3,void);cv=Image.fromarray(pic.clip(0,255).astype('uint8'));D=np.pi/180;P=[];far=(8,14,26,.42)
    def st(n,deg,w,o=0,dx=0,dy=0,flip=0,dark=1,tint=None):
        x,y=ring(k,deg*D,o);P.append((y+dy,n,x+dx,w,flip,dark,tint))
    # the wood behind, two deep
    for j,deg in enumerate(range(-178,0,13)):
        if abs(deg+90)>9:st('pineA' if j%2 else 'pineB',deg,190,96,0,-6,j%3==0,.55,far)
    for j,deg in enumerate(range(-172,-4,15)):
        if abs(deg+90)>12 and deg>-150:st('pineB' if j%2 else 'pineA',deg,168,44,0,2,j%2,.86)
    # his camp: hut and fire on the left, what he has killed on the right
    st('hut',-132,232,6,0,34);st('rack',-47,206,2,6,30);st('tusk',-108,150,2,-6,10);st('tusk',-74,140,2,4,6);st('skull',-18,170,10,20,36);st('spears',-166,130,14,-10,34);st('bones',-36,84,-8,10,18)
    st('fire',163,112,34,0,30,0,1)
    for j,deg in enumerate([-3,9,22,38,146,184]):st('pineA' if j%2 else 'pineB',deg,160,66,0,44,j%2,.84)
    st('skull',176,120,20,-14,40,1);st('spears',6,120,18,10,34,1)
    # the front: only the tips of the trees come up to the edge
    for j,deg in enumerate(range(46,140,12)):st('pineB' if j%2 else 'pineA',deg,150,58,0,92,j%3==0,.80)
    for deg,n,w,f in[(64,'spears',92,0),(118,'bones',88,1),(84,'bones',74,0)]:st(n,deg,w,8,0,34,f,.9)
    for p_ in sorted(P,key=lambda q:q[0]):put(cv,p_[1],p_[2],p_[0],p_[3],p_[4],p_[5],p_[6])
    for x,y,w in[(560,1010,60),(960,520,54),(420,690,52),(1040,930,60)]:put(cv,'bones',x,y,w,x>700,.9,None,.35)
    print('fire at',ring(k,163*D,34));finish(k,cv,hall)
star();stand_()
