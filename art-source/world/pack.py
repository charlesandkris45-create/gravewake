import sys,json
from kit import *
def pack(A,keys,out,W=640):
    ks=sorted(keys,key=lambda k:-A[k]['s'].h);x=y=0;rh=0;M={}
    for k in ks:
        s=A[k]['s']
        if x+s.w>W:x=0;y+=rh+2;rh=0
        M['z_'+k]=[x,y,s.w,s.h];x+=s.w+2;rh=max(rh,s.h)
    C=S(W,y+rh)
    for k in ks:b=M['z_'+k];C.a[b[1]:b[1]+b[3],b[0]:b[0]+b[2]]=A[k]['s'].a
    C.img().save(out+'.webp',lossless=True,method=6);json.dump(M,open(out+'.json','w'));return M
