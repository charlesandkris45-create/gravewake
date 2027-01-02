#!/usr/bin/env python3
"""The game's pictures, out of the game and back into it.

  python3 tools/art.py export [folder]   writes every picture the game uses into a folder (the art pack)
  python3 tools/art.py apply  [assets]   takes the redrawn pictures and settings in art/ and puts them into the game
  python3 tools/art.py check             says what is in art/ and whether the game can use it

A character is a folder: one PNG for each move, one row for each side he is seen from, one column for each picture of the move,
and a settings.json. Everything else is a plain picture. Nothing in the game's own files is changed by hand."""
import sys,os,re,json,base64,hashlib,io,shutil
from PIL import Image
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));ASSETS=ROOT+'/app/src/main/assets/';ART=ROOT+'/art/'
PAD=24                      # free room round the biggest picture of a move, so a new hat fits
URI=re.compile(r'data:image/[a-z0-9+.-]+;base64,([A-Za-z0-9+/=]+)')
sha=lambda b:hashlib.sha1(b if isinstance(b,bytes) else b.encode()).hexdigest()[:16]
SET={'size':1,'up':0,'side':0,'attack':0}
# sheet: (file, where its picture is, where its table is, {beginning of a name: folder})
A1={'walker':'skeleton','scrapper':'bone_scrapper','cimp':'red_imp','crawler':'venom_spider','stalker':'shadow_stalker'}
MOB=lambda act,n:{k:f'monsters/{act}/{v}' for k,v in zip(A1,n)}
FIG=[('index.html','pal',{'':'heroes/paladin'}),('index.html','sor',{'':'heroes/sorcerer'}),('index.html','nec',{'':'heroes/necromancer'}),('index.html','bar',{'':'heroes/barbarian'}),('grit.js','palb',{'':'heroes/paladin'}),
('index.html','ang',{'':'heroes/angel_form'}),('index.html','wing',{'':'heroes/angel_wings'}),('index.html','fx',{'sk':'allies/skeleton','rp':'heroes/reaper_form','':'effects/turning_weapons'}),
('index.html','mob',MOB('act1',A1.values())),('index.html','town1',{'smith':'townsfolk/hollowmere/smith','trainer':'townsfolk/hollowmere/trainer','merchant':'townsfolk/hollowmere/merchant','woman':'townsfolk/hollowmere/woman','man':'townsfolk/hollowmere/man','elder':'townsfolk/hollowmere/father_aldous','alch':'townsfolk/hollowmere/alchemist'}),
('index.html','folk',{'guard':'townsfolk/hollowmere/guard','dog':'townsfolk/hollowmere/dog','cat':'townsfolk/hollowmere/cat'}),
('sheets.js','mini',{'captain':'bosses/captain_of_bones','brood':'bosses/broodmother','herald':'bosses/ashen_herald','warden':'bosses/grave_warden','bile':'bosses/bile_king'}),
('index.html','g_varkhul',{'varkhul':'bosses/varkhul'}),('index.html','g_silith',{'silith':'bosses/silith'}),('index.html','g_morveth',{'morveth':'bosses/morveth'}),('index.html','g_maw',{'maw':'bosses/abyssal_maw'}),('index.html','g_sexton',{'sexton':'bosses/malgrim'}),
('sheets.js','sum',{'gb':'allies/mud_golem','gr':'allies/blood_golem','gs':'allies/iron_golem','hd':'allies/grave_hound','sm':'allies/skeleton_mage'}),('sheets.js','hyd',{'hf':'allies/fire_hydra','hi':'allies/ice_hydra','hl':'allies/lightning_hydra'}),
('act2.js','mob2',MOB('act2',['frozen_walker','ice_scrapper','frost_imp','grave_wolf','snow_stalker'])),('act2.js','mini2',{'mother':'bosses/ashmaw','abbot':'bosses/frozen_abbot'}),('act2.js','g_hroth',{'hroth':'bosses/hroth'}),('act2.js','norse',{k:'townsfolk/stillbone/'+k for k in('brynja','sigge','hask','runa','eyvind','inga')})]
for k,a,n in(('crys','act3',['crystal_husk','shard_reaper','glass_imp','geode_spider','prism_wraith']),('burn','act3',['cinder_walker','ashbone_reaper','ember_imp','magma_spider','smoke_stalker']),('hell','act4',['hell_walker','hell_reaper','hell_imp','hell_spider','hell_stalker']),('void','act4',['void_walker','void_reaper','void_imp','void_spider','void_stalker'])):FIG.append((f'mob_{k}.js',k,MOB(a,n)))
for k,v in dict(hulk='gravebound_hulk',golem='lava_golem',imp='cinder_imp',scorp='shardback',yeti='rime_troll',watcher='watcher',ash='ashbone_knight',hound='cinder_hound',ram='hell_ram').items():FIG.append((f'bst_{k}.js',k,{k:'monsters/great_beasts/'+v}))
FIG.append(('spells.js','spells',{'':'effects/spells'}))
FIG.append(('big_ignar.js','ignar',{'':'bosses/ignar'}))
# art that has been taken out of the game (the old beasts of Act 3) is not looked for
FIG=[x for x in FIG if os.path.exists(ASSETS+x[0])]
for i,n in((1,'king'),(2,'winged'),(3,'risen')):FIG.append((f'big_waker{i}.js',f'waker{i}',{'':f'bosses/gravewaker_{i}_{n}'}))
for f,t in(('town2.js','quenchwell'),('town3.js','lastlight')):FIG.append((f,t,{'':'townsfolk/'+t}))

