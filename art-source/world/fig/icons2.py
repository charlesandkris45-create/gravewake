import re
src=open('icons.py').read().replace('from r8 import','from r9 import');i=src.index("O={}\nsword=");exec(src[:i]);O={}
exec(src[src.index("def tongue("):src.index("b=add(b,bl(fl(1),16)")])
Fi,Co,Li,Gr,Pu,Re,Go='#ff7a1e','#6cc8ff','#a98cff','#54e08a','#b060f0','#ff4a30','#ffb030'
def mon(k,Q,yaw=-35,S=120,size=190,dx=0,dy=0,pitch=14):
    f=shot(Q,yaw,pitch,k,520,520,S,2).astype(np.float32)/255;f=np.pad(f,((0,0),(0,0),(0,0)));bb=cv2.boundingRect((f[...,3]*255).astype(np.uint8));s=size/max(bb[2:]);M=np.float32([[s,0,cx+dx-s*(bb[0]+bb[2]/2)],[0,s,cy+dy-s*(bb[1]+bb[3]/2)]]);return cv2.warpAffine(f,M,(N,N),flags=cv2.INTER_AREA)
def line(P,w):
    return draw(lambda d:d.line([(a*2,b*2) for a,b in P],fill=255,width=int(w*2),joint='curve'))
def boltp(x0,y0,x1,y1,sd,n=7,j=16):
    g=np.random.default_rng(sd);P=[(x0,y0)]
    for i in range(1,n):P.append((x0+(x1-x0)*i/n+g.uniform(-j,j),y0+(y1-y0)*i/n+g.uniform(-j*.4,j*.4)))
    return P+[(x1,y1)]
def zapd(b,P,c,w=7):m=line(P,w);b=add(b,bl(m,11),c,2.2);b=add(b,bl(m,3),c,1.2);return add(b,line(P,w*.45),'#ffffff',1.)
def arcs(b,X,Y,c,a0,a1,rs=(46,70,94),w=9):
    for i,r in enumerate(rs):
        m=np.clip(1-np.abs(np.hypot(xx-X,yy-Y)-r)/(w-i*1.5),0,1);an=np.arctan2(yy-Y,xx-X);k=((an>a0)&(an<a1)).astype(np.float32);m=m*bl(k,2);b=add(b,bl(m,6),c,1.5);b=add(b,m,'#ffffff',.45-.1*i);b=add(b,m,c,.8)
    return b
def flames(b,xs,Y,h,w,cols=('#d8380a','#ff7a18','#ffb830','#fff2b0'),gl='#ff5a10'):
    def f(k):
        m=np.zeros((N,N),np.float32)
        for i,X in enumerate(xs):m=np.maximum(m,tongue(X,Y-(1-k)*18,h*(.82+.3*((i*37)%5)/5)*k,w*k,(12 if i%2 else -12)*k))
        return bl(m,1.6)
    b=add(b,bl(f(1),14),gl,1.2)
    for k,c in zip((1,.82,.62,.4),cols):m=f(k)[...,None];b=b*(1-m)+H(c)*m
    return b
def poly(P):return draw(lambda d:d.polygon([(a*2,b*2) for a,b in P],fill=255))
def shardp(b,X,Y,L,w,a,al=1):
    ca,sa=np.cos(a),np.sin(a);pt=lambda u,v:(X+u*ca-v*sa,Y+u*sa+v*ca);A1=poly([pt(-L*.5,0),pt(-L*.1,-w),pt(L*.5,0)]);A2=poly([pt(-L*.5,0),pt(-L*.1,w),pt(L*.5,0)]);b=add(b,bl(np.maximum(A1,A2),8),'#3090ff',.9*al)
    for m,c in((A1,'#e8f8ff'),(A2,'#5aa8f0')):m=m[...,None]*al;b=b*(1-m)+H(c)*m
    return b
