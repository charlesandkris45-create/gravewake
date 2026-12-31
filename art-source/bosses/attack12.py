"""The bosses' new attacks: python3 attack12.py <boss pack folder> <rife model folder> [names]
Twelve drawings for each of eight views (Gravewake_Bosses_and_Completed_Enemy_Animations.zip) become 21 frames. The drawings stay as drawn; each view is set to
the size, footing and tone he has in the game, and nine in-betweens are made where he moves most. An in-between in which a weapon fades is thrown away."""
import sys,re,json,base64,io,os,math,numpy as np
from PIL import Image
PACK,MODEL=sys.argv[1:3];WHO=sys.argv[3:] or ['sexton','silith','varkhul','hulk'];sys.argv=['x']
from rife_ncnn_vulkan_python import Rife
A=os.environ.get('GW_ASSETS') or os.path.dirname(os.path.abspath(__file__))+'/../../app/src/main/assets/'
NAME={'warden':'Grave_Warden','silith':'Queen_Silith','varkhul':'Lord_Varkhul','sexton':'Malgrim','hulk':'Gravebound_Hulk'}
MAN=json.load(open(PACK+'/animation_manifest.json'))['full_direction_candidates']
W,H,CX,CY=384,352,192,300;rife=Rife(gpuid=-1,model=MODEL,num_threads=1,width=W,height=H)
IMG=r'data:image/\w+;base64,([A-Za-z0-9+/=]+)';op=lambda b:Image.open(io.BytesIO(base64.b64decode(b))).convert('RGBA')
def pre(c):a=np.asarray(c).astype(np.float32).copy();a[...,:3]*=a[...,3:]/255;return a
def step(a,b,t):
    o=[]
    for bg in(0,255):
        q=[Image.fromarray(np.clip(f[...,:3]+bg*(1-f[...,3:]/255),0,255).astype(np.uint8)) for f in(a,b)];o.append(np.asarray(rife.process(q[0],q[1],timestep=t)).astype(np.float32))
    al=np.clip(255-np.median(o[1]-o[0],2),0,255);return np.dstack([np.minimum(o[0],al[...,None]),al])
solid=lambda f:float((f[...,3]>200).sum());ghost=lambda f:float(((f[...,3]>28)&(f[...,3]<190)).sum())
def pale(f):
    m=((f[...,3]>24)&(f[...,3]<200)).astype(np.float32);c=np.pad(m,((1,0),(1,0))).cumsum(0).cumsum(1);n=9;return float((c[n:,n:]-c[:-n,n:]-c[n:,:-n]+c[:-n,:-n]).max()/(n*n))
