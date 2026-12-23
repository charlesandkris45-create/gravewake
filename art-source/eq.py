import cv2,numpy as np,sys
# xBR-style 2x with colour tolerance, run in YUV distance
def dist(a,b): d=a.astype(np.float32)-b.astype(np.float32); y=d@np.array([.114,.587,.299],np.float32); u=(d[...,0]-y)*.5; v=(d[...,2]-y)*.7; return np.abs(y)*1.0+np.abs(u)*.8+np.abs(v)*.8
def xbr2(im):
    h,w=im.shape[:2]; P=cv2.copyMakeBorder(im,2,2,2,2,cv2.BORDER_REPLICATE).astype(np.float32); g=lambda dy,dx:P[2+dy:2+dy+h,2+dx:2+dx+w]
    out=np.repeat(np.repeat(im.astype(np.float32),2,0),2,1)
    for (sy,sx) in((1,1),(1,-1),(-1,1),(-1,-1)):
        G=lambda y,x:g(y*sy,x*sx)
        E,F,H,I,B,C,D,GG,A=G(0,0),G(0,1),G(1,0),G(1,1),G(-1,0),G(-1,1),G(0,-1),G(1,-1),G(-1,-1); F4,I4,H5,I5=G(0,2),G(1,2),G(2,0),G(2,1)
        e=dist(E,C)+dist(E,GG)+dist(I,F4)+dist(I,H5)+4*dist(H,F); i=dist(H,D)+dist(H,I5)+dist(F,I4)+dist(F,B)+4*dist(E,I)
        m=(e<i)[...,None]; px=np.where((dist(E,F)<=dist(E,H))[...,None],F,H); f2=(dist(F,GG)*2<=dist(H,C))[...,None]; l2=(dist(F,GG)>=2*dist(H,C))[...,None]
        yy=1 if sy>0 else 0; xx=1 if sx>0 else 0
        def mix(y,x,k,a): s=out[y::2,x::2]; out[y::2,x::2]=np.where(k,s*(1-a)+px*a,s)
        mix(yy,xx,m,.5); mix(yy,xx,m&(f2|l2),.5); mix(yy,1-xx,m&f2,.25); mix(1-yy,xx,m&l2,.25)
    return np.clip(out,0,255).astype(np.uint8)
def clean(a):
    # flatten jpeg-like noise inside the sprite, keep edges
    rgb=a[...,:3].copy(); m=(a[...,3]>120); f=rgb.copy(); inv=(~m).astype(np.uint8)*255; f=cv2.inpaint(f,inv,2,cv2.INPAINT_TELEA) if inv.any() else f
    f=cv2.bilateralFilter(f,5,26,1.6); return f,m
def up(path):
    a=cv2.imread(path,-1); a=cv2.copyMakeBorder(a,8,8,8,8,cv2.BORDER_CONSTANT,value=(0,0,0,0)); f,m=clean(a); A=(m*255).astype(np.uint8); A3=np.dstack([A]*3)
    for _ in range(3): f=xbr2(f); A3=xbr2(A3)
    f=cv2.medianBlur(f,7); f=cv2.resize(f,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); A3=cv2.medianBlur(A3,9); A3=cv2.resize(A3,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
    f=cv2.bilateralFilter(f,7,22,3)
    al=cv2.GaussianBlur(A3[...,0],(0,0),1.1); al=np.clip((al.astype(np.float32)-96)*255/64,0,255)
    f=f.astype(np.float32); L=cv2.cvtColor(f.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)/255
    # local contrast, so folds and muscles read at the bigger size
    base=cv2.GaussianBlur(f,(0,0),9); f=f+ .2*(f-base); fine=cv2.GaussianBlur(f,(0,0),1.3); f=f+.3*(f-fine)
    # height map from distance + brightness -> soft torch light from the upper left, cool rim from the right
    d=cv2.distanceTransform((al>127).astype(np.uint8),cv2.DIST_L2,5); hgt=np.minimum(d,26)/26; hgt=np.sqrt(np.clip(1-(1-hgt)**2,0,1))*16+cv2.GaussianBlur(L,(0,0),3)*7
    hgt=cv2.GaussianBlur(hgt,(0,0),1.6); nx=-cv2.Sobel(hgt,cv2.CV_32F,1,0,ksize=3)/8; ny=-cv2.Sobel(hgt,cv2.CV_32F,0,1,ksize=3)/8; nz=np.ones_like(nx); n=np.sqrt(nx*nx+ny*ny+1); nx/=n;ny/=n;nz/=n
    key=np.clip(nx*-.55+ny*-.6+nz*.58,0,1); rim=np.clip(nx*.85-ny*.25-.18,0,1)*np.clip(1-d/9,0,1)
    f=f*(.7+.52*key)[...,None]*1.16; f+=np.dstack([np.full_like(rim,165),np.full_like(rim,150),np.full_like(rim,175)])*(rim*.42)[...,None]*(.35+L)[...,None]
    spec=np.clip(key-.86,0,1)*2.2*np.clip(L-.32,0,1); f+=np.dstack([spec*150,spec*190,spec*230])
    f=np.clip(f,0,255); return np.dstack([f,al]).astype(np.uint8)
if __name__=='__main__':
    row=[]
    for n in['Sorcerer','Barbarian','Necromancer','Paladin']:
        o=up(f'/tmp/art/{n}_idle_0.png'); cv2.imwrite(f'/tmp/up/hd_{n}_idle.png',o); a=cv2.imread(f'/tmp/art/{n}_idle_0.png',-1); a=cv2.copyMakeBorder(a,8,8,8,8,cv2.BORDER_CONSTANT,value=(0,0,0,0)); a=cv2.resize(a,None,fx=4,fy=4,interpolation=cv2.INTER_NEAREST)
        for q in(a,o):
            c=np.zeros((490,235,3),np.float32)+np.array([44,30,38]); h,w=q.shape[:2]; w2=min(w,235); x0=(w-w2)//2; k=q[:490,x0:x0+w2,3:]/255.; c[:min(h,490),:w2]=q[:490,x0:x0+w2,:3]*k+c[:min(h,490),:w2]*(1-k); row.append(c.astype(np.uint8))
    cv2.imwrite('/tmp/up/hd.png',np.hstack(row))
