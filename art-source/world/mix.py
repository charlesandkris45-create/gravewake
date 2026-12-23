from world import *
from pack import pack
import json
NA=json.loads('{"col":[0,0,39,191],"col1":[41,0,41,191],"w0":[594,0,58,124],"w4":[120,193,58,124],"w7":[300,193,58,124],"wall0":[642,193,58,124],"wall1":[702,193,58,124],"wall2":[0,319,58,124],"wall3":[60,319,58,124],"garg":[246,445,58,59],"pew":[0,445,122,60],"f0":[473,445,58,58],"f3":[653,445,58,58],"f5":[60,507,58,58],"braz":[393,319,32,65]}')
nd=lambda k:ext('129.webp',None,NA[k])
X={}
def add(k,s):X[k]=dict(s=s,name=k,g='g')
def jag(s,y0,seed,amp=16,left=1,right=1):
    """break the top off along a ragged line"""
    r=random.Random(seed);m=np.zeros((s.h,s.w),bool);y=y0
    for x in range(s.w):
        if x%3==0:y+=r.randint(-3,3);y=max(y0-amp,min(y0+amp,y))
        m[:max(0,y),x]=1
    s.a[m]=0;return s
def vines(s,seed,n=8,top=None,ramp=MOSS):
    r=random.Random(seed);m0=s.a[...,3]>200
    for _ in range(n):
        x=r.randint(1,s.w-2);ys=np.nonzero(m0[:,x])[0]
        if len(ys)==0:continue
        y=ys[0]+r.randint(-1,2) if r.random()<.75 else r.choice(list(ys));L=r.randint(8,int(s.h*.6))
        for q in range(L):
            if 0<=y+q<s.h and 0<=x<s.w and m0[y+q,x]:
                s.a[y+q,x,:3]=ramp[r.choice([1,2])]
                if r.random()<.45:
                    for a in(-1,1):
                        if 0<=x+a<s.w and m0[y+q,x+a]:s.a[y+q,x+a,:3]=ramp[r.choice([1,2,3])]
            if r.random()<.25:x+=r.choice([-1,1])
def grow(s,seed,th=.9):Y=XY(s)[0];moss(s,s.a[...,3]>200,seed,th,(Y/s.h-.45)*1.3)
def tuft(s,seed,cols=GRASS,n=14):
    r=random.Random(seed);xs=np.nonzero((s.a[-14:,:,3]>200).any(0))[0]
    if len(xs)==0:return
    for _ in range(n):
        x=r.randint(int(xs[0])-2,int(xs[-1])+2);b=s.h-3-r.randint(0,3)
        for q in range(r.randint(3,8)):
            if 0<=x<s.w:s.a[b-q,x]=(*cols[r.choice([3,4,5])],255)
def pad(s,l=6,t=4,r=6,b=8):
    o=S(s.w+l+r,s.h+t+b);o.blit(s,l,t);return o
