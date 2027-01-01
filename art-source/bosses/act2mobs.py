"""The sixteen monsters of Act 2, and the eleven of Act 3, out of Grok's drawings: python3 act2mobs.py <folder for the .js files> [names]
Five ways are kept (front, front right, right, back right, back); the game turns them round for the left.
Legs are cut at hip, knee and ankle and stepped; many-legged ones get a wave through their legs; robes sway."""
import os,sys,json,io,base64,numpy as np,cv2
from PIL import Image
from scipy import ndimage as N
HERE=os.path.dirname(os.path.abspath(__file__))+'/';D=HERE+'act2_sheets/';S=480;FY=420
_r=None
def rife():
    global _r
    if _r is None:
        from rife_ncnn_vulkan_python import Rife;_r=Rife(gpuid=-1,model=os.environ.get('RIFE','/home/claude/in/rife-v4.6'),num_threads=4,width=S,height=S)
    return _r
_s={}
def key(f,c,r,cols,rows):
    """magenta out, black kept: how much more red and blue than green there is, against the floor's own"""
    if f not in _s:
        a=np.asarray(Image.open((D if os.path.exists(D+f) else HERE+'act3_sheets/')+f).convert('RGB'),float);_s[f]=(a,np.median(np.concatenate([a[3:10].reshape(-1,3),a[-10:-3].reshape(-1,3)]),0))
    a,b=_s[f];H,W=a.shape[:2];me=M.get(f[:-4],{});ys=me.get('ys');x0,x1=int(c*W/cols),int((c+1)*W/cols);y0,y1=(int(ys[r]*H),int(ys[r+1]*H)) if ys else (int(r*H/rows),int((r+1)*H/rows));X0,X1,Y0,Y1=max(0,x0-50),min(W,x1+50),max(0,y0-(0 if ys else 40)),min(H,y1+(0 if ys else 40));q=a[Y0:Y1,X0:X1];R,G,B=q[...,0],q[...,1],q[...,2]
    k=(np.minimum(R,B)-G)/(min(b[0],b[2])-b[1]);al=1-np.clip((k-.06)/.62,0,1);sat=(R-G)/np.maximum(R,1);al[(sat>.62)&(R>46)&(k>(.3 if M.get(f[:-4],{}).get('warm') else .14))]=0
    col=(q-(1-al)[...,None]*b)/np.maximum(al,.15)[...,None];col=np.clip(col,0,255);g=col[...,1]
    if M.get(f[:-4],{}).get('warm'):
        # fire and lava keep their red; only what the floor shines through loses it
        col[...,0]=np.where(k>.07,np.minimum(col[...,0],np.maximum(g*2.6+12,60)),col[...,0]);col[...,2]=np.minimum(col[...,2],g*1.05+8)
        if me['warm']==2:e=(k>.07)[...,None];col=np.where(e,g[...,None]*np.array([1.05,1,1.06]),col)
    else:col[...,0]=np.minimum(col[...,0],g*1.35+8);col[...,2]=np.minimum(col[...,2],g*1.35+10)
    fine=me.get('fine');al=np.clip(al*1.7,0,1) if fine else al;solid=al>(.3 if fine else .5);L,n=N.label(solid);cx,cy=(x0+x1)/2-X0,(y0+y1)/2-Y0;keep=np.zeros(al.shape,bool)
    for i,s in enumerate(N.find_objects(L),1):
        m=L[s]==i;h,w=m.shape
        if m.sum()<(14 if fine else 60) or h<=3 or w<=3:continue
        if abs((s[1].start+s[1].stop)/2-cx)<(x1-x0)*.5 and abs((s[0].start+s[0].stop)/2-cy)<(y1-y0)*.5:keep[s]|=m
    al=al*N.binary_dilation(keep);y=np.nonzero(keep.any(1))[0];x=np.nonzero(keep.any(0))[0];sl=(slice(y[0],y[-1]+1),slice(x[0],x[-1]+1));al=al[sl];return np.dstack([col[sl]*al[...,None],al*255]).astype(np.float32)
