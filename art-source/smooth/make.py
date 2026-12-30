"""In-between pictures for figures that already have their drawings: python3 make.py <sheet.js> <figure> <out folder> <model folder>
Standing 8, walking 16, attack 19 to 21, casting 21, dying 11 to 16. The drawings themselves are kept dot for dot; between two of them RIFE v4.6
(pip rife-ncnn-vulkan-python-tntwise, model from github.com/nihui/rife-ncnn-vulkan) makes what is missing. An in-between in which a weapon
fades or doubles is thrown away and the nearest drawing is shown for longer. Writes <figure>.webp, <figure>.json and a sheet to look at."""
import re,json,base64,io,sys,math,numpy as np
from PIL import Image
SRC,K,OUT,MODEL=sys.argv[1:5];sys.argv=['x']
from rife_ncnn_vulkan_python import Rife
s=open(SRC).read();t=re.search(r'\{"\w+?_(?:idle|walk|atk|die)":\[\[\[',s);A,_=json.JSONDecoder().raw_decode(s[t.start():])
im=Image.open(io.BytesIO(base64.b64decode(re.search(r'data:image/\w+;base64,([A-Za-z0-9+/=]+)',s)[1]))).convert('RGBA')
A={k[len(K)+1:]:v for k,v in A.items() if k.startswith(K+'_')}
if K=='hulk':A['atk']=[A['idle'][0]]+A['atk']+[A['idle'][0]]
R0=[r for v in A.values() for f in v for r in f]
L=max(r[4] for r in R0)+6;T=max(r[5] for r in R0)+6;W=math.ceil((L+max(r[2]-r[4] for r in R0)+6)/32)*32;H=math.ceil((T+max(r[3]-r[5] for r in R0)+6)/32)*32
rife=Rife(gpuid=-1,model=MODEL,num_threads=1,width=W,height=H)
def full(r):
    c=Image.new('RGBA',(W,H));c.paste(im.crop((r[0],r[1],r[0]+r[2],r[1]+r[3])),(L-r[4],T-r[5]));a=np.asarray(c).astype(np.float32).copy();a[...,:3]*=a[...,3:]/255;return a
def step(a,b,t):
    o=[]
    for bg in(0,255):
        q=[Image.fromarray(np.clip(f[...,:3]+bg*(1-f[...,3:]/255),0,255).astype(np.uint8)) for f in(a,b)];o.append(np.asarray(rife.process(q[0],q[1],timestep=t)).astype(np.float32))
    al=np.clip(255-np.median(o[1]-o[0],2),0,255);return np.dstack([np.minimum(o[0],al[...,None]),al])
solid=lambda f:float((f[...,3]>200).sum())
ghost=lambda f:float(((f[...,3]>28)&(f[...,3]<190)).sum())
def pale(f):# the worst small patch: how much of it is see-through
    m=((f[...,3]>24)&(f[...,3]<200)).astype(np.float32);c=np.pad(m,((1,0),(1,0))).cumsum(0).cumsum(1);n=9;return float((c[n:,n:]-c[:-n,n:]-c[n:,:-n]+c[:-n,:-n]).max()/(n*n))
def reach(f):# how far the farthest solid part is from the body: a blade that is gone makes it short
    y,x=np.where(f[...,3]>150);return float(np.percentile(np.hypot(x-np.median(x),y-np.median(y)),99.5))
def plan(a,n):
    want={'idle':8,'walk':16,'atk':20,'call':20,'die':12}[a];loop=a in('idle','walk');return max(1,round(want/(n if loop else n-1))),loop
F=[];bad=0;tot=0
for a,v in A.items():
    k,loop=plan(a,len(v))
    for d in range(8):
        D=[full(f[d]) for f in v];m=len(D);j=0
        for i in range(m if loop else m-1):
            x,y=D[i],D[(i+1)%m]
            for q in range(k):
                if q==0:f=x;z=0
                else:
                    f=step(x,y,q/k);u=q/k;tot+=1;so=solid(x)*(1-u)+solid(y)*u;gh=ghost(x)*(1-u)+ghost(y)*u
                    # paler or more smeared than the drawings on both sides: not good enough to show
                    z=solid(f)<so*.90 or ghost(f)-gh>so*.085 or pale(f)>max(pale(x),pale(y))+.13 or a in('atk','call') and reach(f)<min(reach(x),reach(y))*.93
                    if z:bad+=1;f=x if u<.5 else y
                F.append((a,j,d,f,bool(z)));j+=1
        if not loop:F.append((a,j,d,D[-1],False))
cut={};T2=[]
for a,j,d,f,z in F:
    al=f[...,3:];c=np.where(al>0,f[...,:3]/np.maximum(al,1)*255,0);p=np.dstack([np.clip(c,0,255),np.where(f[...,3]<10,0,f[...,3])]).astype(np.uint8);ys,xs=np.where(p[...,3]>12)
    x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;q=p[y0:y1,x0:x1];h=(q.shape,q.tobytes());cut.setdefault(h,q);T2.append((a,j,d,h,int(L-x0),int(T-y0)))
SW=1024 if len(cut)*np.mean([q.shape[0]*q.shape[1] for q in cut.values()])<3.6e6 else 2048;X=Y=h0=0;pos={}
for h,q in sorted(cut.items(),key=lambda t:-t[1].shape[0]):
    g,w=q.shape[:2]
    if X+w+2>SW:X=0;Y+=h0+2;h0=0
    pos[h]=(X,Y);X+=w+2;h0=max(h0,g)
S=Image.new('RGBA',(SW,Y+h0));M={}
for h,q in cut.items():S.paste(Image.fromarray(q),pos[h])
for a,j,d,h,ax,ay in T2:M.setdefault(a,{}).setdefault(j,{})[d]=[*pos[h],h[0][1],h[0][0],ax,ay]
M={K+'_'+a:[[v[j][d] for d in range(8)] for j in sorted(v)] for a,v in M.items()}
S.save(f'{OUT}/{K}.webp',quality=84,alpha_quality=80,method=6);json.dump(M,open(f'{OUT}/{K}.json','w'),separators=(',',':'))
print(K,S.size,{k.split('_')[-1]:len(v) for k,v in M.items()},'in-betweens',tot,'thrown away',bad,flush=True)
cw=W;n=max(len(v) for v in M.values());rows=[(a,d) for a in M for d in(0,2,5)];o=Image.new('RGBA',(n*cw,len(rows)*H),(86,86,96,255))
for y,(a,d) in enumerate(rows):
    for j,f in enumerate(M[a]):r=f[d];o.alpha_composite(S.crop((r[0],r[1],r[0]+r[2],r[1]+r[3])),(j*cw+L-r[4],y*H+T-r[5]))
z=min(1,2400/o.width);o.convert('RGB').resize((int(o.width*z),int(o.height*z)),Image.LANCZOS).save(f'{OUT}/{K}.jpg',quality=88)
