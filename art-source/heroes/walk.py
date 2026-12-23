# Walk cycles, 12 frames each, made from one whole pose so nothing is cut at the waist.
import cv2,numpy as np
from scipy.interpolate import LinearNDInterpolator
from build import cut,over,trim,FL
N=12
def poly(q,p):
    m=np.zeros(q.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(p,np.int32)],1); return m>0
def only(q,m): o=q.copy(); o[~m]=0; return o
def remap(q,mx,my):   # premultiplied, so no dark rims
    f=q.astype(np.float32); f[...,:3]*=f[...,3:]/255; o=cv2.remap(f,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR,borderValue=(0,0,0,0))
    a=o[...,3:]; o[...,:3]=o[...,:3]*255/np.maximum(a,1); return np.clip(o,0,255).astype(np.uint8)
def pad(q,l,r): return cv2.copyMakeBorder(q,0,0,l,r,cv2.BORDER_CONSTANT,value=(0,0,0,0))
def ss(a,b,v): t=np.clip((v-a)/(b-a),0,1); return t*t*(3-2*t)
def dim(q,k): o=q.copy(); o[...,:3]=(o[...,:3]*k).astype(np.uint8); return o
def foot(u,A,lift):   # u 0..1: planted and sliding back for .55 of the cycle, then swinging through
    u%=1
    if u<.55: s=u/.55; return A*(1-2*s),0,(-10*(1-s/.18) if s<.18 else 22*max(0,(s-.75)/.25))
    s=(u-.55)/.45; e=s*s*(3-2*s); return A*(2*e-1),lift*np.sin(np.pi*s)**.8,22*(1-s)**2*(1 if s<.7 else 0)-10*max(0,(s-.7)/.3)
def robe(r,box,cx,staff,boots,boot,hipx,y0,y1,A):
    q=pad(cut('A',box[0],box[1],r),12,12); H,W=q.shape[:2]; P=lambda p:[(a+12,b) for a,b in p]
    st=poly(q,P(staff)); sp=only(q,st); b=only(q,poly(q,P(boot))); body=q.copy(); body[st]=0
    for p in boots: body[poly(q,P(p))]=0
    ys,xs=np.nonzero(b[...,3]>40); bx=xs.min()+6; yy,xx=np.mgrid[:H,:W].astype(np.float32); out=[]
    shank=np.median(b[ys.min():ys.min()+4][b[ys.min():ys.min()+4][...,3]>40],0)
    b2=b.copy(); top=ys.min(); b2[top-14:top+3,bx-3:bx+5]=np.r_[np.array([30,28,30]),255]
    b2=over(b2,b)
    xs=np.nonzero(body[y1-12:y1,:,3]>40)[1]; xl,xr=xs.min(),xs.max()
    for i in range(N):
        u=i/N; o=np.zeros_like(q); f=[foot(u+.5,A,7),foot(u,A,7)]
        for (dx,l,a),k in zip(f,(.62,1)):
            m=cv2.getRotationMatrix2D((float(bx),float(top)),-a*.8,1); m[0,2]+=hipx+12+dx-bx; m[1,2]-=l
            t=b2.astype(np.float32); t[...,:3]*=t[...,3:]/255; t=cv2.warpAffine(t,m,(W,H),flags=cv2.INTER_LINEAR); t[...,:3]=t[...,:3]*255/np.maximum(t[...,3:],1); o=over(o,dim(np.clip(t,0,255).astype(np.uint8),k))
        ph=2*np.pi*u; bob=1.6*abs(np.sin(ph+.3))
        w=ss(y0,y1+4,yy)**1.15; g=np.clip((xx-xl)/(xr-xl),0,1); lag=(yy-y0)/(y1-y0)*.7
        lead=np.abs(np.cos(ph-lag)); front=lead*12-5; back=-(np.abs(np.cos(ph-lag-.35))*11-5)
        d=w*(back*(1-g)+front*g+4*np.sin(ph-lag+g*2.6)*np.sin(np.pi*g)+1.1*np.sin(2*ph-yy*.09+xx*.13))
        sway=.9*np.sin(ph)*(1-ss(20,y0,yy))   # the hood and shoulders give a little
        rise=bob*(1-w)-w*0+1.2*w*np.sin(2*ph+g*3)
        o=over(o,remap(body,xx-d-sway,yy+rise)); o=over(o,remap(sp,xx-sway,yy+bob))
        out.append((o,cx+12))
    return out
def ik(h,t,a,b):
    dx,dy=t[0]-h[0],t[1]-h[1]; d=min(np.hypot(dx,dy),(a+b)*.998); base=np.arctan2(dy,dx); k=np.arccos(np.clip((a*a+d*d-b*b)/(2*a*d),-1,1)); th=base-k
    kn=(h[0]+a*np.cos(th),h[1]+a*np.sin(th)); an=(h[0]+d*np.cos(base),h[1]+d*np.sin(base)); return kn,an
