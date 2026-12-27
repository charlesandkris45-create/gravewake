"""The paladin: bare body, sword arm, sword and shield as separate layers, into hero_pal.js.   python3 -I pack_paladin.py KITS OUTDIR
   Sword and shield come in four metals, made from the kit's own two pictures."""
import sys,json,base64,io,colorsys
from PIL import Image
K,OUT=sys.argv[1]+'/pal/',sys.argv[2]+'/'
A=dict(idle=('Idle','idle',(91,135)),walk=('Walk','walk',(102,136)),atk=('Attack','attack',(112,182)),cast=('Cast','cast',(67,182)),hurt=('Hurt','hurt',(89,136)),die=('Death','death',(112,166)),bash=('Shield Bash','shield_bash',(106,134)))
parts=[];seen={};fr={}
def put(q,feet):
    b=q.getchannel('A').getbbox()
    if not b:return[-1,0,0,0]
    c=q.crop(b);k=(c.size,c.tobytes());o=[b[0]-feet[0],b[1]-feet[1]]
    if k in seen:return[seen[k],0]+o
    m=c.transpose(0);k2=(c.size,m.tobytes())
    if k2 in seen:return[seen[k2],1]+o
    seen[k]=len(parts);parts.append(c);return[seen[k],0]+o
for a,(d,n,f) in A.items():
    P=K+f'{d}/paladin_{n}_';j=json.load(open(P+'positions.json'));B,R=(Image.open(P+e+'_HD.png').convert('RGBA') for e in('body','arm'));C,w,h=j['columns'],j['cell'][0]*2,j['cell'][1]*2
    assert B.size==R.size==(C*w,16*h);ft=[2*v for v in f];fr[a]=[]
    for k in range(C):
        L=[]
        for r in range(16):
            bx=(k*w,r*h,k*w+w,r*h+h);q=j['frames'][r][k];s,e=q['sword'],q['shield']
            L.append(put(B.crop(bx),ft)+put(R.crop(bx),ft)+[s['x']*2-ft[0],s['y']*2-ft[1],s['angle'],s['length'],e['x']*2-ft[0],e['y']*2-ft[1],e['angle'],e['width'],int(e['side']=='back'),''.join({'body':'b','arm':'a','sword':'s','shield':'h'}[o] for o in q['order'])])
        fr[a].append(L)
# metal: hue, how much colour, how bright the darks and lights are; cross: the colour of the shield's cross
METAL=dict(steel=None,blue=((.60,.50,.80,1.08),(.58,.10,1.0)),gold=((.115,.66,.86,1.12),(.985,.80,.80)),ember=None)
import numpy as np
from PIL import ImageFilter
# the new shield: red cloth field with a brass rim and cross. Told apart by hue, softly, so no colour ever comes out in patches
SHC=dict(blue=(((8,14,34),(38,70,140),(96,146,214)),((26,32,46),(132,146,168),(236,242,250))),gold=(((38,4,8),(140,20,30),(214,60,54)),((58,34,6),(206,156,48),(255,236,156))),ember=(((8,5,8),(44,16,14),(112,34,14)),((40,12,6),(226,92,18),(255,216,110))))
def shieldcol(m,k):
    a=np.array(m).astype('float32');r,g,b=a[...,0],a[...,1],a[...,2];v=a[...,:3].max(-1);w=np.clip(((r-g)/np.maximum(r,1)-.30)/.22,0,1)
    w=np.array(Image.fromarray((w*255).astype('uint8')).filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.GaussianBlur(.7))).astype('float32')/255
    F,T=SHC[k];lf=np.clip(v*1.5,0,255);lt=np.clip(v*1.12,0,255);f=np.stack([np.interp(lf,[0,120,255],[c[i] for c in F]) for i in range(3)],-1);t=np.stack([np.interp(lt,[0,130,235],[c[i] for c in T]) for i in range(3)],-1)
    a[...,:3]=f*w[...,None]+t*(1-w[...,None]);return Image.fromarray(a.clip(0,255).astype('uint8'),'RGBA')
def metal(m,k,front):
    if k=='steel':return m
    if front:return shieldcol(m,k)
    o=m.copy();p=o.load()
    for y in range(m.height):
        for x in range(m.width):
            r,g,b,a=p[x,y]
            if not a:continue
            h,s,v=colorsys.rgb_to_hsv(r/255,g/255,b/255);red=front and s>.35 and v>.25 and(h<.07 or h>.93)
            if not front and s>.22 and v<.5:continue# leather and wood stay
            if k=='ember':# black iron, burning along the edges and in the cross
                if red:q=colorsys.hsv_to_rgb(.045+.07*v,.95,min(1,.45+v*.75))
                else:
                    u=max(0,(v-.62)/.38);q=colorsys.hsv_to_rgb(.01+.10*u,.45+.5*min(1,u*3)-.35*u*u,v*.42+u*.62) if u else colorsys.hsv_to_rgb(.98,.22,v*.5)
            else:
                (H,S,lo,hi),(ch,cs,cv)=METAL[k]
                if red:q=colorsys.hsv_to_rgb(ch,cs,min(1,.25+v*cv*.95))
                else:q=colorsys.hsv_to_rgb(H,S*(1-.55*max(0,v-.6)/.4),min(1,v*(lo+(hi-lo)*v)))
            p[x,y]=tuple(round(255*min(1,c)) for c in q)+(a,)
    return o
IT={}
for n in('sword','shield_front','shield_back'):
    m=Image.open(K+f'Items/{n}_HD.png').convert('RGBA');print(n,m.size)
    for k in METAL:IT[n+'_'+k]=len(parts);parts.append(metal(m,k,n=='shield_front'))
W=2048;rec=[None]*len(parts);X=Y=R=0
for i in sorted(range(len(parts)),key=lambda i:-parts[i].height):
    q=parts[i]
    if X+q.width+2>W:X=0;Y+=R;R=0
    rec[i]=[X,Y,q.width,q.height];X+=q.width+2;R=max(R,q.height+2)
S=Image.new('RGBA',(W,Y+R))
for q,r in zip(parts,rec):S.paste(q,(r[0],r[1]))
b=io.BytesIO();S.save(b,'WEBP',quality=90,alpha_quality=100,method=6)
t="HERO2('pal',"+json.dumps(dict(rec=rec,item=IT,sg=[25,148],hg=[32,53],fr=fr,img='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()),separators=(',',':'))+')'
open(OUT+'hero_pal.js','w').write(t);print(S.size,len(parts),len(t)/1e6)
v=Image.new('RGB',(1500,420),(70,66,60))
for i,k in enumerate(METAL):
    for j,n in enumerate(('sword','shield_front','shield_back')):m=parts[IT[n+'_'+k]];m=m.resize((m.width*2,m.height*2));v.paste(m,(i*370+j*130,20),m)
v.save('/tmp/met.png')
