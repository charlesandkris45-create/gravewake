# 4. where every picture stands: (x,y) of the ground under him and how much to resize it
import numpy as np,json,cv2
from PIL import Image,ImageDraw
D='/home/claude/work/mg/';al=json.load(open(D+'w/al.json'));P={}
def cen(b):
    a=b[...,3]>150;rgb=b[...,:3].astype(int);red=(rgb[...,0]>110)&(rgb[...,0]>rgb[...,1]*2);q=a&~red;ys,xs=np.where(q if q.sum()>800 else a if a.any() else b[...,3]>=0);return float(np.median(xs))
for k,o in al.items():
    p,v,r,c=k[0],k[1],int(k[2]),int(k[3]);b=np.load(D+f'w/b{k}.npy');good=o['m']>=.5
    x=o['x'] if good else cen(b);y=o['low'];s=1/o['sc'] if o['m']>=.55 else 1
    if p=='2' and good:y=(o['top']+o['by']*o['sc']+o['low'])/2
    P[k]=[x,y,round(max(.92,min(1.1,s)),3)]
O=json.load(open(D+'over.json')) if __import__('os').path.exists(D+'over.json') else {}
for k,v in O.items():P[k]=[a if a is not None else b for a,b in zip(v,P[k])]
json.dump(P,open(D+'w/place.json','w'))
W,H,AX,AY=640,576,320,510
def put(k,W=W,H=H,AX=AX,AY=AY):
    b=np.load(D+f'w/b{k}.npy').astype(np.float32);x,y,s=P[k];b[...,:3]*=b[...,3:]/255;M=np.float32([[s,0,AX-x*s],[0,s,AY-y*s]]);return np.clip(cv2.warpAffine(b,M,(W,H),flags=cv2.INTER_CUBIC),0,255)   # premultiplied
if __name__=='__main__':
    for p in'123':
        for v in'FSR':
            ks=[k for k in P if k[:2]==p+v];R=[]
            for i in range(0,len(ks),6):R.append(np.hstack([put(k) for k in ks[i:i+6]]))
            S=np.vstack(R);bg=np.array([74,74,85.]);im=S[...,:3]+bg*(1-S[...,3:]/255);im=Image.fromarray(np.clip(im,0,255).astype(np.uint8));d=ImageDraw.Draw(im)
            for r in range(len(R)):
                d.line((0,r*H+AY,W*6,r*H+AY),fill=(90,255,90))
                for c in range(6):d.line((c*W+AX,r*H,c*W+AX,r*H+H),fill=(90,255,90));d.line((c*W,r*H,c*W,r*H+H),fill=(0,0,0))
            im.resize((im.width//2,im.height//2)).save(f'/tmp/pl{p}{v}.jpg',quality=80)
