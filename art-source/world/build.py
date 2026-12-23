import json,base64,glob,re,sys
src=open(glob.glob('/tmp/claude-tool-results/*/mcp-claude-artifacts-blob-*.html')[0],encoding='utf8').read()
def rep(a,b,n=1):
    global src
    c=src.count(a)
    if c!=n: raise SystemExit(f'{c} matches, wanted {n}: {a[:90]}')
    src=src.replace(a,b)
b64=lambda f,t:f'data:image/{t};base64,'+base64.b64encode(open(f,'rb').read()).decode()
js=open('areas.js').read()+open('journey.js').read();areas=open('areadata.js').read();story=open('story.js').read()
sheets=''.join(f"addSheet('{n}','{b64(f'art/sheet_{n}.webp','webp')}',{open(f'art/sheet_{n}.json').read()});\n" for n in open('sheets.txt').read().split())
js=js.replace('/*SHEETDATA*/',sheets).replace('/*AREADATA*/',areas).replace('/*STORY*/',story).replace('/*TPICONS*/',','.join(f"{k}:'{b64(f'art/tp_{k}.png','png')}'" for k in('scr','bok','pic')))
# map makers learn about areas
rep("const wood=wave<=WOODS,nave=!wood&&wave<=NAVES,act=wood?5:nave?6:actOf(wave);RM={act,","AREA=areaOf(wave);const wood=wave<=WOODS||AREA?.kind=='out',nave=!wood&&(wave<=NAVES||AREA?.kind=='in'),act=AREA?AREA.act:wood?5:nave?6:actOf(wave);RM={act,area:AREA,")
rep("const enterRoom0=enterRoom;","let AREA=null;const enterRoom0=enterRoom;")
rep("if(practice||m==15||ARENAS[LEAD()])return enterRoom0();","if(practice||bossKind(wave)==2)return enterRoom0();")
rep("if(wood)paintWood();if(nave)paintNave();","if(WORLD)seams();if(PREP)RM.job=AREA?(wood?paintOutG():paintInG()):wood?paintWoodG():paintNaveG();else if(AREA){wood?paintOut():paintIn()}else{if(wood)paintWood();if(nave)paintNave()}")
rep("if(RM.wood)woodFloor();if(RM.nave)naveFloor();","if(RM.area)areaFloor();else{if(RM.wood)woodFloor();if(RM.nave)naveFloor()}")
rep("if(RM.wood)woodDoor();else","if(RM.area)areaDoor();else if(RM.wood)woodDoor();else")
rep("const river=wave%3!=1&&tries<30?","const river=(AREA?AREA.wet&&wave%3!=1:wave%3!=1)&&tries<30?")
rep("ponds.length>(river?1:2))continue;","ponds.length>(river?1:2)||AREA&&!AREA.wet)continue;")
rep("/* every clearing has to be reachable on foot */","const furn=AREA?furnish(AREA,{g,soft,rooms,wet},offTrail):null;\n/* every clearing has to be reachable on foot */")
rep("bridges,trails,lone,trees:[],small:[]}}}","bridges,trails,lone,trees:[],small:[],low:furn?.low,extra:furn?.out,decals:furn?.decals,front:furn?.front}}}")
rep("const w=RM.wood;return!!w&&w.wet(X,Y)<1.1};","const w=RM.wood;return!!w&&(w.wet(X,Y)<1.1||w.low?.[Math.floor(Y/TS)*GC+Math.floor(X/TS)]>0)};")
rep("const sprOf=k=>WD[k]","let sprOf=k=>WD[k]")
rep("const thing=(k,X,Y,w,h,z=1,lo=1,o={})=>{if(!room4(X,Y,w,h))return;","const thing=(k,X,Y,w,h,z=1,lo=1,o={})=>{if(!room4(X,Y,w,h))return;if(AREA){const q=AREA.swap[k];if(!q)return;const s=pickOf(q);k=s[0];z=s[1];o={...o,lit:s[2]||0,lift:s[3]||30}}")
rep("for(let n=0;n<5;n++){const X=(x0+1+R()*(w-2))*TS,Y=(y0+2+R()*(h-3))*TS;decals.push([","for(let n=0;n<5;n++){const X=(x0+1+R()*(w-2))*TS,Y=(y0+2+R()*(h-3))*TS;decals.push([AREA?pickOf(AREA.decal):")
rep("c=RM.wood?['#d8ff7a','#f6ffc8']:","c=RM.area?.motes||(RM.wood?['#d8ff7a','#f6ffc8']:");rep("['#ffd9a0','#fff0d0'];for(const f of W.flies)","['#ffd9a0','#fff0d0']);for(const f of W.flies)")
rep("{n:'The Fallen Cathedral',tint:'#8c8478',trim:'#6b6450',glow:'#ffb04a'}];","{n:'The Fallen Cathedral',tint:'#8c8478',trim:'#6b6450',glow:'#ffb04a'},{n:'The Cathedral Graveyard',tint:'#8c96b4',trim:'#4a5a48',glow:'#ffb04a'},{n:'The Bone Catacombs',tint:'#8c7a68',trim:'#5a4a38',glow:'#ff9a3a'},{n:'The Gates of Hell',tint:'#8a4a40',trim:'#a82a18',glow:'#ff5a1a'}];")
rep("Waves 1 to 10 are the Gloomwood and 11 to 20 the Fallen Cathedral. After that come the Overgrown Catacombs, Volcanic Ruins, Crystal Cavern and Abyssal Depths.",open('details.txt').read().strip())
rep("for(const w of[1,...Array.from({length:15},(_,i)=>i*5+5)]){","for(const w of Array.from({length:48},(_,i)=>i+1).filter(w=>!CROSS.some(c=>c[0]==w))){")
rep("box=document.createElement('div');box.style.cssText='display:grid;grid-template-columns:repeat(4,1fr);gap:8px';for(const w of","box=document.createElement('div');crossings($('menu'));box.style.cssText='display:grid;grid-template-columns:repeat(4,1fr);gap:8px';for(const w of")
rep("'<b>Test a wave</b>: 1, 5, 10, 15 and on up to 75'","'<b>Test a wave</b>: walk any area, up to wave 75'")
# denser waves: one dial for the whole game
rep("n=boss==2?1:boss?(RM.grid?24:9):Math.round(((RM.grid?17:6)+Math.min(wave,18))*(RM.grid?1.9:1.6));","n=boss==2?1:RM.grid?Math.round(CROWD(lvOf(wave))*(boss?.8:1)):boss?9:Math.round((6+Math.min(wave,18))*1.6);")
rep("left=4+(R()*4|0);","left=7+(R()*6|0);")
rep("const a=R()*7,d=30+R()*85,","const a=R()*7,d=30+R()*130,")
rep("function spawn(){enterRoom();","/* monsters on a walking map, by wave. Raise 115 for more */\nconst CROWD=w=>50+(115-50)*Math.min(1,(w-1)/17);\nfunction spawn(){enterRoom();")
# the journey: seeded places, walked south to north
rep("const CAMP='';","let RNG=Math.random,WORLD=false;\nconst CAMP='';")
rep("x=cv.getContext('2d'),R=Math.random,","x=cv.getContext('2d'),R=()=>RNG(),")
rep("const roomClear=()=>RM.grid&&","const roomClear=()=>WORLD?false:RM.grid&&")
rep("if(open&&RM.grid&&!practice&&!e.sum){p.ux+=","if(open&&RM.grid&&!practice&&!WORLD&&!e.sum){p.ux+=")
rep("const edge=rooms.map((r,i)=>i).filter(i=>rooms[i].cx!=1||rooms[i].cy!=1)","const edge=rooms.map((r,i)=>i).filter(i=>WORLD?rooms[i].cy==2:rooms[i].cx!=1||rooms[i].cy!=1)")
rep("const exit=rooms.reduce((a,r)=>r.d>a.d||r.d==a.d&&r.j<a.j?r:a,rooms[st]);exit.exit=1;[rooms[0]","const exit=(WORLD?rooms.filter(r=>r.cy==0):rooms).reduce((a,r)=>!a||r.d>a.d||r.d==a.d&&r.j<a.j?r:a,null);exit.exit=1;const fromDoor=AREA?.front&&wave==AREA.from;if(WORLD&&!fromDoor){const r=rooms[st];trails.push([[(r.i+.5)*TS,(r.j+.5)*TS],[(r.i+.5)*TS,(GR-6)*TS],[(r.i+.5)*TS,(GR+4)*TS]])}[rooms[0]")
rep("const furn=AREA?","if(WORLD&&!fromDoor){const r=rooms[0];for(let n=lone.length-1;n>=0;n--){const o=lone[n];if(Math.abs(o.x-(r.i+.5)*TS)<3*TS&&o.y>r.j*TS){const i=Math.round(o.x/TS)-1,j=Math.round((o.y-20)/TS)-1;for(const[a,b]of[[0,0],[1,0],[0,1],[1,1]]){g[(j+b)*GC+i+a]=1;soft[(j+b)*GC+i+a]=1}lone.splice(n,1)}}southWay(g,soft,r.i,r.j)}\nconst furn=AREA?")
rep("chest:{x:(rooms[0].i+2.5)*TS,y:(rooms[0].j+.5)*TS},torches:[],wood:{","chest:{x:(rooms[0].i+2.5)*TS,y:(rooms[0].j+.5)*TS},back:!WORLD?null:furn?.front?{x:furn.front.x,y:furn.front.y+24}:{x:(rooms[0].i+.5)*TS,y:(GR-3.6)*TS,south:1},torches:[],wood:{")
rep("(e=>e[R()*e.length|0])(rooms.filter(q=>!q.nave));st.d=0;","(e=>e[R()*e.length|0])(rooms.filter(q=>!q.nave&&(!WORLD||q.r==2)));if(WORLD)dig(st.i-1,st.y0+st.h-1,3,GR);st.d=0;")
rep("const exit=rooms.filter(q=>!q.nave&&q!=st).reduce(","const exit=rooms.filter(q=>!q.nave&&q!=st&&(!WORLD||q.r==0)).reduce(")
rep("chest:{x:(st.i+2.5)*TS,y:(st.j+.5)*TS},torches:[],props,","chest:{x:(st.i+2.5)*TS,y:(st.j+.5)*TS},back:WORLD?{x:(st.i+.5)*TS,y:(GR-1.9)*TS,south:1}:null,torches:[],props,")
# two functions shared one name: the set's axes broke Whirlwind's Flying axes
rep("function axeAt(X,Y,z,r,k){","function ancAxe(X,Y,z,r,k){")
rep("axeAt(s.x-Math.cos(s.a)*26,s.y-Math.sin(s.a)*26,1.05,r-.7,2)","ancAxe(s.x-Math.cos(s.a)*26,s.y-Math.sin(s.a)*26,1.05,r-.7,2)")
rep("axeAt(s.x,s.y,1.15,r,2)","ancAxe(s.x,s.y,1.15,r,2)")
# one mistake must never freeze the game: note it, wipe the canvas state, carry on
rep("if(run&&!matchMedia('(orientation:portrait) and (max-width:700px)').matches)update(dt);if(titleOn)drawTitle();else if(p)draw();requestAnimationFrame(loop)}","requestAnimationFrame(loop);try{if(run&&!matchMedia('(orientation:portrait) and (max-width:700px)').matches)update(dt)}catch(e){oops(e)}try{if(titleOn)drawTitle();else if(p)draw()}catch(e){cv.width=cv.width;oops(e)}}\nconst BUGS=new Set();function oops(e){const t=String(e&&e.message||e);if(BUGS.has(t))return;BUGS.add(t);console.error(e);say('Bug caught, game kept going: '+t.slice(0,60))}")
# ===== the road: 48 places instead of 76. Every place says which boss waits there, and how strong its monsters are =====
rep("const FINAL='waker',fin=()=>wave==76;","""const FINAL='waker';
/* great bosses close an area, mini bosses sit about half way between them */
const GREATS={10:'varkhul',19:'silith',28:'ignar',35:'morveth',42:'maw',48:'waker'},MINIW={5:'captain',14:'warden',24:'herald',32:'brood',39:'bile',45:'captain'},BOSSW=[5,10,14,19,24,28,32,35,39,42,45,48];
/* strength: place on the road, and the old wave (1 to 76) it is as strong as. Bosses are as hard as they always were */
const POWER=[[1,1],[5,5],[10,15],[14,22],[19,30],[24,38],[28,45],[35,60],[42,75],[48,76]];
const lvOf=w=>{if(w>=48)return 76+(w-48)*1.5;for(let i=1;i<POWER.length;i++){const[a,x0]=POWER[i-1],[b,x1]=POWER[i];if(w<=b)return Math.round(x0+(x1-x0)*(w-a)/(b-a))}return w};
const fin=()=>practice?wave==76:wave==48,bossKind=w=>GREATS[w]?2:MINIW[w]?1:0;
/* fewer places, so each kill is worth more: the hero is as strong at every boss as before */
const worth=e=>practice||FL||e.b==2||wave>42?1:e.b?1.6:Math.max(1,lvOf(wave+1)-lvOf(wave));""")
rep("const actOf=w=>Math.floor((w-1)/15)%5,level=()=>practice?(wave%15&&!fin()?5:15):wave,","const actOf=w=>Math.floor(((practice?w:lvOf(w))-1)/15)%5,level=()=>practice?(wave%15&&!fin()?5:15):lvOf(wave),")
rep("function enterRoom(){const m=fin()?15:(wave-1)%15+1,","function enterRoom(){const m=fin()||!practice&&bossKind(wave)==2?15:(wave-1)%15+1,")
rep("const m=fin()?15:(wave-1)%15+1,act=RM.act,boss=m==15?2:m%5==0?1:0,","const m=fin()?15:(wave-1)%15+1,act=RM.act,boss=practice?(m==15?2:m%5==0?1:0):bossKind(wave),")
rep("Math.max(2,Math.min(5,(wave+3)>>1)));\nconst lead=boss==2?(fin()?FINAL:BIGS[act]):MINIS[(Math.floor((wave-1)/15)*2+(m==10?1:0))%5],","Math.max(2,Math.min(5,(lvOf(wave)+3)>>1)));\nconst lead=LEAD(),")
rep("const LEAD=()=>{const m=","const LEAD=()=>{if(!practice)return GREATS[wave]||MINIW[wave]||null;const m=")
rep("v:Math.round((3+wave+R()*4)*(1+rar*.4))","v:Math.round((3+lvOf(wave)+R()*4)*(1+rar*.4))")
rep("(base+per*Math.min(wave,60))","(base+per*Math.min(lvOf(wave),60))")
rep("v:Math.round((5+wave)*1.8*","v:Math.round((5+lvOf(wave))*1.8*")
rep("p.ux+=[5,60,200][e.b];p.ug+=[1,40,150][e.b];","p.ux+=Math.round([5,60,200][e.b]*worth(e));p.ug+=Math.round([1,40,150][e.b]*worth(e));")
rep("if(e.b||R()<.035)for(","if(e.b||R()<.035*worth(e))for(")
rep("else if((wave%5==0||fin())&&!RM.grid)portal();","else if(bossKind(wave)&&!RM.grid)portal();")
rep("if(RM.grid&&wave%5==0&&!RM.offered)","if(RM.grid&&bossKind(wave)&&!RM.offered)")
rep("portal()}else{wave++;spawn()}}}}","portal()}else if(wave>=LASTW){reset0();town('The town is safe. For now.')}else{wave++;spawn()}}}}")
rep("for(let w=1;w<=p.best+1;w+=5)add(","for(const w of[1,...BOSSW.map(b=>b+1)].filter(w=>w<=p.best+1&&w<=48))add(")
rep("p.best=Math.max(p.best,Math.floor(wave/5)*5)","p.best=Math.max(p.best,bossBefore(wave))")
rep("p.best=Math.max(p.best,wave);bank(1.25)","p.best=Math.max(p.best,Math.min(47,wave));bank(1.25)")
rep("let lair=wave<3||((wave-1)%15+1)%5==0;","let lair=wave<3||bossKind(wave)>0;")
rep("p.ug+=10+wave*2;","p.ug+=10+Math.round(lvOf(wave))*2;")
rep("JSON.stringify({p:{best:p.best},wave:p.best+1})","JSON.stringify({p:{best:p.best,road:2},wave:p.best+1})")
rep("const WOODS=10,","const WOODS=5,");rep("const NAVES=20,","const NAVES=10,")
rep("A portal home opens after every 5th wave.","A portal home opens after every boss.")
rep("up to wave 75'","up to the final boss'")
# secret: a hero named FAST runs at four times the speed, for looking round the world
rep("p.x+=dx/l*mv*dt;p.y+=dy/l*mv*dt;step();","p.x+=dx/l*mv*FASTX()*dt;p.y+=dy/l*mv*FASTX()*dt;step();")
rep("const nx=p.x+dx/l*240*dt,ny=p.y+dy/l*240*dt;","const nx=p.x+dx/l*240*FASTX()*dt,ny=p.y+dy/l*240*FASTX()*dt;")
rep("function update(dt){\n","const FASTX=()=>/^\\s*fast\\s*$/i.test(heroName)?4:1;\nfunction update(dt){\n")
# seamless: ground, fog and sight carry on over the edge of a map
rep("const field=(S,X,Y)=>{const u=X/TS-.5,v=Y/TS-.5,i=Math.floor(u),j=Math.floor(v),a=u-i,b=v-j,at=(i,j)=>i>=0&&j>=0&&i<GC&&j<GR?S[j*GC+i]:0;","const field=(S,X,Y)=>{const u=X/TS-.5,v=Y/TS-.5,i=Math.floor(u),j=Math.floor(v),a=u-i,b=v-j,at=(i,j)=>{if(WORLD)j=j==-1?0:j==GR?GR-1:j;return i>=0&&j>=0&&i<GC&&j<GR?S[j*GC+i]:0};")
rep("const onFloor=(X,Y)=>field(RM.soft,X,Y)>=.5;","const onFloor=(X,Y)=>{const N=RM.nb;if(N){if(RM.lock&&Y<RM.lock)return false;const q=Y<0?N.n:Y>=RM.h?N.s:null;if(!q&&(Y<-30||Y>RM.h+30||Y<0&&!RM.seamN||Y>=RM.h&&!RM.seamS))return false;if(q)return field(q.Z.RM.soft,X-q.ox,Y-q.oy)>=.5}return field(RM.soft,X,Y)>=.5};")
rep("if(!STORM)L.push([p.y+12,3,p]);","if(!STORM&&!GHOST)L.push([p.y+12,3,p]);")
rep("if(RM.area)areaDoor();else if(RM.wood)","if(RM.seamN&&open&&RM.nave);else if(RM.area)areaDoor();else if(RM.wood)")
OUTN="[[RM.exitRoom.x,RM.exitRoom.y],[door.x,door.y],[door.x+6,RM.top-60],[door.x-10,RM.top-150],[door.x+20,RM.top-290]]"
rep("const out="+OUTN+";","const out=RM.seamN?[[RM.exitRoom.x,RM.exitRoom.y],[door.x,RM.top],[door.x,-200]]:"+OUTN+";")
rep("onOut=(X,Y)=>Y<RM.top+30&&Y>RM.top-420&&Math.abs(X-door.x)<76+(RM.top-Y)*.06;","onOut=(X,Y)=>RM.seamN&&Y<RM.top+30&&Math.abs(X-door.x)<118||RM.seamS&&(Y>=RM.h||Y>RM.h-420&&Math.abs(X-RM.back.x)<112)||Y<RM.top+30&&Y>RM.top-420&&Math.abs(X-door.x)<76+(RM.top-Y)*.06;")
# faster regular monsters, with real frames
rep("walker:[1.6,42,1.3,74],scrapper:[1,78,1,74],cimp:[.7,108,.8,62],crawler:[1,66,.9,56],stalker:[.9,72,1.1,92,1]","walker:[1.6,68,1.3,74],scrapper:[1,122,1,74],cimp:[.7,150,.8,62],crawler:[1,108,.9,56],stalker:[.9,112,1.1,92,1]")
rep("e.wait2>.25?0:mon(e.type,e.x,base,e.ht,left,o);","e.wait2>.25?0:minion(e,e.x,base,e.ht,left,o);")
rep("for(const c of corpses){const q=","for(const c of corpses){if(MF&&['walker','scrapper','cimp','crawler','stalker'].includes(c.type)){fallen(c);continue}const q=")
# shop and bag
rep("p.gold<30||p.pots[i]>=2))}\nif(view=='trainer')","p.gold<30||p.pots[i]>=2));tpShop(m,el,done)}\nif(view=='trainer')")
rep("${p.pots[i]}/2</span>`).join('')+`<span class=\"coin\">","${p.pots[i]}/2</span>`).join('')+tpBag()+`<span class=\"coin\">")
# test chest: a quick boost
rep("const row=(k,label,fn)=>{add(`<b style=\"color:#4be37a\">","add('<b style=\"color:#4aa0ff\">Boost this hero for testing</b><br><small>Level 30, 5,000 gold and a full teleport book</small>',()=>{p.lv=Math.max(p.lv,30);p.xp=0;p.gold+=5000;Object.assign(tpOf(),{b:1,c:TPMAX});p.hp=maxHp();save();sfx('legend');testChest('Boosted to level '+p.lv+'.')});\nconst row=(k,label,fn)=>{add(`<b style=\"color:#4be37a\">")
rep("const BUILD='23 browser test'","const BUILD='27 world test copy'")
rep("<title>Gravewake</title>","<title>Gravewake test copy</title>")
rep('content="A phone action RPG','content="Test copy with a town portal and new areas. A phone action RPG')
css='''#veil{position:fixed;inset:0;background:#050406;opacity:0;pointer-events:none;transition:opacity .09s;z-index:6}#veil.on{opacity:1}
#tpBtn{position:fixed;display:none;right:248px;bottom:calc(14px + env(safe-area-inset-bottom));width:62px;height:62px;border-radius:50%;border:2px solid #4aa0ff;padding:0;align-items:center;justify-content:center;background:#08101f}#tpBtn img{height:48px;image-rendering:pixelated;pointer-events:none}#tpBtn span{position:absolute;right:-6px;bottom:-4px;min-width:22px;padding:0 5px;border-radius:10px;background:#0a1838;border:1.5px solid #4aa0ff;color:#d8f0ff;font:bold 13px/18px system-ui;text-align:center}#tpBtn.hot{box-shadow:0 0 16px #4aa0ff}@media(max-height:500px){#tpBtn{right:220px;width:58px;height:58px}#tpBtn img{height:42px}}body.front #tpBtn{display:none!important}
#areaCard{position:fixed;left:50%;top:21%;transform:translateX(-50%);width:min(620px,86vw);text-align:center;pointer-events:none;opacity:0;transition:opacity .7s;z-index:3}#areaCard.on{opacity:1}#areaCard b{display:block;font:700 clamp(34px,6vw,58px)/1 'Grenze Gotisch',serif;color:#f0d59a;text-shadow:0 3px 0 #2a1808,0 0 18px #000,0 0 6px #000}#areaCard span{display:block;margin-top:8px;font:16px/1.35 system-ui;color:#efe6d2;text-shadow:0 1px 3px #000,0 0 8px #000}body.front #areaCard{display:none}
'''
i=src.index('</style>',src.index('#setBtn{'));src=src[:i]+css+src[i:]
i=src.rindex('</script></body></html>',0,src.rindex('</body></html>'));src=src[:i]+js+src[i:]
def body(a,z):
    i=src.index(a);return src[i+len(a):src.index(z,i)].rstrip()
