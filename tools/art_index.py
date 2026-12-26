#!/usr/bin/env python3
"""Makes tools/art_index.json: where every plain picture sits in the game, and what it is called in the art pack.
Run whenever a picture was added to the game:  NODE_PATH=$(npm root -g) python3 tools/art_index.py"""
import subprocess,json,re,os,tempfile,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from art import*
tmp=tempfile.mktemp();subprocess.run(['node',ROOT+'/tools/art_scan.js',ASSETS+'index.html',tmp],check=True);L=json.load(open(tmp));os.remove(tmp)
g=Game(ASSETS);figs=set()
for f,n,M,x in moves(g):figs.add(sha(x[2]['p'] if f=='big_ignar.js' else x[0]))
TOWNN={'smith':'smith','trainer':'trainer','merchant':'merchant'};LOW=lambda s:re.sub(r'[^a-z0-9]+','_',s.lower()).strip('_')
H={'Sorcerer':'sorcerer','Barbarian':'barbarian','Necromancer':'necromancer','Paladin':'paladin'}
SPOTN={'pal':'','x':''}
def name(p):
    q=p.split('.');a,r=q[0],q[1:];j='_'.join(LOW(x) for x in r if x not in('u','im'))
    S=lambda d:d+'/'+(j or LOW(a))
    if a=='TOWN':return'places/town_1_hollowmere'
    if a in('LAIRART','LAIRIM'):return'places/boss_rooms/'+j.replace('_0','_floor').replace('_1','_piece')
    if a=='TITLEART':return'menus/title'
    if a=='CAMPART':return S('menus/campfire')
    if a=='SKIC':return S('icons/skills')
    if a in('IPIC','GEAR','POTI','GI'):return'icons/items/'+LOW(a)+'_'+j
    if a in('UIP','UI','BTNPIC','FXPIC'):return'icons/'+dict(UIP='buttons',UI='shops',BTNPIC='buttons',FXPIC='curses')[a]+'/'+j
    if a=='QFACE':return S('portraits/townsfolk')
    if a in('PORTRAIT','HDART','HMASK'):return'portraits/heroes/'+j+dict(PORTRAIT='',HDART='_big',HMASK='_mask')[a]
    if a in('HERO','SPR'):return'heroes/'+LOW(r[0])+'/still_poses/'+'_'.join(r[1:]).replace('im_','')
    if a=='WIM':return'scenery/act1_gloomwood'
    if a=='NIM':return'scenery/act1_cathedral'
    if a=='AK':return'scenery/set_'+AKN.get(r[0],LOW(r[0]))
    if a=='HELLART':return'scenery/act4_hell_ruins'
    if a=='TILES':return'scenery/old_tiles/'+j
    if a in('ART','WKI','FISTIM','FNA','TPS','TPI','RELI','ASIGN','BOARDPIC'):return'effects/'+LOW(a)+('_'+j if j else '')
    if a=='MON':return'bosses/still_pictures/'+j
    if a=='FOLKART':return'townsfolk/still_pictures/'+j
    return'other/'+LOW(p)
AKN={}
html=g.text('index.html');byname={}
for m in re.finditer(r"addSheet\('(\w+)','(data:[^']+)'",html):byname[sha(m[2])]='scenery/'+dict(grave='act1_graveyard',volcano='act3_volcano',forge='act3_forge',crystal='act3_crystal',abyss='act4_abyss',hell='act4_hell',way='doors_and_signs',mix='mixed_ruins').get(m[1],m[1])
OUT={};miss=[]
def put(path,f,u,**k):
    t=g.text(f)
    if u not in t:miss.append(path);return
    n=300
    while n<len(u) and t.count(u[:n])>1:n*=2
    if t.count(u[:n])!=1 and n<len(u):miss.append(path);return
    try:size=list(img(u).size)
    except Exception:miss.append(path+' (no picture)');return
    if min(size)<4:return
    p=path;i=2
    while p+'.png' in OUT:p=f'{path}_{i}';i+=1
    OUT[p+'.png']=dict(file=f,head=u[:n],sha=sha(u),size=size,**k)
seen=set()
for p,u in L:
    if sha(u) in figs or sha(u) in seen or u not in html or p.split('.')[0] in('SHOUT','FGI'):continue
    seen.add(sha(u));put(byname.get(sha(u)) or name(p),'index.html',u)
d=g.doc('act2.js')[0][2]
for k,n in dict(north='scenery/act2_north',town='places/town_2_stillbone',ribs='places/town_2_ribs',relics2='effects/act2_relics',lair='places/boss_rooms/hroth_floor',lairhall='places/boss_rooms/hroth_wall').items():put(n,'act2.js',d['pic'][k])
for k,u in d['face'].items():put('portraits/townsfolk/'+k,'act2.js',u)
for f,n in(('town2.js','places/town_3_quenchwell'),('town3.js','places/town_4_lastlight')):
    d=g.doc(f)[0][2];put(n,f,d['pic'])
    for k,u in d['face'].items():put('portraits/townsfolk/'+k,f,u)
d=g.doc('grit.js')[0][2]
for k,n in dict(a='effects/rocks_swords_and_meteors',b='effects/bursts',x='effects/lightning',f='effects/flames',k='effects/storm_clouds').items():put(n,'grit.js',d[k])
d=g.doc('scene.js')[0][2]
for k,n in dict(p='scenery/act3_and_4_stones',lava='scenery/lava',grime='scenery/ground_wear').items():put(n,'scene.js',d[k])
d=g.doc('pup.js')[0][2]
for f_,P in d.items():
    for k,o in P.items():
        n=300
        while g.text('pup.js').count(o['a'][:n])>1 and n<len(o['a']):n*=2
        put(f'bosses/gravewaker/form_{f_}/{k}','pup.js',o['c'],alpha=o['a'][:n])
json.dump(OUT,open(ROOT+'/tools/art_index.json','w'),indent=0);print(len(OUT),'plain pictures;',len(miss),'left out:',miss[:20])
