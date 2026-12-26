# lays a great one's pictures out, one sheet for each thing it does: app/src/main/assets/big_<name>.js     OUT=... python3 pack_big.py ignar ...
import os,sys,json,re,io,base64
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__));src=open(here+'/bosses.py').read()
for w in sys.argv[1:]:
    W,H,foot=[float(v) for v in re.search(r"LIGHT\['%s'\]=.*?,(\d+),(\d+),(\.\d+)\)"%w,src).groups()];A=eval(re.search(r"ANIM\['%s'\]=(\[.*?\])"%w,src)[1]);o='';k=0
    for a,n in A:
        F=[]
        for f in range(n):
            for d in range(8):
                p=f"{os.environ['OUT']}/{w}_{k+f:02d}_"
                if not os.path.exists(p+f'{d}.png'):continue# the game turns the other three over itself
                im=Image.open(p+f'{d}.png');b=im.getbbox();F.append((f,d,im.crop(b),b))
        k+=n;SW=2000;x=y=r=0;pl=[]
        for q in sorted(F,key=lambda q:-q[2].height):
            if x+q[2].width+1>SW:x=0;y+=r+1;r=0
            pl.append((q,x,y));x+=q[2].width+1;r=max(r,q[2].height)
        S=Image.new('RGBA',(SW,y+r));M=[[0]*8 for _ in range(n)]
        for(f,d,im,b),X,Y in pl:S.paste(im,(X,Y));M[f][d]=[X,Y,im.width,im.height,round(W/2)-b[0],round(H*(1-foot))-b[1]]
        if w=='ignar':# he stands on black ground: he has to be hotter than it
            import numpy as np;c=np.asarray(S).astype(np.float32);h=c[...,:3]/255;h=np.stack([1-(1-h[...,0])**1.62,1-(1-h[...,1])**1.24,1-(1-h[...,2])**1.06],-1);c[...,:3]=h*255;S=Image.fromarray(c.astype(np.uint8))
        q=io.BytesIO();S.save(q,'WEBP',quality=80,alpha_quality=95,method=6);o+=f"GREATSET('{w}','{a}',"+json.dumps(dict(p='data:image/webp;base64,'+base64.b64encode(q.getvalue()).decode(),m=M),separators=(',',':'))+');\n';print(w,a,S.size,len(q.getvalue())//1024,'KB')
    open(here+f'/../../../app/src/main/assets/big_{w}.js','w').write(o)
