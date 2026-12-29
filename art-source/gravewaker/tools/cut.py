# 1. every figure cut out whole: a pixel belongs to the figure it is joined to, never to the square it falls in
import numpy as np,cv2,os,sys
from scipy import ndimage as nd
from PIL import Image
D='/home/claude/work/mg/';C=209;os.makedirs(D+'w',exist_ok=True)
def cut(n):
    a=np.array(Image.open(D+f'kit/source/{n}.png').convert('RGBA'));A=a[...,3];m=A>24;H,W=A.shape
    seed=np.zeros((H,W),np.int32)
    for r in range(6):
        for c in range(6):
            y0,x0=r*C,c*C;s=np.zeros_like(m);s[y0+55:y0+165,x0+60:x0+150]=A[y0+55:y0+165,x0+60:x0+150]>190;seed[s]=r*6+c+1
    lab,k=nd.label(m,np.ones((3,3)));own=seed*m
    # spread from the middle of each figure along what is painted
    st=nd.generate_binary_structure(2,2)
    for i in range(260):
        d=nd.grey_dilation(own,footprint=st);new=(own==0)&m&(d>0)
        if not new.any():break
        own[new]=d[new]
    # what is joined to nobody goes to the square its middle is in, unless a figure is right beside it
    lab,k=nd.label(m&(own==0),np.ones((3,3)))
    for i,sl in enumerate(nd.find_objects(lab),1):
        q=lab[sl]==i;cy,cx=nd.center_of_mass(q);cy+=sl[0].start;cx+=sl[1].start
        r=min(5,int(cy//C));c=min(5,int(cx//C))
        if n=='1_0' and r<5 and cy%C>C*.93:r+=1
        own[sl][q]=r*6+c+1
    out={}
    for r in range(6):
        for c in range(6):
            q=own==r*6+c+1;ys,xs=np.where(q);b=a.copy();b[~q]=0;y0,x0=r*C-30,c*C-40
            pad=np.zeros((C+70,C+80,4),np.uint8)
            Y0,X0=max(0,y0),max(0,x0);Y1,X1=min(H,y0+C+70),min(W,x0+C+80);pad[Y0-y0:Y1-y0,X0-x0:X1-x0]=b[Y0:Y1,X0:X1]
            lost=q.sum()-(pad[...,3]>24).sum();cutline=[(q[0]).sum(),(q[-1]).sum(),(q[:,0]).sum(),(q[:,-1]).sum()]
            if lost>3 or max(cutline)>3:print(n,r,c,'lost',lost,'on the sheet edge',cutline)
            out[r,c]=pad
    return out
if __name__=='__main__':
    for p in'123':
        for s in'01':
            K=cut(f'{p}_{s}')
            for (r,c),i in K.items():np.save(D+f'w/k{p}{s}{r}{c}.npy',i)
            S=np.vstack([np.hstack([K[r,c] for c in range(6)]) for r in range(6)]);b=Image.new('RGBA',(S.shape[1],S.shape[0]),(74,74,85,255));b.alpha_composite(Image.fromarray(S));b.convert('RGB').save(f'/tmp/cut{p}{s}.jpg',quality=88)
