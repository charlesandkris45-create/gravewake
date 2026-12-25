# skill pictures for the three hydras, cut from their sheet
import json,numpy as np
from PIL import Image,ImageFilter,ImageDraw
d=json.load(open('hyd.json'));im=Image.open('hyd.webp').convert('RGBA')
for n,k,c in(('fhydra','hf',(255,110,30)),('ihydra','hi',(90,180,255)),('lhydra','hl',(150,100,255))):
    Y,X=np.mgrid[0:112,0:112];q=np.clip(1-np.hypot(X-56,Y-50)/66,0,1)[...,None];bg=np.array([10,8,14])+np.array(c)*.62*q**1.3
    o=Image.fromarray(np.dstack([np.clip(bg,0,255),np.full((112,112),255)]).astype(np.uint8),'RGBA')
    a=d[k+'_idle'][1][0];f=im.crop((a[0],a[1],a[0]+a[2],a[1]+a[3]));w,h=f.size;s=.86;f=f.resize((int(w*s),int(h*s)),Image.LANCZOS)
    g=Image.new('RGBA',o.size);g.paste(f,(56-f.width//2,4),f);sh=Image.new('RGBA',o.size,(0,0,0,0));sh.putalpha(g.split()[3].filter(ImageFilter.GaussianBlur(3)));o.alpha_composite(sh);o.alpha_composite(g);o.convert('RGB').save(f'ic_{n}.webp',quality=88)
