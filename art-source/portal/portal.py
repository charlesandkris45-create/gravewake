"""The town portal: a gate of old stone and bone out of the Skull Throne set, with grave mist turning in it.
python3 art-source/portal/portal.py -> art-source/portal/pics.json (gate, mist: 24 pictures that loop)"""
import io,json,base64,os,numpy as np
from PIL import Image,ImageFilter
R=os.path.dirname(os.path.abspath(__file__))+'/';N=24
g=Image.open(R+'crown_gate.png').convert('RGBA');g=g.crop(g.getbbox());H=360;W=round(g.width*H/g.height);g=g.resize((W,H),Image.LANCZOS)
# colder, darker stone, the bone keeps its colour
a=np.asarray(g).astype(np.float32);l=a[...,:3]@np.float32([.3,.55,.15]);sat=a[...,:3].max(-1)-a[...,:3].min(-1);bone=np.clip((l-120)/50,0,1)[...,None]
cold=l[...,None]*np.float32([.80,.93,.98]);a[...,:3]=np.clip((cold*(1-bone)+a[...,:3]*bone)*1.0,0,255)
# the hole: what is empty and closed in by the arch
al=a[...,3]<60;hole=np.zeros_like(al);S=[(H//2,W//2)];hole[S[0]]=1
bottom=H-8
while S:
    y,x=S.pop()
    for v,u in((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
        if 0<=v<bottom and 0<=u<W and al[v,u] and not hole[v,u]:hole[v,u]=1;S.append((v,u))
ys,xs=np.where(hole);x0,x1,y0,y1=xs.min()-6,xs.max()+7,ys.min()-6,min(H,ys.max()+7);print('hole',x0,y0,x1,y1,'gate',W,H)
m=Image.fromarray((hole*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(2));M=np.asarray(m).astype(np.float32)[y0:y1,x0:x1]/255
# cold light on the inner edge of the stone
rim=np.asarray(Image.fromarray((hole*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9))).astype(np.float32)/255;k=(rim*.85*(a[...,3]/255))[...,None]
a[...,:3]=np.clip(a[...,:3]*(1+k*.5)+k*np.float32([40,150,140])*(.35+l[...,None]/170),0,255);g=Image.fromarray(a.astype(np.uint8))
h,w=M.shape;rs=np.random.RandomState(7);G=[rs.rand(32,32) for _ in range(3)]
def vn(x,y,i=0):
    q=G[i];a0=np.floor(x).astype(int);b0=np.floor(y).astype(int);u=x-a0;v=y-b0;u=u*u*(3-2*u);v=v*v*(3-2*v);f=lambda i,j:q[j%32,i%32];return(f(a0,b0)*(1-u)+f(a0+1,b0)*u)*(1-v)+(f(a0,b0+1)*(1-u)+f(a0+1,b0+1)*u)*v
Y,X=np.mgrid[0:h,0:w].astype(np.float32);cx,cy=w/2,h*.52;dx=(X-cx)/(w/2);dy=(Y-cy)/(h/2);r=np.hypot(dx,dy);th=np.arctan2(dy,dx);F=[]
P=np.float32([[4,8,12],[7,26,30],[16,70,72],[52,150,138],[176,240,218]])
for n in range(N):
    p=n/N*2*np.pi;s=th+2.6*np.log(r+.28)+0
    # two arms that make half a turn in one loop, broken up by drifting smoke
    c1,s1=np.cos(p)*1.1,np.sin(p)*1.1
    nx=vn(X/19+c1+5,Y/19+s1+3)*.6+vn(X/8+s1*1.7+9,Y/8-c1*1.7+2,1)*.4
    arm=.5+.5*np.cos(2*s-p*1+nx*4.2);arm2=.5+.5*np.cos(3*s-p*1+2+nx*5)
    v=.12+.42*arm**1.6*(.45+nx)+.22*arm2**3*nx*1.6;v+=.28*np.exp(-(r/.26)**2)*(.75+.25*np.sin(p));v*=1-.45*np.clip(r-.45,0,1);v+=.2*np.clip(r-.78,0,.4)*nx
    q=np.clip(v,0,1)*4;i=np.minimum(q.astype(int),3);t=(q-i)[...,None];c=P[i]*(1-t)+P[i+1]*t
    c=np.asarray(Image.fromarray(np.clip(c,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6)));F.append(np.dstack([c,M*255]).astype(np.uint8))
sh=Image.fromarray(np.vstack([np.hstack(F[j:j+8]) for j in range(0,N,8)]))
u=lambda im,q:(lambda b:(im.save(b,'WEBP',quality=q,alpha_quality=80,method=6),'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode())[1])(io.BytesIO())
O=dict(gate=u(g,88),mist=u(sh,82),d=[W,H,int(x0),int(y0),w,h]);json.dump(O,open(R+'pics.json','w'));print(len(O['gate']),len(O['mist']),sh.size)
v=Image.new('RGBA',(W*4,H),(40,38,44,255))
for i in range(4):
    v.alpha_composite(Image.fromarray(F[i*6]),(i*W+x0,y0));v.alpha_composite(g,(i*W,0))
v.save('/tmp/portal.png')
