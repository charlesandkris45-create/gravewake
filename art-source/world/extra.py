from set import *
import set as Z
def ext(f,h=None,box=None):
    i=Image.open(f).convert('RGBA')
    if box:i=i.crop((box[0],box[1],box[0]+box[2],box[1]+box[3]))
    s=S(*i.size);s.a=np.array(i);return s
ND={"w0":[594,0,58,124],"w4":[120,193,58,124],"w7":[300,193,58,124],"w1":[654,0,58,124],"wall0":[642,193,58,124],"wall1":[702,193,58,124]}
def facade():
    s=S(352,142);x=0
    for k in ('wall0','w7',None,'w4','wall1','w0'):
        pass
    x=0
    for k in ('w7','w0',None,'w4','w1'):
        if k is None:s.blit(A['cdr']['s'],x+12,0);[s.blit(ext('129.webp',None,ND['wall0']),q,0) for q in()];x+=120;continue
        s.blit(ext('129.webp',None,ND['wall0' if k in('w7','w4') else 'wall1']),x,0);s.blit(ext('129.webp',None,ND[k]),x,0);x+=58
    b=ext('129.webp',None,ND['wall1'])
    for x in(116,220):
        q=S(12,124);q.blit(b,0,0);s.blit(q,x,0)
    for x in(0,98,216,312):s.blit(A['but']['s'],x if x<312 else 312,2)
    return s
reg('fac',facade(),'Cathedral from outside','g3')
def path():
    s=flags(192,192,81,STONE,3.0,5,2.0);keep=np.random.default_rng(2).random(81)<.72;st=keep[s.k]&(s.e>=2);sh=shift(st,1,1)&~st;a=s.a.copy();moss(s,st,12,1.5);a=s.a.copy()
    o=S(192,192);o.a[sh]=(8,6,5,170);o.a[st]=a[st];return o
reg('pth',path(),'Path stones','g0')
def gateopen():
    s=plain(12,96)
    for i,(w,b) in enumerate(((66,4.6),(56,3))):solid(s,arch(s,48,12+i*5,w,88-i*5),CRYPT,b,40+i,.35,1)
    a=arch(s,48,22,48,78);Y=np.mgrid[:100,:96][0];s.flat(a,(5,4,5));s.a[a,:3]=np.stack([10+(Y-20)*1.3,6+(Y-20)*.7,6+(Y-20)*.25],-1)[a].clip(0,255).astype(np.uint8)
    for i in range(5):s.put(s.rect(24,70+i*6,48,2)&a,1.5+i*.5,CRYPT)
    s.blit(bigskull(),41,6);return s
reg('cgo',gateopen(),'Crypt gate, open','c1')
def mauclosed():
    s=S(176,190);s.a=A['mau']['s'].a.copy();a=arch(s,88,96,38,70);s.flat(a,(6,6,8))
    for x in range(72,106,7):s.put(s.rect(x,90,3,80)&a,2.6,IRON);s.put(s.rect(x,90,1,80)&a,4,IRON)
    for y in(118,144):s.put(s.rect(60,y,60,3)&a,3,IRON)
    return s
reg('mac',mauclosed(),'Mausoleum, barred','g3')
# teleport icons
PAP=H('#1a120a #4a3418 #8a6a3a #c0a068 #e4cf9a #f8ecc8');BLU=H('#0a1430 #16306a #2a5cc0 #4aa0ff #a8e0ff #f0fbff')
def scroll():
    s=S(24,24);m=s.poly([(6,5),(19,5),(17,19),(4,19)]);s.put(m,4+noise(24,24,1,2)*.35,PAP)
    for y in(3,18):
        m=s.rect(3 if y>9 else 5,y,17,4);s.put(m,3.2,PAP);s.put(s.rect(3 if y>9 else 5,y,17,1),5,PAP);s.put(s.rect(3 if y>9 else 5,y+3,17,1),1.6,PAP)
    m=s.ell(11.5,12,4.3,4.3)&~s.ell(11.5,12,2.6,2.6);s.put(m,2.6,BLU);s.put(s.ell(11.5,12,1.6,1.6),3.6,BLU);return s.outline()
def book():
    s=S(24,24);s.put(s.rect(4,3,16,18),1.7,BLU);s.put(s.rect(4,3,16,1)|s.rect(4,3,3,18),2.4,BLU);s.put(s.rect(5,19,15,2),4.6,PAP);s.put(s.rect(18,4,2,15),4,PAP)
    m=s.ell(12.5,11,5,5)&~s.ell(12.5,11,3.4,3.4);s.put(m,3.7,BLU);s.put(s.ell(12.5,11,1.8,1.8),5,BLU)
    for x,y in((7,4),(16,4),(7,16),(16,16)):s.flat(s.rect(x,y,2,2),(224,176,74))
    return s.outline()
def picon():
    s=S(40,40);Y,X=np.mgrid[:40,:40];d=np.hypot((X-19.5)/13,(Y-19.5)/17);a=np.arctan2((Y-19.5)/17,(X-19.5)/13);v=2.4+np.sin(a*3+d*9)*1.5+(1-d)*2.2;m=d<1;s.put(m,v,BLU);s.put(m&(d>.86),4.3,BLU);return s.outline()
for k,f in(('scr',scroll),('bok',book),('pic',picon)):reg(k,f(),k,'t')
