# everything the gates and the blows need, in one file the game fetches once it is running: app/src/main/assets/grit.js
import os,json,base64,io,glob,sys
from PIL import Image
D=os.environ['OUT']+'/';h=os.path.dirname(os.path.abspath(__file__));I={}
ft=lambda n:364 if n[0]=='g' else None
for f in sorted(glob.glob(D+'g_*.png')+glob.glob(D+'w_*.png')+glob.glob(D+'p_*.png')):
    n=os.path.basename(f)[:-4];im=Image.open(f);b=im.getbbox();W,H=im.size;foot=H*(1-(.09 if n[0]=='g' else .5 if n[0]=='p' else .3 if 'jaw' in n else .14));I[n]=(im.crop(b),round(W/2-b[0]),round(foot-b[1]))
SW=1400;x=y=r=0;pl={}
for n in sorted(I,key=lambda n:-I[n][0].height):
    im,ox,oy=I[n]
    if x+im.width+2>SW:x=0;y+=r+2;r=0
    pl[n]=[x,y,im.width,im.height,ox,oy];x+=im.width+2;r=max(r,im.height)
S=Image.new('RGBA',(SW,y+r))
for n,p in pl.items():S.paste(I[n][0],(p[0],p[1]))
def b64(im,**k):q=io.BytesIO();im.save(q,'WEBP',method=6,**k);return'data:image/webp;base64,'+base64.b64encode(q.getvalue()).decode()
o=h+'/../../app/src/main/assets/grit.js';open(o,'w').write('GRIT('+json.dumps(dict(a=b64(S,quality=86,alpha_quality=100),m=pl,b=b64(Image.open(D+'blast.png').quantize(64).convert('RGBA'),lossless=True)),separators=(',',':'))+')\n');print(S.size,os.path.getsize(o)/1e6)