def cracks(s,seed,ramp,n=4,L=16):
    r=random.Random(seed);m0=s.a[...,3]>200
    for _ in range(n):
        x,y=r.randint(4,s.w-5),r.randint(12,s.h-20);p=[(x,y)]
        for _ in range(L//2):x+=r.choice([-4,-2,2,4]);y+=r.randint(1,5);p.append((x,y))
        l=s.line(p,2)&m0;g=cv2.dilate(l.astype(np.uint8),np.ones((3,3),np.uint8))>0;s.dark(g&m0&~l,.55);s.put(l,3+noise(s.w,s.h,1.5,seed)*.9,ramp)
# forest -> cathedral
def mcol(k,seed,y):s=nd(k);jag(s,y,seed);s=pad(s);s.outline();grow(s,seed);vines(s,seed,7);tuft(s,seed);return s.shadow(s.w/2+2,s.h-5,s.w/2-4,5)
add('mc1',mcol('col',3,78));add('mc2',mcol('col1',8,120));add('mc3',mcol('col',12,20))
def mwall(seed,win,y):
    s=S(174,124);[s.blit(nd(k),i*58,0) for i,k in enumerate(('wall0','wall2','wall1'))]
    if win:s.blit(nd(win),58,0)
    r=random.Random(seed);m=np.zeros((124,174),bool);h=y
    for x in range(174):
        if x%4==0:h=int(np.clip(h+r.randint(-7,7),2,96))
        e=min(x,173-x);t=h if not(win and 54<x<120) else min(h,r.choice([2,3]));t=max(t,int(100-e*3.1));m[:t,x]=1
    s.a[m]=0;s=pad(s);s.outline();grow(s,seed,.95);vines(s,seed,20);tuft(s,seed,n=34);rock(s,[(4,s.h-3),(10,s.h-16),(24,s.h-13),(30,s.h-3)],SAND,seed,3.5,6);return s.shadow(s.w/2,s.h-6,s.w/2-4,5)
add('mw1',mwall(5,'w7',40));add('mw2',mwall(9,'w4',66));add('mw3',mwall(14,None,54))
def mgarg():s=S(70,96);bricks(s,8,54,54,34,SAND,3.8,4,11,(12,18),False);solid(s,s.rect(4,48,62,8),SAND,4.8,2,.3,1);s.blit(nd('garg'),6,-6);s.outline();grow(s,5);vines(s,6,8);tuft(s,7);return s.shadow(35,91,32,4)
add('mg1',mgarg())
def mpew():s=pad(nd('pew'));s.outline();grow(s,21,.7);vines(s,22,14);tuft(s,23,n=24);return s.shadow(s.w/2,s.h-6,s.w/2-5,4)
add('mp1',mpew())
def mfall():s=S(86,40);s.a=fallen(SAND,6).a.copy();grow(s,31,.7);tuft(s,32);return s
add('mf1',mfall())
def shrine():s=S(62,70);bricks(s,10,40,40,24,SAND,3.6,4,10,(12,18),False);solid(s,s.rect(6,34,48,7),SAND,4.8,2,.3,1);b=A['cdl']['s'];s.blit(b,13,8);s.outline();grow(s,41,1.0);tuft(s,42);return s.shadow(31,65,26,4)
add('ms1',shrine())
# cathedral -> graveyard: walls that have been broken through
def breach(seed,big):
    s=nd('wall0' if big else 'wall2');Y,XX=XY(s);m=(((XX-29)/(19 if big else 11))**2+((Y-(62 if big else 50))/(40 if big else 22))**2+noise(58,124,2.4,seed)*.16)<1;u=np.clip(Y/124,0,1)
    s.a[m,:3]=np.stack([14+u*16,20+u*22,36+u*22],-1)[m].astype(np.uint8);r=random.Random(seed)
    for _ in range(9):
        x,y=r.randint(10,47),r.randint(20,70)
        if m[y,x]:s.a[y,x,:3]=(200,214,255)
    if big:k=s.ell(36,44,6,6)&m;s.flat(k,(222,228,240))
    e=cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0;s.dark(e&~m,.35);vines(s,seed,9);grow(s,seed+3,1.5);return s
add('mb1',breach(3,1));add('mb2',breach(8,0))
def ivywall():s=nd('wall1');vines(s,4,22);vines(s,5,14);grow(s,6,1.0);return s
add('mb3',ivywall())
def floortree():s=tree(41,120,122);rock(s,[(34,118),(40,106),(52,110),(56,119)],SAND,4,3.6,5);rock(s,[(66,119),(72,107),(84,110),(88,118)],SAND,5,3.4,5);return s
add('mt1',floortree())
# walls with the next place coming through
def cwall(k,ramp,seed,n):s=S(48,100);s.a=(A[k]['s'] if k in A and k[0]!='b' else W[{'f':'forge','b':'abyss'}[k[0]]][k]['s']).a.copy();cracks(s,seed,ramp,n,18);return s
add('ml1',cwall('cw0',LAV,3,5));add('ml2',cwall('cw1',LAV,8,4))
def crwall(k,ramp,seed):
    s=S(48,100);s.a=W['forge'][k]['s'].a.copy();r=random.Random(seed)
    for i in range(9):x=r.randint(6,42);y=r.randint(40,97);shard(s,x,y,r.randint(12,34),r.randint(5,9),r.uniform(-.6,.6),r.choice([CY,MG,BV]) if ramp is None else ramp,r.uniform(-.3,.3))
    return s
add('mk1',crwall('fw0',None,4));add('mk2',crwall('fw1',CY,9));add('mh1',cwall('bw0',LAV,5,5));add('mh2',cwall('bw1',LAV,11,4))
def lavapillar(src,seed,ramp):s=S(*[(q.w,q.h) for q in(src,)][0]);s.a=src.a.copy();cracks(s,seed,ramp,6,26);return s
add('mh3',lavapillar(W['abyss']['bcl']['s'],4,LAV));add('ml3',lavapillar(A['cpl']['s'],6,LAV))
def gearheap():
    s=S(78,48);r=random.Random(3)
    for cx,cy,q in((22,30,14),(52,28,16),(38,20,11)):
        Y,XX=XY(s);th=np.arctan2(Y-cy,XX-cx);d=np.hypot(XX-cx,(Y-cy)*1.25);m=d<q+np.where(np.sin(th*8)>0,3,0);under(s,m,IRON[0]);s.put(m,3+bevel(m,1.1),GOLD);s.flat((d<q*.55)&(d>q*.25),FB[0])
    s.outline();return s.shadow(38,43,34,4)
add('me1',gearheap())
def voidcr():
    s=S(92,124);r=random.Random(5);L=cluster(92,124,CY,3,8);s.a=L.a.copy();m=s.a[...,3]>200;n=noise(92,124,5,3)+(XY(s)[0]/124-.5)*2.4;k=m&(n>.1);lum=s.a[...,:3].mean(-1)/255*5.4;s.put(k,lum,GLO);tent(s,14,118,62,8,3,1);tent(s,80,118,54,7,9,-1);return s
add('mv1',voidcr())
if __name__=='__main__':
    pack(X,list(X),'sheet_mix',640);c=Image.new('RGB',(1500,620),(58,64,58));d=ImageDraw.Draw(c);x=y=6;rh=0
    for k,a in X.items():
        i=a['s'].img()
        if x+i.width>1494:x=6;y+=rh+16;rh=0
        c.paste(i,(x,y+11),i);d.text((x,y),k);x+=i.width+8;rh=max(rh,i.height)
    c.save('../z.png')
