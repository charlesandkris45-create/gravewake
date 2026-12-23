from r3 import *;import json,os;from PIL import Image
F=many([(pose(fl=f*6.2832/6),d*45,20,17,264,250,66,3) for f in range(6) for d in range(8)]);bb=[cv2.boundingRect(f[...,3]) for f in F];X=Y=h=0;SW=1536;P=[]
for (x,y,w,hh) in bb:
    if X+w+1>SW:X=0;Y+=h+1;h=0
    P.append((X,Y));X+=w+1;h=max(h,hh)
S0=np.zeros((Y+h,SW,4),np.uint8);out={'wing':[[] for _ in range(6)]}
for j,(x,y,w,hh) in enumerate(bb):
    X,Y=P[j];S0[Y:Y+hh,X:X+w]=F[j][y:y+hh,x:x+w];out['wing'][j//8].append([X,Y,w,hh,132-x,225-y])
Image.fromarray(S0).save('wing.webp',quality=84,alpha_quality=100,method=6);json.dump(out,open('wing.json','w'),separators=(',',':'));print('wing',S0.shape,os.path.getsize('wing.webp'))