over=lambda a,b:b+a*(1-b[...,3:]/255)
warp=lambda im,M:cv2.warpAffine(im,np.asarray(M,np.float32),(im.shape[1],im.shape[0]),flags=cv2.INTER_LINEAR)
def remap(im,dx,dy):
    h,w=im.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(np.float32);return cv2.remap(im,(xx-dx).astype(np.float32),(yy-dy).astype(np.float32),cv2.INTER_LINEAR)
def place(s,lift=0):
    """on the big square, the middle of what it stands on at 240,420"""
    m=s[...,3]>128;h=m.shape[0];low=np.nonzero(m.sum(1)>6)[0].max();band=m[int(low*.45):low+1];cx=float(np.median(np.nonzero(band)[1]));o=np.zeros((S,S,4),np.float32);ox=int(round(S/2-cx));oy=FY-low-lift
    for y in range(h):
        Y=y+oy
        if 0<=Y<S:
            a=max(0,-ox);b=min(s.shape[1],S-ox);o[Y,a+ox:b+ox]=s[y,a:b]
    return o,ox,oy
def seg(p0,p1,q0,q1):
    a=np.subtract(p1,p0);b=np.subtract(q1,q0);la,lb=np.hypot(*a),max(1e-3,np.hypot(*b));u=a/la;v=b/lb;A=np.array([[v[0],-v[1]],[v[1],v[0]]])@np.diag([np.clip(lb/la,.55,1.5),1])@np.array([[u[0],-u[1]],[u[1],u[0]]]).T;return np.column_stack([A,np.array(q0)-A@np.array(p0)])
def dist(xx,yy,p,q):
    a,b=np.subtract(q,p);t=np.clip(((xx-p[0])*a+(yy-p[1])*b)/(a*a+b*b+1e-6),0,1);return np.hypot(xx-p[0]-a*t,yy-p[1]-b*t),t
