import numpy as np,cv2
from scipy.fft import dctn,idctn
from scipy.ndimage import map_coordinates as mc,gaussian_filter as gf
from PIL import Image
from multiprocessing import Pool
FIRE=np.array([[int(h[i:i+2],16) for i in(1,3,5)] for h in('#1a0c08','#3a140a','#6e200a','#a5350c','#d45a12','#f08a24','#fbb040','#fdd070','#ffeaa8')],float)
K=2;W,H=120*K,190*K
def flames(seed,n=20,src=31*K,warm=180,step=8,fade=7):
    r=np.random.default_rng(seed);u=np.zeros((H,W));v=u.copy();T=u.copy();Y,X=np.mgrid[0:H,0:W].astype(float);lam=2*np.cos(np.pi*X/W)+2*np.cos(np.pi*Y/H)-4;lam[0,0]=1
    nz=gf(r.standard_normal((900,W)),(5,4*K))+.5*gf(r.standard_normal((900,W)),(3,2*K))*.5;nz/=nz.std();out=[]
    for t in range(warm+(n+fade)*step):
        a=nz[t%880];wx=W/2+3*K*np.sin(t*.045+seed)
        for y0 in range(H-13*K,H-5*K):
            m=np.clip(1.25-np.abs(X[y0]-wx)/src,0,1);T[y0]=np.maximum(T[y0],np.clip(m*(1.05+.38*a),0,1.35)*(m>0))
        v-=T*.27/K;gy,gx=np.gradient(gf(T,.5));w=np.gradient(v,axis=1)-np.gradient(u,axis=0);ay,ax=np.gradient(np.abs(w));l=np.hypot(ax,ay)+1e-4;u+=.7/K*ay/l*w;v-=.7/K*ax/l*w
        u*=.9925;v*=.9925;v[-3*K:]=0
        d=np.gradient(u,axis=1)+np.gradient(v,axis=0)-gf(np.clip(T-.35,0,1),1.5*K)*.085*np.clip((Y-(H-120*K))/(60*K),0,1);q=idctn(dctn(d,norm='ortho')/lam,norm='ortho');q-=q.mean();gy,gx=np.gradient(q);u-=gx;v-=gy
        bx,by=X-u,Y-v;S=lambda f:mc(f,[by,bx],order=1,mode='nearest');u,v,T=S(u),S(v),S(T);T=np.maximum(0,T*.9925-.00475-.0225*np.clip((H-62*K-Y)/H,0,1))
        if t>=warm and (t-warm)%step==0:out.append(T.copy())
    for i in range(fade):k=(i+1)/(fade+1);out[i]=out[i]*k+out[n+i]*(1-k)
    return out[:n]
def paint(T):
    T=T.astype('f4');f=T+(cv2.GaussianBlur(T,(0,0),1.5*K)-cv2.GaussianBlur(T,(0,0),4.8*K))*.9;q=np.clip(f*1.02-.06,0,.999)*8
    im=np.dstack([np.interp(q,range(9),FIRE[:,k]) for k in range(3)]);al=np.clip((T-.12)/.10,0,1)*np.clip(70+T*560,0,255)
    e=np.clip(np.minimum(np.arange(W),np.arange(W)[::-1])/(6*K),0,1);al=al*e*np.clip(np.arange(H)[::-1]/(14*K),0,1)[:,None]
    return np.dstack([im,al]).clip(0,255).astype('u1')
if __name__=='__main__':
    with Pool(4) as p:L=p.map(flames,[3,10,17,24])
    S=np.vstack([np.hstack([paint(T) for T in F]) for F in L]);im=Image.fromarray(S);im.save('flames.png');print(im.size)
    m=Image.new('RGBA',(W*6,H*2),(30,30,34,255));[m.alpha_composite(im.crop((k*3*W,j*H,k*3*W+W,j*H+H)),(k*W,j*H)) for j in(0,1) for k in range(6)];m.save('flv.png')