def leg(q,m,J,tgt,scale=1,wide=1):   # bend a painted leg: hip, knee and ankle, skin blended across each joint
    ys,xs=np.nonzero(m&(q[...,3]>40)); H,W=q.shape[:2]; h0,k0,a0=[np.array(j,float) for j in J]; (h1,k1,a1,pitch)=tgt
    P=np.stack([xs,ys],1).astype(float)
    def rig(P,o0,d0,o1,d1): c=np.arctan2(d1[1],d1[0])-np.arctan2(d0[1],d0[0]); R=np.array([[np.cos(c),-np.sin(c)],[np.sin(c),np.cos(c)]]); v=(P-o0)*scale; n=np.array([-d0[1],d0[0]])/np.hypot(*d0); v=v+np.outer(v@n,n)*(wide-1); return v@R.T+o1
    h1,k1,a1=map(np.array,(h1,k1,a1)); A=rig(P,h0,k0-h0,h1,k1-h1); B=rig(P,k0,a0-k0,k1,a1-k1); c=np.radians(pitch); C=rig(P,a0,np.array([1,0.]),a1,np.array([np.cos(c),np.sin(c)]))
    wb=ss(k0[1]-7,k0[1]+7,P[:,1])[:,None]; wc=ss(a0[1]-5,a0[1]+4,P[:,1])[:,None]; D=(A*(1-wb)+B*wb)*(1-wc)+C*wc
    yy,xx=np.mgrid[:H,:W]; inv=LinearNDInterpolator(D,P)(np.stack([xx,yy],-1)); hole=np.isnan(inv[...,0]); inv=np.nan_to_num(inv,nan=-9)
    o=remap(only(q,m),inv[...,0],inv[...,1]); o[hole]=0
    near=np.zeros((H,W),np.uint8); d=np.round(D).astype(int); ok=(d[:,0]>=0)&(d[:,0]<W)&(d[:,1]>=0)&(d[:,1]<H); near[d[ok,1],d[ok,0]]=1; near=cv2.morphologyEx(near,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); o[near==0]=0
    return o
def barb():
    q=cut('A',5,173,1); H,W=q.shape[:2]; yy,xx=np.mgrid[:H,:W].astype(np.float32)
    legm=poly(q,[(86,130),(104,130),(106,164),(113,176),(113,190),(84,190),(82,163),(82,148),(88,146)])
    src=only(q,legm)
    for y in range(106,131): src[y]=src[min(H-1,261-y)] if 261-y<152 else src[151]   # thigh carried up behind the belt
    lm=src[...,3]>40
    body=q.copy(); kill=poly(q,[(48,130),(66,130),(70,146),(66,166),(56,190),(30,190),(34,146)])|poly(q,[(87,130),(105,130),(107,164),(113,172),(113,190),(82,190),(80,163),(84,150)]); body[kill]=0
    J=((95,116),(94,151),(95,177)); a,b=35.,26.; out=[]
    for i in range(N):
        u=i/N; ph=2*np.pi*u; drop=2.6*abs(np.cos(ph)); o=np.zeros_like(q)
        for hx,uu,k,s in((86,u+.5,.68,1),(67,u,1,1.06)):
            dx,l,pit=foot(uu,22,11); hy=118+drop; gx=77+(hx-76)*.2+dx-2
            kn,an=ik((hx,hy),(gx,177-l-(max(0,pit)*.18)),a*s,b*s); o=over(o,dim(leg(src,lm,J,((hx,hy),kn,an,pit),s,1.28),k))
        flap=ss(128,160,yy)*((xx>64)&(xx<92)); sway=1.2*np.sin(ph)*(1-ss(40,120,yy)); d=flap*(4*np.sin(ph-.8)+1.5*np.sin(2*ph-yy*.1))+sway
        out.append((over(o,remap(body,xx-d,yy-drop+1)),73))
    return out

def flow(a,b):
    g=lambda q:cv2.cvtColor((q[...,:3]*(q[...,3:]/255.)*1.6+60*(1-q[...,3:]/255.)).clip(0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY)
    d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); d.setFinestScale(0); d.setPatchSize(12); d.setPatchStride(3); f=d.calc(g(a),g(b),None); return cv2.GaussianBlur(cv2.medianBlur(f.astype(np.float32),5),(0,0),3)
def tween(a,b,t):   # bend the nearer painted pose toward the other, never cross-fade
    if t>.5: return tween(b,a,1-t)
    f=flow(a,b); H,W=a.shape[:2]; yy,xx=np.mgrid[:H,:W].astype(np.float32); g=f.copy()
    for _ in range(4): g=cv2.remap(f,xx-g[...,0]*t,yy-g[...,1]*t,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    return remap(a,xx-g[...,0]*t,yy-g[...,1]*t)
def pala():
    # legs, cape and helm from the walking poses; the sword is one steady layer in the hand
    q=cut('A',17,142,3); sw=only(q,poly(q,[(4,102),(36,108),(60,112),(122,152),(122,168),(104,168),(44,134),(24,130),(4,116)]))
    F=[cut('A',150,268,3),cut('A',276,390,3),cut('A',412,544,3)]; H=q.shape[0]; W=180
    sh=only(F[0],poly(F[0],[(80,62),(118,62),(118,149),(80,149)]))
    def at(t,dx,dy): o=np.zeros((H,W,4),np.uint8); y,x=np.nonzero(t[...,3]); Y=y+dy; X=x+dx; k=(Y>=0)&(Y<H)&(X>=0)&(X<W); o[Y[k],X[k]]=t[y[k],x[k]]; return o
    cs=(64,62,74); K=[at(f,85-c,0) for f,c in zip(F,cs)]; K[1]=over(K[1],at(sh,9+85-62,0)); S=[(24+85-64,-4),(28+85-62,-3),(36+85-74,-4)]
    seq=[0,1,2,1]; out=[]
    for i in range(N):
        k,t=divmod(i,3); t/=3; a,b=seq[k],seq[(k+1)%4]; o=K[a] if t==0 else tween(K[a],K[b],t)
        dx=S[a][0]*(1-t)+S[b][0]*t; dy=S[a][1]*(1-t)+S[b][1]*t; out.append((over(o,at(sw,int(round(dx)),int(round(dy)))),85))
    return out