FACE={'S':np.pi/2,'SE':np.pi/4,'E':0,'NE':-np.pi/4,'N':-np.pi/2}
def walk(im,legs,d,stride=24,lift=15,bob=2.4,guard=(),quad=False,arms=5,n=16):
    fx,fy=np.cos(FACE[d]),np.sin(FACE[d])*.55;yy,xx=np.mgrid[0:S,0:S].astype(np.float32);Ds=[]
    for hip,knee,ank,toe,w in legs:
        d0,t0=dist(xx,yy,hip,knee);d1,_=dist(xx,yy,knee,ank);d2,_=dist(xx,yy,ank,toe);d0=np.where(t0<.38,d0+30,d0);Ds.append((d0/w,d1/w,d2/(w*1.25)))
    near=np.stack([np.minimum(np.minimum(a,b),c) for a,b,c in Ds]);own=near.argmin(0);best=near.min(0);body=np.ones((S,S),np.float32)
    for(p,q,w)in guard:best=np.where(dist(xx,yy,p,q)[0]<w,9,best)
    blur=lambda m:cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5)[...,None];P=[]
    for j,(hip,knee,ank,toe,w) in enumerate(legs):
        a,b,c=Ds[j];k=np.stack([a,b,c]).argmin(0);mine=(own==j)&(best<np.where(k==0,1,1.55));body[mine]=0;jk=np.hypot(xx-knee[0],yy-knee[1])<w*.8;ja=np.hypot(xx-ank[0],yy-ank[1])<w*.6
        up=dist(xx,yy,hip,knee)[0]<w*.95
        for(q0,q1,gw)in guard:up&=~(dist(xx,yy,q0,q1)[0]<gw)
        P.append((hip,knee,ank,im*blur((mine&((k==0)|jk))|(up&(yy<knee[1]+w*.5))),im*blur(mine&((k==1)|jk|ja)),im*blur(mine&((k==2)|ja))))
    lb,nb=N.label((body>0)&(im[...,3]>40));sz=N.sum(np.ones_like(lb),lb,range(1,nb+1));body[np.isin(lb,[i+1 for i,v in enumerate(sz) if v<160])]=0
    B=im*blur(body);NAf=[l[2] for l in legs]
    if not quad and len(legs)==2:
        mid=np.mean(NAf,0);hw=np.hypot(*np.subtract(legs[0][0],legs[1][0]))*.5;px,py=-np.sin(FACE[d]),np.cos(FACE[d])*.55;sg=1 if (legs[0][0][0]-legs[1][0][0])*px+(legs[0][0][1]-legs[1][0][1])*py>=0 else -1;k=.35 if d in('S','N') else .8;soft=np.array([mid+sg*np.array([px,py])*hw,mid-sg*np.array([px,py])*hw]);NAf=[tuple((1-k)*np.array(a)+k*b) for a,b in zip(NAf,soft)]
    PH=[0,.5] if not quad else {4:[.25,.75,0,.5],3:[.25,.75,0],2:[0,.5]}[len(legs)];F=[]
    for i in range(n):
        t=i/n;by=-bob*np.cos(4*np.pi*t-.5);J=[]
        for j,(hip,knee,ank,T,Sh,Fo) in enumerate(P):
            u=(t+PH[j])%1
            if u<.58:s=1-2*u/.58;z=0;tilt=(10*(1-u/.10) if u<.10 else 0)-(22*(u-.44)/.14 if u>.44 else 0)
            else:v=(u-.58)/.42;s=-np.cos(np.pi*v);z=np.sin(np.pi*v)*lift;tilt=-22*(1-v)**1.5+10*v*v
            s*=stride;H2=(hip[0],hip[1]+by);A2=(NAf[j][0]+s*fx,NAf[j][1]+s*fy-z);hh=np.hypot(ank[0]-hip[0],ank[1]-hip[1]);h2=np.hypot(A2[0]-H2[0],A2[1]-H2[1]);r=np.hypot(*np.subtract(knee,hip));r=r/(r+np.hypot(*np.subtract(ank,knee)));off=np.subtract(knee,np.add(hip,r*np.subtract(ank,hip)));give=np.clip((hh-h2)*.9,-6,lift*1.4)+z*.35
            K2=np.add(np.add(H2,r*np.subtract(A2,H2)),off*np.clip(1-.25*s/stride*np.sign(off[0]*fx+1e-6),.6,1.3))+give*np.array([fx*.55,fy*.4]);f=warp(T,seg(hip,knee,H2,K2));f=over(f,warp(Sh,seg(knee,ank,K2,A2)));a=np.radians(tilt)*-abs(fx);R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]);f=over(f,warp(Fo,np.column_stack([R,np.array(A2)-R@np.array(ank)])));J.append((legs[j][3][1]+s*fy*.5,f))
        J.sort(key=lambda q:q[0]);g=np.zeros_like(im);hx=np.mean([l[0][0] for l in legs]);hy=np.mean([l[0][1] for l in legs])
        for _,f in J:g=over(g,f)
        sw=np.sin(2*np.pi*t);up=np.clip((hy-yy)/170,0,1);side=np.clip(np.abs(xx-hx)/70-.55,0,1)*np.sign(xx-hx);low=np.clip((yy-(hy-95))/110,0,1)
        mx=1.5*sw*up+(0 if quad else arms*sw*np.abs(side)*low*fx)+(1.2*np.sin(4*np.pi*t)*up*fx if quad else 0);my=by+(0 if quad else arms*.45*sw*side*low)+(1.6*np.sin(4*np.pi*t+1.2)*np.clip((xx-hx)*fx/90,-1,1) if quad else 0);F.append(over(g,remap(B,mx,my)))
    return F
