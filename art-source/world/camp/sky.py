"""Puts the night sky behind the clearing: a real moon, thin cloud, small stars.  python3 sky.py moon.png front.png|- OUT.png"""
import sys,numpy as np,cv2
a=cv2.imread(sys.argv[1],-1).astype(np.float32)/65535;h,w=a.shape[:2];s=w/1288;al=a[...,3:];rgb=a[...,:3]   # sRGB, straight alpha
rs=np.random.RandomState(4);Y,X=np.mgrid[0:h,0:w].astype(np.float32);X/=s;Y/=s
def fbm(sx,sy,seed,o=6):
    r=np.random.RandomState(seed);t=np.zeros((h,w),np.float32);k=1
    for i in range(o):
        gw,gh=int(1288/sx*2**i)+4,int(724/sy*2**i)+4;t+=cv2.resize(r.rand(gh,gw).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*k;k*=.55
    t-=t.min();return t/t.max()
def sm(a_,b,v):t=np.clip((v-a_)/(b-a_),0,1);return t*t*(3-2*t)
MX,MY,MR=640,118,58;d=np.hypot(X-MX,Y-MY)
v=np.clip(Y/400,0,1)[...,None];sky=(np.array([.105,.062,.036])*(1-v)+np.array([.235,.165,.110])*v)   # BGR
for i in range(300):
    x,y=rs.rand()*w,rs.rand()**1.4*380*s;b=rs.rand()**5*.60+.05
    if np.hypot(x/s-MX,y/s-MY)>MR+16:cv2.circle(sky,(int(x*16),int(y*16)),int(16*s*(.28+.42*b)),tuple(float(q) for q in np.clip(np.array(sky[min(int(y),h-1),int(x)])+b,0,1)),-1,cv2.LINE_AA,4)
sky+=(np.array([.50,.42,.33])*(np.exp(-np.maximum(d-MR,0)/95)*.34+np.exp(-np.maximum(d-MR,0)/20)*.24)[...,None])
# the moon: a lit ball with dark seas, bright young craters and their rays
ux,uy=(X-MX)/MR,(Y-MY)/MR;r2=ux*ux+uy*uy;z=np.sqrt(np.clip(1-r2,0,1));sea=np.zeros((h,w),np.float32)
for cx,cy,r,k in((-.34,-.42,.34,1),(-.52,-.02,.36,1),(.14,-.40,.24,1),(.36,-.20,.24,1),(.55,-.02,.17,.9),(.70,-.38,.13,1),(-.30,.40,.24,.8),(-.55,.30,.17,.8),(.48,.16,.15,.8)):
    sea=np.maximum(sea,k*sm(r*1.35,r*.62,np.hypot(ux/np.maximum(z,.3)*.93-cx,uy-cy)+.30*(fbm(40,40,9)-.5)))
m=.93-.36*sea+.20*(fbm(14,14,21)-.5)+.10*(fbm(5,5,22,3)-.5)
for cx,cy,r in((-.10,.72,.05),(-.36,-.12,.04),(-.60,-.20,.03)):
    q=np.hypot(ux-cx,uy-cy);an=np.arctan2(uy-cy,ux-cx);m+=.16*np.exp(-(q/r)**2)+.10*np.exp(-q*3.2)*np.maximum(0,np.sin(an*7+np.sin(an*3)*2))**3*(r/.05)
for i in range(70):
    a_,k=rs.rand()*6.28,rs.rand()**.5*.95;cx,cy=np.cos(a_)*k,np.sin(a_)*k;r=.012+.035*rs.rand()**2;q=np.hypot((ux-cx)/max(.35,np.sqrt(1-k*k)),uy-cy);m+=(np.exp(-((q-r)/(r*.35))**2)*.10-.10*sm(r,r*.5,q))
m=np.clip(m*(.62+.38*z**.45),0,1);e=sm(MR+.7,MR-.7,d)[...,None];sky=sky*(1-e)+m[...,None]*np.array([.86,.93,.97])*e
# cloud: long torn bands, lit where they pass near the moon
c=fbm(520,120,31,8);c2=fbm(300,90,37,8);cl=sm(.47,.80,c+.10*np.clip(Y/380,0,1))*.85;near=np.exp(-d/170)[...,None]
lit=(np.array([.150,.105,.074])+np.array([.50,.45,.39])*near)*(.55+.75*(c2[...,None]))
cv=np.clip(cl*(.35+.65*sm(0,130,d)),0,.92)[...,None];sky=sky*(1-cv)+lit*cv
o=sky*(1-al)+rgb*al
o+=(np.exp(-((Y-392)/34)**2)*.055)[...,None]*np.array([1,.8,.6])*(fbm(400,60,51)[...,None]+.2)
vg=1-.42*sm(.55,1.15,np.hypot((X-644)/760,(Y-380)/470))[...,None];o=np.clip(o*vg,0,1);o+=(rs.rand(h,w,1)-.5)/255
cv2.imwrite(sys.argv[2],(np.clip(o,0,1)*255).astype(np.uint8))
