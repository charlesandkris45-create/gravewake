# 5. what does not belong in a picture is taken out of it
from place import *
from scipy import ndimage as nd
def poly(f,pts,soft=1.2):
    m=np.zeros(f.shape[:2],np.float32);cv2.fillPoly(m,[np.int32(pts)],1);m=cv2.GaussianBlur(m,(0,0),soft);f=f*(1-m[...,None]);return f
def loose(f,n=260):
    l,k=nd.label(f[...,3]>40);
    if k>1:
        s=nd.sum(np.ones_like(l),l,range(1,k+1))
        for i,q in enumerate(s,1):
            if q<n:f[nd.binary_dilation(l==i,iterations=2)]=0
    return f
def fixed(k):
    f=fix0(put(k,600,560,300,500),k);return cv2.copyMakeBorder(f,10,6,20,20,cv2.BORDER_CONSTANT,value=(0,0,0,0))
def fix0(f,k):
    if k in('1S13','1R43'):f=poly(f,[(100,360),(214,360),(222,400),(196,450),(170,520),(100,520)])   # a second sword
    if k[:2]=='3R':                                                                              # gravestones that would slide about with him
        rgb=f[...,:3];al=f[...,3];u=rgb/np.maximum(al[...,None],1)*255;mx,mn=u.max(2),u.min(2);sat=(mx-mn)/np.maximum(mx,1);grey=(al>60)&(sat<.42)
        box=np.zeros(al.shape,bool);c=k[2:]
        L=(130,236);R=(364,478);top=386
        if c in('32','42'):box[top:512,408:478]=1
        elif c=='55':box[418:512,130:222]=1;box[top:512,376:478]=1
        else:box[top:512,L[0]:L[1]]=1;box[top:512,R[0]:R[1]]=1
        g=nd.binary_opening(grey&box,iterations=1);l,n=nd.label(nd.binary_dilation(g,iterations=3)&box);big=np.zeros_like(box)
        for i in range(1,n+1):
            q=l==i
            if q.sum()>900:big|=q
        big=nd.binary_fill_holes(nd.binary_closing(big,iterations=7))&box
        # everything outward of the stone at its height goes with it (its edge and the grass on it)
        ys,xs=np.where(big);mid=300
        for y in range(top,512):
            r=np.where(big[y])[0]
            for side in(-1,1):
                q=r[(r<mid)] if side<0 else r[(r>mid)]
                if len(q)>3:
                    if side<0:big[y,:q.max()+1]=1
                    else:big[y,q.min():]=1
        m=cv2.GaussianBlur(big.astype(np.float32),(0,0),1.3);f=loose(f*(1-m[...,None]),900)
    return f
if __name__=='__main__':
    ks=['1S13','1R43','3R35','3R45','3R33','3R43','3R53','3R54','3R55','3R32','3R42','3R52'];F=[fixed(k) for k in ks];S=np.vstack([np.hstack(F[i:i+4]) for i in(0,4,8)]);im=S[...,:3]+np.array([84,84,95.])*(1-S[...,3:]/255);Image.fromarray(np.clip(im,0,255).astype(np.uint8)).resize((1800,1260)).save('/tmp/fx.jpg',quality=85)
