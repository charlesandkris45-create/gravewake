"""The black round each piece is taken away, the black inside it stays."""
import numpy as np,cv2
from scipy import ndimage as N
def load(f,t=6):
    a=cv2.imread(f+'.png');m=a.max(-1);q=N.maximum_filter(m,3)<=t;l,n=N.label(q);e=set(l[0])|set(l[-1])|set(l[:,0])|set(l[:,-1]);o=N.binary_dilation(np.isin(l,list(e-{0})),iterations=1)&(m<=t*2);h=q&~o;l,n=N.label(h);S=N.sum(h,l,range(1,n+1)) if n else [];return a,o,l,S
if __name__=='__main__':
    for f in('forest','town'):
        a,o,l,S=load(f);v=a.copy();v[o]=(110,60,110);v=cv2.resize(v,None,fx=1.25,fy=1.25)
        for i,(s,ob) in enumerate(zip(S,N.find_objects(l))):
            if s>45:y,x=ob[0].start,ob[1].start;M=cv2.resize(((l==i+1)*255).astype(np.uint8),(v.shape[1],v.shape[0]))>99;v[M]=(0,255,255);cv2.putText(v,str(i+1),(int(x*1.25),int(y*1.25)),0,.45,(255,255,255),1)
        cv2.imwrite(f'/tmp/c2_{f}.png',v)