def crawl(im,d,wave,amp=8,low=.5,n=16):
    m=im[...,3]>128;y=np.nonzero(m.any(1))[0];x=np.nonzero(m.any(0))[0];yy,xx=np.mgrid[0:S,0:S].astype(np.float32);w=np.clip((yy-(y[0]+(y[-1]-y[0])*low))/((y[-1]-y[0])*(1-low)*.8),0,1);w=w*w*(3-2*w);edge=np.clip(np.abs(xx-(x[0]+x[-1])/2)/((x[-1]-x[0])*.5),0,1);w=np.clip(w*(.55+.6*edge),0,1);F=[]
    fx=np.cos(FACE[d]);sg=np.sign(xx-(x[0]+x[-1])/2) if d in('S','N') else 1
    for i in range(n):
        t=i/n*2*np.pi;ph=t-xx*2*np.pi/wave;F.append(remap(im,w*amp*.75*np.cos(ph)*(fx if fx else .5)*1.0,w*-amp*np.maximum(0,np.sin(ph))+1.8*np.sin(2*t)*(1-w)))
    return F
def sway(im,amp=1,frm=.3,n=16):
    m=im[...,3]>128;y=np.nonzero(m.any(1))[0];x=np.nonzero(m.any(0))[0];yy,xx=np.mgrid[0:S,0:S].astype(np.float32);u=np.clip((yy-y[0])/(y[-1]-y[0]),0,1);v=(xx-x[0])/(x[-1]-x[0]);h=np.clip((u-frm)/(1-frm),0,1)**1.5;F=[]
    for i in range(n):
        t=i/n*2*np.pi;F.append(remap(im,amp*h*(8*np.sin(t-u*4.4)+4*np.sin(2*t-u*8-v*5)),amp*h*3.5*np.sin(t-v*6-1)))
    return F
def step(a,b,t):
    o=[]
    for bg in(0,255):q=[Image.fromarray(np.clip(f[...,:3]+bg*(1-f[...,3:]/255),0,255).astype(np.uint8)) for f in(a,b)];o.append(np.asarray(rife().process(q[0],q[1],timestep=t)).astype(np.float32))
    return np.dstack([np.clip(o[0],0,255),np.clip(255-(o[1]-o[0]).mean(-1),0,255)])
def mid(a,b,k):return [a if a is b else step(a,b,i/k) for i in range(1,k)]
def squash(f,sy,rot=0,dx=0,sx=1):
    a=np.radians(rot);R=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]])@np.diag([sx,sy]);c=np.array([S/2,FY]);return warp(f,np.column_stack([R,c-R@c+np.array([dx,0])]))
def swing(im,z,ox,oy):
    """an arm and what it holds, turned about the shoulder: for a blow seen from behind that was not drawn"""
    P=[(z['p'][j]+ox,z['p'][j+1]+oy) for j in range(0,len(z['p']),2)];yy,xx=np.mgrid[0:S,0:S].astype(np.float32);D=[dist(xx,yy,a,b) for a,b in zip(P,P[1:])];g=lambda q,k:cv2.GaussianBlur((np.min([e[0]/(w*(k if j==len(D)-1 else 1.25 if j and k>2 else 1)) for j,(e,w) in enumerate(zip(D,q))],0)<1).astype(np.float32),(0,0),1.2)[...,None];m=g(z['w'],1.15);A=im*m;B=im*(1-g(z['w'],2.1));L,n=N.label(B[...,3]>40);B=B*np.isin(L,[0]+[i+1 for i,v in enumerate(N.sum(np.ones_like(L),L,range(1,n+1))) if v>400])[...,None];c=np.array(P[0]);F=[]
    for a,sy,rot in z['a']:
        t=np.radians(a);R=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]]);q=warp(A,np.column_stack([R,c-R@c]));F.append(squash(over(B,q) if z.get('back') else over(q,B),sy,rot))
    return F