class Game:
    """the asset files, held in memory; a table or a picture is looked up once and written back only if it changed"""
    def __init__(s,d):s.d=d;s.t={};s.js={}
    def text(s,f):
        if f not in s.t:s.t[f]=open(s.d+f,encoding='utf-8').read()
        return s.t[f]
    def doc(s,f):
        """a data file: name(…,{json}), one or more to the file"""
        if f not in s.js:
            t=s.text(f);L=[];i=0;D=json.JSONDecoder()
            while True:
                m=re.compile(r"[A-Z0-9]+\((?:'[^']*',|\d+,)*(?=\{)").search(t,i)
                if not m:break
                v,e=D.raw_decode(t,m.end());L.append([m.end(),e,v,m[0]]);i=e
            s.js[f]=L
        return s.js[f]
    def sheet(s,f,n):
        """-> (uri, table, put(uri,table))"""
        if f in('index.html','sheets.js'):
            t=s.text('index.html');m=re.compile(r'(?:\bFG\.'+n+r'=|[{,]'+n.replace('g_','')+r':)(?=\{"\w+":\[\[)').search(t);tab,e=json.JSONDecoder().raw_decode(t,m.end());span=(m.end(),e)
            if f=='sheets.js':L=s.doc(f)[0];uri=L[2][n]
            else:
                q=re.compile(r"(?:FGI\."+n+r"=|[{,(]"+n+r":)IM\('(data:image/[^']+)'\)").search(t);uri=q[1]
            def put(u,T):
                t=s.t['index.html'];a,b=span;old=t[a:b];assert t.count(old)==1;t=t.replace(old,json.dumps(T,separators=(',',':')))
                if f=='sheets.js':L[2][n]=u;L.append(1)
                else:assert t.count(uri)>=1;t=t.replace(uri,u)
                s.t['index.html']=t
            return uri,tab,put
        L=s.doc(f)
        if f=='act2.js':d=L[0][2];K=lambda u,T:(d['pic'].__setitem__(n,u),d['map'].__setitem__(n,T),L[0].append(1));return d['pic'][n],d['map'][n],K
        if f=='grit.js':d=L[0][2];return d['p'],{'shield_bash':d['pm']},lambda u,T:(d.__setitem__('p',u),d.__setitem__('pm',T['shield_bash']),L[0].append(1))
        if f.startswith('town'):d=L[0][2];return d['folk'],{k+'_all':v for k,v in d['map'].items()},lambda u,T:(d.__setitem__('folk',u),d.__setitem__('map',{k[:-4]:v for k,v in T.items()}),L[0].append(1))
        d=L[0][2];return d['p'],d['m'],lambda u,T:(d.__setitem__('p',u),d.__setitem__('m',T),L[0].append(1))
    def flush(s):
        """what was changed in the data files goes into their text"""
        for f,L in s.js.items():
            if any(len(x)>4 for x in L):
                t=s.t[f]
                for x in sorted(L,key=lambda x:-x[0]):
                    if len(x)>4:t=t[:x[0]]+json.dumps(x[2],separators=(',',':'),ensure_ascii=False)+t[x[1]:]
                s.t[f]=t
        s.js={}
    def save(s):
        s.flush()
        for f,t in s.t.items():open(s.d+f,'w',encoding='utf-8').write(t)

