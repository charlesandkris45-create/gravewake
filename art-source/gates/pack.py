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
# the skills' own pictures: the shield bash, the flames, the storm (art-source/world/skillfx puts them in the same folder)
import numpy as np
BF=[[Image.open(D+f'b_{i}_{d:02d}.png') for d in range(16)] for i in range(3)];SW2=1024;L=[];x=y=r=0
for i,d in sorted(((i,d) for i in range(3) for d in range(16)),key=lambda t:-(lambda b:b[3]-b[1])(BF[t[0]][t[1]].getbbox())):
    b=BF[i][d].getbbox();w,hh=b[2]-b[0],b[3]-b[1]
    if x+w+1>SW2:x=0;y+=r+1;r=0
    L.append((i,d,b,x,y));x+=w+1;r=max(r,hh)
P=Image.new('RGBA',(SW2,y+r));PM=[[0]*16 for _ in range(3)]
for i,d,b,X,Y in L:P.paste(BF[i][d].crop(b),(X,Y));PM[i][d]=[X,Y,b[2]-b[0],b[3]-b[1],88-b[0],158-b[1]]
o=h+'/../../app/src/main/assets/grit.js';open(o,'w').write('GRIT('+json.dumps(dict(a=b64(S,quality=86,alpha_quality=100),m=pl,b=b64(Image.open(D+'blast.png').quantize(64).convert('RGBA'),lossless=True),p=b64(P,quality=86,alpha_quality=100),pm=PM,x=b64(Image.open(D+'mblast.png'),quality=78,alpha_quality=90),f=b64(Image.open(D+'flame.png'),quality=80,alpha_quality=90),k=b64(Image.open(D+'cloud.png'),quality=84,alpha_quality=90)),separators=(',',':'))+')\n');print(S.size,os.path.getsize(o)/1e6)
