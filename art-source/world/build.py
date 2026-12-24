import json,base64,glob,re,sys,os
MOB3=not os.environ.get('NOMOB')
src=open(glob.glob('/tmp/claude-tool-results/*/mcp-claude-artifacts-blob-*.html')[0],encoding='utf8').read()
def rep(a,b,n=1):
    global src
    c=src.count(a)
    if c!=n: raise SystemExit(f'{c} matches, wanted {n}: {a[:90]}')
    src=src.replace(a,b)
b64=lambda f,t:f'data:image/{t};base64,'+base64.b64encode(open(f,'rb').read()).decode()
js=open('areas.js').read()+open('journey.js').read()+open('blend.js').read()+open('figs.js').read()+open('figs2.js').read()+(open('figs3.js').read()+open('figs4.js').read() if MOB3 else '')+open('skills.js').read()+open('skills2.js').read()+open('items.js').read();areas=open('areadata.js').read();story=open('story.js').read()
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
# depth
rep("if(!FL&&RM.grid)drawFog();","if(!FL&&RM.grid)drawFog();if(!FL)tilt();")
rep("return{x:p.x+(MOUSE.x-w/2)/k,y:p.y+(MOUSE.y-h/2)/k}}","const[mx,my]=unTilt(MOUSE.x,MOUSE.y);return{x:p.x+(mx-w/2)/k,y:p.y+(my-h/2)/k}}")
# attack on purpose
rep("const t=near(p,C.range);\nif(t&&p.atk<=0){","const want=atkWants(),t=ATKE||(want?near(p,C.range):null);if(want&&!t&&p.atk<=0&&!(p.spin>0))airSwing();\nif(t&&p.atk<=0){")
# zones blend, bodies have depth
rep("const furn=AREA?furnish(AREA,{g,soft,rooms,wet},offTrail):null;","const furn=visitors({g,soft,rooms,wet},offTrail,AREA?furnish(AREA,{g,soft,rooms,wet},offTrail):null);")
rep("for(let n=0;n<GC*GR;n++)if(RM.grid[n]||W.wet((n%GC+.5)*TS","for(let n=0;n<GC*GR;n++)if(RM.grid[n]||W.low?.[n]||W.wet((n%GC+.5)*TS")
rep("fl=look(RM.soft,J0,X)*(1-b)+look(RM.soft,J1,X)*b","fl=look(LIT,J0,X)*(1-b)+look(LIT,J1,X)*b")
rep("const T={};for(const k of['g0','g1','cl','cl1','dirt','cob','wat'])","const LIT=Float32Array.from(RM.soft);for(let n=0;n<LIT.length;n++)if(W.low?.[n])LIT[n]=1;const T={};for(const k of['g0','g1','cl','cl1','dirt','cob','wat'])")
rep("g.putImageData(im,0,0);\n","g.putImageData(im,0,0);blendGround(g,1/P,(X,Y)=>W.wet(X,Y)<1.16||field(LIT,X,Y)<.5);\n")
rep("add=(k,X,Y,z=1)=>W.trees.push({k,x:X,y:Y,z,f:R()<.5}),","add=(k,X,Y,z=1)=>W.trees.push(mixProp(/^(pine|oak|elm|dead)/.test(k),X,Y)||{k,x:X,y:Y,z,f:R()<.5}),")
rep("RM.props=W.trees;\n","W.trees.push(...(W.extra||[]));RM.props=W.trees;\n")
rep("/* small bits must stay on open floor */","hallGuests(g,rooms,st,room4,solid,props);\n/* small bits must stay on open floor */")
rep("for(const[X,a,b]of N.carpets){const[u,v,w,h]=ND.carp;","blendGround(g,1/P);for(const[X,a,b]of N.carpets){const[u,v,w,h]=ND.carp;")
rep("put('wall'+(R()*4|0),X,YB-186)","{const k=mixWall(YB,'wall'+(R()*4|0));spr(g,k,X,YB-186,P)}")
rep("glowAt(o.x,o.y-30,150,'#ff9a3a',","glowAt(o.x,o.y-(o.lift||30),o.lit>1?o.lit:150,o.gl||'#ff9a3a',")
rep("x.globalAlpha=1;p.turn=(p.turn??1)+(face-(p.turn??1))*.35;x.scale(Math.abs(p.turn)<.18?.18*face:p.turn,1);","""x.globalAlpha=1;const V=turnTo(p,face,p.moving?Math.sin(p.face||0)>.55?1:Math.sin(p.face||0)<-.55?-1:0:0);if(a=='spin'){const n=Math.floor(t/42)%8;V.flip=n>2&&n<7;V.yaw=[0,26,52,52,26,0,-26,-26][n];f=S.spin?S.spin[0]:S.atk[0];sx=1}
if(!(a=='die'&&f==S.die[0])){f=solid3(f,f.ax,V.yaw,V.flip);if(a!='die')castShadow(f,-f.ax*f.width*k,-f.height*k+3+(f.foot||0)*k,f.width*k,f.height*k,V.flip,.42*al*(1-Math.min(.7,leap/H)))}x.scale(V.flip?-1:1,1);""")
rep("const i=bossArt(k);if(!i.width)return;const w=ht*i.width/i.height*sx,H=ht*sy,N=i.height/10|0","const i=solid3(bossArt(k),.5,BYAW,left);if(!i.width)return;const w=ht*i.width/i.height*sx,H=ht*sy,N=i.height/10|0")
# secret: a hero named FAST runs at four times the speed, for looking round the world
rep("p.x+=dx/l*mv*dt;p.y+=dy/l*mv*dt;step();","p.x+=dx/l*mv*FASTX()*dt;p.y+=dy/l*mv*FASTX()*dt;step();")
rep("const nx=p.x+dx/l*240*dt,ny=p.y+dy/l*240*dt;","const nx=p.x+dx/l*240*FASTX()*dt,ny=p.y+dy/l*240*FASTX()*dt;")
rep("function update(dt){\n","const FASTX=()=>/^\\s*fast\\s*$/i.test(heroName)?5:1;\nfunction update(dt){\n")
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
rep("for(const c of corpses){const q=","for(const c of corpses){if(MF&&(['walker','scrapper','cimp','crawler','stalker'].includes(c.type)||typeof B3!='undefined'&&B3[c.type])){fallen(c);continue}const q=")
# shop and bag
rep("p.gold<30||p.pots[i]>=2))}\nif(view=='trainer')","p.gold<30||p.pots[i]>=2));tpShop(m,el,done)}\nif(view=='trainer')")
rep("${p.pots[i]}/2</span>`).join('')+`<span class=\"coin\">","${p.pots[i]}/2</span>`).join('')+tpBag()+`<span class=\"coin\">")
# test chest: a quick boost
rep("const row=(k,label,fn)=>{add(`<b style=\"color:#4be37a\">","add('<b style=\"color:#4aa0ff\">Boost this hero for testing</b><br><small>Level 30, 5,000 gold and a full teleport book</small>',()=>{p.lv=Math.max(p.lv,30);p.xp=0;p.gold+=5000;Object.assign(tpOf(),{b:1,c:TPMAX});p.hp=maxHp();save();sfx('legend');testChest('Boosted to level '+p.lv+'.')});\nconst row=(k,label,fn)=>{add(`<b style=\"color:#4be37a\">")
rep("const BUILD='23 browser test'","const BUILD='37 world test copy'")
rep("<title>Gravewake</title>","<title>Gravewake test copy</title>")
rep('content="A phone action RPG','content="Test copy with a town portal and new areas. A phone action RPG')
css='''#veil{position:fixed;inset:0;background:#050406;opacity:0;pointer-events:none;transition:opacity .09s;z-index:6}#veil.on{opacity:1}
#tpBtn{position:fixed;display:none;right:248px;bottom:calc(14px + env(safe-area-inset-bottom));width:62px;height:62px;border-radius:50%;border:2px solid #4aa0ff;padding:0;align-items:center;justify-content:center;background:#08101f}#tpBtn img{height:48px;image-rendering:pixelated;pointer-events:none}#tpBtn span{position:absolute;right:-6px;bottom:-4px;min-width:22px;padding:0 5px;border-radius:10px;background:#0a1838;border:1.5px solid #4aa0ff;color:#d8f0ff;font:bold 13px/18px system-ui;text-align:center}#tpBtn.hot{box-shadow:0 0 16px #4aa0ff}@media(max-height:500px){#tpBtn{right:220px;width:58px;height:58px}#tpBtn img{height:42px}}body.front #tpBtn{display:none!important}
#atkBtn{overflow:hidden;position:fixed;display:none;right:170px;bottom:calc(14px + env(safe-area-inset-bottom));width:88px;height:88px;border-radius:50%;border:3px solid #ffd98a;padding:0;align-items:center;justify-content:center;background:radial-gradient(#8a3028,#3a1010 75%);box-shadow:0 3px 10px #000a;touch-action:none}#atkBtn canvas{position:absolute!important;inset:0!important;width:100%!important;height:100%!important;border-radius:50%;pointer-events:none}.wsub{font:600 20px 'Grenze Gotisch',serif;color:#ffe2a0;margin:8px 0 2px}.grid.g-back{background:none;border-color:#3a322c}.g-back .cell small{position:absolute;right:3px;bottom:1px;color:#ffe08a;font-size:11px}#c{transition:filter .9s}body.dead #c{filter:grayscale(1) brightness(.6)}body.dead #skills,body.dead #pots,body.dead #atkBtn,body.dead #roll,body.dead #tpBtn,body.dead #setBtn{opacity:.15;pointer-events:none}#deathBox{position:fixed;inset:0;display:none;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:6px;padding:16px;background:radial-gradient(#0a0a0c66,#050506d9);z-index:60;color:#d8d4cc;font:17px/1.45 Inter,system-ui,sans-serif}#deathBox.on{display:flex}#deathBox h1{font:700 clamp(38px,9vh,64px)/1 'Grenze Gotisch',serif;color:#a82a24;text-shadow:0 2px 10px #000;margin:0 0 6px}#deathBox p{margin:0;max-width:520px}#deathBox .by{font-size:24px;color:#efe8da}#deathBox .by b{color:#ff8a6a}#deathBox .sm{font-size:14px;color:#a8a49c;margin-top:4px}#deathBox button{margin-top:16px;min-height:50px;padding:0 28px;font:700 22px 'Grenze Gotisch',serif;color:#ffe9b8;background:#2a1a14;border:2px solid #b98a3a;border-radius:8px;cursor:pointer}#atkBtn.on{transform:scale(.93);background:radial-gradient(#c04a34,#5a1a14 75%)}#roll{right:268px!important}#tpBtn{right:268px!important;bottom:calc(86px + env(safe-area-inset-bottom))!important;width:62px!important;height:62px!important;background:#14100c!important;border:2px solid #b98a3a!important;box-shadow:0 2px 6px #0008!important}#tpBtn svg{width:70%;height:70%}#setBtn{right:181px!important;bottom:calc(112px + env(safe-area-inset-bottom))!important}@media(max-height:500px){#atkBtn{right:149px;width:76px;height:76px}#roll{right:234px!important}#tpBtn{right:234px!important;bottom:calc(80px + env(safe-area-inset-bottom))!important;width:58px!important;height:58px!important}#setBtn{right:156px!important;bottom:calc(98px + env(safe-area-inset-bottom))!important}}body.front #atkBtn{display:none!important}
#areaCard{position:fixed;left:50%;top:21%;transform:translateX(-50%);width:min(620px,86vw);text-align:center;pointer-events:none;opacity:0;transition:opacity .7s;z-index:3}#areaCard.on{opacity:1}#areaCard b{display:block;font:700 clamp(34px,6vw,58px)/1 'Grenze Gotisch',serif;color:#f0d59a;text-shadow:0 3px 0 #2a1808,0 0 18px #000,0 0 6px #000}#areaCard span{display:block;margin-top:8px;font:16px/1.35 system-ui;color:#efe6d2;text-shadow:0 1px 3px #000,0 0 8px #000}body.front #areaCard{display:none}
'''
i=src.index('</style>',src.index('#setBtn{'));src=src[:i]+css+open('skills.css').read()+open('items.css').read()+src[i:]
FN=lambda n:{'ang':'ang2'}.get(n,n)
for n in('sor','nec','bar','ang','fx','wing','mob'): js=js.replace('/*'+n.upper()+'J*/',open(f'fig/{FN(n)}.json').read()).replace('/*'+n.upper()+'I*/',b64(f'fig/{FN(n)}.webp','webp'))
GREAT=[k for k in ['varkhul','silith','ignar','morveth','maw','waker'] if os.path.exists(f'fig/g_{k}.json')] if MOB3 else [];print('great bosses in 3D:',GREAT)
js=js.replace('/*GREATJ*/',','.join(k+':'+open(f'fig/g_{k}.json').read() for k in GREAT)).replace('/*GREATI*/',''.join(f"FGI.g_{k}=IM('{b64(f'fig/g_{k}.webp','webp')}');" for k in GREAT))
if MOB3: js=js.replace('/*MINIJ*/',open('fig/mini.json').read()).replace('/*MINII*/',b64('fig/mini.webp','webp'))
js=js.replace('/*ICONS3*/',open('fig/icons3.json').read()).replace('/*ALCHJ*/',open('fig/alch.json').read()).replace('/*ALCHI*/',b64('fig/alch.webp','webp')).replace('/*ALSIGN*/',b64('fig/sign.webp','webp')).replace('/*ALFACE*/',b64('fig/alch_face.jpg','jpeg'))
js=js.replace('/*SKICONS2*/',open('fig/icons2.json').read()).replace('/*SUMJ*/',open('fig/sum.json').read()).replace('/*SUMI*/',b64('fig/sum.webp','webp')).replace('/*SKICONS*/',open('fig/icons.json').read()).replace('/*FISTI*/',b64('fig/fist.webp','webp'))
import numpy as _n
from PIL import Image as _I
for a,b in[('pal','pal'),('folk2','folk2')]+[(n,n) for n in('sor','nec','bar','ang2','fx','wing','mob')]+[(n,n) for n in(['mini','sum']+['g_'+k for k in GREAT] if MOB3 else [])]:
    A=_n.array(_I.open(f'fig/{a}.webp').convert('RGBA'))[...,3];J=json.load(open(f'fig/{b}.json'))
    for L in J.values():
        for r in L:
            for x0,y0,w0,h0,_,_ in r:
                q=A[y0:y0+h0,x0:x0+w0]
                if q.shape!=(h0,w0) or not(q[0].any() and q[-1].any() and q[:,0].any() and q[:,-1].any()): raise SystemExit(f'sheet {a} does not match its map')
