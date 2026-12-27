# ground that breaks: row 0 three discs of heaved, cracked earth (260) and their glow (white, in the cracks only) beside them; rows 1-2 a burst of earth and of ice, 14 pictures each.   python3 earth.py out.webp
import cv2,numpy as np,sys
from PIL import Image
N=260;W,H,F=250,230,14
def noise(h,w,s,sd):
    r=np.random.default_rng(sd).random((h,w)).astype(np.float32);r=cv2.GaussianBlur(r,(0,0),s);return (r-r.mean())/r.std()
def disc(sd):
    g=np.random.default_rng(sd);Y,X=np.mgrid[0:N,0:N].astype(np.float32);u,v=(X-N/2+.5)/(N/2),(Y-N/2+.5)/(N/2);R=np.hypot(u,v);A=np.arctan2(v,u)
    wx,wy=noise(N,N,9,sd+1)*5+noise(N,N,3,sd+7)*1.8,noise(N,N,9,sd+2)*5+noise(N,N,3,sd+8)*1.8;P=[]
    for r,n in((0,1),(.20,5),(.42,9),(.66,14),(.88,20),(1.06,24)):
        for i in range(n):a=(i+g.uniform(-.32,.32))/n*6.283+r*3;q=r+g.uniform(-.05,.05);P.append((N/2+np.cos(a)*q*N/2,N/2+np.sin(a)*q*N/2))
    d=np.stack([np.hypot(X+wx-a,Y+wy-b) for a,b in P]);o=np.sort(d,0);idx=d.argmin(0);gap=o[1]-o[0]
    tx=np.array([g.uniform(-1,1) for _ in P])[idx];ty=np.array([g.uniform(-1,1) for _ in P])[idx];up=np.array([g.uniform(.3,1) for _ in P])[idx]
    w=2.2+6.5*np.clip(1-R,0,1)**1.3;c=np.clip(gap/w,0,1);hgt=c**.5*up*(3+7*R)+(tx*(X-N/2)+ty*(Y-N/2))*.045+noise(N,N,1.1,sd+3)*.42+noise(N,N,4,sd+4)*.8
    gy,gx=np.gradient(cv2.GaussianBlur(hgt,(0,0),.8));n=1/np.sqrt(gx*gx+gy*gy+.55);L=np.clip((gx*.62+gy*.72+.74)*n,0,1.5)
    base=np.array([74,60,47.])*(.72+.22*noise(N,N,5,sd+5)[...,None]*.5)+noise(N,N,1.2,sd+6)[...,None]*4;col=base*L[...,None]*1.15;col=col*(c[...,None]*.94+.06)
    edge=.90+.055*noise(N,N,7,sd+9)*.6+.05*np.sin(A*7+sd)+.02*np.sin(A*17);al=np.clip((edge-R)/.10,0,1)*np.clip(.55+.5*c+.4*(1-R),0,1);al*=np.clip(1.25-.75*np.clip((R-.55)/.4,0,1)*(noise(N,N,6,sd+11)*.5+.5),0,1)
    gl=np.clip(1-gap/(w*1.25),0,1)**1.4*np.clip((edge-.04-R)/.30,0,1);gl=np.clip(gl+cv2.GaussianBlur(gl,(0,0),5)*.55,0,1)
    return np.dstack([np.clip(col,0,255),al*255]),np.dstack([np.full((N,N,3),255.),gl*255])