img=lambda u:Image.open(io.BytesIO(base64.b64decode(u.split(',',1)[-1]))).convert('RGBA')
def uri(im,was='',q=87):
    b=io.BytesIO()
    if 'image/jpeg' in was[:20]:im.convert('RGB').save(b,'JPEG',quality=q);k='jpeg'
    else:im.save(b,'WEBP',quality=q,method=4);k='webp'
    return f'data:image/{k};base64,'+base64.b64encode(b.getvalue()).decode()
def rows(v):
    """a move as [picture][side]; a move seen from one side only is made to look the same"""
    if isinstance(v[0],(int,float)):return[[v]]
    if isinstance(v[0][0],(int,float)):return[[r] for r in v]
    return v
def views(v):
    """the sides that really differ: some characters look the same from several, and are drawn only once for those"""
    V=rows(v);n=len(V[0]);key=[json.dumps([F[j][:6] for F in V]) for j in range(n)];first=[key.index(k) for k in key];return sorted(set(first)),first
def cell(v):
    R=[r for f in rows(v) for r in f];L=max(r[4] for r in R)+PAD;T=max(r[5] for r in R)+PAD;return L,T,L+max(r[2]-r[4] for r in R)+PAD,T+max(r[3]-r[5] for r in R)+PAD
def owner(P,k):
    """whose move this is, and what it is called"""
    for p in sorted(P,key=len,reverse=True):
        if p and k.startswith(p+'_'):return P[p],k[len(p)+1:]
        if p and k==p:return P[p],'picture'
    return(P[''],k) if '' in P else(None,None)
def moves(g):
    for f,n,P in FIG:
        if f.startswith('big_'):
            for i,x in enumerate(g.doc(f)):
                a=re.findall(r"'(\w+)'",x[3])[1];yield f,(n,i),{a+'':(P[''],a)},x
            continue
        u,T,put=g.sheet(f,n);M={}
        for k in T:
            w,a=owner(P,k)
            if f.startswith('town'):w,a=P['']+'/'+k[:-4],'all'
            if w:M[k]=(w,a)
        yield f,n,M,(u,T,put)
def singles():return json.load(open(ROOT+'/tools/art_index.json'))

