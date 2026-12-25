# flames (a small burning-gas simulation) and storm clouds (a lit volume).   OUT=<folder> python sky.py
import os,numpy as np,cv2
from scipy.fft import dctn,idctn
from scipy.ndimage import map_coordinates as mc,gaussian_filter as gf
from PIL import Image
OUT=os.environ['OUT']+'/'
hx=lambda *L:np.array([[int(h[i:i+2],16) for i in(1,3,5)] for h in L],np.float32)
FIRE=hx('#1a0c08','#3a140a','#6e200a','#a5350c','#d45a12','#f08a24','#fbb040','#fdd070','#ffeaa8')
def flames(seed,n=20,W=120,H=190,src=31,warm=90,step=4,fade=7):
    r=np.random.default_rng(seed);u=np.zeros((H,W));v=np.zeros((H,W));T=np.zeros((H,W));Y,X=np.mgrid[0:H,0:W].astype(float);ky,kx=np.mgrid[0:H,0:W];lam=2*np.cos(np.pi*kx/W)+2*np.cos(np.pi*ky/H)-4;lam[0,0]=1
    nz=gf(r.standard_normal((900,W)),(5,4));nz/=nz.std();out=[]
    for t in range(warm+(n+fade)*step):
        a=nz[(t*2)%880];wx=W/2+3*np.sin(t*.09+seed)
        for y0 in range(H-13,H-5):
            m=np.clip(1.25-np.abs(X[y0]-wx)/src,0,1);T[y0]=np.maximum(T[y0],np.clip(m*(1.05+.38*a),0,1.35)*(m>0))
        v-=T*.27;gy,gx=np.gradient(gf(T,.5));w=np.gradient(v,axis=1)-np.gradient(u,axis=0);ay,ax=np.gradient(np.abs(w));l=np.hypot(ax,ay)+1e-4;u+=.7*ay/l*w;v-=.7*ax/l*w
        u+=r.standard_normal((H,W))*0;u*=.985;v*=.985;v[-3:]=0
        d=np.gradient(u,axis=1)+np.gradient(v,axis=0)-gf(np.clip(T-.35,0,1),1.5)*.17*np.clip((Y-(H-120))/60,0,1);q=idctn(dctn(d,norm='ortho')/lam,norm='ortho');q=q-q.mean();gy,gx=np.gradient(q);u-=gx;v-=gy
        bx,by=X-u,Y-v;S=lambda f:mc(f,[by,bx],order=1,mode='nearest');u,v,T=S(u),S(v),S(T);T=np.maximum(0,T*.985-.0095-.045*np.clip((H-62-Y)/H,0,1))
        if t>=warm and (t-warm)%step==0:out.append(T.copy())
    for i in range(fade):k=(i+1)/(fade+1);out[i]=out[i]*k+out[n+i]*(1-k)      # the end runs into the beginning
    return out[:n]
def paint(T,w,h):
    T=cv2.resize(T.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA);f=T+(cv2.GaussianBlur(T,(0,0),1.)-cv2.GaussianBlur(T,(0,0),3.2))*.9;q=np.clip(f*1.02-.06,0,.999);m=T>.17
    im=FIRE[(q*len(FIRE)).astype(int)];e=m&~cv2.erode(m.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool);im[e]*=.92;al=np.where(m,np.clip(70+T*560,0,255),0);return np.dstack([im,al]).clip(0,255).astype(np.uint8)
fw,fh,n=80,126,20;S=np.zeros((fh*3,fw*n,4),np.uint8)
for j in range(3):
    for i,T in enumerate(flames(j*7+3)):S[j*fh:j*fh+fh,i*fw:i*fw+fw]=paint(T,fw,fh)