T0=gp(sw=.2);skul=obj(42,-14,0,0,10,170);axe=obj(45,90,0,0,10,170);bone=obj(46,20,0,0,10,170);met=obj(44,0,0,0,10,170);sword=obj(43,20,0,0,10,190);shield=obj(50,14,-8,0,8,230);fist=obj(51,24,0,0,8,230);horn=obj(48,0,0,0,8,200);wall=obj(55,14,0,0,10,170)
tint=lambda o,c,k:np.dstack([o[...,:3]*(1-k)+H(c)*(o[...,:3].mean(2,keepdims=True)*1.6)*k,o[...,3:]])
# --- Sorcerer
b=bg('#7a2a08',y=.7);b=flames(b,[28,66,104,144,184,226],214,142,30);save('fwall',sparks(b,Fi,18,11))
for n,k,c,d in(('fhydra',61,Fi,'#7a2608'),('ihydra',62,Co,'#143e78'),('lhydra',63,Li,'#3a2078')):
    b=bg(d);o=mon(k,HYD['atk'][1],-40,150,200,0,2);b=glow(b,o,c,17,1.2);b=over(b,o);save(n,sparks(b,c,16,12+k))
b=bg('#8a300a');rr=R;q=np.clip(1-np.abs(rr-88-7*np.sin(A*9)-4*np.sin(A*17+1))/20,0,1);b=add(b,bl(q,9),'#ff5010',1.6);b=add(b,q**.8,'#ff8a20',1.);b=add(b,q**3,'#fff0a0',.9);m=rays(18,30,82,.05,.1);b=add(b,bl(m,4),'#ff7a1e',1.);b=add(b,np.exp(-(R/30)**2),'#ffd070',1.2);save('fnova',sparks(b,Fi,26,15))
b=bg('#7a2a08',y=.6);t=((xx-150)*-.6+(yy-150)*-.8)*-1;u=np.abs((xx-104)*.8-(yy-156)*.6*-1*0-(yy-156)*-.6);w=np.abs((xx-104)*.8+(yy-156)*.6);al=(xx-104)*.6-(yy-156)*.8;tail=np.clip(1-w/(46*np.clip(1-al/190,0,1)+.1),0,1)*(al>0)*np.clip(1-al/190,0,1);b=add(b,bl(tail,5),'#ff5a10',1.8);b=add(b,tail**2,'#ffd060',1.2);o=fit(met,104,-24,28);b=glow(b,o,Fi,16,1.3);b=over(b,o);save('meteor',sparks(b,Fi,24,16))
b=bg('#164a86');t=((xx-150)*-.707+(yy-106)*.707);w=np.abs((xx-150)*.707+(yy-106)*.707);tail=np.clip(1-w/(24*np.clip(1-t/150,0,1)+.1),0,1)*(t>-10)*np.clip(1-t/155,0,1);b=add(b,bl(tail,5),'#3a9cff',1.6);b=add(b,tail**2,'#d0f0ff',.8);b=shardp(b,146,110,132,24,-.785);save('ibolt',sparks(b,Co,20,17))
b=bg('#164a86');o=tint(fit(shield,150,0,4,0),'#7cc8ff',.75);b=glow(b,o,'#3a9cff',18,1.2);b=over(b,o)
for i in range(9):
    a=i*.698;b=shardp(b,cx+np.cos(a)*84,cy+4+np.sin(a)*84,54,11,a)