def reach(f):y,x=np.where(f[...,3]>150);return float(np.percentile(np.hypot(x-np.median(x),y-np.median(y)),99.5))
def box(a):m=a[...,3]>60;y=np.nonzero(m.any(1))[0];x=np.nonzero(m.any(0))[0];return x[0],y[0],x[-1]+1,y[-1]+1
def body(a):y,x=np.where(a[...,3]>128);return float(np.median(x))
def main(k):
    f=A+('bst_hulk.js' if k=='hulk' else f'boss_{k}.js');s=open(f).read();P=[op(b) for b in re.findall(IMG,s)];i=re.search(r'\{"\w+_idle":',s).start();G,n=json.JSONDecoder().raw_decode(s[i:]);old=G[k+'_atk']
    c=[c for c in MAN if c['file'].endswith(f'{NAME[k]}_attack.png')][0];S=Image.open(PACK+'/'+c['file']).convert('RGBA');w,h=c['cell_width'],c['cell_height'];px,py=c['pivot'];D=[];z=[];tone=[]
    def was(r):
        p=(P[r[6]] if len(r)>6 else P[0]).crop((r[0],r[1],r[0]+r[2],r[1]+r[3]));q=Image.new('RGBA',(W,H));q.paste(p,(CX-r[4],CY-r[5]));return q
    for d in range(8):
        o=np.asarray(was(G[k+'_idle'][0][d]));q=Image.new('RGBA',(W,H));q.paste(S.crop((0,d*h,w,(d+1)*h)),(CX-px,CY-py));q=np.asarray(q);bo,bq=box(o),box(q);g=(bo[3]-bo[1])/(bq[3]-bq[1]);z.append(min(1.1,max(.93,g)))
        mo,mq=o[...,3]>230,q[...,3]>230;tone.append([[o[mo][:,j].mean(),o[mo][:,j].std(),q[mq][:,j].mean(),q[mq][:,j].std()] for j in range(3)])
    T=np.array(tone).mean(0);gain=np.clip(T[:,1]/T[:,3],.8,1.2);bias=T[:,0]-T[:,2]*gain
    if k=='sexton':gain[:]=gain.mean();bias[:]=(T[:,0]-T[:,2]*gain).mean()# his wood stays brown
    print(k,'size',np.round(z,3),'tone',np.round(gain,2),np.round(bias,1))
    for d in range(8):
        v=[];g=z[d];o=np.asarray(was(G[k+'_idle'][0][d]))
        for j in range(12):
            q=S.crop((j*w,d*h,(j+1)*w,(d+1)*h)).resize((round(w*g),round(h*g)),Image.LANCZOS);u=Image.new('RGBA',(W,H));u.paste(q,(0,0));v.append((np.asarray(q)))
        # first picture on his standing one: feet on the same line, body in the same place
        b0=box(v[0]);b1=box(o);X=round(body(o)-body(v[0]));Y=b1[3]-b0[3];R=[]
        for q in v:
            q=q.astype(np.float32).copy();q[...,:3]=np.clip(q[...,:3]*gain+bias,0,255);u=Image.new('RGBA',(W,H));u.paste(Image.fromarray(q.astype(np.uint8)),(X,Y));R.append(pre(u))
        D.append(R)
    mv=[np.mean([np.abs(D[d][j]-D[d][j+1]).mean() for d in range(8)]) for j in range(11)];gaps=sorted(np.argsort(mv)[2:].tolist());F=[];at=[];bad=0
    for j in range(12):
        at.append(len(F));F.append([D[d][j] for d in range(8)])
        if j in gaps:
            row=[]
            for d in range(8):
                x,y=D[d][j],D[d][j+1];f0=step(x,y,.5);so=(solid(x)+solid(y))/2;gh=(ghost(x)+ghost(y))/2
                if solid(f0)<so*.93 or ghost(f0)-gh>so*.08 or pale(f0)>max(pale(x),pale(y))+.60 or reach(f0)<min(reach(x),reach(y))*.95:bad+=1;f0=y if j>=4 else x
                row.append(f0)
            F.append(row)
    print('  frames',len(F),'drawings at',at,'thrown away',bad,'of',len(gaps)*8)
    cut={};rec=[]
    for fr in F:
        L=[]
        for q in fr:
            al=q[...,3:];p=np.dstack([np.clip(np.where(al>0,q[...,:3]/np.maximum(al,1)*255,0),0,255),np.where(q[...,3]<10,0,q[...,3])]).astype(np.uint8);ys,xs=np.where(p[...,3]>12);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
            q=p[y0:y1,x0:x1];kk=(q.shape,q.tobytes());cut.setdefault(kk,q);L.append((kk,int(CX-x0),int(CY-y0)))
        rec.append(L)
    pages=[];X=Y=hh=0;cur=[];pos={}
    def flush():
        I=Image.new('RGBA',(2048,max(y+cut[q].shape[0] for q,x,y in cur)))
        for q,x,y in cur:I.paste(Image.fromarray(cut[q]),(x,y));pos[q]=(x,y,len(pages))
        b=io.BytesIO();I.save(b,'WEBP',quality=82,alpha_quality=80,method=6);pages.append('data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode())
    for q in sorted(cut,key=lambda q:-q[0][0]):
        gh,gw=q[0][:2]
        if X+gw+2>2048:X=0;Y+=hh+2;hh=0
        if Y+gh>2048:flush();cur=[];X=Y=hh=0
        cur.append((q,X,Y));X+=gw+2;hh=max(hh,gh)
    flush();return k,s,i,n,G,rec,cut,pos,pages,at
def save(k,s,i,n,G,rec,cut,pos,pages,at):
    f=A+('bst_hulk.js' if k=='hulk' else f'boss_{k}.js');L0=len(s)
    if k!='hulk':
        oldp=re.findall(r'"(data:image/\w+;base64,[A-Za-z0-9+/=]+)"',s);use=sorted({r[6] for v in G[k+'_atk'] for r in v});keep=[p for p in range(len(oldp)) if p not in use];nw=[oldp[p] for p in keep]+pages;ren={p:j for j,p in enumerate(keep)}
        for a in G:
            if a!=k+'_atk':G[a]=[[[*r[:6],ren[r[6]]] for r in v] for v in G[a]]
        G[k+'_atk']=[[[*pos[q][:2],q[0][1],q[0][0],ax,ay,len(keep)+pos[q][2]] for q,ax,ay in v] for v in rec]
        t=s[i+n:];j=t.index('PAGES(');e=t.index('],p=>');q0=t.index('[',j);t=t[:q0]+json.dumps(nw)+t[e+1:]
        a='const v=a*4,r=Math.round(v);F[K+\'_atk\'].fill(at(L.atk,r%4==2?(v<r?r-1:r+1):r));';assert t.count(a)==1
        # rest, half up, up, coming down, down, rest: where these lie among the twelve drawings
        t=t.replace(a,f"const PS=[0,2,4,7,8,11],DR={json.dumps(at)},lin=(Q,v)=>{{const j=Math.max(0,Math.min(Q.length-2,Math.floor(v)));return Q[j]+(Q[j+1]-Q[j])*(v-j)}};F[K+'_atk'].fill(at(L.atk,lin(DR,lin(PS,a))));")
        s=s[:i]+json.dumps(G,separators=(',',':'))+t
    else:return 'hulk',G,rec,cut,pos,pages,at,s,i,n
    open(f,'w').write(s);print('  ',k,L0//1024,'->',len(s)//1024,'KB')
def hulk(G,rec,cut,pos,pages,at,s,i,n):
    # his pictures lie on one sheet: the new ones take the place of the old attack
    im=op(re.search(IMG,s)[1]);L0=len(s);new=[op(p.split(',')[1]) for p in pages];it={}
    for a in G:
        if a!='hulk_atk':
            for v in G[a]:
                for r in v:it[('o',*r[:4])]=im.crop((r[0],r[1],r[0]+r[2],r[1]+r[3]))
    for q in cut:it[('n',q)]=Image.fromarray(cut[q])
    SW=2720;X=Y=h=0;P={}
    for q in sorted(it,key=lambda q:-it[q].height):
        g=it[q]
        if X+g.width+2>SW:X=0;Y+=h+2;h=0
        P[q]=(X,Y);X+=g.width+2;h=max(h,g.height)
    I=Image.new('RGBA',(SW,Y+h))
    for q in it:I.paste(it[q],P[q])
    b=io.BytesIO();I.save(b,'WEBP',quality=82,alpha_quality=80,method=6)
    for a in G:
        if a!='hulk_atk':G[a]=[[[*P[('o',*r[:4])],*r[2:]] for r in v] for v in G[a]]
    G['hulk_atk']=[[[*P[('n',q)],q[0][1],q[0][0],ax,ay] for q,ax,ay in v] for v in rec]
    t=s[:i]+json.dumps(G,separators=(',',':'))+s[i+n:];t=t.replace(re.search(IMG,t)[0],'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode())
    a='F.hulk_atk.fill(D.atk[Math.max(0,Math.min(D.atk.length-1,Math.round(P*(D.atk.length-1)/6)))]);';assert t.count(a)==1
    t=t.replace(a,'const q=sp(Math.max(0,Math.min(6,P)),[[0,0],[1,4],[3,8],[4.4,9],[6,11]]),DR='+json.dumps(at)+',j=Math.min(10,Math.floor(q));F.hulk_atk.fill(D.atk[Math.round(DR[j]+(DR[j+1]-DR[j])*(q-j))]);')
    open(A+'bst_hulk.js','w').write(t);print('   hulk',L0//1024,'->',len(t)//1024,'KB',I.size)
if __name__=='__main__':
  for k in WHO:
    r=save(*main(k))
    if r:hulk(*r[1:])