W=body("function paintWood(){","\nconst wsp=");O=body("function paintOut(){","\n/* paint halls */");I=body("function paintIn(){","\n/* moving parts");N=body("function paintNave(){","\nfunction naveFloor")
def cut(t,subs):
    for a,c in subs:
        assert t.count(a)==1,(t.count(a),a);t=t.replace(a,c)
    return t
TREE="X<RM.w;X+=58){const a=X+"
W=cut(W,[("for(let y=0;y<h;y++){","for(let y=0;y<h;y++){if(y%8==0)yield;"),("g.putImageData(im,0,0);","g.putImageData(im,0,0);yield;"),(TREE,"X<RM.w;X+=58){if(X<41)yield;const a=X+"),("RM.props=W.trees;","RM.props=W.trees;yield;")]).replace("paintWood()","0")
O=cut(O,[("for(let y=0;y<lh;y++){","for(let y=0;y<lh;y++){if(y%5==0)yield;"),("lay(LA,A.trail);if(A.stones)lay(LB,A.stones);if(LW)lay(LW,A.liquid);","yield;lay(LA,A.trail);yield;if(A.stones)lay(LB,A.stones);yield;if(LW)lay(LW,A.liquid);yield;"),(TREE,"X<RM.w;X+=58){if(X<41)yield;const a=X+"),("const tr=m.getImageData","yield;const tr=m.getImageData")]).replace("paintOut()","0")
I=cut(I,[("const WH=150;","yield;const WH=150;"),("g.save();g.clip(F);if(A.tint)","yield;g.save();g.clip(F);if(A.tint)")]).replace("paintIn()","0")
N=cut(N,[("/* tall walls along the north side of every hall, with stained glass */","yield;"),("/* coloured light falling through the glass */","yield;")]).replace("paintNave()","0")
W,O,I,N=[t.replace("RM.edgePath=edge;","RM.edgePath=edge;yield;",1) for t in (W,O,I,N)]
W=cut(W,[("const T={};for(const k of[","yield;const T={};for(const k of["),("const tr=m.getImageData(","yield;const tr=m.getImageData("),("/* how deep into the trees each cell is */","yield;")])
O=cut(O,[("const dep=new Float32Array(GC*GR).fill(99);","yield;const dep=new Float32Array(GC*GR).fill(99);"),("g.save();g.scale(1/P,1/P);for(const[k,X,Y]of W.decals","yield;g.save();g.scale(1/P,1/P);for(const[k,X,Y]of W.decals")])
W,O,I,N=[t.replace('=shapes()','=yield* shapesG()',1) for t in (W,O,I,N)]
gen=''.join(f"function* {n}(){{yield;{t}\n" for n,t in(('paintWoodG',W),('paintOutG',O),('paintInG',I),('paintNaveG',N)))
rep("/*GENERATORS*/",gen)
# drop the outer wrapper that a reader of the page adds
j=src.index('<!doctype html>\n<html lang="en">');src=src[j:];k=src.index('</script></body></html>',src.index('function tpShop'));src=src[:k]+'</script></body></html>\n'
open('build/index.html','w',encoding='utf8').write(src);print(len(src))