save('farmor',sparks(b,Co,14,18))
b=bg('#164a86');
for i in range(14):a=i*.4488;b=shardp(b,cx+np.cos(a)*(78+10*(i%2)),cy+np.sin(a)*(78+10*(i%2)),46,8,a,.95)
e=np.clip(1-R/50,0,1);b=add(b,np.exp(-(R/46)**2),'#3a9cff',1.4);b=add(b,(R<44)*(.35+.5*(R/44)**3),'#8fdcff',1.);b=add(b,np.exp(-(np.hypot(xx-112,yy-110)/13)**2),'#ffffff',1.2);save('orb',sparks(b,Co,18,19))
b=bg('#1c4474',y=.75);g=np.random.default_rng(4)
for X,Y,L in[(60,70,80),(112,46,64),(168,64,84),(214,104,60),(88,140,92),(146,150,104),(44,170,58),(198,186,74),(112,208,56)]:b=shardp(b,X,Y,L,L*.13,1.95)
save('blizz',sparks(b,'#e0f4ff',46,20,.05,.47))
b=bg('#2c2272',y=.6)
for i,(x1,y1) in enumerate([(34,66),(104,34),(196,44),(232,126)]):b=zapd(b,boltp(96,200,x1,y1,30+i,6,17),'#7a6aff',6)
b=add(b,np.exp(-(np.hypot(xx-96,yy-200)/30)**2),'#c0b0ff',1.6);save('cbolt',sparks(b,Li,20,21))
b=bg('#2c2272',y=.3);cl=np.zeros((N,N),np.float32)
for X,Y,r in[(70,66,38),(112,52,46),(160,56,44),(196,72,34),(130,80,42),(92,82,34)]:cl=np.maximum(cl,np.clip((r-np.hypot(xx-X,(yy-Y)*1.25))/6,0,1))
sh=np.clip((yy-20)/90,0,1)[...,None];b=add(b,bl(cl,12),'#6a58d8',.9);b=b*(1-cl[...,None])+(H('#8a86b8')*(1-sh)+H('#2c2850')*sh)*cl[...,None];b=zapd(b,boltp(120,96,88,226,41,7,18),'#7a6aff',8);b=zapd(b,boltp(168,92,186,206,43,6,14),'#7a6aff',5);save('tstorm',sparks(b,Li,14,22))
# --- Necromancer
b=bg('#1c5c28');q=np.clip(1-np.abs(R-92-6*np.sin(A*8))/17,0,1);b=add(b,bl(q,9),'#2fc050',1.5);b=add(b,q,'#7af060',.8)
for i in range(16):
    a=i*.3927;m=np.clip((13+5*(i%3)-np.hypot(xx-cx-np.cos(a)*(92+6*(i%2)),yy-cy-np.sin(a)*(92+6*(i%2))))/5,0,1);b=add(b,m,'#4ac050',.35)
o=tint(fit(skul,104,0,0),'#8af070',.55);b=glow(b,o,Gr,14,1.);b=over(b,o);save('pnova',sparks(b,Gr,18,23))
b=bg('#2c4a3a',y=.7);o=fit(wall,218,0,8);b=glow(b,o,Gr,15,.8);b=over(b,o);save('bwall',sparks(b,Gr,12,24))
b=bg('#2c4a3a',y=.4)
for X,Y,s,r in[(-62,-58,74,30),(8,-74,64,-50),(66,-46,78,70),(-34,2,84,-20),(40,18,90,40),(-70,58,70,80),(6,74,78,-65),(74,72,64,10)]:o=fit(bone,s,X,Y,r);b=glow(b,o,Gr,8,.5);b=over(b,o)
save('orain',sparks(b,Gr,20,25))
def summ(n,k,Q,c=Gr,d='#1c4a30',yaw=-30,size=180,dy=-14,**kw):
    b=ring(bg(d,y=.45),c,.84,.38);o=mon(k,Q,yaw,130,size,0,dy,**kw);b=glow(b,o,c,15,.9);b=over(b,o);save(n,sparks(b,c,14,len(n)*7))
summ('smage',60,SMG['idle'][0]);summ('golem',56,GOL['idle'][0],size=196);summ('hound',59,HOU['atk'][0],yaw=-50,size=186,dy=0);summ('revive',20,gset()['atk'][0],size=188)
sword2=fit(sword,190,0,0,40)
def curse(n,c,d,fn):
    b=bg(d);b=fn(b);save(n,sparks(b,c,16,len(n)*11))
def amp(b):
    m=rays(12,44,116,.16,.2);b=add(b,bl(m,5),'#ff3a1e',1.3);b=add(b,m,'#ffb080',.5);o=tint(fit(skul,128,0,4),'#ff7a5a',.5);b=glow(b,o,Re,12,1.);return over(b,o)
