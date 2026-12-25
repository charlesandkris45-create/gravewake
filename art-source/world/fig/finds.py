# the shrines, the chest, the fire bowl and the living roots, from k.c, side by side in finds.webp + finds.json
import os,json
here=os.path.dirname(os.path.abspath(__file__));src=open(here+'/r.py').read();src=src[:src.index('from math')].replace('/home/claude/fig/k',os.environ.get('K9','./k'));exec(src)
from PIL import Image
L=[('heal',90,.1),('heal0',90,.7),('might',91,.1),('might0',91,.7),('chest',92,.1),('chest1',93,.1),('bowl',94,.1),('root0',88,.3),('root1',88,1.2)]
F=many([(pose(fl=v),0,28,k,200,260,84 if k in(90,91) else 92 if k in(92,93) else 60 if k==94 else 78,3) for n,k,v in L]);X=0;o=np.zeros((230,1500,4),np.uint8);J={};H=0
for (n,k,v),f in zip(L,F):
    x,y,w,h=cv2.boundingRect(f[...,3]);o[:h,X:X+w]=f[y:y+h,x:x+w];J[n]=[X,0,w,h,100-x,234-y];X+=w+2;H=max(H,h)
Image.fromarray(o[:H,:X]).save(here+'/finds.webp',quality=88,alpha_quality=100,method=6);json.dump(J,open(here+'/finds.json','w'),separators=(',',':'));print(J,os.path.getsize(here+'/finds.webp'));b=Image.new('RGBA',(X,H),(50,54,50,255));b.alpha_composite(Image.fromarray(o[:H,:X]));b.save(os.environ.get('OUT','/tmp')+'/finds.png')
