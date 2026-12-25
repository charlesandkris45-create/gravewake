# lays the rendered hydras on one sheet: ../fig/hyd.webp + hyd.json.   OUT=<folder hydra.py wrote to> python pack_hydra.py
import os,json
from PIL import Image
D=os.environ['OUT']+'/';h=os.path.dirname(os.path.abspath(__file__))+'/../fig/';F=[]
for e in'fil':
    for f in range(8):
        for d in range(8):im=Image.open(f'{D}hy{e}_{f}_{d}.png');b=im.getbbox();F.append((e,f,d,im.crop(b),b))
SW=1600;X=Y=r=0;pl=[]
for q in sorted(F,key=lambda q:-q[3].height):
    if X+q[3].width+1>SW:X=0;Y+=r+1;r=0
    pl.append((q,X,Y));X+=q[3].width+1;r=max(r,q[3].height)
S=Image.new('RGBA',(SW,Y+r));O={}
for(e,f,d,im,b),x,y in pl:
    S.paste(im,(x,y));L=O.setdefault('h%s_%s'%(e,'idle' if f<6 else'atk'),[[0]*8 for _ in range(6 if f<6 else 2)]);L[f if f<6 else f-6][d]=[x,y,im.width,im.height,128-b[0],round(216*.87)-b[1]]
S.save(h+'hyd.webp',quality=84,alpha_quality=100,method=6);json.dump(O,open(h+'hyd.json','w'),separators=(',',':'));print(S.size,os.path.getsize(h+'hyd.webp')/1e6)
