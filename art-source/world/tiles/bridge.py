"""The bridge he forgot to draw, laid from his own stones: his cobbles for the way, his wall for the sides"""
import numpy as np,cv2
from ground import cands,grow,SETS
def bridge(O,n=236,dh=86):
    w=O['wall'];face=w[29:118,155:208].copy();pil=w[2:112,8:49].copy();R=np.random.RandomState(4)
    deck=np.clip(grow(cands(O,SETS['cobd']),n+8,dh+8,21),0,255)[:dh,:n].astype(np.float32)
    H=24+dh+46;S=np.zeros((H,n,4),np.float32);y=np.arange(dh)[:,None,None]
    sh=.72+.28*np.clip((y-4)/22,0,1);sh=sh*(1-.30*np.clip((y-(dh-10))/10,0,1));e=np.abs(np.arange(n)-n/2)/(n/2);S[24:24+dh,:,:3]=deck*1.05*sh;S[24:24+dh,:,3]=255
    def row(y0,h,src,sc=1.,seed=0):
        x=0;i=seed
        while x<n:
            t=face[:h] if i%2==0 else face[:h,::-1];t=t.astype(np.float32);k=min(t.shape[1],n-x);a=t[:,:k,3:]/255.;S[y0:y0+h,x:x+k,:3]=S[y0:y0+h,x:x+k,:3]*(1-a)+t[:,:k,:3]*a*sc;S[y0:y0+h,x:x+k,3]=np.maximum(S[y0:y0+h,x:x+k,3],t[:,:k,3]);x+=k;i+=1
    row(4,26,face,.86);row(24+dh-14,60,face,1.,1)
    # two low arches with the dark of the water under them
    m=np.zeros((H,n),np.uint8);b=24+dh+46
    for cx in(n*.33,n*.67):cv2.ellipse(m,(int(cx),b),(30,31),0,180,360,255,-1)
    r=cv2.dilate(m,np.ones((5,5),np.uint8))>m;S[...,:3][r]*=.45;q=m>0;S[...,:3][q]=np.array([24,17,9],np.float32);S[b-5:b,:,:3][q[b-5:b]]=np.array([58,44,20],np.float32)
    # posts at the four corners
    for x0,y0,h in((0,0,44),(n-pil.shape[1],0,44),(0,24+dh-30,76),(n-pil.shape[1],24+dh-30,76)):
        t=pil[:h].astype(np.float32);t=t[:,::-1] if x0 else t;a=t[...,3:]/255.;S[y0:y0+h,x0:x0+t.shape[1],:3]=S[y0:y0+h,x0:x0+t.shape[1],:3]*(1-a)+t[...,:3]*a;S[y0:y0+h,x0:x0+t.shape[1],3]=np.maximum(S[y0:y0+h,x0:x0+t.shape[1],3],t[...,3])
    return np.clip(S,0,255).astype(np.uint8)
if __name__=='__main__':
    from pieces import get
    b=bridge(get());a=b[...,3:]/255.;i=(b[...,:3]*a+np.array([60,40,25])*(1-a)).astype(np.uint8);cv2.imwrite('/tmp/a.png',cv2.resize(i,None,fx=3,fy=3,interpolation=0));print(b.shape)
