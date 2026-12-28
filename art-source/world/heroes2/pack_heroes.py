"""The two robed heroes: staffless bodies (HD), the fingers that go over the staff, and the staffs, into hero_nec.js / hero_sor.js.
   python3 -I pack_heroes.py KITS OUTDIR"""
import sys
if '--old' not in sys.argv:sys.exit('hero_nec.js and hero_sor.js are finished files now (Three new heroes kit, build 94). Running this would bring the old heroes back. Add --old if you really mean to.')
sys.argv.remove('--old')
import sys,json,base64,io
from PIL import Image
K,OUT=sys.argv[1]+'/',sys.argv[2]+'/'
FEET={'nec':dict(idle=(69,160),walk=(79,161),atk=(122,176),cast=(53,194),hurt=(69,166),die=(84,149))}
def J(p):return json.load(open(p))
S={'nec':dict(dir={a:(K+f'anim/{b}/{b.lower()}_body_HD.png',K+f'anim/{b}/{b.lower()}_fingers_HD.png',K+f'anim/{b}/{b.lower()}_hand_positions.json') for a,b in dict(idle='Idle',atk='Attack',cast='Cast',hurt='Hurt',die='Death').items()},staffs=('skull','crystal','crescent'),sd=K+'anim/Staffs/'),
 'sor':dict(dir={a:tuple(K+f'sorc/{b}/sorceress_{b.lower()}_{e}' for e in('body_HD.png','fingers_HD.png','hand_positions.json')) for a,b in dict(idle='Idle',walk='Walk',atk='Attack',cast='Cast',hurt='Hurt',die='Death').items()},staffs=('sorceress','skull','crystal','crescent'),sd=K+'sorc/Staffs/')}
S['nec']['dir']['walk']=(K+'staff/hero_body_HD.png',K+'staff/hero_fingers_HD.png',K+'staff/staff_hand_positions.json')
FEET['sor']=json.load(open(K+'sorfeet.json'))
S['rp']=dict(dir={a:tuple(K+f'reaper/{b}/reaper_{b.lower()}_{e}' for e in('body_HD.png','fingers_HD.png','hand_positions.json')) for a,b in dict(idle='Idle',atk='Attack').items()},staffs=('scythe',),sd=K+'reaper/Scythe/')
FEET['rp']=dict(idle=(99,159),atk=(107,183))
# how much longer the step has to be, seen from each side, for the planted foot to stand still on the ground
STEP={4:1.19,12:1.19,5:1.12,11:1.12}
def longer(m,g,feet):
    """widen the hem and the feet round the middle, growing from nothing above the hem to g at the ground"""
    o=m.copy();w,h=m.size;y1=feet[1]-14;y0=y1-46
    for y in range(max(0,y0),h):
        u=min(1,(y-y0)/(y1-y0));u=u*u*(3-2*u);z=1+(g-1)*u;c=w/2
        o.paste(m.crop((0,y,w,y+1)).transform((w,1),Image.AFFINE,(1/z,0,c-c/z,0,1,0),Image.BICUBIC),(0,y))
    return o
for n,d in S.items():
    parts=[];seen={};fr={}
    def put(q,cellw,feet):
        b=q.getchannel('A').getbbox()
        if not b:return[-1,0,0,0]
        c=q.crop(b);k=c.tobytes()+bytes(str(c.size),'ascii');ox,oy=b[0]-feet[0],b[1]-feet[1]
        if k in seen:return[seen[k],0,ox,oy]
        k2=c.transpose(0);k2=k2.tobytes()+bytes(str(c.size),'ascii')
        if k2 in seen:return[seen[k2],1,ox,oy]
        seen[k]=len(parts);parts.append(c);return[seen[k],0,ox,oy]
    for a,(pb,pf,pj) in d['dir'].items():
        j=J(pj);B,F=Image.open(pb).convert('RGBA'),Image.open(pf).convert('RGBA');C,w,h=j['columns'],j['cell'][0]*2,j['cell'][1]*2
        assert B.size==F.size==(C*w,16*h),(a,B.size,C*w,16*h)
        ft=[2*v for v in FEET[n][a]];fr[a]=[]
        for k in range(C):
            L=[]
            for r in range(16):
                bx=(k*w,r*h,k*w+w,r*h+h);b=B.crop(bx);H=j['hand'][r][k]
                if a=='walk' and r in STEP and n!='rp':b=longer(b,STEP[r],ft)
                be=bool(H['behind']);fi=not be and H.get('fingers',True)
                L.append(put(b,w,ft)+(put(F.crop(bx),w,ft) if fi else[-1,0,0,0])+[H['x']*2-ft[0],H['y']*2-ft[1],H.get('angle',0),int(H['flip']),int(be)])
            fr[a].append(L)
    st=[Image.open(d['sd']+('scythe_HD.png' if s=='scythe' else f'staff_{s}_HD.png')).convert('RGBA') for s in d['staffs']];i0=len(parts);parts+=st
    W=2048;rec=[None]*len(parts);X=Y=R=0
    for i in sorted(range(len(parts)),key=lambda i:-parts[i].height):
        q=parts[i]
        if X+q.width+2>W:X=0;Y+=R;R=0
        rec[i]=[X,Y,q.width,q.height];X+=q.width+2;R=max(R,q.height+2)
    A=Image.new('RGBA',(W,Y+R))
    for q,r in zip(parts,rec):A.paste(q,(r[0],r[1]))
    b=io.BytesIO();A.save(b,'WEBP',quality=93,alpha_quality=100,method=6,exact=False)
    t=f"HERO2('{n}',"+json.dumps(dict(rec=rec,grip=[32,134] if n=='rp' else [28,120],staff={s:i0+i for i,s in enumerate(d['staffs'])},fr=fr,img='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()),separators=(',',':'))+')'
    open(OUT+f'hero_{n}.js','w').write(t);print(n,A.size,len(parts),len(t)/1e6)
