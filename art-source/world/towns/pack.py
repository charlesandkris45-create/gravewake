# one file a town: the picture, its people, their faces.   PIC=<folder with town_*.png> OUT=<folder beasts.py wrote f_* to> python3 pack.py 2|3
import os,sys,io,json,base64,subprocess
from PIL import Image
h=os.path.dirname(os.path.abspath(__file__));A=h+'/../../../app/src/main/assets/';b=lambda d:'data:image/webp;base64,'+base64.b64encode(d).decode()
for n in sys.argv[1:]:
    w={'2':'quench','3':'light'}[n];P=dict(quench='marga voss pim senna tolly',light='ysolde nails oswin penny lull')[w].split();W,H,ft=210,240,.13
    png=os.environ['OUT']+f'/fin_{w}.png';subprocess.check_call([sys.executable,h+'/finish.py',os.environ['PIC']+f'/town_{w}.png',png,w]);q=io.BytesIO();Image.open(png).convert('RGB').save(q,'WEBP',quality=84,method=6)
    F=[]
    for k in P:
        for f in range(6):
            for d in range(8):im=Image.open(f"{os.environ['OUT']}/f_{k}_{f:02d}_{d}.png");bb=im.getbbox();F.append((k,f,d,im.crop(bb),bb))
    x=y=r=0;pl=[]
    for e in sorted(F,key=lambda e:-e[3].height):
        if x+e[3].width+1>1600:x=0;y+=r+1;r=0
        pl.append((e,x,y));x+=e[3].width+1;r=max(r,e[3].height)
    S=Image.new('RGBA',(1600,y+r));M={k:[[0]*8 for _ in range(6)] for k in P}
    for(k,f,d,im,bb),X,Y in pl:S.paste(im,(X,Y));M[k][f][d]=[X,Y,im.width,im.height,round(W/2)-bb[0],round(H*(1-ft))-bb[1]]
    import numpy as np;c=np.asarray(S).astype(np.float32);c[...,:3]=255*(1-(1-c[...,:3]/255)**1.42);S=Image.fromarray(c.astype(np.uint8))
    s=io.BytesIO();S.save(s,'WEBP',quality=84,alpha_quality=95,method=6);face={k:b(open(h+f'/../fig/face_{k}.webp','rb').read()) for k in P}
    open(A+f'town{n}.js','w').write(f'TWNSET({n},'+json.dumps(dict(pic=b(q.getvalue()),folk=b(s.getvalue()),map=M,face=face),separators=(',',':'))+')');print(w,len(q.getvalue())//1024,len(s.getvalue())//1024,'KB',S.size)
