# sharpen, grade, and for Lastlight put the dark and the stars where there is no ground     python finish.py in out quench|light
import sys,cv2,numpy as np
a=cv2.imread(sys.argv[1]).astype(np.float32)/255;w=sys.argv[3];H,W=a.shape[:2]
if (W,H)!=(2048,1024):a=cv2.resize(a,(2048,1024),interpolation=cv2.INTER_CUBIC)
b=cv2.GaussianBlur(a,(0,0),1.2);a=np.clip(a+(a-b)*.95,0,1);g=cv2.GaussianBlur(a,(0,0),26);a=np.clip(a+(a-g)*.22,0,1);l=a.mean(2,keepdims=True);a=np.clip((a-l)*1.14+l,0,1);a=a**1.10
if w=='light':# old glass: three hundred years of candle smoke on it
    h=cv2.cvtColor(a.astype(np.float32),cv2.COLOR_BGR2HSV);m=((h[...,1]>.42)&(h[...,2]>.42)).astype(np.float32);m[345:]=0;m[:,900:1070]=0;m=cv2.GaussianBlur(m,(0,0),1.2)[...,None];q=h.copy();q[...,1]*=.72;q[...,2]*=.46;n=np.random.default_rng(1).random((1024//8,2048//8)).astype(np.float32);q[...,2]*=.6+.7*cv2.resize(n,(2048,1024),interpolation=cv2.INTER_CUBIC);a=a*(1-m)+cv2.cvtColor(q,cv2.COLOR_HSV2BGR)*m
rng=np.random.default_rng(4);a=np.clip(a+rng.normal(0,.010,a.shape[:2])[...,None],0,1);a=np.round(a*42)/42;cv2.imwrite(sys.argv[2],(a*255).astype(np.uint8))