LAYERED={'bar':'barbarian','pal':'paladin','nec':'necromancer','sor':'sorcerer','rp':'reaper_form'}
def layered(out):
    """the heroes whose weapon is a picture of its own: the body, the layer that goes over the weapon, and the weapons. For looking at and drawing from: these are not read back from art/"""
    n=0
    for k,w in LAYERED.items():
        t=open(ASSETS+f'hero_{k}.js').read();d=json.loads(t[t.index(',')+1:-1]);im=img(d['img']);cut=lambda i,f:(lambda q:q.transpose(0) if f else q)(im.crop((d['rec'][i][0],d['rec'][i][1],d['rec'][i][0]+d['rec'][i][2],d['rec'][i][1]+d['rec'][i][3])))
        D=f'{out}/heroes/{w}';os.makedirs(D+'/weapons',exist_ok=True)
        for a,F in d['fr'].items():
            P=[(b[o],b[o+2],b[o+3]) for L in F for b in L for o in(0,4) if b[o]>=0];x0=min(p[1] for p in P)-8;y0=min(p[2] for p in P)-8;W=max(p[1]+d['rec'][p[0]][2] for p in P)+8-x0;H=max(p[2]+d['rec'][p[0]][3] for p in P)+8-y0
            for o,l in((0,'body'),(4,'arm' if k in('pal','bar') else 'fingers')):
                S=Image.new('RGBA',(W*len(F),H*16))
                for i,L in enumerate(F):
                    for r,b in enumerate(L):
                        if b[o]>=0:S.paste(cut(b[o],b[o+1]),(i*W+b[o+2]-x0,r*H+b[o+3]-y0))
                S.save(f'{D}/{a}_{l}.png');n+=1
        for q,i in(d.get('item') or d['staff']).items():cut(i,0).save(f'{D}/weapons/{q}.png');n+=1
    for k,w in(('ang','angel_form'),('wing','angel_wings')):
        t=open(ASSETS+f'hero_{k}.js').read();d=json.loads(t[t.index(',')+1:-1]);im=img(d['img']);D=f'{out}/heroes/{w}';os.makedirs(D,exist_ok=True)
        for a,F in d['fr'].items():
            P=[b for L in F for b in L if b[0]>=0];Q=lambda b:d['rec'][b[0]];x0=min(b[2] for b in P)-8;y0=min(b[3] for b in P)-8;W=round(max(b[2]+Q(b)[2] for b in P)+8-x0);H=round(max(b[3]+Q(b)[3] for b in P)+8-y0);S=Image.new('RGBA',(W*len(F),H*len(F[0])))
            for i,L in enumerate(F):
                for r,b in enumerate(L):
                    if b[0]<0:continue
                    x,y,w1,h1=Q(b);q=im.crop((x,y,x+w1,y+h1));S.paste(q.transpose(0) if b[1] else q,(round(i*W+b[2]-x0),round(r*H+b[3]-y0)))
            S.save(f'{D}/{a}.png');n+=1
    return n
def export(out):
    g=Game(ASSETS);man={'moves':{},'pictures':{}};n=0;os.makedirs(out,exist_ok=True)
    for f,name,M,x in moves(g):
        if name in LAYERED or name in('palb','ang','wing'):continue# drawn from their own layers now, see below
        if f.startswith('big_'):u=x[2]['p'];T={next(iter(M)):x[2]['m']}
        else:u,T,_=x
        im=img(u)
        for k,(w,a) in M.items():
            J,_=views(T[k]);V=[[F[j] for j in J] for F in rows(T[k])];L,Tp,W,H=cell(T[k]);S=Image.new('RGBA',(W*len(V),H*len(V[0])),(0,0,0,0))
            for i,F in enumerate(V):
                for j,r in enumerate(F):S.paste(im.crop((r[0],r[1],r[0]+r[2],r[1]+r[3])),(i*W+L-r[4],j*H+Tp-r[5]))
            p=f'{w}/{a}.png';os.makedirs(f'{out}/{w}',exist_ok=True);S.save(f'{out}/{p}');man['moves'][p]=dict(columns=len(V),rows=len(V[0]),cell=[W,H],feet=[L,Tp],sha=sha(open(f'{out}/{p}','rb').read()));n+=1
            sp=f'{out}/{w}/settings.json'
            if not os.path.exists(sp):json.dump(SET,open(sp,'w'),indent=1)
    n+=layered(out)
    for p,q in singles().items():
        t=g.text(q['file']);m=re.search(re.escape(q['head'])+r'[A-Za-z0-9+/=]*',t)
        if not m or sha(m[0])!=q['sha']:print('not found any more:',p);continue
        im=img(m[0]);
        if 'alpha' in q:
            m2=re.search(re.escape(q['alpha'])+r'[A-Za-z0-9+/=]*',t);A=img(m2[0]).convert('L');C=im.convert('RGB');px=Image.merge('RGBA',(*C.split(),A));import numpy as np;v=np.asarray(px).astype(float);v[...,:3]=np.clip(v[...,:3]*255/np.maximum(v[...,3:],12),0,255);im=Image.fromarray(v.astype('uint8'),'RGBA')
        o=f'{out}/{p}';os.makedirs(os.path.dirname(o),exist_ok=True);im.save(o);man['pictures'][p]=dict(size=list(im.size),sha=sha(open(o,'rb').read()));n+=1
    json.dump(man,open(out+'/pack.json','w'),indent=1);shutil.copy(ROOT+'/art/README.md',out+'/READ ME FIRST.txt') if os.path.exists(ROOT+'/art/README.md') else 0;print(n,'pictures written to',out);return man

