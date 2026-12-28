import numpy as np,cv2,sys
N,L=44,32;a=np.fromfile('/tmp/fire.raw',np.uint8).reshape(N,336,224).astype(np.float32)/255
f=np.stack([a[i]*(i-0)/(N-L)+a[i+L]*(1-i/(N-L)) if i<N-L else a[i] for i in range(L)])
def col(t):
    X=[0,.10,.24,.40,.58,.78,1];R=[0,.10,.62,.98,1,1,1];G=[0,.012,.14,.40,.68,.88,.97];B=[0,.0,.015,.05,.17,.44,.78]
    return np.stack([np.interp(t,X,c) for c in(B,G,R)],-1)
S=[]
for i in range(L):
    t=f[i];b=cv2.GaussianBlur(t,(0,0),1.1);t=np.clip(t+.7*(t-b),0,1);c=col(t**1.45);c+=.30*cv2.GaussianBlur(c,(0,0),9);S.append(np.clip(c,0,1))
S=np.stack(S);C=8;R=L//C;sh=np.zeros((R*336,C*224,3),np.float32)
for i in range(L):sh[i//C*336:i//C*336+336,i%C*224:i%C*224+224]=S[i]
cv2.imwrite('/tmp/flame.png',(sh*255).astype(np.uint8));cv2.imwrite('/tmp/fl.png',(np.hstack([S[i] for i in(0,5,11,16,21,27)])*255).astype(np.uint8))