def burst(cols,dust,sd,ice=0):
    g=np.random.default_rng(sd);out=[];C=[]
    for j in range(150):
        b=g.uniform(0,6.283);C.append((b,g.uniform(18,170),g.uniform(110,430)*(1-.25*ice),g.uniform(1.2,4.6) if j>16 else g.uniform(5,9.5),g.uniform(0,6),g.uniform(-9,9),j))
    T=[noise(H*2,W*2,s,sd+k) for k,s in enumerate((16,8,4))];D=[(g.uniform(0,6.283),g.uniform(.2,1),g.uniform(.6,1.25),g.uniform(0,1)) for _ in range(26)]
    for f in range(F):
        t=.03+.80*(f/(F-1))**1.1;P=np.zeros((H,W,4),np.float32);cx,cy=W/2,H*.76;Y,X=np.mgrid[0:H,0:W].astype(np.float32);A=np.zeros((H,W),np.float32);S=np.zeros((H,W),np.float32)
        for b,l,z,k in D:
            e=1-(1-min(1,t*2.2))**2.2;x0=cx+np.cos(b)*l*(16+74*e);y0=cy+np.sin(b)*l*(9+30*e)-z*(1-k*.5)*(16+70*e*(1-.25*t));r=(11+25*e)*(.65+.5*k);q=np.exp(-((X-x0)**2+(Y-y0)**2)/(r*r));A=np.maximum(A,q)+q*.18;S+=q*((y0-Y)/r*.55+(x0-X)/r*.35)
        o=int(f*5);n=.5*T[0][o:o+H,:W]+.35*T[1][o*2:o*2+H,20:20+W]+.3*T[2][o*2:o*2+H,60:60+W];a=np.clip((A*1.15-.42+n*.20)*2.1,0,1)*max(0,1-(t/.86)**1.5)*(.92-.25*ice);s=np.clip(.62+.30*S+.20*n,.18,1.35)[...,None];P[...,:3]=np.array(dust)*s;P[...,3]=a*255
        im=np.dstack([P[...,:3]*(P[...,3:]/255),P[...,3:]]).astype(np.float32)
        for b,v,vz,r,ro,sp,j in sorted(C,key=lambda c:np.sin(c[0])):
            z=vz*t-560*t*t
            if z<-2:continue
            px,py=cx+np.cos(b)*v*t*1.15,cy+np.sin(b)*v*t*.62-z;a0=ro+sp*t;gg=np.random.default_rng(j+sd);n_=9 if not ice else 4;pts=[]
            for i in range(n_):
                an=a0+i*6.283/n_;q=r*(gg.uniform(.80,1.1) if ice else gg.uniform(.55,1.2))*((1.9 if i%2==0 else .5) if ice else 1);pts.append((px+np.cos(an)*q,py+np.sin(an)*q))
            pts=np.array(pts);cen=pts.mean(0);k=min(1,(.86-t)*5)
            cv2.fillPoly(im,[np.round((cen+(pts-cen)*(1.10 if r>4 else 1))*16).astype(np.int32)],(24*k,18*k,14*k,255*k),cv2.LINE_AA,4)
            for i in range(n_):
                m=(pts[i]+pts[(i+1)%n_])/2-cen;l=np.clip(.62-(m[1]*.8+m[0]*.45)/max(1,r)*.62,.16,1.4);l=l*.62+.30+gg.uniform(-.16,.16)*(not ice);c=np.array(cols[j%len(cols)])*l*(1 if ice else .86);cv2.fillPoly(im,[np.round(np.array([cen+(m*-.12),pts[i],pts[(i+1)%n_]])*16).astype(np.int32)],tuple(float(min(255,x)*k) for x in c)+(255*k,),cv2.LINE_AA,4)
        al=np.maximum(im[...,3:],1);im[...,:3]=np.clip(im[...,:3]*255/al,0,255);out.append(np.clip(im,0,255).astype(np.uint8))
    return np.hstack(out)
S=np.zeros((N+2*H,W*F,4),np.uint8)
for i in range(3):
    d,g=disc(21+i*13);S[:N,i*N:i*N+N]=np.clip(d,0,255);S[:N,(3+i)*N:(4+i)*N]=np.clip(g,0,255)
S[N:N+H]=burst([(116,96,76),(88,72,58),(140,118,94),(66,55,46)],(112,94,76),3);S[N+H:]=burst([(170,214,240),(226,244,255),(112,170,214)],(188,214,234),5,1)
im=Image.fromarray(S);im.save(sys.argv[1],quality=74,alpha_quality=85,method=6);v=Image.new('RGB',(1560,N+2*H),(66,64,60));c=im.crop((0,0,1560,N));v.paste(c,(0,0),c)
for r in(0,1):
    for k in range(6):c=im.crop((k*2*W+W*(k>0)*0,N+r*H,k*2*W+W,N+r*H+H));v.paste(c,(k*W,N+r*H),c)
v.save('/tmp/earth.png')
