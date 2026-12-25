# snow over the pieces the world already has: north.webp + north.json (names n_...). SPR=folder of single sprites, K9=path to k
import os,json,sys
import numpy as np,cv2
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__));SPR=os.environ['SPR']+'/'
def nz(h,w,s,seed,tile=False):
    r=np.random.default_rng(seed)
    if tile:
        g=r.standard_normal((max(1,round(h/s)),max(1,round(w/s)))).astype(np.float32);g=np.tile(g,(3,3));H,W=h*3,w*3;return cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC)[h:2*h,w:2*w]
    return cv2.resize(r.standard_normal((int(h/s)+3,int(w/s)+3)).astype(np.float32),(int(s*(int(w/s)+3)),int(s*(int(h/s)+3))),interpolation=cv2.INTER_CUBIC)[:h,:w]
SN=np.array([[132,146,170],[168,182,204],[204,214,230],[232,238,247]],np.float32)
def cold(c,k=.55):
    g=c@np.array([.3,.55,.15],np.float32);t=g[...,None]*np.array([.86,.98,1.18],np.float32);return c*(1-k)*np.array([.9,.96,1.06],np.float32)+t*k
def snow(im,depth=5,amt=1.,k=.5,seed=1,icicles=True):
    a=np.array(im.convert('RGBA'));h,w=a.shape[:2];al=a[...,3]>40;c=cold(a[...,:3].astype(np.float32),k);lum=a[...,:3].astype(np.float32).mean(2);n=nz(h,w,4,seed);n2=nz(h,w,1.6,seed+1)
    # how far below open air each point is
    run=np.zeros((h,w),np.float32);cur=np.zeros(w,np.float32)
    for y in range(h):cur=np.where(al[y],cur+1,0);run[y]=cur
    top=al&(run<=np.maximum(1,(depth+n*depth*.45)*amt))
    # and every ledge inside: a bright row right under a dark one
    up=np.roll(lum,2,0);ledge=al&(lum-up>(16+n*8))&(up<lum*.75)&(run>depth);ledge=ledge|(np.roll(ledge,1,0)&al&(n2>-.4));lit=al&(lum>np.percentile(lum[al],72) if al.any() else False)&(n+n2*.6>1.05-amt*.35)
    m=top|((ledge|lit)&(n>-1.1+(1-amt)))
    # drifts, not salt: drop specks, close pinholes
    u=m.astype(np.uint8);nb=cv2.filter2D(u,-1,np.ones((3,3),np.uint8),borderType=cv2.BORDER_CONSTANT);u=((u>0)&(nb>=5)|(nb>=7)).astype(np.uint8);c_,lb,st_,_=cv2.connectedComponentsWithStats(u,connectivity=4);u[np.isin(lb,np.where(st_[:,4]<9)[0])]=0;m=(u>0)&al
    b=np.clip(1.9+.5*n2+.35*n-(run/ max(1,depth)<.35)*-.9-(np.roll(m,-1,0)==0)*1.1,0,3);s=SN[np.round(b).astype(int)];c=np.where(m[...,None],s,c)
    if icicles:
        # rime hanging from undersides
        und=al&~np.roll(al,-1,0);r=np.random.default_rng(seed+5)
        for x in range(0,w,3):
            for y in np.where(und[:h-8,x])[0]:
                if y>h*.72 or r.random()>.16*amt:continue
                L=r.integers(2,6)
                for i in range(L):
                    if y+1+i<h and not al[y+1+i,x]:c[y+1+i,x]=[190,215,240];a[y+1+i,x,3]=255
    o=np.dstack([c.clip(0,255),a[...,3]]).astype(np.uint8);return Image.fromarray(o)
