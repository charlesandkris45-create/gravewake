# The running heroes. The sheets have one weapon painted in; the game puts the weapon he really wears in his hand,
# so the painted one is lifted out and what is behind it is filled from the open-handed sheet and the walking body.
import cv2,numpy as np,json,base64,sys
from prep import D,GY,load,cell,strip
from grade import ungrade
K=np.ones((3,3),np.uint8)
def sh(im,dx,dy):return cv2.warpAffine(im,np.float32([[1,0,dx],[0,1,dy]]),(im.shape[1],im.shape[0]),flags=cv2.INTER_NEAREST)
def diff(a,b):return ((np.abs(a.astype(int)-b.astype(int)).max(2)>14)).astype(np.uint8)
def off(run,walk,body,g=None):   # where the head and chest have gone, to the dot
    a=body[...,3]>200;y0=np.nonzero(a.any(1))[0].min();m=a.copy();m[:y0]=0;m[y0+95:]=0;ys,xs=np.nonzero(m);v=walk[ys,xs,:3].astype(int);best=None
    R=[(x,y) for x in range(-4,5) for y in range(-14,6)] if g is None else [(g[0]+x,g[1]+y) for x in(-1,0,1) for y in(-1,0,1)]
    for dx,dy in R:
        s=np.abs(run[ys+dy,xs+dx,:3].astype(int)-v)[::1 if g else 5].mean()
        if best is None or s<best[0]:best=(s,dx,dy)
    return best if g is not None else off(run,walk,body,best[1:])
def pack(L,W=2048):
    o=sorted(range(len(L)),key=lambda i:-L[i].shape[0]);x=y=h=0;P={}
    for i in o:
        H,w=L[i].shape[:2]
        if x+w+2>W:x=0;y+=h+2;h=0
        P[i]=(x,y);x+=w+2;h=max(h,H)
    S=np.zeros((y+h,W,4),np.uint8)
    for i,(x,y) in P.items():S[y:y+L[i].shape[0],x:x+L[i].shape[1]]=L[i]
    return S,P
def out(n,kind,pics,offs):
    L=[];R=[]
    for c in pics:
        a=c[...,3]>8;ys=np.nonzero(a.any(1))[0];xs=np.nonzero(a.any(0))[0];y,Y,x,X=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        L.append(c[y:Y,x:X]);R.append((x-210,y-GY,X-x,Y-y))
    S,P=pack(L);ok,b=cv2.imencode('.webp',S,[cv2.IMWRITE_WEBP_QUALITY,88])
    fr=[[[int(v) for v in(*P[r*16+f],R[r*16+f][2],R[r*16+f][3],R[r*16+f][0],R[r*16+f][1],*offs[r*16+f])] for r in range(16)] for f in range(16)]
    js='HERO2R(%s,%s,%s)'%(json.dumps(n),json.dumps(kind),json.dumps({'fr':fr,'img':'data:image/webp;base64,'+base64.b64encode(b).decode()},separators=(',',':')))
    open(f'out/hero_{n}_run{"" if kind=="w" else "_empty"}.js','w').write(js);print(n,kind,S.shape,len(js)//1024,'KB')
if __name__=='__main__':
    import os;os.makedirs('out',exist_ok=True)
    for n in(sys.argv[1:] or D):
        A,E=load(n,1),load(n,0);Wp=[];Ep=[];O=[]
        for r in range(16):
            fu,no=[cv2.imread(f'walk/{n}_{l}_{r}.png',-1) for l in('full','none')];w=lambda S,k:S[:,(k%8)*420:(k%8+1)*420]
            for f in range(16):
                a=strip(cell(A,r,f));e=strip(cell(E,r,f));k=f//2;ks=[k] if f%2==0 else [k,k+1];of=[off(a,w(fu,j),w(no,j)) for j in ks];gy=GY+of[0][2];a,e=ungrade(a,gy),ungrade(e,gy);m=np.zeros((360,420),np.uint8)
                for q,j in zip(of,ks):m|=sh(diff(w(fu,j),w(no,j)),q[1],q[2])
                m=cv2.dilate(m,K,iterations=4 if n in('bar','pal') else 6)>0
                q=of[0];wk=sh(w(no,k),q[1],q[2]);y0=GY-70+q[2]   # the waist: above it the walking body, below it the running legs
                u=e.copy();u[:y0]=wk[:y0]
                b=a.copy();b[m]=u[m];
                # crumbs of the weapon left behind
                nn,lb,st,_=cv2.connectedComponentsWithStats((b[...,3]>40).astype(np.uint8),connectivity=8);big=1+int(np.argmax(st[1:,4]))
                for i in range(1,nn):
                    if i!=big and st[i][4]<900:b[lb==i]=0
                b[b[...,3]<8]=0;Wp.append(b);Ep.append(e);O.append((q[1],q[2],of[-1][1],of[-1][2]))
        out(n,'w',Wp,O);out(n,'e',Ep,O)
        np.save(f'out/{n}.npy',np.array(Wp))
        print(n,[o[1] for o in O[4*16:5*16]],[o[3] for o in O[4*16:5*16]])
        G=[]
        for r in(0,2,4,6,8,10,12,14):G.append(np.hstack([Wp[r*16+f][70:340,90:330] for f in(0,1,2,4,5,6,10,13)]))
        G=np.vstack(G);bg=np.full(G.shape[:2]+(3,),(78,70,70),np.uint8);al=G[...,3:]/255.;cv2.imwrite(f'/tmp/b_{n}.png',(G[...,:3]*al+bg*(1-al)).astype(np.uint8))