js=js.replace('/*PALJ*/',open('fig/pal.json').read()).replace('/*FOLKJ*/',open('fig/folk2.json').read()).replace('/*PALI*/',b64('fig/pal.webp','webp')).replace('/*FOLKI*/',b64('fig/folk2.webp','webp')).replace('/*TPSHEET*/',b64('fig/tp.webp','webp'))
rep("const TOWN=IM(ART.town)","const TOWN=IM('"+b64('fig/town2.webp','webp')+"')")
rep("[1100,820],[950,880],[380,850],[280,700],","[1120,820],[1100,880],[900,945],[560,985],[340,925],[290,800],[290,745],")
rep("[430,690,475,860],[475,825,850,900],","[1032,592,1124,676],[1118,512,1264,656],[1118,655,1222,735],[1222,640,1266,716],[1262,540,1304,664],[1380,540,1424,700],[1384,690,1424,756],")
rep("const BOARD=[950,610]","const BOARD=[535,268]")
rep("folk(false);hero(100);folk(true);","folk(false);hero(86);folk(true);")
rep("if(!(a=='die'&&f==S.die[0])){f=solid3(","if(figHero(a,H,al,leap,dy)){if(slash>0&&slash<1&&C.range<100){x.translate(0,-H*.46-leap);x.scale(1,.72);x.rotate(p.swA||0);x.globalAlpha=(1-slash)*.8;x.strokeStyle='#fff3cc';x.lineCap='round';x.lineWidth=H*.07*(1-slash*.6);x.beginPath();x.arc(H*.1,0,H*.6,-1.15+slash*.7,-.35+slash*1.5);x.stroke()}x.restore();return}\nif(!(a=='die'&&f==S.die[0])){f=solid3(")
rep("const spr2=(","let spr2=(")
rep("f=q<.93?(cls=='Barbarian'?S.die[0]:S.run[0]):S.idle[0],Y=p.y+14","f=figRoll(q)||(q<.93?(cls=='Barbarian'?S.die[0]:S.run[0]):S.idle[0]),Y=p.y+14")
rep("put(s.x,s.y,s.l,.1+.05*(15-n)/5)","reapFig(s.x,s.y,H,k,bob,.1+.05*(15-n)/5)||put(s.x,s.y,s.l,.1+.05*(15-n)/5)")
rep("const L=b.arc>0;put(p.x,p.y,p.left,.97*k);const f=p.left?-1:1;for(const o of[-5,4])","const L=b.arc>0,fig3=reapFig(p.x,p.y,H,k,bob,.97*k);if(!fig3)put(p.x,p.y,p.left,.97*k);const f=p.left?-1:1;if(!fig3)for(const o of[-5,4])")
rep("/* paving */\n","hallMass(g,is,null);\n",src.count("/* paving */\n"))
rep("g.globalCompositeOperation='source-over';g.lineJoin='round';","g.globalCompositeOperation='source-over';poolLight(g,N);g.lineJoin='round';",src.count("g.globalCompositeOperation='source-over';g.lineJoin='round';"))
rep("poly([[-40,-3],[4,-3],[4,3],[-40,3]],'#4a2c14');","if(fxPic('axe',(a+o)/6.28319*16+4,0,0,.92)){x.restore();continue}poly([[-40,-3],[4,-3],[4,3],[-40,3]],'#4a2c14');")
rep("burst(e,C.c,crit?10:4,120);","burst(e,C.c,crit?10:4,120);if(crit)vShake(.1);{const kb=mod('kb');if(kb&&e.b!=2&&e.hp>0&&R()<kb/100){const a=Math.atan2(e.y-p.y,e.x-p.x),v=e.b?160:420;PUSHED.push({e,vx:Math.cos(a)*v,vy:Math.sin(a)*v,t:.16})}}")
rep("txt:Math.round(d),c:crit?'#ffd34d':'#fff',t:.5}","txt:Math.round(d)+(crit?'!':''),c:crit?'#ffd34d':'#fff',big:crit?1:0,t:crit?.7:.5}")
rep("gold:['% more gold',6,.6]}","gold:['% more gold',6,.6],kb:['% chance to knock back',7,.12]}")
rep("joy=null;keys={};WAY=null;MOUSE.down=false;sfx('portal');gate()}","joy=null;keys={};WAY=null;MOUSE.down=false;goZone(1)}")
rep("save();TRIAL=JSON.stringify({p,wave});enter(w)","save();TRIAL=safeJSON({p,wave});enter(w)",1)
js=js.replace("save();TRIAL=JSON.stringify({p,wave});enter(w)","save();TRIAL=safeJSON({p,wave});enter(w)")
rep("var TRIAL;","var TRIAL;\n/* a copy of the hero that can always be written down */\n/* only what belongs to the hero is written down: never a map, a picture or a big table */\nconst NOSAVE=(k,v)=>k=='map'||typeof v=='function'||v&&typeof v=='object'&&(v instanceof Node||ArrayBuffer.isView(v))?undefined:v;\nfunction safeJSON(o){try{return JSON.stringify(o,NOSAVE)}catch(e){console.warn('odd save',e);const up=[];return JSON.stringify(o,function(k,v){if(k=='map'||typeof v=='function')return;if(v&&typeof v=='object'){while(up.length&&up[up.length-1]!==this)up.pop();if(up.includes(v))return;up.push(v)}return v})}}")
rep(",[730,730,850,800]]","]")
rep("localStorage.setItem(saveKey,JSON.stringify({p,wave}))","localStorage.setItem(saveKey,safeJSON({p,wave}))")
# killers
rep("const hurt=(d,soft)=>{","let WHO=null;const hurt=(d,soft)=>{")
rep("h.hit=1;hurt(e.dmg*h.dm);","h.hit=1;WHO={e,dash:1};hurt(e.dmg*h.dm);")
rep("e.atk=.35;hurt(e.dmg)","e.atk=.35;WHO={e};hurt(e.dmg)")
rep("{hurt(h.dmg*dt,1);","{WHO=h;hurt(h.dmg*dt,1);")
rep("if(segD(p,h)<30)hurt(h.dmg)","if(segD(p,h)<30){WHO=h;hurt(h.dmg)}")
rep("if(D(p,h)<h.r)hurt(h.dmg);","if(D(p,h)<h.r){WHO=h;hurt(h.dmg)}")
rep("try{h.after()}","try{h.after();tagAll(h.by)}")
rep("b.t=0;hurt(b.dmg)","b.t=0;WHO=b;hurt(b.dmg)")
rep("if(p.dying>0){p.dying-=dt;if(p.dying<=0){","if(p.dying>0){p.dying-=dt;if(p.dying<=0&&!deathGo){p.dying=.001;deathScreen();return}if(p.dying<=0){deathGo=0;")
# packs
rep("const CROWD=w=>50+(115-50)*Math.min(1,(w-1)/17);","const CROWD=w=>1.15*(50+(115-50)*Math.min(1,(w-1)/17));")
rep("const mobs=en.filter(e=>!e.b);let pack=0,c=null,left=0;","const mobs=en.filter(e=>!e.b).map(e=>[R(),e]).sort((a,b)=>a[0]-b[0]).map(a=>a[1]),cs=[];let pack=0,c=null,left=0;")
rep("const spawnP=spawn;","const MONK=['walker','crawler','scrapper','cimp','stalker'];/* a pack is mostly one kind and stands together */\nconst spawnP=spawn;")
rep("left=7+(R()*6|0);","left=9+(R()*6|0);")
rep("&&Math.hypot(X-p.x,Y-p.y)>470)c={x:X,y:Y}}c=c||spotIn(520)}","&&Math.hypot(X-p.x,Y-p.y)>470&&(k>28||!cs.some(o=>Math.hypot(o.x-X,o.y-Y)<430)))c={x:X,y:Y}}c=c||spotIn(520);cs.push(c)}")
rep("const a=R()*7,d=30+R()*130,","const a=R()*7,d=16+Math.sqrt(R())*88,")
rep("e.gx=null;fix(e,e.s)}};\nconst thinkP","e.gx=null;fix(e,e.s);e.hx=c.x;e.hy=c.y}};\nconst thinkP")
rep("e.wa=R()<.5?null:R()*7}","e.wa=R()<.5?null:e.hx!=null&&Math.hypot(e.x-e.hx,e.y-e.hy)>190?Math.atan2(e.hy-e.y,e.hx-e.x):R()*7}")
rep("if(!f.done&&known(f)){","if(!f.done&&f.kind!='cache'&&known(f)){")
# clearer numbers and health bars
rep("else if(f.txt)x.fillText(f.txt,f.x,f.y-(.5-f.t)*40);","else if(f.txt){x.font=f.big?\"bold 28px system-ui\":\"bold 19px system-ui\";x.textAlign='center';x.lineWidth=4;x.strokeStyle='#120a08';x.lineJoin='round';const Y=f.y-(.5-f.t)*44;x.strokeText(f.txt,f.x,Y);x.fillText(f.txt,f.x,Y)}")
rep("x.fillStyle='#000a';x.fillRect(e.x-bw/2,base-e.ht-10,bw,4);x.fillStyle='#e0535c';x.fillRect(e.x-bw/2,base-e.ht-10,bw*Math.max(0,e.hp/e.max),4)","const u=Math.max(0,e.hp/e.max);if(!e.idle||u<1||e.b){x.fillStyle='#0b0708';x.fillRect(e.x-bw/2-2,base-e.ht-13,bw+4,9);x.fillStyle='#3a1216';x.fillRect(e.x-bw/2,base-e.ht-11,bw,5);x.fillStyle=u>.5?'#d8303a':u>.25?'#e8742a':'#f0c040';x.fillRect(e.x-bw/2,base-e.ht-11,bw*u,5);x.fillStyle='#ffffff40';x.fillRect(e.x-bw/2,base-e.ht-11,bw*u,1.5)}")
rep("sfx(['drop','magic','rare','legend'][it.rar])}}\n/* chance","sfx(it.set?'legend':['drop','magic','rare','legend'][it.rar])}}\n/* chance")
# merchant: sell everything, buy back the good things
rep("function inv(){run=0;","const PRIZE=i=>i.rar==3||!!i.set||!!i.uniq,soldOff=(it,g)=>{if(!PRIZE(it))return;p.back=p.back||[];p.back.unshift({it,g});p.back.length=Math.min(12,p.back.length)};let sureAll=0;\nfunction inv(){run=0;")
rep("const g=it.v*(it.rar+1);p.gold+=g;p.bag.splice(i,1);","const g=it.v*(it.rar+1);p.gold+=g;soldOff(it,g);p.bag.splice(i,1);")
rep("p.gold+=price;p.bag.splice(i,1);done('Sold.')","p.gold+=price;soldOff(it,price);p.bag.splice(i,1);done(PRIZE(it)?'Sold. You can buy it back above.':'Sold.')")
rep("tpShop(m,el,done)}\n","""tpShop(m,el,done);
{const n=p.bag.length,sum=p.bag.reduce((a,i)=>a+i.v*(i.rar+1),0),good=p.bag.filter(PRIZE).length,sure=sureAll&&performance.now()-sureAll<5000;el(m,'button','wide',!n?'Sell all: your bag is empty':sure?`Tap again to sell all, with ${good} legendary or set item${good==1?'':'s'}`:`Sell all ${n} item${n==1?'':'s'} in your bag for ${sum} gold`,()=>{if(good&&!sure){sureAll=performance.now();return inv()}sureAll=0;for(const i of p.bag){const g=i.v*(i.rar+1);p.gold+=g;soldOff(i,g)}p.bag=[];done('Sold '+n+' items for '+sum+' gold.')},!n);
if(p.back?.length){el(m,'div','wsub','Buy back');const g=el(m,'div','grid g-stock g-back');p.back.forEach((b,i)=>{const c=el(g,'button','cell',`<img src="${GEAR[b.it.s]}" alt="${nameOf(b.it)}"><small>${b.g}</small>`,()=>{if(p.bag.length>=BAG)return done('Your bag is full.');if(p.gold<b.g)return done(nameOf(b.it)+' costs '+b.g+' gold to buy back.');p.gold-=b.g;p.back.splice(i,1);p.bag.push(b.it);done('Bought back '+nameOf(b.it)+'.')});c.style.borderColor=colorOf(b.it);c.title=nameOf(b.it)})}}}
""")
rep("for(const m of mins){m.t-=dt;m.cd-=dt;","for(const m of mins){if(m.al)continue;m.t-=dt;m.cd-=dt;")
rep("for(const m of mins)if(Math.hypot(m.x-p.x,m.y-p.y)>420)","for(const m of mins)if(!m.al&&Math.hypot(m.x-p.x,m.y-p.y)>420)")
rep("const aim=e=>Math.atan2(p.y-e.y,p.x-e.x);","let AIMF=e=>Math.atan2(p.y-e.y,p.x-e.x);const aim=e=>AIMF(e);")
rep("'Frost Nova is twice as wide','Lightning jumps 6 more times','Blink explodes on arrival'","'Blizzard is far wider','Chain Lightning jumps 6 more times','Teleport explodes on arrival'")
rep("'Leap Slam shockwave is huge','War Cry heals half your life','Earth Splitter cracks 3 ways'","'Leap shockwave is huge','War Horn heals half your life','Earthsplitter cracks 3 ways'")
rep("'Command twice the skeletons','Corpse Burst is far wider','Bone Spear fires 3 spears','Wither also freezes'","'Command twice the skeletons and hounds','Corpse Explosion is far wider','Bone Spear fires 3 spears','Weaken also freezes'")
rep("${CL[h.cls].sk.map((k,i)=>`<div><i data-i=\"${i}\"></i><span><b>${k[0]}</b>${SKINFO[h.cls][i]}<small>${k[1]?k[1]+' '+CL[h.cls].res:'Free'}, ${k[2]}s cooldown</small></span></div>`).join('')}","${SKT[h.cls].flatMap(b=>[b[2][0],b[2][4]]).filter((k,i)=>i!=4).slice(0,4).map(k=>`<div><i data-k=\"${k}\"></i><span><b>${SKD[k].n}</b>${SKD[k].t}</span></div>`).join('')}")
rep("m.querySelectorAll('.skl i').forEach(e=>e.style.backgroundImage=`url(${SKPIC[h.cls][e.dataset.i]})`)","m.querySelectorAll('.skl i').forEach(e=>e.style.backgroundImage=`url(${skPic(e.dataset.k)})`)")
rep("x.save();x.translate(757,505);x.globalCompositeOperation='lighter';x.fillStyle='#2060ff30';","return;x.save();x.translate(757,505);x.globalCompositeOperation='lighter';x.fillStyle='#2060ff30';")
rep("function draw(){const d=devicePixelRatio||1,","function draw(){const d=DPR(),")
rep("if(practice){reset0();town('Practice fight won.')}else if(bossKind(wave)","if(practice)practiceWon();else if(bossKind(wave)")
rep("}else if(open&&(RM.grid?","}else if(open&&!practice&&(RM.grid?")
rep("const points=()=>p.lv-1","const points=()=>typeof SKT!='undefined'&&SKT[cls]&&p.st?skPoints():p.lv-1")
rep("if(view=='trainer'){el(","if(view=='trainer'&&typeof SKT!='undefined'&&SKT[cls])skTrainer(m,el,done);else if(view=='trainer'){el(")
import re as _r
_m=_r.search(r"if\(p\.hp<=0\|\|HEAVEN[^;]*;p\.hp-=(.*?);if\(!soft\)",src);src=src[:_m.start(1)]+'SOAK('+_m.group(1)+')'+src[_m.end(1):]
rep("sk:[['Hammer Orbit',30,7],['Shield Charge',15,4],['Consecrate',30,9],['Judgment',25,5]],leg:['Twice as many hammers','Shield Charge stuns'","sk:[['Blessed Hammer',9,.8],['Charge',15,4],['Consecrate',28,9],['Judgment',25,5]],leg:['Twice as many Blessed Hammers','Charge stuns'")
rep("boom(at,cls=='Necromancer'?'soul':'ice',44,0,.28)","boom(at,s.kind=='holy'?'holy':cls=='Necromancer'?'soul':'ice',44,0,.28)")
rep("p.gold+=d.gold;p.xp+=d.xp;p.bag.push(it);","p.gold+=d.gold;p.xp+=d.xp;p.bag.push(it);p.qn=(p.qn||0)+1;const pt=q.id=='big'||p.qn%3==0;if(pt)p.bonus=(p.bonus||0)+1;")
rep("questBoard(`Paid. You got: ${nameOf(it)}.`)","questBoard(`Paid. You got: ${nameOf(it)}${pt?' and a bonus skill point':''}.`)")
rep("Finish a job, then claim your pay here.","Finish a job, then claim your pay here. Every third job, and every great boss, also pays a skill point.")
rep("trainer=()=>openInv('trainer','Spend gold to make your skills stronger.')","trainer=()=>openInv('trainer',SKT[cls]?'You earn a skill point every level. I can also give your points back.':'Spend gold to make your skills stronger.')")
rep("Paladin:['Holy hammers circle and strike'","Paladin:['Holy hammers spiral out from you'")
rep("if(d.got){delete d.mine;delete d.hold}","if(d.got)for(const k of['mine','hold','map','gx','gy','x','y','lx','ly','pile'])delete d[k]")
rep("localStorage.setItem('gw_shared',JSON.stringify(v))","localStorage.setItem('gw_shared',safeJSON(v))")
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
# ---- charms, uniques, worked gear, the alchemist
rep("setE(E,'Gravewarden')>=2?.2:0","setE(E,'Gravewarden')>=2?.12:0");rep("ownSet(E)>=2?.2:0","ownSet(E)>=2?.12:0");rep("bigSet(E)>=2?.25:0","bigSet(E)>=2?.15:0")
rep("setE(E,'Gravewarden')>=3?.3:0","setE(E,'Gravewarden')>=3?.15:0");rep("ownSet(E)>=3?.25:0","ownSet(E)>=3?.15:0");rep("bigSet(E)>=4?.4:0","bigSet(E)>=4?.22:0")
rep("ownSet(E)>=2?.15:0","ownSet(E)>=2?.1:0");rep("bigSet(E)>=6?.2:0","bigSet(E)>=6?.12:0")
rep("two:'15% faster cooldowns'","two:'10% faster cooldowns'",2);rep("three:'+25% damage'","three:'+15% damage'",4);rep("two:'+20% max health'","two:'+12% max health'",3);rep("two:'+25% max health'","two:'+15% max health'",4);rep("four:'+40% damage'","four:'+22% damage'",4);rep("six:'20% faster cooldowns'","six:'12% faster cooldowns'",4);rep("three:'+30% damage'","three:'+15% damage'")
rep("it.v=Math.round(it.v*1.12)","it.v=Math.round(it.v*1.06)");rep("(S.cl?1.12:1)","(S.cl?1.06:1)")
rep("function enrich(it){const n=","function enrich(it){let n=");rep("break}}\nif(n){const keys","break}}\nif(it.set)n=2;if(n){const keys")
rep("modE=(E,k)=>E.reduce((a,i)=>a+(i?.mods?.[k]||0),0)","modE=(E,k)=>E.reduce((a,i)=>a+(i?.mods?.[k]||0),0)+(E.nc?0:charmMod(k))")
rep("kb:['% chance to knock back',7,.12]","kb:['% chance to knock back',7,.12],res:['% magic resist',3,.2]")
rep("['Gold found',100+m('gold'),'%']]}","['Gold found',100+m('gold'),'%'],['Magic resist',Math.min(60,m('res')),'%']]}")
rep("const none=NOEQ(),A=statsWith(p.eq)","const none=Object.assign(NOEQ(),{nc:1}),A=statsWith(p.eq)")
rep("row('Health regained','Health a second',' a second'),","row('Magic resist','Magic resist','%','Less damage from spells, shots, fire and poison'),row('Health regained','Health a second',' a second'),")
rep('"Items" is what you are wearing.','"Items" is what you are wearing and the charms in your bag.')
rep("hurt(h.dmg*dt,1)","hurt(h.dmg*dt*RESF(),1)");rep("hurt(h.dmg)","hurt(h.dmg*RESF())",2);rep("hurt(b.dmg)","hurt(b.dmg*RESF())")
js0="function RESF(){return 1-Math.min(60,mod('res'))/100}\n"
rep("function hazards(dt){",js0+"function hazards(dt){")
rep("colorOf=i=>i.set?'#4be37a':RC[i.rar]","colorOf=i=>i.uniq?UCOL:i.set?'#4be37a':i.mw>3?'#bfeaff':RC[i.rar]")
rep("nameOf=i=>i.set?","nameOf=i=>i.uniq?UNQ[i.uniq].n:i.ch?chName(i):i.mw?MWN[i.mw]+' '+SL[i.s]:i.set?")
rep("const score=i=>i?i.v","const score=i=>i?.ch?-1:i?i.v");rep("+(i.rar==3?6:0)","+(i.uniq?8:i.rar==3?6:0)")
rep("const pow=i=>i&&i.rar==3?","const pow=i=>i&&i.rar==3&&i.cl?");rep("${i.rar==3?`<br>${i.cl}:","${ucWords(i)}${i.rar==3&&i.cl?`<br>${i.cl}:")
rep("const desc=i=>`","const desc=i=>i.ch?chDesc(i):`")
rep(":i.set?'#4be37a':['#e8e8e8','#4f94ff','#ffd83d','#ff8a1a'][i.rar]",":i.uniq?UCOL:i.set?'#4be37a':['#e8e8e8','#4f94ff','#ffd83d','#ff8a1a'][i.rar]")
rep("const im=GI[pot?8+i.pot:i.s];","const im=pot?GI[8+i.pot]:imgOf(i);")
rep('`<img src="${GEAR[it.s]}" alt="${nameOf(it)}">${it.plus','`<img src="${picOf(it)}" alt="${nameOf(it)}">${it.plus');rep("g.src=GEAR[it.s]","g.src=picOf(it)");rep('<img src="${GEAR[b.it.s]}"','<img src="${picOf(b.it)}"');rep('<img class="ic" src="${GEAR[it.s]}" alt="">','<img class="ic" src="${picOf(it)}" alt="">')
rep("</b>${score(it)>score(p.eq[slotFor(it)])","</b>${!it.ch&&score(it)>score(p.eq[slotFor(it)])");rep('${nameOf(it)} +${it.v}</b>','${nameOf(it)}${it.ch?"":" +"+it.v}</b>')
rep("el(g,'button','cell'+(sel&&","el(g,'button','cell'+(it?.ch>1&&key=='bag'?' z'+it.ch:'')+(sel&&")
rep("for(let i=0;i<n;i++){const c=cell(g,list[i],key,i);","if(key=='bag')n=Math.max(list.length,list.length+BAG-bagUse());for(let i=0;i<n;i++){const c=cell(g,list[i],key,i);")
rep("<span>${p.bag.length}/${BAG}</span>","<span>${bagUse()}/${BAG}</span>");rep("<p>Bag ${p.bag.length}/${BAG}</p>","<p>Bag ${bagUse()}/${BAG}</p>")
rep("p.bag.sort((a,b)=>b.rar-a.rar","p.bag.sort((a,b)=>(a.ch||0)-(b.ch||0)||b.rar-a.rar")
rep("if(k=='bag'&&view!='stash'&&view!='merchant')return move(k,i,'eq');","if(k=='bag'&&view!='stash'&&view!='merchant'&&view!='alch'&&!it.ch)return move(k,i,'eq');")
rep("if(view=='merchant'&&k=='bag'){if(it.rar==3)","if(view=='merchant'&&k=='bag'){if(it.rar==3||it.ch)")
rep("if(view=='stash'&&k=='box'){if(p.bag.length>=BAG)","if(view=='stash'&&k=='box'){if(!hasRoom(it))")
rep("if(to=='eq'){if(it.cl","if(to=='eq'){if(it.ch)return done('A charm works from your bag. There is no need to wear it.');if(it.cl")
rep("if(dst.length>=(to=='bag'?BAG:30))return done('No room there.')","if(to=='bag'?!hasRoom(it):dst.length>=30)return done('No room there.')")
rep("if(k=='bag'){act('Equip',","if(k=='bag'){if(!it.ch&&view!='smith'&&view!='alch')act('Equip',")
rep("box.innerHTML=k=='eq'?`<div><small>Wearing</small><br>${desc(it)}</div>`:compare(it);","box.innerHTML=k=='eq'||(view=='smith'||view=='alch')&&!it.ch?`<div>${k=='eq'?'<small>Wearing</small><br>':''}${desc(it)}</div>`:compare(it);")
rep("done('Unequipped.')},p.bag.length>=BAG)","done('Unequipped.')},!hasRoom(it))");rep("done('Taken.')}},p.bag.length>=BAG)","done('Taken.')}},!hasRoom(it))");rep("p.gold<price*8||p.bag.length>=BAG)","p.gold<price*8||!hasRoom(it))")
rep("()=>{if(p.bag.length>=BAG)return done('Your bag is full.');if(p.gold<b.g)","()=>{if(!hasRoom(b.it))return done('Your bag is full.');if(p.gold<b.g)")
rep("else if(p.bag.length<BAG)","else if(hasRoom(d))",3)
rep("{const n=p.bag.length,sum=p.bag.reduce(","{const SA=p.bag.filter(i=>!i.ch),n=SA.length,sum=SA.reduce(");rep("good=p.bag.filter(PRIZE)","good=SA.filter(PRIZE)");rep("`Tap again to sell all, with ${good} legendary or set item","`Tap again to sell all, with ${good} legendary, unique or set item");rep("'Sell all: your bag is empty'","'Sell all: nothing to sell'");rep("in your bag for ${sum} gold`","for ${sum} gold. Charms stay`");rep("for(const i of p.bag){const g=i.v*(i.rar+1);p.gold+=g;soldOff(i,g)}p.bag=[];","for(const i of SA){const g=i.v*(i.rar+1);p.gold+=g;soldOff(i,g)}p.bag=p.bag.filter(i=>i.ch);")
rep("const PRIZE=i=>i.rar==3||","const PRIZE=i=>i.rar==3||i.mw>1||i.ch>1||")
rep("p.stock=[0,1,2].map(()=>item({x:0,y:0,b:3}))","p.stock=[0,1,2].map(()=>item({x:0,y:0,b:3})).concat(R()<.6?[charm()]:[])")
rep("<b>Send everything in my bag</b>',()=>send([...p.bag]),!p.bag.length)","<b>Send everything but my charms</b>',()=>send(p.bag.filter(i=>!i.ch)),!p.bag.some(i=>!i.ch))")
rep("stash:'Stash',bag:'Inventory'}[view]","stash:'Stash',bag:'Inventory',alch:'Alchemist'}[view]")
rep("if(view=='trainer'&&typeof SKT!='undefined'&&SKT[cls])","if(view=='alch')alchPane(m,el,done);if(view=='smith')el(m,'div','matw',matRow());\nif(view=='trainer'&&typeof SKT!='undefined'&&SKT[cls])")
rep("if(view=='smith'&&(k=='eq'||k=='bag')&&it.s<2)","if(view=='alch')alchCard(it,k,i,act,(t,keep)=>{if(!keep)return done(t);info=t;save();inv()},sel);if(view=='smith'&&(k=='eq'||k=='bag')&&mwOk(it))mwCard(box,it,act,t=>{sel={k,i};info=t;save();inv()});if(view=='smith'&&(k=='eq'||k=='bag')&&it.s<2)")
rep("'Sharpen your weapon or armor with gold.'","'Sharpen your weapon or armor with gold, or tap a plain white item to work it into something fine.'")
rep("const save=()=>{if(TRIAL)return;","const save=()=>{if(TRIAL)return;if(typeof lendSync=='function')lendSync();")
rep("gearSk=id=>p.eq.reduce((a,i)=>a+(i?.sk&&(i.sk.k==id||i.sk.k=='all'&&(!i.sk.c||i.sk.c==cls))?i.sk.n:0),0),skRank=id=>{const b=skBase(id);return b?b+gearSk(id):0}","gearSk=id=>gearSkN(id),skRank=id=>{const b=skBase(id);return b?b+gearSk(id):lent(id)?gearSk(id):0}")
src=src.replace("p.bag.length>=BAG","bagUse()>=BAG").replace("p.bag.length+","bagUse()+")
# drop the outer wrapper that a reader of the page adds
j=src.index('<!doctype html>\n<html lang="en">');src=src[j:];k=src.index('</script></body></html>',src.index('function tpShop'));src=src[:k]+'</script></body></html>\n'
open('build/index.html','w',encoding='utf8').write(src);print(len(src))
