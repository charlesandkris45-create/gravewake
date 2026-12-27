import os,json,math
from PIL import Image,ImageFilter
import numpy as np
EL=.52;PX=72;ax,ay=176,144+.80*math.cos(EL)*PX   # where the middle of the pool lies in the 288 picture
NM={'f':'fire','i':'ice','l':'lightning'};KIT='../out/hydrakit/'
GS=60/72 # the game sheet keeps the size of the hydras it replaces
def small(im):
    a=np.asarray(im).astype('f4');q=a[...,3:]/255;import cv2;n=int(288*GS);w=round(352*GS);p=cv2.resize(np.dstack([a[...,:3]*q,a[...,3]]),(w,n),interpolation=cv2.INTER_AREA);A=p[...,3:];c=np.where(A>8,p[...,:3]*255/np.maximum(A,1e-3),0);return Image.fromarray(np.dstack([c,np.where(A>8,A,0)]).clip(0,255).astype('u1'),'RGBA')
def load(e,f,d,n):
    a=np.asarray(Image.open(f'fr/{e}_{f:02d}_{d}.png').convert('RGBA')).astype('f4');a[...,:3]*=a[...,3:]/255
    if a.shape[1]==1152:a=np.pad(a,((0,0),(128,128),(0,0)))
    k=1152//n;a=a.reshape(n,k,1408//k,k,4).mean((1,3));al=a[...,3:];c=np.where(al>0,a[...,:3]*255/np.maximum(al,1e-3),0);al=np.where(al<9,0,al)
    im=Image.fromarray(np.dstack([c,al]).clip(0,255).astype('u1'),'RGBA');r,g,b,A=im.split();o=Image.merge('RGB',(r,g,b)).filter(ImageFilter.UnsharpMask(.8 if n<400 else 1.2,60,0));o.putalpha(A);return o
F=[];S={}
for e in 'fil':
    for f in range(16):
        for d in range(8):S[e,f,d]=load(e,f,d,288)
    for f,src in list(enumerate(range(0,12,2)))+[(6,13),(7,14)]:
        for d in range(8):im=small(S[e,src,d]);b=im.getchannel('A').point(lambda v:255 if v>14 else 0).getbbox();F.append((e,f,d,im.crop(b),b))
SW=1600;X=Y=r=0;pl=[]
for q in sorted(F,key=lambda q:-q[3].height):
    if X+q[3].width+1>SW:X=0;Y+=r+1;r=0
    pl.append((q,X,Y));X+=q[3].width+1;r=max(r,q[3].height)
T=Image.new('RGBA',(SW,Y+r));O={}
for (e,f,d,im,b),x,y in pl:
    T.paste(im,(x,y));L=O.setdefault('h%s_%s'%(e,'idle' if f<6 else 'atk'),[[0]*8 for _ in range(6 if f<6 else 2)]);L[f if f<6 else f-6][d]=[x,y,im.width,im.height,round(ax*GS-b[0]),round(ay*GS-b[1])]
G=KIT+'For the game/';os.makedirs(G,exist_ok=True)
T.save(G+'hyd.webp',quality=86,alpha_quality=92,method=6);json.dump(O,open(G+'hyd.json','w'),separators=(',',':'));print('sheet',T.size,os.path.getsize(G+'hyd.webp')/1e6)
from collections import defaultdict
for e in 'fil':
    P=KIT+f'{NM[e].title()} Hydra/';os.makedirs(P,exist_ok=True)
    bs=[S[e,f,d].getbbox() for f in range(16) for d in range(8)];b=(min(q[0] for q in bs)-2,min(q[1] for q in bs)-2,max(q[2] for q in bs)+2,max(q[3] for q in bs)+2);w,h=b[2]-b[0],b[3]-b[1];meta={}
    for nm,fr in(('idle',range(12)),('attack',range(12,16))):
        for k,hd in((1,''),(2,'_HD')):
            M=Image.new('RGBA',(w*k*len(fr),h*k*8))
            for c,f in enumerate(fr):
                for d in range(8):M.paste((S[e,f,d] if k==1 else load(e,f,d,576)).crop([q*k for q in b]),(c*w*k,d*h*k))
            if k==1:M.save(P+f'{NM[e]}_hydra_{nm}.png',optimize=True)
            else:M.save(P+f'{NM[e]}_hydra_{nm}_HD.webp',quality=90,alpha_quality=95,method=4)
        meta[nm]=dict(columns_frames=len(fr),rows_directions=8,cell=[w,h],cell_HD=[2*w,2*h],ground_point=[round(ax-b[0]),round(ay-b[1])],ms_per_frame=85 if nm=='idle' else 80)
    json.dump(meta,open(P+f'{NM[e]}_hydra_layout.json','w'),indent=1);print(e,w,h)
# moving preview
fr=[]
for d in(0,1,2):
    for f in list(range(12))*(2 if d==0 else 1)+[12,13,14,14,15]:
        M=Image.new('RGBA',(3*320,280),(46,48,44,255))
        for c,e in enumerate('fil'):M.alpha_composite(S[e,f,d],(c*320-15,0))
        fr.append(M.convert('RGB').resize((1200,350),3))
pal=[q.quantize(255,dither=Image.Dither.FLOYDSTEINBERG) for q in fr];pal[0].save('../out/Hydras moving preview.gif',save_all=True,append_images=pal[1:],duration=85,loop=0)