def fit(im,W,H,p,warn):
    if im.size==(W,H):return im
    if abs(im.width/im.height-W/H)/(W/H)>.02:warn.append(f'{p}: is {im.width}x{im.height}, but its shape has to be that of {W}x{H}. NOT USED');return None
    warn.append(f'{p}: {im.width}x{im.height} brought to {W}x{H}');return im.resize((W,H),Image.LANCZOS)
def apply(d,dry=False):
    """what lies in art/ goes over what is in the game"""
    g=Game(d);have={os.path.relpath(os.path.join(r,f),ART).replace(os.sep,'/') for r,_,F in os.walk(ART) for f in F};used=set();warn=[];done=[]
    if not any(p.endswith(('.png','settings.json')) for p in have):print('art/ is empty: the game keeps its own pictures');return 0
    low={p.lower():p for p in have};get=lambda p:low.get(p.lower())
    def settings(w):
        p=get(w+'/settings.json')
        if not p:return dict(SET)
        used.add(p)
        try:q=json.load(open(ART+p));q={**SET,**{k:float(v) for k,v in q.items() if k in SET}}
        except Exception as e:warn.append(f'{p}: cannot be read ({e}). NOT USED');return dict(SET)
        q['size']=min(4,max(.25,q['size']));return q
    for f,name,M,x in moves(g):
        if f.startswith('big_'):k0=next(iter(M));u=x[2]['p'];T={k0:x[2]['m']};put=lambda u,T,x=x,k0=k0:(x[2].__setitem__('p',u),x[2].__setitem__('m',T[k0]),x.append(1))
        else:u,T,put=x
        new={};sets={};same=[]
        for k,(w,a) in M.items():
            q=settings(w)
            if q!=SET:sets[k]=q
            p=get(f'{w}/{a}.png')
            if p:
                used.add(p);J,first=views(T[k]);V=[[F[j] for j in J] for F in rows(T[k])];same.append((rows(T[k]),first));L,Tp,W,H=cell(T[k]);S=fit(Image.open(ART+p).convert('RGBA'),W*len(V),H*len(V[0]),p,warn)
                if S:new[k]=(S,V,L,Tp,W,H)
        if not new and not sets:continue
        if new:
            im=img(u);rest={tuple(r[:4]) for k in T if k not in new for F in rows(T[k]) for r in F};X=Y=0;rowh=0;add=[];Y=im.height+2;memo={}
            for k in new:# their old places are cleared, unless somebody else is still drawn from there
                for F in new[k][1]:
                    for r in F:
                        if tuple(r[:4]) not in rest:im.paste((0,0,0,0),(r[0],r[1],r[0]+r[2],r[1]+r[3]))
            free={}
            for k,(S,V,L,Tp,W,H) in new.items():
                for i,F in enumerate(V):
                    for j,r in enumerate(F):
                        c=S.crop((i*W,j*H,i*W+W,j*H+H));b=c.getchannel('A').point(lambda v:255 if v>10 else 0).getbbox() or(L,Tp-1,L+1,Tp);c=c.crop(b);key=sha(c.tobytes()+bytes(str(c.size),'ascii'));old=tuple(r[:4])
                        if key in memo:q=memo[key]
                        elif old not in rest and old not in free and c.width<=r[2] and c.height<=r[3]:im.paste(c,(r[0],r[1]));free[old]=1;q=memo[key]=[r[0],r[1]]
                        else:
                            if X+c.width+2>im.width:X=0;Y+=rowh+2;rowh=0
                            q=memo[key]=[X,Y];add.append((c,X,Y));X+=c.width+2;rowh=max(rowh,c.height)
                        r[:6]=[*q,c.width,c.height,L-b[0],Tp-b[1]]
                done.append(f'{M[k][0]}/{M[k][1]}')
            if add:
                if Y+rowh>8000:raise SystemExit(f'{f} {name}: the new pictures do not fit on one sheet; draw them no bigger than the old ones')
                big=Image.new('RGBA',(im.width,Y+rowh),(0,0,0,0));big.paste(im,(0,0));im=big
                for c,X_,Y_ in add:im.paste(c,(X_,Y_))
            for V,first in same:
                for F in V:
                    for j,i in enumerate(first):F[j][:6]=F[i][:6]
            u=uri(im)
        for k,q in sets.items():
            v=T[k];z=int(q['attack'])
            if z and isinstance(v[0],list) and M[k][1] not in('idle','walk') and len(v)>1:n=len(v);T[k]=v=[json.loads(json.dumps(v[min(n-1,max(0,i+z))])) for i in range(n)]
            for F in rows(v):
                for r in F:r[6:]=[[q['size'],q['up'],q['side']]]
            done.append(f'settings of {M[k][0]}') if f'settings of {M[k][0]}' not in done else 0
        put(u,T)
    g.flush()
    for p,q in singles().items():
        o=get(p)
        if not o:continue
        used.add(o);t=g.text(q['file']);m=re.search(re.escape(q['head'])+r'[A-Za-z0-9+/=]*',t)
        if not m:warn.append(f'{p}: its place in the game was not found. NOT USED');continue
        S=fit(Image.open(ART+o).convert('RGBA'),*q['size'],p,warn)
        if not S:continue
        raw=not q['head'].startswith('data:');f=q['file'];cut=(lambda s:s.split(',',1)[1]) if raw else(lambda s:s)
        if 'alpha' in q:
            m2=re.search(re.escape(q['alpha'])+r'[A-Za-z0-9+/=]*',t);bl=Image.new('RGBA',S.size,(0,0,0,255));bl.alpha_composite(S);t=t.replace(m2[0],cut(uri(Image.merge('RGB',[S.getchannel('A')]*3).convert('RGBA')))).replace(m[0],cut(uri(bl)))
        else:t=t.replace(m[0],cut(uri(S,m[0])))
        g.t[f]=t;done.append(p)
    for p in sorted(have-used):
        if p.endswith('.png'):warn.append(f'{p}: the game has no picture of that name. NOT USED')
    for w in warn:print('  !',w)
    for w in done:print('  +',w)
    if not dry:g.save()
    print(len(done),'changes','would go' if dry else 'went','into the game');return sum('NOT USED' in w for w in warn)
if __name__=='__main__':
    a=sys.argv[1:]or['check']
    if a[0]=='export':export(a[1] if len(a)>1 else ROOT+'/art-pack')
    elif a[0]=='apply':apply((a[1].rstrip('/')+'/') if len(a)>1 else ASSETS)
    else:sys.exit(1 if apply(ASSETS,True) else 0)
