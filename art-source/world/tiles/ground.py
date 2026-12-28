"""Grows his ground tiles into as much ground as is wanted, patch by patch, each cut along the line where it fits best (image quilting)."""
import numpy as np,cv2
from scipy import ndimage as N
from pieces import get
PW,PH,OX,OY=26,18,9,7
def cands(O,names):
    L=[]
    for k in names:
        q=O[k];m=N.binary_erosion(q[...,3]>200,iterations=4);c=q[...,:3].astype(np.float32)
        s=N.uniform_filter(m.astype(np.float32),(PH,PW))>.995
        for y,x in zip(*np.nonzero(s)):
            y0,x0=y-PH//2,x-PW//2
            if y0>=0 and x0>=0 and y0+PH<=c.shape[0] and x0+PW<=c.shape[1] and (x+y*2)%2==0:p=c[y0:y0+PH,x0:x0+PW];L+=[p,p[:,::-1]]
    P=np.stack(L);mu=P.mean((1,2));ok=np.abs(mu.mean(-1)-np.median(mu.mean(-1)))<11;return P[ok]
def seam(e):# cheapest way down through e
    c=e.copy()
    for i in range(1,len(c)):c[i]+=np.minimum(np.minimum(c[i-1],np.r_[1e9,c[i-1,:-1]]),np.r_[c[i-1,1:],1e9])
    j=int(np.argmin(c[-1]));o=[j]
    for i in range(len(c)-2,-1,-1):a=max(0,j-1);j=a+int(np.argmin(c[i,a:j+2]));o.append(j)
    return o[::-1]
def grow(P,w,h,seed=1):
    r=np.random.RandomState(seed);O=np.zeros((h+PH,w+PW,3),np.float32);F=P.reshape(len(P),PH,PW,3);sx,sy=PW-OX,PH-OY
    L=F[:,:,:OX].reshape(len(P),-1);T=F[:,:OY].reshape(len(P),-1);L2=(L**2).sum(1);T2=(T**2).sum(1)
    for y in range(0,h,sy):
        for x in range(0,w,sx):
            o=O[y:y+PH,x:x+PW];e=np.zeros(len(P))
            if x:v=o[:,:OX].ravel();e+=L2-2*L@v
            if y:v=o[:OY].ravel();e+=T2-2*T@v
            k=r.choice(np.argpartition(e,8)[:8]) if x or y else r.randint(len(P));p=F[k];m=np.ones((PH,PW),bool)
            if x:
                for i,j in enumerate(seam(((o[:,:OX]-p[:,:OX])**2).sum(-1))):m[i,:j]=0
            if y:
                for i,j in enumerate(seam(((o[:OY]-p[:OY])**2).sum(-1).T)):m[:j,i]=0
            o[m]=p[m]
    return O[:h,:w]
SETS=dict(grass=['g_grass2','g_gr0','g_gr1','g_mix','g_grass1'],moss=['g_grass0','g_grass1'],dirt=['g_dirt0','g_dirt1','g_dirt2'],cob=['g_st1','g_st3','g_st4','g_st0'],cobd=['g_cob0','g_st5','g_cob1'])
if __name__=='__main__':
    O=get();W=[]
    for k in SETS:P=cands(O,SETS[k]);g=grow(P,340,240);cv2.imwrite(f'/tmp/g_{k}.png',g);W.append(g);print(k,len(P),g.mean((0,1)))
    cv2.imwrite('/tmp/a.png',np.hstack(W))
