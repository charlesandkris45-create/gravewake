#!/usr/bin/env python3
"""One pack of scenery for each act: the town, the places, and every piece that stands in them, cut out on its own. No bosses, no monsters, no heroes.
   python3 tools/act_packs.py [out]      -> out/act-1-gloomwood … act-4-abyss-and-hell"""
import re,json,io,os,sys,base64,glob,shutil
from PIL import Image,ImageDraw
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=R+'/app/src/main/assets/';out=sys.argv[1] if len(sys.argv)>1 else 'act-packs'
H=open(A+'index.html',encoding='utf-8').read();J=json.JSONDecoder()
img=lambda u:Image.open(io.BytesIO(base64.b64decode(u.split(',',1)[-1]))).convert('RGBA')
def data(f):t=open(A+f,encoding='utf-8').read();return J.raw_decode(t,t.index('{'))[0]
S={}
for m in re.finditer(r"addSheet\('(\w+)','(data:[^']+)',",H):S[m[1]]=(img(m[2]),J.raw_decode(H,m.end())[0])
def pair(n,i):
    m=re.search(r'\b'+n+r'=(?=\{")',H);M=J.raw_decode(H,m.end())[0];return img(re.search(r'\b'+i+r"=IM\('(data:[^']+)'",H)[1]),M
S['wood']=pair('WD','WIM');S['nave']=pair('ND','NIM')
m=re.search(r'const HELLART=(?=\{"u")',H);h=J.raw_decode(H,m.end())[0];S['ruins']=(img(h['u']),h['m'])
t=data('tiles.js');S['tiles']=(img(t['p']),t['m']);w=data('gloomwood.js');S['landmarks']=(img(w['p']),w['m']);sc=data('scene.js');S['stones']=(img(sc['p']),sc['m'])
a2=data('act2.js');S['north']=(img(a2['pic']['north']),a2['map']['north'])
P=dict(
 a1=('act-1-gloomwood',{'gloomwood_pieces_from_your_sheets':'tiles','gloomwood_landmarks':'landmarks','gloomwood_old_trees_and_rocks':'wood','cathedral':'nave','graveyard':'grave','ruins':'mix','doors_and_signs':'way'}),
 a2=('act-2-winterwood-north-road',{'winterwood_and_ice':'north','doors_and_signs':'way'}),
 a3=('act-3-volcano-forge-crystal',{'volcano':'volcano','forge':'forge','crystal':'crystal','big_stones':'stones','doors_and_signs':'way'}),
 a4=('act-4-abyss-and-hell',{'abyss':'abyss','hell':'hell','hell_ruins':'ruins','big_stones':'stones','doors_and_signs':'way'}))
def save(i,p):os.makedirs(os.path.dirname(p),exist_ok=True);i.save(p)
def sheet(D,n,k):
    im,M=S[k];C=[]
    for q,r in M.items():
        c=im.crop((r[0],r[1],r[0]+r[2],r[1]+r[3]));save(c,f'{D}/pieces/{n}/{q}.png');C.append((q,c))
    save(im,f'{D}/whole_sheets/{n}.png')
    W=1600;x=y=8;h=0;L=[]
    for q,c in sorted(C,key=lambda t:-t[1].height):
        if x+max(c.width,70)+10>W:x=8;y+=h+26;h=0
        L.append((q,c,x,y));x+=max(c.width,70)+10;h=max(h,c.height)
    O=Image.new('RGB',(W,y+h+30),(58,62,60));d=ImageDraw.Draw(O)
    for q,c,x,y in L:O.paste(c,(x,y),c);d.text((x,y+c.height+4),q,fill=(255,236,190))
    save(O,f'{D}/overview_{n}.png');return len(C)
shutil.rmtree(out,ignore_errors=True)
TOWN={'a1':('hollowmere',re.search(r"TOWN=IM\('(data:[^']+)'",H)[1]),'a2':('stillbone',a2['pic']['town']),'a3':('quenchwell',data('town2.js')['pic']),'a4':('lastlight',data('town3.js')['pic'])}
for k,(d,L) in P.items():
    D=f'{out}/{d}';n=sum(sheet(D,a,b) for a,b in L.items());save(img(TOWN[k][1]),f'{D}/town_{TOWN[k][0]}.png')
    if k=='a1':
        for g,u in t['g'].items():save(img(u),f'{D}/ground/{g}.png')
        for f in('forest','town'):shutil.copy(f'{R}/art-source/world/tiles/{f}.png',f'{D}/whole_sheets/your_{f}_sheet.png')
    if k in('a3','a4'):save(img(sc['lava']),f'{D}/ground/lava.png')
    for f in sorted(glob.glob(f'{R}/art-source/act-maps/{k}_*.jpg')):os.makedirs(D+'/how_it_looks_in_the_game',exist_ok=True);shutil.copy(f,D+'/how_it_looks_in_the_game/'+os.path.basename(f)[3:])
    open(D+'/READ ME.txt','w').write(f"""{d}: the scenery of this act, {n} pieces. No bosses, monsters or heroes.

town_{TOWN[k][0]}.png          the whole town as one painting
how_it_looks_in_the_game/   maps of the roads and places, put together the way the game does it
overview_*.png              every piece side by side with its name under it
pieces/                     every piece alone, see-through behind
whole_sheets/               the same pieces the way the game keeps them

To change something: draw a new piece and keep its name. Then the game can swap it in where the old one stood.
""");print(d,n)