W5=['S','SE','E','NE','N']
# st standing, pu drawn back, hi the blow, de dead, ca the call: (column,row,turned round). legs: hip knee ankle toe width
M=json.load(open(HERE+'act2mobs.json'))
def build(name,out):
    m=M[name];cols,rows=m.get('cols',5),m['rows'];raw={}
    def P(q,lift=0):
        k=(tuple(q),lift)
        if k not in raw:
            c,r,f=q[:3];s=key(name+'.jpg',c,r,cols,rows);s=s[:,::-1].copy() if f else s;raw[k]=place(s,lift)
        return raw[k]
    boss=m.get('boss');R={'walk':{},'atk':{},'die':{}};R.update({'call':{}} if boss else {});per={}
    for i,d in enumerate(W5):
        st,ox,oy=P(m['st'][i]);L=m.get('legs',{}).get(str(m['li'][i])) if 'li' in m else None;q=(tuple(m['st'][i]),i if not L else m['li'][i])
        fd=m.get('fd',W5)[i]
        if m['kind']=='legs':
            mv=lambda p:(p[0]+ox,p[1]+oy);legs=[(mv(l[0:2]),mv(l[2:4]),mv(l[4:6]),mv(l[6:8]),l[8]) for l in L];g=[(mv(z[0:2]),mv(z[2:4]),z[4]) for z in m.get('guard',{}).get(str(m['li'][i]),[])];F=per.get((q,fd)) or walk(st,legs,fd,m.get('stride',24),m.get('lift',15),m.get('bob',2.4),g,m.get('quad',False),m.get('arms',5));per[(q,fd)]=F
        elif m['kind']=='crawl':F=per.get(q) or crawl(st,d,m['wave'],m.get('amp',8),m.get('low',.5));per[q]=F
        else:F=per.get(q) or sway(st,m.get('amp',1),m.get('from',.3));per[q]=F
        R['walk'][d]=F;pu=P(m['pu'][i])[0] if m['pu'][i] else squash(st,.93,0,0,1.04);hi=P(m['hi'][i],m.get('up',0))[0] if m['hi'][i] else squash(st,1.07,0,0,.97);a=per.get(('a',str([m['st'][i],m['pu'][i],m['hi'][i]])))
        if a is None and m.get('swing',{}).get(str(i)):a=swing(st,m['swing'][str(i)],ox,oy);per[('a',str([m['st'][i],m['pu'][i],m['hi'][i]]))+(i,)]=a
        if a is None:
            if boss:p2=squash(pu,1.02,0,0,.99);h2=squash(hi,.98,0,0,1.01);q=lambda v:squash(st,v,0,0,2-v if v<1 else 1);a=[st,q(.975),q(.95),q(.925)]+mid(q(.925),pu,2)+[pu,p2,squash(pu,1.03,0,0,.985)]+mid(pu,hi,2)+[squash(hi,1.04),h2,squash(hi,1.01),hi]+mid(hi,st,3)+[q(.95),q(.98),q(1.01),st]
            else:a=[st]+mid(st,pu,2)+[pu,squash(pu,1.02)]+mid(pu,hi,2)+[hi,squash(hi,.975,0,0,1.01),hi]+mid(hi,st,5)+[st]
            per[('a',str([m['st'][i],m['pu'][i],m['hi'][i]]))]=a
        R['atk'][d]=a
        if boss:
            ca=P(m['ca'][i])[0];k=('c',str([m['st'][i],m['ca'][i]]));a=per.get(k)
            if a is None:q=lambda v:squash(st,v,0,0,2-v if v<1 else 1);a=[st,q(.97),q(.94),q(.92)]+mid(q(.92),ca,2)+[squash(ca,1+.018*np.sin(j*1.6),.8*np.sin(j*2.1)) for j in range(9)]+mid(ca,st,3)+[q(.96),q(.985),st];per[k]=a
            R['call'][d]=a
        de=P(m['de'][i])[0];k=('d',str([m['st'][i],m['de'][i]]));a=per.get(k)
        if a is None:
            s=-1 if m['de'][i][2] else 1;a=[squash(st,1-.07*j,s*3.2*j,s*2.5*j,1+.02*j) for j in range(5)];a+=mid(a[-1],de,3)+[squash(de,1.10,0,0,.98),squash(de,.94,0,0,1.02),squash(de,1.03),de];per[k]=a
        R['die'][d]=a
    Q=m['px']/float((P(m['st'][1])[0][...,3]>128).any(1).sum());uniq={};keys={}
    def ready(f,box):
        k=(id(f),box)
        if k not in uniq:
            b=box
            if b is None:y=np.nonzero((f[...,3]>24).any(1))[0];x=np.nonzero((f[...,3]>24).any(0))[0];b=(x[0]-2,y[0]-2,x[-1]+3,y[-1]+3)
            w,h=max(1,round((b[2]-b[0])*Q)),max(1,round((b[3]-b[1])*Q));g=np.dstack([np.asarray(Image.fromarray(f[...,j]).crop(tuple(map(int,b))).resize((w,h),Image.LANCZOS)) for j in range(4)]).clip(0,255);al=g[...,3:];rgb=np.where(al>3,g[...,:3]/np.maximum(al,1)*255,0).clip(0,255);uniq[k]=(Image.fromarray(np.dstack([rgb,al]).astype('uint8'),'RGBA'),round((S/2-b[0])*Q),round((FY-b[1])*Q)-round(m.get('sink',4)),f)
        return k
    J={}
    for a in R:
        n=len(R[a]['S']);J[a]=[[None]*5 for _ in range(n)]
        for j,d in enumerate(W5):
            F=R[a][d];box=None
            if a=='walk':U=np.max([f[...,3] for f in F],0)>24;y=np.nonzero(U.any(1))[0];x=np.nonzero(U.any(0))[0];box=(int(x[0]-2),int(y[0]-2),int(x[-1]+3),int(y[-1]+3))
            for i,f in enumerate(F):J[a][i][j]=ready(f,box)
    for W in(m.get('W',2048),):
        pos={};x=y=rh=0
        for k in sorted(uniq,key=lambda k:-uniq[k][0].height):
            o=uniq[k][0]
            if x+o.width+1>W:x=0;y+=rh+1;rh=0
            pos[k]=(x,y);x+=o.width+1;rh=max(rh,o.height)
        H=y+rh+1
    sh=Image.new('RGBA',(W,H))
    for k,(x,y) in pos.items():sh.paste(uniq[k][0],(x,y))
    b=io.BytesIO();sh.save(b,'WEBP',quality=80,method=6,alpha_quality=85);j={a:[[[*pos[k],uniq[k][0].width,uniq[k][0].height,uniq[k][1],uniq[k][2]] for k in f] for f in v] for a,v in J.items()}
    open(f'{out}/a2_{name}.js','w').write(f'A2ART({json.dumps(name)},'+json.dumps({'m':j,'p':'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()},separators=(',',':'))+')\n');print(name,len(uniq),'pictures',sh.size,round(len(b.getvalue())/1e6,2),'MB',{a:len(v) for a,v in J.items()},flush=True);return R
def sheet(R,fn,z=.40):
    """a look at the lot"""
    w=int(S*z);rows=[];c=lambda f:np.clip(f[...,:3]+np.array([70,80,94.])*(1-f[...,3:]/255),0,255).astype('uint8')
    for d in W5:
        L=[R['walk'][d][i] for i in range(0,16,2)]+[R['atk'][d][i] for i in np.linspace(0,len(R['atk'][d])-1,7).astype(int)]+[R['die'][d][i] for i in(3,6,len(R['die'][d])-1)]+([R['call'][d][9]] if 'call' in R else []);rows.append(np.hstack([c(f)[130:450,110:370] for f in L]))
    Image.fromarray(np.vstack(rows)).resize((int(260*19*.38),int(320*5*.38))).save(fn,quality=88)
if __name__=='__main__':
    out=sys.argv[1]
    for n in sys.argv[2:] or list(M):R=build(n,out);os.environ.get('LOOK') and sheet(R,f"{os.environ['LOOK']}/{n}.jpg")
