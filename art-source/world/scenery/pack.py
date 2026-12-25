# lays the scenery on one sheet: app/src/main/assets/scene.js     OUT=<folder scenery.py wrote to> python3 pack.py
import os,json,base64,io,glob
from PIL import Image
import numpy as np
D=os.environ['OUT']+'/';h=os.path.dirname(os.path.abspath(__file__));I={os.path.basename(f)[2:-4]:Image.open(f) for f in glob.glob(D+'s_*.png')};SW=1100;x=y=r=0;pl={}
for n in sorted(I,key=lambda n:-I[n].height):
    i=I[n]
    if x+i.width+2>SW:x=0;y+=r+2;r=0
    pl[n]=[x,y,i.width,i.height];x+=i.width+2;r=max(r,i.height)
S=Image.new('RGBA',(SW,y+r))
for n,p in pl.items():S.paste(I[n],(p[0],p[1]))
a=np.asarray(S).astype(np.float32);a[...,:3]=255*(1-(1-a[...,:3]/255)**1.18);S=Image.fromarray(a.astype(np.uint8));q=io.BytesIO();S.save(q,'WEBP',quality=88,alpha_quality=100,method=6)
o=h+'/../../../app/src/main/assets/scene.js';open(o,'w').write('SCENE('+json.dumps(dict(k=1.5,p='data:image/webp;base64,'+base64.b64encode(q.getvalue()).decode(),m=pl,**{n:'data:image/webp;base64,'+base64.b64encode(open(h+'/'+n+'.webp','rb').read()).decode() for n in('lava','grime')}),separators=(',',':'))+')');print(S.size,os.path.getsize(o))