def ground(w,h,seed,kind):
    n1,n2,n3=nz(h,w,16,seed,True),nz(h,w,6,seed+1,True),nz(h,w,2,seed+2,True);v=n1*.5+n2*.4+n3*.22
    if kind=='snow':b=np.clip(1.6+v*.5,0,3);P=np.array([[150,162,184],[166,177,197],[181,191,209],[200,208,223]],np.float32)
    if kind=='trail':b=np.clip(1.5+v*.9,0,3);P=np.array([[98,100,112],[116,119,132],[136,140,154],[158,164,180]],np.float32)
    if kind=='ice':b=np.clip(1.5+v*.7,0,3);P=np.array([[34,62,88],[46,82,112],[62,104,136],[92,138,168]],np.float32)
    c=P[np.round(b).astype(int)]
    if kind=='snow':
        r=np.random.default_rng(seed)
        for _ in range(w*h//150):x,y=r.integers(w),r.integers(h);c[y,x]=[226,233,245]
        g=n2-np.roll(n2,2,0);c[g>1.]=[142,154,178]
    if kind=='ice':
        r=np.random.default_rng(seed)
        for _ in range(max(2,w*h//900)):
            x,y=float(r.integers(w)),float(r.integers(h));a=r.random()*6.28
            for i in range(r.integers(8,26)):c[int(y)%h,int(x)%w]=[150,190,214];x+=np.cos(a);y+=np.sin(a)*.7;a+=r.normal(0,.35)
    return Image.fromarray(np.dstack([c.clip(0,255),np.full((h,w),255)]).astype(np.uint8))
E1=lambda n:Image.open(SPR+n+'.png').convert('RGBA')
O={}
for i,s in enumerate(['pine','oak','elm','dead0','dead1','dead2','dead3','rock0','rock1','rock3','moss0','moss1','snag','stump','stump1','log0','log1','bush','thorn','rock2','z_tr0','z_tr1','z_mt1','z_ang','z_obe','z_hs1','z_hs3','z_hs5','z_hs6','z_lmp','z_sgn','z_pst','z_cs1','z_cs2','z_cs3','z_mac','z_mau','z_fe0','z_ctd','z_mc1','z_mc2','z_mc3','z_mw3','z_mw1']):O['n_'+s.replace('z_','')]=snow(E1(s),depth=7 if s in('pine','oak','elm') else 5,amt=1.15,seed=i*7+1)
# indoors the frost is thinner: rime on the ledges, cold light on everything
for i,s in enumerate(['altar','alt1','organ','pew','pew1','col','col1','lect','desk','desk1','bar0','bar1','bar2','crate','crate1','garg','garg1','braz','arch','z_cgt','z_cgo','z_cof','z_coo','z_sar','z_cdl']):O['n_'+s.replace('z_','')]=snow(E1(s),depth=3,amt=.7,k=.6,seed=i*5+400,icicles=s not in('braz','z_cdl'))
for i,s in enumerate(['wall0','wall1','wall2','wall3','w0','w1','w2','w3','w4','w5','w6','w7','rose','z_mb1','z_mb2']):O['n_'+s.replace('z_','')]=snow(E1(s),depth=2,amt=.45,k=.62,seed=i*3+700)
for i in range(8):
    f=E1('f%d'%i);a=np.array(f);h,w=a.shape[:2];c=cold(a[...,:3].astype(np.float32),.75)*np.array([1.16,1.2,1.16],np.float32);n=nz(h,w,14,i+50)*.6+nz(h,w,4,i+60)*.45;m=n>.62;c[m]=(c[m]*.35+np.array([128,144,170])*.65);m=n>1.05;c[m]=[170,184,206];O['n_f%d'%i]=Image.fromarray(np.dstack([c.clip(0,255),a[...,3]]).astype(np.uint8))
for i,s in enumerate(['x0','x1','x3']):f=np.array(E1(s));f[...,:3]=(cold(f[...,:3].astype(np.float32),.6)*1.1).clip(0,255);O['n_'+s]=Image.fromarray(f)
for k in list(O):
    if k[:3]=='n_f' and k[3:].isdigit() or k in('n_x0','n_x1','n_x3'):O[k]=O[k].resize((48,48),Image.LANCZOS)
# the abbey's own walls, 48 x 100, with its windows let in
W0=[snow(E1(n),depth=2,amt=.5,k=.6,seed=60+i) for i,n in enumerate(('z_cw0','z_cw1','z_cw1','z_ni1','z_ni0','z_ni1'))]
O['n_aw0'],O['n_aw1'],O['n_ab0'],O['n_ab1'],O['n_aw6']=W0[0],W0[1],W0[2],W0[3],W0[4]
for j,w_ in enumerate(('w1','w4','w6','w7')):
    b=W0[j%2].copy();g=O['n_'+w_].resize((40,82),Image.LANCZOS);g=np.array(g);g[...,3]=(g[...,3]>120)*255;g[...,:3]=(g[...,:3]*np.array([1.05,1.12,1.25])).clip(0,255);g=Image.fromarray(g);b.paste(g,(4,9),g);O['n_aw%d'%(j+2)]=b
p=np.array(E1('z_pth'));h,w=p.shape[:2];c=cold(p[...,:3].astype(np.float32),.6)*1.15;n=nz(h,w,12,9)*.6+nz(h,w,3,8)*.5;c[n>.45]=[150,164,188];p[...,:3]=c.clip(0,255);O['n_pth']=Image.fromarray(p)
# one snow, four ways: every tile keeps the same rim, so no seam shows
B_=np.array(ground(96,96,100,'snow')).astype(np.float32)
yy_,xx_=np.mgrid[0:48,0:48];e_=np.minimum(np.minimum(xx_,47-xx_),np.minimum(yy_,47-yy_)).astype(np.float32);rim=np.array(ground(48,48,100,'snow')).astype(np.float32)
for i in range(4):
    t=np.array(ground(48,48,100+i,'snow')).astype(np.float32);k=np.clip((e_-5+nz(48,48,5,300+i)*3)/7,0,1)[...,None]>.5;O['n_sn%d'%i]=Image.fromarray(np.where(k,t,rim).astype(np.uint8))
O['n_str']=ground(48,48,130,'trail');O['n_wa']=ground(96,96,140,'ice')
f=np.array(E1('z_cfa'));O['n_cfa']=snow(Image.fromarray(f),depth=6,amt=.9,k=.45,seed=77);O['n_cgc']=snow(E1('z_cgc'),depth=3,amt=.7,seed=78);O['n_cgx']=snow(E1('z_cgx'),depth=3,amt=.7,seed=79);O['n_fac']=snow(E1('z_fac'),depth=4,amt=.8,seed=80)
# great ribs and a half-buried skull, sculpted
if os.environ.get('K9'):
    src=open(here+'/r.py').read();src=src[:src.index('from math')].replace('/home/claude/fig/k',os.environ['K9']);exec(src)
    for n,k,z,v in(('n_rib0',445,64,.3),('n_rib1',445,52,1.4),('n_skl',444,40,.3),('n_rack',451,58,.3),('n_sled',449,56,.3),('n_pn0',453,62,.3),('n_pn1',453,66,1.7),('n_pn2',453,54,2.9),('n_spr',406,64,.3)):
        f=many([(pose(fl=v),0,26,k,260,240,z,3)])[0];x,y,w,h=cv2.boundingRect(f[...,3]);f=f[y:y+h,x:x+w].copy();f[...,:3]=(f[...,:3]*(np.array([.74,.86,1.06]) if 'pn' in n else np.array([.86,.92,1.]))).clip(0,255);O[n]=Image.fromarray(f)
    # the bone gate of Stillbone, seen from outside
    P_=os.environ['HUT']+'/';w_=Image.open(P_+'wall.png');g_=Image.open(P_+'gate.png');c=Image.new('RGBA',(352,150));w_=w_.resize((78,80),Image.LANCZOS)
    for X in(0,56,232,284):c.paste(w_,(X-6 if X<100 else X,58),w_)
    g_=g_.resize((222,131),Image.LANCZOS);c.paste(g_,(65,16),g_);c=np.array(c);c[...,3]=(c[...,3]>120)*255;c[...,:3]=(c[...,:3]*.86).astype(np.uint8);O['n_gfr']=Image.fromarray(c)
    g_=np.array(Image.open(P_+'gate.png').resize((222,131),Image.LANCZOS));g_[...,3]=(g_[...,3]>120)*255;g_[...,:3]=(g_[...,:3]*.86).astype(np.uint8);O['n_gat']=Image.fromarray(g_)
W=1024;L=sorted(O,key=lambda k:-O[k].height);X=Y=H=0;pl={}
for k in L:
    w,h=O[k].size
    if X+w+2>W:X=0;Y+=H+2;H=0
    pl[k]=[X,Y,w,h];X+=w+2;H=max(H,h)
o=Image.new('RGBA',(W,Y+H))
for k in L:o.paste(O[k],tuple(pl[k][:2]))
o.save(here+'/north.webp',quality=90,alpha_quality=100,method=6,exact=True);json.dump(pl,open(here+'/north.json','w'),separators=(',',':'));print(o.size,os.path.getsize(here+'/north.webp'))
b=Image.new('RGBA',o.size,(40,44,56,255));b.alpha_composite(o);b.convert('RGB').save(os.environ.get('OUT','/tmp')+'/north.png')
