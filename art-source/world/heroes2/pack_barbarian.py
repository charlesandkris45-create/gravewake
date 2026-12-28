"""The barbarian: body, arm and axe as separate layers, into hero_bar.js, with a plain-size sheet of him holding the first axe for the Ancients.
   python3 -I pack_barbarian.py KITS OUTDIR      The axe comes in four metals, made from the kit's own picture."""
import sys
if '--old' not in sys.argv:sys.exit('hero_bar.js are finished files now (Three new heroes kit, build 94). Running this would bring the old heroes back. Add --old if you really mean to.')
sys.argv.remove('--old')
import sys,json,base64,io,colorsys
from PIL import Image
K,OUT=sys.argv[1]+'/bar/',sys.argv[2]+'/'
A=dict(idle=('Idle','idle',(77,146)),walk=('Walk','walk',(79,146)),atk=('Attack','attack',(95,161)),cast=('Cast','cast',(87,157)),hurt=('Hurt','hurt',(107,139)),die=('Death','death',(119,167)))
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
    P=K+f'{d}/barbarian_{n}_';j=json.load(open(P+'positions.json'));B,R=(Image.open(P+e+'_HD.png').convert('RGBA') for e in('body','arm'));C,w,h=j['columns'],j['cell'][0]*2,j['cell'][1]*2
    assert B.size==R.size==(C*w,16*h);ft=[2*v for v in f];fr[a]=[]
    for k in range(C):
        L=[]
        for r in range(16):
            bx=(k*w,r*h,k*w+w,r*h+h);q=j['frames'][r][k];s=q['axe']
            L.append(put(B.crop(bx),ft)+put(R.crop(bx),ft)+[s['x']*2-ft[0],s['y']*2-ft[1],s['angle'],s['length'],s['width'],''.join({'body':'b','arm':'a','axe':'s'}[o] for o in q['order'])])
        fr[a].append(L)
# metal: hue, how much colour, how bright the darks and lights are; cross: the colour of the shield's cross
METAL=dict(steel=None,blue=((.60,.50,.80,1.08),(.58,.10,1.0)),gold=((.115,.66,.86,1.12),(.985,.80,.80)),ember=None)
def metal(m,k,front):
    if k=='steel':return m
    o=m.copy();p=o.load()
    for y in range(m.height):
        for x in range(m.width):
            r,g,b,a=p[x,y]
            if not a:continue
            h,s,v=colorsys.rgb_to_hsv(r/255,g/255,b/255);red=front and s>.35 and v>.25 and(h<.07 or h>.93)
            if s>.22:continue# wood and leather stay
            if k!='steel' and v>.12:v=min(1,v*1.35+.06)# his iron is darker than the paladin's steel
            if k=='ember':# black iron, burning along the edges and in the cross
                if red:q=colorsys.hsv_to_rgb(.045+.07*v,.95,min(1,.45+v*.75))
                else:
                    u=max(0,(v-.55)/.45);q=colorsys.hsv_to_rgb(.01+.10*u,.45+.5*min(1,u*3)-.35*u*u,v*.42+u*.62) if u else colorsys.hsv_to_rgb(.98,.22,v*.5)
            else:
                (H,S,lo,hi),(ch,cs,cv)=METAL[k]
                if red:q=colorsys.hsv_to_rgb(ch,cs,min(1,.25+v*cv*.95))
                else:q=colorsys.hsv_to_rgb(H,S*(1-.55*max(0,v-.6)/.4),min(1,v*(lo+(hi-lo)*v)))
            p[x,y]=tuple(round(255*min(1,c)) for c in q)+(a,)
    return o
IT={}
for n in('axe',):
    m=Image.open(K+f'Items/{n}_HD.png').convert('RGBA');print(n,m.size)
    for k in METAL:IT[n+'_'+k]=len(parts);parts.append(metal(m,k,False))
W=2048;rec=[None]*len(parts);X=Y=R=0
for i in sorted(range(len(parts)),key=lambda i:-parts[i].height):
    q=parts[i]
    if X+q.width+2>W:X=0;Y+=R;R=0
    rec[i]=[X,Y,q.width,q.height];X+=q.width+2;R=max(R,q.height+2)
S=Image.new('RGBA',(W,Y+R))
for q,r in zip(parts,rec):S.paste(q,(r[0],r[1]))
b=io.BytesIO();S.save(b,'WEBP',quality=90,alpha_quality=100,method=6)
# plain size, first axe in hand: what the three Ancients are made of
sp=[];sf={}
for a,(d,n,f) in A.items():
    m=Image.open(K+f'{d}/barbarian_{n}_with_axe.png').convert('RGBA');C=len(fr[a]);w,h=m.width//C,m.height//16;sf[a]=[]
    for k in range(C):
        L=[]
        for r in range(16):
            q=m.crop((k*w,r*h,k*w+w,r*h+h));x=q.getchannel('A').getbbox();L.append([len(sp),x[2]-x[0],x[3]-x[1],f[0]-x[0],f[1]-x[1]]);sp.append(q.crop(x))
        sf[a].append(L)
pos=[None]*len(sp);X=Y=R=0
for i in sorted(range(len(sp)),key=lambda i:-sp[i].height):
    q=sp[i]
    if X+q.width+4>W:X=0;Y+=R;R=0
    pos[i]=(X,Y);X+=q.width+4;R=max(R,q.height+4)
P=Image.new('RGBA',(W,Y+R))
for q,r in zip(sp,pos):P.paste(q,r)
sf={a:[[[*pos[r[0]],*r[1:]] for r in L] for L in F] for a,F in sf.items()}
b2=io.BytesIO();P.save(b2,'WEBP',quality=90,alpha_quality=100,method=6);U=lambda b:'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
t="HERO2('bar',"+json.dumps(dict(rec=rec,item=IT,ag=[80,114],fr=fr,img=U(b),plain=dict(fr=sf,img=U(b2))),separators=(',',':'))+')'
print('plain',P.size)
open(OUT+'hero_bar.js','w').write(t);print(S.size,len(parts),len(t)/1e6)
v=Image.new('RGB',(1300,400),(70,66,60))
for i,k in enumerate(METAL):m=parts[IT['axe_'+k]];m=m.resize((m.width*2,m.height*2));v.paste(m,(i*320,4),m)
v.save('/tmp/met.png')
