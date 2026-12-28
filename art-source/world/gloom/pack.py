# lays the landmarks of the open Gloomwood on one sheet: app/src/main/assets/gloomwood.js     OUT=<folder landmarks.py wrote to> python3 pack.py
import os,json,base64,io,glob
from PIL import Image
import numpy as np
D=os.environ['OUT']+'/';h=os.path.dirname(os.path.abspath(__file__));I={os.path.basename(f)[2:-4]:Image.open(f).convert('RGBA') for f in glob.glob(D+'s_gw_*.png')};SW=1800;x=y=r=0;pl={}
for n in sorted(I,key=lambda n:-I[n].height):
    i=I[n]
    if x+i.width+2>SW:x=0;y+=r+2;r=0
    pl[n]=[x,y,i.width,i.height];x+=i.width+2;r=max(r,i.height)
S=Image.new('RGBA',(SW,y+r))
for n,p in pl.items():S.paste(I[n],(p[0],p[1]))
q=io.BytesIO();S.save(q,'WEBP',quality=88,alpha_quality=100,method=6);S.save(D+'sheet.png')
o=h+'/../../../app/src/main/assets/gloomwood.js';open(o,'w').write('GLOOM('+json.dumps(dict(k=1.5,p='data:image/webp;base64,'+base64.b64encode(q.getvalue()).decode(),m=pl),separators=(',',':'))+')');print(S.size,os.path.getsize(o))
