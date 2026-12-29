from rife_ncnn_vulkan_python import Rife
from fix import *
import time
R=Rife(gpuid=-1,model='rife-v4.6',num_threads=2,width=640,height=576)
def step(a,b,t):   # a,b premultiplied
    from PIL import Image as I
    o=[]
    for bg in(0,255):
        q=[I.fromarray(np.clip(f[...,:3]+bg*(1-f[...,3:]/255),0,255).astype(np.uint8)) for f in(a,b)];o.append(np.asarray(R.process(q[0],q[1],timestep=t)).astype(np.float32))
    al=np.clip(255-np.median(o[1]-o[0],2),0,255);c=np.minimum(o[0],al[...,None]);return np.dstack([c,al])
if __name__=='__main__':
    T=[('1F00','1F01'),('1F04','1F05'),('1F10','1F11'),('1F14','1F15'),('2F13','2F14'),('3F13','3F14'),('1S01','1S02'),('3F44','3F45')];rows=[]
    for a,b in T:
        A,B=fixed(a),fixed(b);t=time.time();rows.append(np.hstack([A,step(A,B,.33),step(A,B,.67),B]));print(a,b,time.time()-t)
    S=np.vstack([np.hstack(rows[i:i+2]) for i in range(0,8,2)]);im=S[...,:3]+np.array([84,84,95.])*(1-S[...,3:]/255);Image.fromarray(np.clip(im,0,255).astype(np.uint8)).resize((2400,1120)).save('/tmp/rf.jpg',quality=88)