curse('amp',Re,'#7a1c14',amp)
def weak(b):
    o=fit(sword,200,0,0,-46);hf=((xx-yy)>-6)[...,None];a1=o*hf;a2=o*(1-hf);a1=np.roll(a1,(-10,12),(0,1));a2=np.roll(a2,(12,-10),(0,1));
    for q in(a1,a2):b=glow(b,q,'#6a8ad0',10,.7);b=over(b,q)
    return add(b,np.exp(-(R/26)**2),'#a0c0ff',.8)
curse('weak','#8aa8e0','#26365e',weak)
def gaze(b):
    o=fit(skul,176,0,0);b=glow(b,o,Go,14,.7);b=over(b,o)
    for X in(99,143):m=np.exp(-(np.hypot(xx-X,yy-118)/19)**2);b=add(b,m,'#ffb020',1.8);b=add(b,np.exp(-(np.hypot(xx-X,yy-118)/8)**2),'#ffffff',1.2)
    return b
curse('gaze',Go,'#5c4410',gaze)
def decr(b):
    for i,r in enumerate((104,84,64)):m=np.clip(1-np.abs(R-r)/3.5,0,1)*((A*3+i)%2<1.5);b=add(b,bl(m,4),Pu,1.6);b=add(b,m,'#e8c0ff',.8)
    G2=poly([(92,60),(164,60),(133,124),(164,196),(92,196),(123,124)]);b=add(b,bl(G2,9),Pu,.9);b=b*(1-G2[...,None]*.7)+H('#d8b8ff')*G2[...,None]*.5;S2=poly([(104,190),(152,190),(128,146)]);b=add(b,S2,'#ffe0a0',.9)
    for Y in(54,196):m=poly([(82,Y),(174,Y),(174,Y+12),(82,Y+12)]);b=b*(1-m[...,None])+H('#a07848')*m[...,None]
    return b
curse('decrep',Pu,'#3c1c60',decr)
def pact(b):
    o1=tint(fit(skul,112,-50,-4,14),'#ff6a4a',.55);o2=tint(fit(skul,112,50,-4,-14)[:,::-1],'#a05af0',.55);o2=np.roll(o2,100,1);
    b=glow(b,o1,Re,13,.9);b=over(b,o1);b=glow(b,o2,Pu,13,.9);b=over(b,o2);return zapd(b,boltp(128,34,128,214,9,8,9),'#ff70c0',4)
