from r8 import *;from PIL import Image,ImageDraw
import numpy as np,cv2,json,base64,io
T=lambda **q:pose(**dict(dict(twist=0,lean=0,root=0),**q));N=256
yy,xx=np.mgrid[0:N,0:N].astype(np.float32);cx=cy=N/2;R=np.hypot(xx-cx,yy-cy);A=np.arctan2(yy-cy,xx-cx)
def obj(k,yaw=0,lean=0,root=0,pitch=12,S=150,dx=0,dy=0):
    f=shot(T(twist=yaw,lean=lean,root=root),0,pitch,k,N*2,N*2,S,2).astype(np.float32)/255
    bb=cv2.boundingRect((f[...,3]*255).astype(np.uint8));mx,my=bb[0]+bb[2]/2,bb[1]+bb[3]/2
    M=np.float32([[1,0,cx+dx-mx],[0,1,cy+dy-my]]);return cv2.warpAffine(f,M,(N,N))
def fit(o,size,dx=0,dy=0,rot=0):
    bb=cv2.boundingRect((o[...,3]*255).astype(np.uint8));s=size/max(bb[2:]);M=cv2.getRotationMatrix2D((bb[0]+bb[2]/2,bb[1]+bb[3]/2),rot,s);M[0,2]+=cx+dx-bb[0]-bb[2]/2;M[1,2]+=cy+dy-bb[1]-bb[3]/2;return cv2.warpAffine(o,M,(N,N),flags=cv2.INTER_AREA)
H=lambda c:np.float32([int(c[i:i+2],16)/255 for i in(1,3,5)])
def bg(c,d='#08060a',y=.5,r=.6):
    g=np.clip(1-np.hypot(xx-cx,yy-N*y)/(N*r),0,1)[...,None]**1.5;return H(d)*(1-g)+H(c)*g