Image.fromarray(S).save(OUT+'flame.png')
# ---- the big blast: the burst from ../../gates/blast.py, half as large again and only of fire
h=os.path.dirname(os.path.abspath(__file__));t=open(h+'/../../gates/blast.py').read().replace("N=132;F=12","N=216;F=15").replace("fbm(40,","fbm(58,").replace("fbm(17,","fbm(25,").replace("fbm(8,","fbm(11,").replace("rng.uniform(1.5,4.5)","rng.uniform(1.,3.4)").replace("range(46 if wet else 26)","range(64)").replace("/blast.png","/mblast.png").replace("im=C[(v*len(C)).astype(int)]","d2=at(e4,x+f*2,y+f*3);v=np.clip(v*1.04+.075*d2*(v>.12)+.05*w3,0,.999);q_=np.floor(v*30)/30*(len(C)-1);k_=q_.astype(int);im=(C[k_]*(1-(q_-k_)[...,None])+C[np.minimum(k_+1,len(C)-1)]*(q_-k_)[...,None])").replace("im[e]=im[e]*.55","im[e]=im[e]*.9").replace("wet=name in","e4=fbm(5,j*3+9,3);wet=name in").replace("sheet=np.zeros","RAMP={'fire':rgb('#120d0c','#231815','#44241a','#7e3514','#b9541a','#e2852c','#f8c060','#ffecb0')};sheet=np.zeros")
exec(compile(t,'blast','exec'),{'__name__':'b'})
# ---- cloud
def vol(seed,sh):
    r=np.random.default_rng(seed);t=np.zeros(sh,np.float32);a=1
    for s in(11,5.5,2.8,1.4):g=gf(r.standard_normal(sh).astype(np.float32),s,mode='wrap');g=g/g.std();t+=a*(.9-1.5*np.abs(g));a*=.62
    return t/t.std()
D,Hc,Wc=70,96,236;z,y,x=np.mgrid[0:D,0:Hc,0:Wc].astype(np.float32);A,B=vol(1,(D,Hc,Wc)),vol(2,(D,Hc,Wc));N=8;C0=[]
R_=np.random.default_rng(8);bl=[(R_.uniform(40,196),R_.uniform(40,58),R_.uniform(22,48),R_.uniform(17,30)) for _ in range(15)]
for f in range(N):
    k=2*np.pi*f/N;n3=.80*np.roll(A,17,2)+.30*(A*np.cos(k)+B*np.sin(k));b=np.full(z.shape,-9.,np.float32)
    for X,Y,Z,r in bl:b=np.maximum(b,1-np.sqrt(((x-X)/r/1.25)**2+((y-Y)/r/.80)**2+((z-Z)/r)**2))
    d=np.clip((b+n3*.30+.04)*2.4,0,1)*(1-np.clip((y-66)/14,0,1)*.7);sun=np.exp(-np.cumsum(d,1)*.085)                       # light from above
    side=np.exp(-np.cumsum(d[:,:,::-1],2)[:,:,::-1]*.03);L=.06+.92*sun+.10*side
    fl=sum(p*np.exp(-(((x-a)/26)**2+((y-c)/15)**2+((z-34)/22)**2)) for a,c,p in((84,60,1.),(150,56,.8)))                        # light from inside
    tr=np.exp(-np.cumsum(d,0)*.16);w=np.concatenate([1-tr[:1],tr[:-1]-tr[1:]],0);al=1-tr[-1];C0.append(((w*L).sum(0)/np.maximum(al,1e-3),(w*fl).sum(0)/np.maximum(al,1e-3),al))
DK=hx('#0b0c14','#161824','#232637','#33374b','#484d63','#646a80','#878ca0','#b0b4c2');LT=hx('#191a30','#2c2c58','#464790','#6a70c8','#97a4f0','#c4d2ff','#eef4ff','#ffffff')
O=np.zeros((Hc*2,Wc*N,4),np.uint8)
for i,(l,fl,al) in enumerate(C0):
    l=l+(cv2.GaussianBlur(l,(0,0),1)-cv2.GaussianBlur(l,(0,0),4))*.8;a=np.clip(al*1.25-.10,0,1);a=np.round(a*6)/6*245
    for j,(P,q) in enumerate([(DK,np.clip(l*1.02,0,.999)),(LT,np.clip(l*.55+fl*.92,0,.999))]):O[j*Hc:j*Hc+Hc,i*Wc:i*Wc+Wc]=np.dstack([P[(q*8).astype(int)],a]).astype(np.uint8)
Image.fromarray(O).save(OUT+'cloud.png')
c=Image.new('RGBA',(1200,560),(38,42,40,255));F=Image.fromarray(S);K=Image.fromarray(O)
for i in range(10):
    for j in(0,2):t=F.crop((i*2*fw,j*fh,i*2*fw+fw,j*fh+fh));c.paste(t,(i*110+10,5+(j//2)*135),t)
for i in range(4):
    for j in(0,1):t=K.crop((i*2*Wc,j*Hc,i*2*Wc+Wc,j*Hc+Hc));c.paste(t,(i*290+20,300+j*120),t)
c.save(OUT+'sky_test.png')