curse('pact','#ff70c0','#4a143c',pact)
# --- Barbarian
b=bg('#7a2008');q=(A+2.5)%(2*np.pi);arc=np.clip(1-np.abs(R-88-q*2)/(7+q*7),0,1)*(q<3.9)*np.clip(q/3.4,0,1);b=add(b,bl(arc,8),'#ff4a14',1.6);b=add(b,arc**.7,'#ffd0a0',.9);o=fit(axe,190,2,12,-36);b=shadow(b,o);b=over(b,o);save('bcleave',sparks(b,Re,14,31))
b=bg('#7a3008');o=fit(axe,196,-6,4,34);b=glow(b,o,'#ff7a1e',9,.6);b=over(b,o);o=fit(axe,196,6,4,34)[:,::-1];b=shadow(b,o);b=over(b,o);save('dswing',sparks(b,'#ff9a40',16,32))
b=bg('#5a2c0c');o=fit(skul,120,-52,6,0);b=glow(b,o,'#ffb060',10,.6);b=over(b,o);b=arcs(b,96,140,'#ff9a40',-.8,.8,(70,96,122),10);save('howl',sparks(b,'#ffb060',12,33))
b=bg('#3c4654');o=tint(fit(shield,150,0,2),'#c8d4e4',.7);b=arcs(b,cx,cy,'#a0c0e8',-3.2,3.2,(96,112),7);b=glow(b,o,'#a0c0e8',14,.9);b=over(b,o);save('ishout',sparks(b,'#d0e0ff',14,34))
b=bg('#7a0c14');D2=draw(lambda d:(d.ellipse([(cx-42)*2,(150-42)*2,(cx+42)*2,(150+42)*2],fill=255),d.polygon([(cx*2,44*2),((cx+38)*2,132*2),((cx-38)*2,132*2)],fill=255)));b=arcs(b,cx,138,'#ff4050',-3.2,3.2,(84,104),7);b=add(b,bl(D2,12),'#ff2030',1.2);s2=np.clip((xx-86)/90,0,1)[...,None];b=b*(1-D2[...,None])+(H('#ff5060')*(1-s2)+H('#7a0410')*s2)*D2[...,None];b=add(b,np.exp(-(np.hypot((xx-110)*1.5,yy-138)/17)**2),'#ffffff',.9);save('bcall',sparks(b,'#ff6070',14,35))
b=bg('#6a3c0c');o=fit(horn,170,26,6,0);b=glow(b,o,Go,14,.9);b=over(b,o);b=arcs(b,84,124,'#ffb040',2.4,3.3,(36,58,80),8);b=arcs(b,84,124,'#ffb040',-3.3,-2.4,(36,58,80),8);save('whorn',sparks(b,Go,14,36))
b=bg('#7a0c0c');o=tint(fit(fist,150,0,8)[::-1],'#ff5a4a',.35);b=flames(b,[70,104,138,176],206,170,30,('#7a0408','#d01818','#ff5a30','#ffc090'),'#ff1a10');b=shadow(b,o);b=over(b,o);save('blust',sparks(b,Re,16,37))
b=bg('#7a2a0c')
for r,al in((60,.25),(38,.4),(14,.6),(-12,1)):o=fit(axe,206,0,0,r);b=glow(b,o,'#ff6a1e',9,.5*al);b=over(b,o,al)
save('frenz',sparks(b,'#ff9a40',18,38))
b=bg('#6a3a10');m=rays(16,30,122,.1,.1);b=add(b,bl(m,5),'#ffa040',1.1);b=add(b,m,'#ffe0b0',.4)
for sx in(-1,1):
    for i in range(3):
        X=cx+sx*(62+22*i);Y=128+(6 if i%2 else -4)-i*7;m=draw(lambda d:d.ellipse([(X-15)*2,(Y-10)*2,(X+15)*2,(Y+10)*2],outline=255,width=11));b=b*(1-m[...,None])+H('#b8bcc8')*m[...,None]
o=fit(fist,140,0,0)[::-1];b=shadow(b,o);b=over(b,o);save('unstop',sparks(b,'#ffc070',16,39))
b=bg('#7a0c0c',y=.6);b=flames(b,[58,92,128,164,198],218,190,30,('#7a0408','#d01818','#ff5a30','#ffc090'),'#ff1a10');o=fit(skul,136,0,16);b=shadow(b,o);b=over(b,o)
for X in(105,140):b=add(b,np.exp(-(np.hypot(xx-X,yy-136)/13)**2),'#ff3010',1.8)
save('ramp',sparks(b,Re,16,40))
b=bg('#8a1008');b=flames(b,[38,74,110,146,184,220],234,220,32,('#6a0406','#c01414','#ff4a24','#ffb080'),'#ff1a10');o=mon(12,A['atk'][0] if 0 else BA['atk'][0] if 'BA' in globals() else gp(srp=150,er=60),-30,130,214,0,4);b=glow(b,o,Re,12,.9);b=over(b,o);save('zerk',sparks(b,Re,18,41))
out=json.load(open('icons.json')) if 0 else {}
rows=(len(O)+8)//9;c=Image.new('RGB',(9*150,rows*150))
for i,(n,im) in enumerate(O.items()):
    B=io.BytesIO();im.save(B,'webp',quality=88);out[n]='data:image/webp;base64,'+base64.b64encode(B.getvalue()).decode();c.paste(im.resize((144,144)),((i%9)*150,i//9*150))
json.dump(out,open('icons2.json','w'));c.save('/home/claude/z.png');print(len(O),sum(map(len,out.values())),list(O))