def over(b,o,al=1):a=o[...,3:]*al;return b*(1-a)+np.minimum(1,o[...,:3]*1.12)*a
def add(b,m,c,k=1):return b+m[...,None]*H(c)*k
bl=lambda m,s:cv2.GaussianBlur(m.astype(np.float32),(0,0),s)
def shadow(b,o,k=.7):return b*(1-bl(np.roll(o[...,3],(8,5),(0,1)),7)[...,None]*k)
def glow(b,o,c,s=14,k=1.1):return add(b,bl(o[...,3],s),c,k)
def draw(fn):
    im=Image.new('L',(N*2,N*2));fn(ImageDraw.Draw(im));return cv2.resize(np.array(im),(N,N),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def rays(n,r0,r1,w,ph=0,X=cx,Y=cy):
    def f(d):
        for i in range(n):
            a=i*2*np.pi/n+ph;r=r1*(1 if i%2 else .72);d.polygon([((X+np.cos(a+w)*r0)*2,(Y+np.sin(a+w)*r0)*2),((X+np.cos(a)*r)*2,(Y+np.sin(a)*r)*2),((X+np.cos(a-w)*r0)*2,(Y+np.sin(a-w)*r0)*2)],fill=255)
    return draw(f)
def ring(b,c,y=.78,r=.40):
    X,Y,rx,ry=cx,N*y,N*r,N*r*.36
    def f(d):
        d.ellipse([(X-rx)*2,(Y-ry)*2,(X+rx)*2,(Y+ry)*2],outline=255,width=9);d.ellipse([(X-rx*.78)*2,(Y-ry*.78)*2,(X+rx*.78)*2,(Y+ry*.78)*2],outline=200,width=4)
        for i in range(16):
            a=i*np.pi/8;d.line([((X+np.cos(a)*rx*.8)*2,(Y+np.sin(a)*ry*.8)*2),((X+np.cos(a)*rx*.97)*2,(Y+np.sin(a)*ry*.97)*2)],fill=230,width=5)
    m=draw(f);b=add(b,bl(m,6),c,1.6);b=add(b,m,c,.9);b=add(b,m,'#ffffff',.35)
    col=np.clip(1-np.abs(xx-X)/(rx*.95),0,1)*np.clip((yy-N*.12)/(N*.66),0,1)*(yy<Y+ry*.4);return add(b,bl(col,5),c,.38)
def sparks(b,c,n,seed,r0=.2,r1=.46):
    g=np.random.default_rng(seed);m=np.zeros((N,N),np.float32)
    for _ in range(n):
        a=g.random()*6.3;r=N*(r0+(r1-r0)*g.random());cv2.circle(m,(int(cx+np.cos(a)*r),int(cy+np.sin(a)*r)),int(g.integers(1,4)),1,-1,cv2.LINE_AA)
    b=add(b,bl(m,5),c,2);return add(b,m,'#fff4d0',.9)
def save(n,b):
    b=1-np.exp(-np.maximum(b,0)*1.25) if 0 else np.clip(b,0,1);v=np.clip(1.28-R/(N*.56),0,1)[...,None];b=b*np.minimum(1,v*1.6);O[n]=Image.fromarray((b*255).astype(np.uint8)).resize((112,112),Image.LANCZOS)
O={}
sword=obj(43,20,0,0,10,190);shield=obj(50,14,-8,0,8,230);fist=obj(51,24,0,0,8,230);flm=obj(52,0,0,0,6,170);ice=obj(53,20,0,0,10,170);thorn=obj(54,16,0,0,8,200)
b=bg('#a86a12');m=rays(14,16,120,.13,.2,cx+34,cy-6);b=add(b,bl(m,5),'#ffb030',1.1);b=add(b,m,'#fff2c0',.6);o=fit(shield,176,-14,8,-10);b=shadow(b,o);b=over(b,o);h=bl(((xx-cx-52)**2+(yy-cy+8)**2<20**2)*1.,9);b=add(b,h,'#ffffff',1.6);save('slam',sparks(b,'#ffb030',20,1))
b=bg('#8a5a10')
for i,(r,al) in enumerate([(52,.25),(30,.4),(8,.6),(-14,1)]):
    o=fit(sword,214,0,0,r-22);b=glow(b,o,'#ffb42a',9,.5*al);b=over(b,o,al)
save('zeal',sparks(b,'#ffcf60',16,2))
b=bg('#94600f');q=(A+2.5)%(2*np.pi);arc=np.clip(1-np.abs(R-84-q*3)/(6+q*7),0,1)*(q<3.9)*np.clip(q/3.4,0,1);b=add(b,bl(arc,8),'#ffb020',1.4);b=add(b,arc**.7,'#fff3c8',1.0);o=fit(sword,196,4,14,-128);b=shadow(b,o);b=over(b,o);save('cleave',sparks(b,'#ffb030',14,3))
b=bg('#7a5210',y=.42);d=np.hypot(xx-158,yy-98);t=((xx-158)*-.707+(yy-98)*.707);w=np.abs((xx-158)*.707+(yy-98)*.707);tail=np.clip(1-w/(30*np.clip(1-t/170,0,1)+.1),0,1)*(t>0)*np.clip(1-t/175,0,1);b=add(b,bl(tail,4),'#ffb834',1.3);b=add(b,tail**2.5,'#fff6d8',1.1);b=add(b,np.exp(-(d/40)**2),'#ffc850',1.7);b=add(b,(d<25)*1.,'#ffffff',.9)
c4=draw(lambda D:(D.rectangle([(158-5)*2,(98-58)*2,(158+5)*2,(98+58)*2],fill=255),D.rectangle([(158-44)*2,(98-5)*2,(158+44)*2,(98+5)*2],fill=255)));b=add(b,bl(c4,5),'#ffd060',1.2);b=add(b,c4,'#ffffff',.75);save('bolt',sparks(b,'#ffd060',22,4))
b=bg('#6f4c12');o=fit(shield,120,0,6,0);b=over(b,o);rr=R/100;e=np.clip(1-np.abs(rr-1)/.07,0,1);b=add(b,(rr<1)*(rr**4)*.6,'#ffc850',1.);b=add(b,(rr<1)*.10,'#ffe9a0',1.);b=add(b,bl(e,5),'#ffc040',1.6);b=add(b,e,'#fff4cc',.9);h=np.exp(-(((xx-88)*.8+(yy-78)*.6)/26)**2-((-(xx-88)*.6+(yy-78)*.8)/10)**2);b=add(b,h,'#ffffff',1.1);save('shield',b)
b=bg('#8e6414',y=.6);w=np.abs(xx-cx);bm=np.clip(1-w/62,0,1);b=add(b,bm*(yy<214),'#ffbe40',.95);b=add(b,np.clip(1-w/30,0,1)*(yy<210),'#fff6d8',.6);m=rays(16,14,112,.12,.1,cx,206)*(yy>150);b=add(b,bl(m,4),'#ffb030',1.4);b=add(b,m,'#fff2c0',.6);o=fit(fist,176,0,-6,0);b=shadow(b,o,.5);b=over(b,o);save('fist',sparks(b,'#ffcf60',16,5))
b=ring(bg('#8a6a1c',y=.45),'#ffd860');m=rays(20,24,92,.1,0,cx,104);b=add(b,bl(m,4),'#ffcf50',1.2);b=add(b,m,'#fffbe0',.6);c5=draw(lambda D:(D.rectangle([(cx-9)*2,42*2,(cx+9)*2,172*2],fill=255),D.rectangle([(cx-42)*2,78*2,(cx+42)*2,96*2],fill=255)));b=add(b,bl(c5,8),'#ffe08a',1.4);b=add(b,c5,'#ffffff',.9);save('light',b)
b=ring(bg('#8a2c08',y=.45),'#ff7a1e')
def tongue(X,Y,h,w,bend,k=1.):
    v=np.clip((Y-yy)/h,0,1);X0=X+bend*v**1.6+np.sin(v*7+X)*5*v;W=w*np.abs(np.sin(np.clip(v*.9+.12,0,.99)*np.pi))**.8*(1-v**2.2)+.01;return np.clip((1-np.abs(xx-X0)/W)*2.2,0,1)*((yy<Y)&(yy>Y-h))
def fl(k):
    m=np.zeros((N,N),np.float32)
    for X,Y,h,w,bn in[(cx,190,160,44,10),(cx-32,186,104,26,-14),(cx+34,186,112,26,16),(cx-12,186,136,28,-22),(cx+16,184,128,26,26)]:m=np.maximum(m,tongue(X,Y-4*(1-k)*6,h*k,w*k,bn*k))
    return bl(m,1.6)
b=add(b,bl(fl(1),16),'#ff5a10',1.3)
for k,c in[(1,'#d8380a'),(.82,'#ff7a18'),(.62,'#ffb830'),(.4,'#fff2b0')]:
    m=fl(k)[...,None];b=b*(1-m)+H(c)*m
save('fire',sparks(b,'#ff8a20',18,6))
b=ring(bg('#1c5a96',y=.45),'#6cc8ff');o=fit(ice,160,0,-20);b=glow(b,o,'#50b0ff',18,1.);b=over(b,o);save('cold',sparks(b,'#a0e0ff',18,7))
b=ring(bg('#8a1c14',y=.45),'#ff5a3a');o=fit(obj(51,24,180,0,-8,230),160,0,-20);b=glow(b,o,'#ff3a1e',18,1.);b=over(b,o);save('might',sparks(b,'#ff9a5a',14,8))
b=ring(bg('#5c1c78',y=.45),'#c86cff');o=fit(thorn,172,0,-20);b=glow(b,o,'#a040f0',18,1.1);b=over(b,o);save('retri',sparks(b,'#d090ff',14,9))
out={}
c=Image.new('RGB',(6*150,300))
for i,(n,im) in enumerate(O.items()):
    B=io.BytesIO();im.save(B,'webp',quality=90);out[n]='data:image/webp;base64,'+base64.b64encode(B.getvalue()).decode();c.paste(im.resize((144,144)),((i%6)*150,i//6*150))
json.dump(out,open('icons.json','w'));c.save('/home/claude/z.png');print(sum(map(len,out.values())))
f=shot(T(twist=24),0,14,51,300,300,150,2);x0,y0,w0,h0=cv2.boundingRect(f[...,3]);Image.fromarray(f[y0:y0+h0,x0:x0+w0]).save('fist.webp',quality=88);print('fist',w0,h0)
