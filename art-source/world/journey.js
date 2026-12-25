
/* =====================================================================
   THE JOURNEY: one walkable world. Every wave is a place on the road from
   town to the end. A hero keeps one world for good: each place is made from
   the hero's own seed, so it looks the same every time you come back.
   Within one sitting the monsters you killed stay dead.
   ===================================================================== */
const ZS=new Map(),WPW=[5,10,14,19,24,28,35,42,47],OLDWP=[10,20,25,30,38,45,60,69,75],LASTW=48,bossBefore=w=>BOSSW.filter(b=>b<=w&&b<48).pop()||0;
const wd=()=>p.world||(p.world={seed:Math.random()*4294967296>>>0,wps:[],deep:0});
const seeded=n=>{let a=n>>>0;return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
const placeName=w=>w>=LASTW?'The Gate of Hell':(w<=WOODS?ACTS[5]:areaOf(w)?ACTS[areaOf(w).act]:ACTS[6]).n;
const areaTitle=w=>w>=25&&w<=28?'The Buried Forge':w>=43&&w<LASTW?'Hell':placeName(w).replace(/^(?!The )/,'The ');
const bossWave=w=>bossKind(w)>0;
let TRAVEL=false,moving=false;
const veil=document.createElement('div');veil.id='veil';document.body.append(veil);
/* keep what happened in a place */
function keepZone(o){const Z=LIVE.get(o.wave);if(Z&&Z.RM===o.RM){Z.en=o.en.filter(e=>e.hp>0);Z.drops=o.drops;Z.corpses=o.corpses;Z.CHEST=o.CHEST}else ZS.set(o.wave,{hero:saveKey,en:o.en.filter(e=>e.hp>0),drops:o.drops,corpses:o.corpses,CHEST:o.CHEST,finds:o.RM.finds,seen:o.RM.seen,total:o.RM.total,q:o.RM.qdone,boss:o.RM.bossDone})}
const keepHere=()=>{if(WORLD&&RM&&!inTown)keepZone({wave,en,drops,corpses,CHEST,RM})};
/* a door between two different places: a blink, not a loading screen, because the next place is ready */
function fade(f){if(moving)return;moving=true;run=0;joy=null;keys={};noWay();MOUSE.down=false;veil.className='on';setTimeout(()=>{try{f()}catch(e){oops(e);try{f()}catch(e2){oops(e2);try{town('Something went wrong on the way, so you are safe in town.')}catch(e3){}run=1}}finally{requestAnimationFrame(()=>{veil.className='';moving=false})}},110)}

/* ---------- places are made ahead of time, a little every frame ---------- */
const LIVE=new Map();let PREP=false,GHOST=0;
const isArena=w=>bossKind(w)==2,seamless=w=>w>=1&&w<LASTW&&!isArena(w)&&!isArena(w+1)&&areaTitle(w)==areaTitle(w+1);
/* called while a map is being made: open the way through to the map north and south of it */
function seams(){RM.seamS=seamless(wave-1);RM.seamN=seamless(wave);const d=RM.door,i=Math.floor(d.x/TS),B=RM.nave?.base,set=(j,a)=>{const n=j*GC+i+a;RM.grid[n]=1;RM.soft[n]=1;if(B)B[n]=1};RM.gate={x:d.x,y:d.y};
if(RM.seamN){for(let j=0;j<=Math.floor((RM.top+30)/TS)&&j<GR;j++)for(let a=-1;a<=1;a++)set(j,a);RM.door={x:(i+.5)*TS,y:26}}
if(RM.back?.south){const k=Math.floor(RM.back.x/TS);if(RM.seamS)for(let j=GR-6;j<GR;j++)for(let a=-1;a<=1;a++){const n=j*GC+k+a;RM.grid[n]=1;RM.soft[n]=1;if(B)B[n]=1}}}
/* run something as if another place were the current one */
function inZone(Z,f,ox=0,oy=0){const k=[RM,en,drops,corpses,CHEST,zones,wave,open,eb,hz,mins,sh,ROCK,SPK,AN,AREA];RM=Z.RM;en=Z.en;drops=Z.drops;corpses=Z.corpses;CHEST=Z.CHEST;zones=[];wave=Z.w;open=!Z.en.some(e=>e.b&&!e.lair&&!e.sum&&e.hp>0);eb=[];hz=[];mins=[];sh=[];ROCK=[];SPK=[];AN=[];AREA=RM.area;p.x-=ox;p.y-=oy;GHOST++;
try{return f()}finally{GHOST--;p.x+=ox;p.y+=oy;[RM,en,drops,corpses,CHEST,zones,wave,open,eb,hz,mins,sh,ROCK,SPK,AN,AREA]=k}}
function makeZone(w){const Z={w,hero:saveKey,rng:seeded(wd().seed+w*7919),en:[],drops:[],corpses:[],CHEST:null},k=[RM,en,drops,corpses,CHEST,zones,wave,open,eb,hz,mins,sh,fx,ROCK,SPK,AN,AREA,glide,msg,msgT,WORLD,practice,FL],P0={...p},G0=[RNG,PREP];
PREP=true;WORLD=true;practice=false;FL=null;wave=w;mins=[];AREA=null;RNG=Z.rng;try{spawn();Z.RM=RM;Z.en=en;Z.at={x:p.x,y:p.y};
if(!RM.back){const s=Z.at;RM.back={x:s.x,y:s.y+46};if(blocked(RM.back))RM.back={...s};RM.back.dn=1}if(WPW.includes(w))RM.wp=wpSpot()}finally{[RNG,PREP]=G0;[RM,en,drops,corpses,CHEST,zones,wave,open,eb,hz,mins,sh,fx,ROCK,SPK,AN,AREA,glide,msg,msgT,WORLD,practice,FL]=k;for(const q in p)if(!(q in P0))delete p[q];const m=p.map;Object.assign(p,P0);p.map=m}
Z.RM.nb={};if(!Z.RM.job)Z.ready=true;
const o=ZS.get(w);if(o&&o.hero==saveKey){Z.en=o.en;Z.drops=o.drops;Z.corpses=o.corpses;for(const e of Z.en){e.map=Z.RM}if(o.finds)Z.RM.finds=o.finds;Z.RM.total=o.total;Z.RM.qdone=o.q;Z.RM.bossDone=o.boss;Z.oldSeen=o.seen}
LIVE.set(w,Z);const n=LIVE.get(w+1),s=LIVE.get(w-1);if(n)link(Z,n);if(s)link(s,Z);return Z}
/* where the northern map lies, measured from the southern one */
function link(A,B){if(!seamless(A.w)||!B.RM.back?.south)return;const ox=A.RM.door.x-B.RM.back.x,oy=-A.RM.h;A.RM.nb.n={Z:B,ox,oy};B.RM.nb.s={Z:A,ox:-ox,oy:A.RM.h}}
/* paint a place for so many milliseconds */
function work(Z,ms){if(Z.ready)return;const k=[RM,wave,RNG,AREA],t=performance.now();RM=Z.RM;wave=Z.w;RNG=Z.rng;AREA=RM.area;const b0=RM.bg;try{do{if(Z.RM.job.next().done){Z.ready=true;Z.RM.job=null;clearWp(Z);break}}while(performance.now()-t<ms)}finally{[RM,wave,RNG,AREA]=k}if(Z.ready&&Z.CHEST)Z.CHEST.bg=Z.RM.bg}
const ready=w=>{const Z=LIVE.get(w)||makeZone(w);work(Z,1e9);return Z};
function dropZone(w){const Z=LIVE.get(w);if(!Z)return;ZS.set(w,{hero:Z.hero,en:Z.en.filter(e=>e.hp>0),drops:Z.drops,corpses:[],finds:Z.RM.finds,seen:Z.RM.seen,total:Z.RM.total,q:Z.RM.qdone,boss:Z.RM.bossDone});if(TPR&&TPR.map===Z.RM&&!HOLD){if(!TPR.free)tpRefund();TPR=null}for(const q of LIVE.values()){if(q.RM.nb.n?.Z===Z)delete q.RM.nb.n;if(q.RM.nb.s?.Z===Z)delete q.RM.nb.s}LIVE.delete(w);const R0=Z.RM;setTimeout(()=>{if(R0!==RM&&!(HOLD&&HOLD.RM===R0)){for(const c of[R0.bg,R0.mini])if(c&&c.width)c.width=c.height=0}},400)}
/* every frame: get the neighbours ready, nearest need first */
let zoneAge=0;function tend(dt){zoneAge+=dt;for(const[w,Z]of LIVE)if(Z.hero!=saveKey)LIVE.delete(w);if(inTown){if(!HOLD&&p.x>1000&&zoneAge>.6)work(LIVE.get(1)||makeZone(1),6);return}if(!WORLD||zoneAge<.8)return;
for(const w of[...LIVE.keys()])if(Math.abs(w-wave)>1)dropZone(w);
const want=[];if(wave<LASTW)want.push(wave+1);if(wave>1)want.push(wave-1);if(RM.seamS&&p.y>RM.h-1500)want.reverse();
for(const w of want){const Z=LIVE.get(w);if(!Z){makeZone(w);return}if(!Z.ready){const near2=w>wave?RM.seamN&&p.y<1500:RM.seamS&&p.y>RM.h-1500;work(Z,near2?11:5);return}}}
const viewH=()=>innerHeight/2/Math.max(.65,Math.min(1,innerHeight/520))+270;
/* never let him see or step on ground that is not there yet */
function mustHave(){if(!WORLD||inTown)return;if(RM.seamN&&p.y<viewH()&&!RM.nb.n?.Z.ready)ready(wave+1);if(RM.seamS&&p.y>RM.h-viewH()&&!RM.nb.s?.Z.ready)ready(wave-1)}
const nbs=()=>{const o=[];if(!WORLD||inTown||GHOST||!RM.nb)return o;const n=RM.nb.n,s=RM.nb.s;if(n?.Z.ready&&p.y<viewH())o.push(n);if(s?.Z.ready&&p.y>RM.h-viewH())o.push(s);return o};
/* make a place the current one */
function wear(Z){RM=Z.RM;en=Z.en;drops=Z.drops;corpses=Z.corpses;CHEST=Z.CHEST;wave=Z.w;AREA=RM.area;WORLD=true;inTown=false;practice=false;FL=null;zoneAge=0;p.map=RM;Z.seen=1}
function firstLook(Z){if(!RM.grid)return;reveal();if(Z.oldSeen){RM.seen.set(Z.oldSeen);Z.oldSeen=null;RM.fogAt=null}}
function arrive(w,how){const fresh=!WORLD,Z=ready(w),w0=wd();if(fresh){reset0();Object.assign(p,{hp:maxHp(),r:cls=='Barbarian'?40:100,atk:0,buff:0,spin:0,ham:0});p.stock=null;p.dying=p.atkT=p.castT=p.hurtT=0}else clearFx();
wear(Z);eb=[];hz=[];sh=[];fx=[];zones=[];open=true;p.x=Z.at.x;p.y=Z.at.y;p.root=p.slow=0;
if(how=='back'){const d=RM.grid?RM.gate:{x:RM.w/2,y:70};p.x=d.x;p.y=d.y+(RM.grid?74:80)}else if(how=='wp'&&RM.wp){p.x=RM.wp.x;p.y=RM.wp.y+44}else if(RM.back.south){p.x=RM.back.x;p.y=RM.back.y-86}else if(RM.grid){p.x=RM.back.x;p.y=RM.back.y+60}
p.gx=null;fix(p,14);for(const m of mins){m.x=p.x;m.y=p.y;m.gx=null}RM.arm=0;firstLook(Z);w0.deep=Math.max(w0.deep,w);run=1;$('menu').style.display='none';areaCard.className='';if(how=='fwd'||how=='wp'){if(STORY[w])showCard();else say(bossWave(w)&&en.some(e=>e.b)?NAMES[en.find(e=>e.b).type]:areaTitle(w)+', wave '+w)}save()}
/* walking over the line: nothing on screen moves, only the numbers underneath change */
function cross(nb){const old=RM,{Z,ox,oy}=nb;const me=LIVE.get(wave),come=en.filter(e=>e.hp>0&&!e.b&&!e.idle&&D(e,p)<1100);me.en=en.filter(e=>!come.includes(e));me.drops=drops;me.corpses=corpses;me.CHEST=CHEST;
const mv=o=>{if(!o||o.x==null)return;o.x-=ox;o.y-=oy;if(o.x2!=null){o.x2-=ox;o.y2-=oy}if(o.gx!=null){o.gx-=ox;o.gy-=oy}if(o.lx!=null){o.lx-=ox;o.ly-=oy}if(o.map===old)o.map=Z.RM},done=new Set(),each=L=>{for(const o of L||[])if(o&&!done.has(o)){done.add(o);mv(o)}},one=o=>{if(o&&!done.has(o)){done.add(o);if(o.x!=null)mv(o);else if(o.map===old)o.map=Z.RM}};
each(come);each(mins);for(const L of[eb,hz,sh,fx,zones,AN,ROCK,SPK,ZN,FLY])each(L);each(p.ghosts);one(glide);one(STORM);if(STORM){each(STORM.pits);one(STORM.last)}one(ANGEL);one(HEAVEN);one(ANC);one(DEATH);one(p);
if(WAY){WAY.map=Z.RM;const w=new Set([...WAY.pts,WAY.to]);w.forEach(o=>{o.x-=ox;o.y-=oy});WAY.x-=ox;WAY.y-=oy}if(tpTap)tpTap=null;wpGo=0;
wear(Z);en.push(...come);VMAP=RM;flow=null;firstLook(Z);for(const o of come){o.pack=-1}wd().deep=Math.max(wd().deep,wave);bank(1);say(bossWave(wave)&&en.some(e=>e.b)?NAMES[en.find(e=>e.b).type]:areaTitle(wave)+', wave '+wave);RM.arm=1}
function goZone(w,how='fwd'){fade(()=>{keepHere();if(!inTown&&!practice)bank(1);arrive(w,how)})}
function walkHome(note,at){fade(()=>{keepHere();bank(1);if(at)tpos={x:at[0],y:at[1]};reset0();town(note)})}
/* where the waypoint lies: open ground all round it, close to where you come in, nothing in front of it */
function wpSpot(){if(!RM.grid){const s={x:p.x,y:p.y};for(const r of[150,120,190,90])for(const a of[Math.PI,0,Math.PI+.5,-.5,Math.PI-.5,.5,-1.57]){const o={x:s.x+Math.cos(a)*r,y:s.y+Math.sin(a)*r*.8};if(!blocked({x:o.x-60,y:o.y})&&!blocked({x:o.x+60,y:o.y})&&!blocked({x:o.x,y:o.y+40}))return o}return{x:s.x,y:s.y-60}}
const R0=RM.rooms[0],c={x:(R0.i+.5)*TS,y:(R0.j+.5)*TS};let best=null,bs=-1e9;for(let j=-6;j<=6;j++)for(let i=-10;i<=10;i++){const X=c.x+i*TS,Y=c.y+j*TS,o={x:X,y:Y};if(!onFloor(X,Y)||Math.hypot(X-RM.chest.x,Y-RM.chest.y)<130||Math.hypot(X-RM.back.x,Y-RM.back.y)<170)continue;let n=0;for(const[a,b]of[[-95,0],[95,0],[0,-60],[-70,-40],[70,-40],[-70,45],[70,45],[0,60],[0,110],[0,160],[-60,110],[60,110]])if(onFloor(X+a,Y+b))n++;const q=n*100-Math.hypot(X-c.x,Y-c.y)*.35;if(q>bs){bs=q;best=o}}return best||c}
/* whatever still leans over it is moved out of the way */
function clearWp(Z){const R0=Z.RM,w=R0.wp;if(!w||!R0.props)return;R0.props=R0.props.filter(o=>{const q=sprOf(o.k)[1],W=q[2]*WZ*(o.z||1)/2,H=q[3]*WZ*(o.z||1);const hit=Math.abs(o.x-w.x)<W+78&&o.y>w.y-34&&o.y-H<w.y+44;if(hit){for(let b=-1;b<=0;b++)for(let a=-1;a<=1;a++){const i=Math.floor(o.x/TS)+a,j=Math.floor((o.y-14)/TS)+b,n=j*GC+i;if(Math.hypot((i+.5)*TS-w.x,(j+.5)*TS-w.y)<150&&R0.grid[n]==0){R0.grid[n]=1;R0.soft[n]=1;if(R0.wood?.low)R0.wood.low[n]=0;if(R0.nave)R0.nave.low[n]=0}}}return!hit})}
/* the map makers: come in from the south, leave to the north */
const southWay=(g,soft,i,j)=>{for(let y=j;y<GR-2;y++)for(let a=-1;a<=1;a++){g[y*GC+i+a]=1;if(soft)soft[y*GC+i+a]=1}};
/* every step in the world */
{const u0=update;update=function(dt){if(p&&run&&!moving){tend(dt);mustHave()}if(WORLD&&!inTown){RM.lost=p.dying>0;if(RM.lost)keepHere()}u0(dt);if(!run||moving||!p)return;
if(inTown)return;
if(!WORLD||p.dying>0||p.hp<=0)return;
const boss=bossWave(wave)&&en.find(e=>e.b&&!e.lair&&!e.sum),n=leftToKill();pass=!boss||FASTX()>1;open=pass;RM.lock=!pass&&RM.seamN?RM.top:0;
if(RM.seamN&&pass&&p.y<-24&&RM.nb.n)return cross(RM.nb.n);if(RM.seamS&&p.y>RM.h+24&&RM.nb.s)return cross(RM.nb.s);if(!pass&&RM.seamN&&Math.hypot(p.x-RM.gate.x,p.y-RM.gate.y)<80&&msgT<=0)say('Defeat '+NAMES[boss.type]+' to pass');
if(bossWave(wave)&&!boss&&!RM.bossDone){RM.bossDone=1;p.best=Math.max(p.best,Math.min(wave,47));p.hp=Math.min(maxHp(),p.hp+maxHp()*.25);if(!RM.qdone){RM.qdone=1;questEvent('clear')}say(wave==LASTW?'It is over. Walk out, the town is safe':'The way on is open');save()}
if(!RM.qdone&&RM.total&&n<=doorAt()){RM.qdone=1;p.hp=Math.min(maxHp(),p.hp+maxHp()*.25);questEvent('clear')}
const dn=RM.grid?Math.hypot(p.x-RM.door.x,p.y-RM.door.y):p.y<90&&Math.abs(p.x-RM.w/2)<50?0:999,db=Math.hypot(p.x-RM.back.x,p.y-RM.back.y);
if(db>43.5)RM.arm=1;
if(RM.wp){const w=RM.wp,d=Math.hypot(p.x-w.x,p.y-w.y);if(d<64&&!wd().wps.includes(wave)){wd().wps.push(wave);bank(1);sfx('legend');anim('flash2',{x:w.x,y:w.y-10,r:150,c:'#4aa0ff',d:.7});say('Waypoint found. You can come back here from town')}
if(wpGo&&d<60){wpGo=0;return wpMenu()}if(wpGo&&!WAY)wpGo=0}
if(dn<46&&!RM.seamN){if(open)return wave>=LASTW?walkHome('The town is safe. For now.'):goZone(wave+1);if(msgT<=0)say('Defeat '+NAMES[boss.type]+' to pass')}
const past=RM.back.south&&p.y>RM.back.y-34&&Math.abs(p.x-RM.back.x)<110;if((RM.arm&&db<42||past)&&!RM.seamS)return wave==1?walkHome('Home again.',[1322,724]):goZone(wave-1,'back')}}
/* dying in the world: the place keeps what is left in it */
{const e0=enter;enter=function(w,test){WORLD=TRAVEL;if(!TRAVEL)TPR=null;e0(w,test)};const f0=enterFloor;enterFloor=function(...a){WORLD=false;f0(...a)};const t0=town;town=function(n){if(HOLD&&inTown&&!n)return t0(n);WORLD=false;areaCard.className='';t0(n)};
const l0=tpLeave;tpLeave=function(){const w=WORLD;l0();areaCard.className='';HOLD.world=w;HOLD.CHEST=CHEST;WORLD=false};const r0=tpReturn;tpReturn=function(){const w=HOLD?.world;r0();WORLD=!!w;if(w)RM.arm=0};
const d0=tpDrop;tpDrop=function(){if(HOLD?.world)keepZone(HOLD);d0()}}
/* the list of places you can jump to */
function wpMenu(){if(HOLD&&TRIAL){tpDrop();town('Test over.')}const here=!inTown,add=screen(`<h1>Waypoints</h1><p>${here?'Travel is free. This place stays as you leave it.':'Travel to any waypoint you have found.'}</p>`),m=$('menu'),shut=()=>{m.style.display='none';run=1;joy=null;keys={}};
add('\u2715',shut);m.lastChild.className='x';if(HOLD)add(`<b style="color:#8ad0ff">Go back to your fight</b>`,()=>{shut();tpReturn()});if(here)add('<b>Town</b>',()=>walkHome('Back in town.',[757,600]));
for(const w of WPW){const on=wd().wps.includes(w);add(on?`<b>${areaTitle(w)}</b><br><small>Wave ${w}${here&&w==wave?', you are here':''}</small>`:`<b>Not found yet</b><br><small>Wave ${w}</small>`,()=>{shut();if(!inTown||HOLD)tpDrop();goZone(w,'wp')},!on||here&&w==wave);if(on)m.lastChild.style.borderColor='#4aa0ff'}}
/* tap a waypoint in the field, or the stone portal in town */
let wpGo=0;const wpHit=e=>{if(!WORLD||inTown||!run||!RM.wp)return false;const k=Math.max(.65,Math.min(1,innerHeight/520)),X=p.x+(e.clientX-innerWidth/2)/k,Y=p.y+(e.clientY-innerHeight/2)/k;return Math.abs(X-RM.wp.x)<62&&Math.abs(Y-RM.wp.y+12)<46};
{const D0=cv.onpointerdown,U0=cv.onpointerup;let T=null;cv.onpointerdown=e=>{T=!e.button&&wpHit(e)?{x:e.clientX,y:e.clientY}:null;wpGo=0;return D0(e)};
cv.onpointerup=e=>{const t=T;T=null;U0(e);if(!t||Math.hypot(e.clientX-t.x,e.clientY-t.y)>14||!RM.wp||!run)return;if(Math.hypot(RM.wp.x-p.x,RM.wp.y-p.y)<110){noWay();wpMenu()}else if(e.pointerType=='mouse'){goTo({x:RM.wp.x,y:RM.wp.y+20});wpGo=1}else say('Walk closer to the waypoint')}}
SPOTS.push([757,572,'Use the waypoint',()=>wpMenu()]);NPC.push([757,540]);
/* the road out of town, past the dungeon gate */
{const a=WALK.findIndex(q=>q[0]==1380&&q[1]==740);WALK.splice(a,1,[1385,745],[1405,800],[1540,812],[1540,872],[1370,868],[1240,838])}
let roadPic=null;function road(){if(roadPic||!WIM.width)return roadPic;const c=document.createElement('canvas'),P=2;c.width=130;c.height=80;const g=c.getContext('2d',{willReadFrequently:true}),pat=(k,f)=>{const[a,b,w,h]=WD[k],q=document.createElement('canvas');q.width=w;q.height=h;q.getContext('2d').drawImage(WIM,a,b,w,h,0,0,w,h);g.fillStyle=g.createPattern(q,'repeat');g.fillRect(0,0,130,80)};
const G=[];for(const k of['g0','cob','dirt']){g.clearRect(0,0,130,80);pat(k);G.push(g.getImageData(0,0,130,80))}const o=g.createImageData(130,80);for(let y=0;y<80;y++)for(let X=0;X<130;X++){const n=(y*130+X)*4,q=(vn(X/6,y/5)-.5)*12,mid=42-X*.02,d=Math.abs(y-mid)+q,far=X/130,src=d<13?(vn(X/9+3,y/7)>.45?G[1]:G[2]):G[0],al=Math.min(1,Math.max(0,(X-8-(d<13?0:34)+q*2.2)/30))*Math.min(1,Math.max(0,(y-(X>88?2:22)+q*2)/16));for(let i=0;i<3;i++)o.data[n+i]=src.data[n+i]*(d>12&&d<15?.55:.78);o.data[n+3]=255*(al>.5?1:al>.25&&(X+y)%2?1:0)}g.putImageData(o,0,0);return roadPic=c}
{const f0=townFx;townFx=function(){f0();glowAt(1343,640,86,'#5ad0a0',.2+.04*Math.sin(performance.now()/900));for(let i=0;i<7;i++){const t=performance.now(),q=(t/5200+i/7)%1,X=1318+i*8+Math.sin(t/900+i*2)*12,Y=668-q*70;x.globalAlpha=Math.sin(q*3.14)*.8;x.fillStyle='#d8ff8a';x.fillRect(Math.round(X),Math.round(Y),2,2)}x.globalAlpha=1;flame(x,1505,803,6);
x.font="24px 'Grenze Gotisch',serif";x.textAlign='center';x.lineWidth=5;x.strokeStyle='#0c1008';x.fillStyle='#d8efb0';x.strokeText('To the Gloomwood',1343,476);x.fillText('To the Gloomwood',1343,476)}}
/* signs, waypoints and the way back, drawn on the ground */
const sayAt=(t,X,Y)=>{x.font="20px 'Grenze Gotisch',serif";x.textAlign='center';x.lineWidth=5;x.strokeStyle='#0c0810';x.fillStyle='#ffe2a0';x.strokeText(t,X,Y);x.fillText(t,X,Y)};
{const r0=room;room=function(){r0();if(!WORLD||!RM.back||inTown)return;const t=performance.now(),b=RM.back,near2=(o,d)=>Math.hypot(o.x-p.x,o.y-p.y)<d;
glowAt(b.x,b.y,70,'#ffd98a',.22+.06*Math.sin(t/400));x.globalAlpha=1;
if(near2(b,240)&&!RM.seamS)sayAt(wave==1?'Back to town':areaTitle(wave-1)==areaTitle(wave)?'Back':'Back to '+areaTitle(wave-1).replace('The ','the '),b.x,b.y+(b.south||b.dn?58:-44));
const d=RM.grid?RM.door:{x:RM.w/2,y:110};if(near2(d,300)&&!RM.seamN)sayAt(wave>=LASTW?'Home':areaTitle(wave+1)==areaTitle(wave)?'Onward':'To '+areaTitle(wave+1).replace('The ','the '),d.x,(RM.grid?RM.top:90)+62);
if(RM.wp){const w=RM.wp,on=wd().wps.includes(wave);if(on){glowAt(w.x,w.y,150,'#4aa0ff',.34+.08*Math.sin(t/300))}else glowAt(w.x,w.y,110,'#9ab8d8',.13+.05*Math.sin(t/500));wsp('z_w'+(RM.area&&RM.area.from!=11||RM.arena||RM.nave?'d':'p')+(on?1:0),w.x,w.y+54,1);if(on)for(let i=0;i<8;i++){const u=(t/1800+i/8)%1,a=i*2.4;x.globalAlpha=Math.sin(u*Math.PI);x.fillStyle='#c8ecff';x.fillRect(w.x+Math.cos(a)*40,w.y+6+Math.sin(a)*14-u*70,3,5)}x.globalAlpha=1;if(near2(w,170))sayAt(on?'Tap to travel':'Waypoint',w.x,w.y-74)}}}
{const h0=hud;hud=function(){h0();if(!WORLD||inTown||!RM)return;const n=leftToKill(),b=bossWave(wave)&&en.find(e=>e.b&&!e.lair&&!e.sum);$('left').textContent=b?'Defeat '+NAMES[b.type].split(',')[0]:n?n+' monsters left':'All clear'}}

/* =====================================================================
   REGULAR MONSTERS: real walk, attack and hurt frames, made once from each
   picture by bending it: legs step, arms swing, wings beat, spider legs ripple
   ===================================================================== */
const MF={};
function minFrame(type,kind,i,N){const key=type+kind+i;if(MF[key])return MF[key];const im=MS[type];if(!im.width)return null;const w=im.width,h=im.height,pad=Math.round(h*.24),c=document.createElement('canvas');c.width=w+pad*2;c.height=h+pad;const g=c.getContext('2d',{willReadFrequently:true});
const q=document.createElement('canvas');q.width=w;q.height=h;const k=q.getContext('2d',{willReadFrequently:true});k.drawImage(im,0,0);const S=k.getImageData(0,0,w,h).data,O=g.createImageData(c.width,c.height),a=i/N*6.2832,u01=i/(N-1||1),E=v=>v*v*(3-2*v);
/* attack: lean back, then snap forward with the arms out */
const wind=kind=='atk'?(u01<.3?E(u01/.3):u01<.5?1-E((u01-.3)/.2)*2.3:-1.3*(1-E((u01-.5)/.5))):kind=='hurt'?1.15:0;
const legs=type=='walker'||type=='scrapper'||type=='cimp',stride=type=='walker'?.085:type=='cimp'?.07:.12;
for(let y=0;y<c.height;y++)for(let X=0;X<c.width;X++){const u=(X-pad-w/2)/h,v=(y-pad)/h,f=1-v;let dx=0,dy=0;
if(wind){dx+=wind*.17*Math.pow(Math.max(0,f),1.25);if(wind<0){const arm=Math.pow(Math.cos(Math.min(1,Math.abs(v-.42)/.34)*1.5708),2)*Math.max(0,Math.min(1,(.12-u)/.45));dx+=wind*.1*arm;dy+=-wind*.05*f}}
if(kind=='walk'){if(legs){const s=Math.tanh(u*11),L=Math.max(0,(v-.56)/.44),P=Math.sin(a)*s;dx+=P*stride*L;dy-=Math.max(0,Math.cos(a)*s)*.075*L;const A=Math.max(0,1-Math.abs(v-.42)/.24)*Math.min(1,Math.abs(u)/.2);dx-=P*.055*A;dx+=Math.sin(a)*.018*f;dy+=Math.abs(Math.sin(a))*.024*Math.min(1,f*2);
if(type=='cimp'&&v<.5){const W=Math.max(0,Math.abs(u+.02)-.13)*Math.max(0,.5-v)*2;dy+=Math.sin(a*2)*.62*W;dx+=Math.sin(a*2)*Math.sign(u)*.2*W}
if(type=='scrapper')dx-=.05*f}
else if(type=='crawler'){const L=Math.min(1,Math.max(0,Math.abs(u)-.2)/.25)*Math.max(0,(v-.2)/.8);dy-=Math.max(0,Math.sin(a+Math.sign(u)*1.6+u*13))*.1*L;dx+=Math.cos(a+Math.sign(u)*1.6+u*13)*.055*L;dy+=Math.sin(a*2)*.014}
else{dx+=Math.sin(a+v*6.5)*.055*(.35+v);dy+=Math.cos(a+u*8)*.02}}
if(kind=='idle'){dy+=Math.sin(a)*.014*Math.max(0,f);if(type=='stalker')dx+=Math.sin(a+v*6)*.035*v;else dx+=Math.sin(a)*.012*f;if(type=='cimp'&&v<.5)dy+=Math.sin(a)*.3*Math.max(0,Math.abs(u)-.13)*Math.max(0,.5-v)*2;if(type=='crawler')dy-=Math.max(0,Math.sin(a+u*9))*.03*Math.min(1,Math.abs(u)*3)*v}
const sx=Math.round((u-dx)*h+w/2),sy=Math.round((v-dy)*h);if(sx<0||sy<0||sx>=w||sy>=h)continue;const n=(y*c.width+X)*4,m=(sy*w+sx)*4;O.data[n]=S[m];O.data[n+1]=S[m+1];O.data[n+2]=S[m+2];O.data[n+3]=S[m+3];if(kind=='hurt'&&S[m+3]>60){O.data[n]=Math.min(255,S[m]*1.3+90);O.data[n+1]=Math.min(255,S[m+1]*1.1+50);O.data[n+2]=Math.min(255,S[m+2]*1.1+50)}}
g.putImageData(O,0,0);c.ph=h;c.pad=pad;return MF[key]=c}
function minion(e,X,Y,ht,left,o){const t=performance.now(),still=e.frz>0;if(e.lx==null){e.lx=e.x;e.ly=e.y;e.st=e.seed*2;e.mt=0}
if(t-(e.lt||0)>12){const d=Math.hypot(e.x-e.lx,e.y-e.ly);if(d<60){e.st+=d/ht*(e.type=='walker'?1.15:e.type=='crawler'?1.9:1.35);if(d>.12)e.mt=t}e.lx=e.x;e.ly=e.y;e.lt=t}
let f,kind='idle',N=6,i=Math.floor(t/170+e.seed*3)%6,dx=0,dy=0,sy=1,al=1;
if(still)i=0;else if(e.atk>0){kind='atk';N=8;const u=1-Math.min(1,e.atk/.4);i=Math.min(7,Math.floor(u*8));const a=aim(e),q=Math.sin(Math.PI*Math.max(0,Math.min(1,(u-.2)/.8)));dx=Math.cos(a)*q*ht*.2;dy=Math.sin(a)*q*ht*.12}
else if(e.hurt>0){kind='hurt';N=1;i=0;dx=Math.sin(t/18)*2}else if(t-e.mt<140){kind='walk';N=8;i=Math.floor(((e.st%1)+1)%1*8)}
if(e.type=='stalker'&&!still)al=.78+.18*Math.sin(t/90+e.seed);if(e.type=='cimp'&&!still)dy-=5+Math.abs(Math.sin(t/140+e.seed))*7;
f=minFrame(e.type,kind,i,N);if(!f)return;const V=turnTo(e,left?-1:1,Math.abs(p.y-e.y)>Math.abs(p.x-e.x)?Math.sign(p.y-e.y):0);f=solid3(f,.5,-V.yaw,V.flip);const k=ht/f.ph,W=f.width*k,H=f.height*k;x.save();x.translate(X+dx*.5,Y);castShadow(f,-W/2,-H,W,H,V.flip,e.type=='stalker'?.2:.36);x.translate(dx*.5,dy);x.scale(V.flip?-1:1,sy);x.globalAlpha=al;x.drawImage(f,-W/2,-H,W,H);if(e.hurt>.07&&!(e.flAt&&performance.now()-e.flAt>90&&performance.now()-e.flAt<420)){if(!e.flAt||performance.now()-e.flAt>420)e.flAt=performance.now();x.globalAlpha=.4;x.drawImage(whiteOf(f),-W/2,-H,W,H)}x.restore()}
/* regular monsters fall over when they die */
function fallen(c){const u=12-c.t,q=Math.min(1,u*3.4),e=1-(1-q)*(1-q),dir=c.left?1:-1,hop=Math.sin(Math.min(1,u*3.4)*Math.PI)*10;if(c.type=='crawler'||c.type=='stalker')return mon(c.type,c.x-dir*e*14,c.y+c.s*.8,c.ht,c.left,{sy:c.type=='crawler'?1-e*1.55:1-e*.85,al:Math.min(c.type=='stalker'?.5:.8,c.t/3),dy:c.type=='crawler'?-e*c.ht*.5-hop:0});
mon(c.type,c.x-dir*e*c.ht*.22,c.y+c.s*.8-e*c.ht*.1,c.ht,c.left,{rot:-dir*e*1.42,dy:-hop,al:Math.min(.85,c.t/3)})}

/* the hero remembers which map he stands on; that must never go into the save file */
{const s0=start;start=function(n){s0(n);const m=p.map;delete p.map;Object.defineProperty(p,'map',{value:m,writable:true,enumerable:false,configurable:true});if(p.road!=2){const o=p.best||0;p.best=BOSSW.filter(b=>b<48&&lvOf(b)<=o).pop()||0;if(p.world?.wps)p.world.wps=p.world.wps.map(w=>[5,10,14,19,24,28,35,42,47][OLDWP.indexOf(w)]).filter(Boolean);p.road=2}save()}}

/* the imp's picture carries a sliver of the spider beside it; clean it once */
{const c0=()=>{const im=MS.cimp;if(!im.width||im.getContext)return;const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(im,0,0);const I=g.getImageData(0,0,c.width,c.height),d=I.data;for(let y=0;y<c.height;y++)for(let X=Math.floor(c.width*.86);X<c.width;X++){const n=(y*c.width+X)*4;if(y>c.height*.5)d[n+3]=0}g.putImageData(I,0,0);MS.cimp=c};if(MS.cimp.width)c0();else MS.cimp.addEventListener('load',c0,{once:true})}

/* ---------- drawing across the line ---------- */
{const r0=room;room=function(){r0();for(const q of nbs())inZone(q.Z,()=>{x.save();x.translate(q.ox,q.oy);x.beginPath();x.rect(-2400,0,RM.w+4800,RM.h);x.clip();room();for(const c of corpses)if(KIND[c.type]&&!BIGS.includes(c.type)&&!MINIS.includes(c.type))fallen(c);x.restore()},q.ox,q.oy)};
const l0=loot;loot=function(){l0();for(const q of nbs())inZone(q.Z,()=>{x.save();x.translate(q.ox,q.oy);loot();x.restore()},q.ox,q.oy)};
const side=q=>inZone(q.Z,()=>{x.save();x.translate(q.ox,q.oy);inDepth();x.restore()},q.ox,q.oy),i0=inDepth;inDepth=function(){const N=nbs();for(const q of N)if(q.oy<0)side(q);i0();for(const q of N)if(q.oy>0)side(q)}}

/* ---------- fog of war: soft, and one piece across every map edge ---------- */
const seenAt=(i,j)=>{if(i<0||i>=GC)return 0;if(j>=0&&j<GR)return RM.seen[j*GC+i];const q=j<0?RM.nb?.n:RM.nb?.s;if(!q||!q.Z.RM.seen)return 0;const I=i-Math.round(q.ox/TS),J=j-Math.round(q.oy/TS);return I>=0&&I<GC&&J>=0&&J<GR?q.Z.RM.seen[J*GC+I]:0};
reveal=function(){if(!RM.seen){RM.seen=new Uint8Array(GC*GR);RM.mini=document.createElement('canvas');RM.mini.width=GC*4;RM.mini.height=GR*4;RM.fogT=new Uint8Array(GC*GR).fill(255);RM.fogA=new Float32Array(GC*GR).fill(255);RM.fogAt=null}
const pi=Math.floor(p.x/TS),pj=Math.floor(p.y/TS),key=pi+','+pj;if(RM.fogAt===key)return;const first=RM.fogAt==null&&!GHOST;RM.fogAt=key;
for(let j=Math.max(0,pj-12);j<=Math.min(GR-1,pj+12);j++)for(let i=Math.max(0,pi-12);i<=Math.min(GC-1,pi+12);i++){const n=j*GC+i,d=Math.hypot(i-pi,j-pj);if(RM.seen[n]||d>12||!RM.grid[n])continue;const o={x:(i+.5)*TS,y:(j+.5)*TS};if(d<4.5||see(p,o)||RM.wood&&seeOver(p,o))RM.seen[n]=1}
const rim=RM.wood?3:RM.nave?4:2,F=RM.fogT,lit=new Path2D();for(let j=0;j<GR;j++)for(let i=0;i<GC;i++){let v=0;const n=j*GC+i;if(F[n]==0&&!(j<rim||j>=GR-rim))v=1;else for(let b=-rim;b<=rim&&!v;b++)for(let a=-rim;a<=rim;a++)if(a*a+b*b<=rim*rim+2&&seenAt(i+a,j+b)){v=1;break}F[n]=v?0:255;if(v)lit.rect(i*4,j*4,4,4)}
if(first)RM.fogA.set(F);if(!RM.floorPath)return;const m=RM.mini.getContext('2d');m.clearRect(0,0,GC*4,GR*4);m.save();m.clip(lit);m.scale(4/TS,4/TS);m.fillStyle='#b4a6c855';m.fill(RM.floorPath);m.strokeStyle='#f0c468cc';m.lineWidth=14;m.lineCap='round';m.stroke(RM.edgePath);m.restore()};
const FOGC=document.createElement('canvas');let fogBuf=null;
function fogStep(R0){const T=R0.fogT,A=R0.fogA;if(!T||!A)return;const now=performance.now(),k=Math.min(1,(now-(R0.fogN||now))/260);R0.fogN=now;for(let n=0;n<T.length;n++)if(A[n]!=T[n]){const q=T[n]-A[n];A[n]=Math.abs(q)<2?T[n]:A[n]+q*k}}
drawFog=function(){reveal();fogStep(RM);for(const q of nbs()){inZone(q.Z,()=>reveal(),q.ox,q.oy);fogStep(q.Z.RM)}
const k=Math.max(.65,Math.min(1,innerHeight/520)),W=Math.ceil(innerWidth/k/TS)+8,H=Math.ceil(innerHeight/k/TS)+8,i0=Math.floor(p.x/TS)-(W>>1),j0=Math.floor(p.y/TS)-(H>>1),g=FOGC.getContext('2d');if(FOGC.width!=W||FOGC.height!=H||!fogBuf){FOGC.width=W;FOGC.height=H;fogBuf={a:new Float32Array(W*H),b:new Float32Array(W*H),I:g.createImageData(W,H)}}
let{a,b,I}=fogBuf;const n0=RM.nb?.n,s0=RM.nb?.s,get=(i,j)=>{if(i<0||i>=GC)return 255;if(j>=0&&j<GR)return RM.fogA[j*GC+i];const q=j<0?n0:s0;if(!q||!q.Z.RM.fogA)return 255;const I2=i-Math.round(q.ox/TS),J=j-Math.round(q.oy/TS);return I2>=0&&I2<GC&&J>=0&&J<GR?q.Z.RM.fogA[J*GC+I2]:255};
for(let y=0;y<H;y++)for(let X=0;X<W;X++)a[y*W+X]=get(i0+X,j0+y);
for(let r=0;r<2;r++){for(let y=0;y<H;y++)for(let X=0;X<W;X++){let s=0;for(let q=-1;q<2;q++){const Y=Math.max(0,Math.min(H-1,y+q));for(let e=-1;e<2;e++)s+=a[Y*W+Math.max(0,Math.min(W-1,X+e))]}b[y*W+X]=s/9}[a,b]=[b,a]}
const c=RM.wood?[5,10,9]:[8,7,10],d=I.data;for(let n=0;n<W*H;n++){d[n*4]=c[0];d[n*4+1]=c[1];d[n*4+2]=c[2];d[n*4+3]=a[n]}g.putImageData(I,0,0);x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';x.globalAlpha=.97;x.drawImage(FOGC,i0*TS,j0*TS,W*TS,H*TS);x.globalAlpha=1;x.imageSmoothingEnabled=false};

/* ---------- the outline of a map, worked out much faster than before ---------- */
shapes=()=>{const g=shapesG();let q;while(!(q=g.next()).done);return q.value};
function* shapesG(){const S=12,floor=new Path2D(),edge=new Path2D(),nx=GC*TS/S,ny=GR*TS/S,v=new Float32Array((nx+1)*(ny+1)),F=RM.soft;for(let j=0;j<=ny;j++){if(j%60==59)yield;const w=j*S/TS-.5,J=Math.floor(w),b=w-J,c=WORLD?q=>Math.max(0,Math.min(GR-1,q)):q=>q,j0=c(J),j1=c(J+1),o0=j0>=0&&j0<GR,o1=j1>=0&&j1<GR;for(let i=0;i<=nx;i++){const u=i*S/TS-.5,I=Math.floor(u),a=u-I,A=I>=0&&I<GC,B=I+1<GC&&I+1>=0;v[j*(nx+1)+i]=((o0&&A?F[j0*GC+I]:0)*(1-a)+(o0&&B?F[j0*GC+I+1]:0)*a)*(1-b)+((o1&&A?F[j1*GC+I]:0)*(1-a)+(o1&&B?F[j1*GC+I+1]:0)*a)*b-.5}}
for(let j=0;j<ny;j++){if(j%16==0)yield;let run0=-1;const cut=i=>{if(run0>=0)floor.rect(run0*S,j*S,(i-run0)*S,S);run0=-1};for(let i=0;i<nx;i++){const k=j*(nx+1)+i,V=[v[k],v[k+1],v[k+nx+2],v[k+nx+1]],n=(V[0]>=0)+(V[1]>=0)+(V[2]>=0)+(V[3]>=0);if(n==4){if(run0<0)run0=i;continue}cut(i);if(!n)continue;const c=[[i,j,V[0]],[i+1,j,V[1]],[i+1,j+1,V[2]],[i,j+1,V[3]]],pts=[];for(let q=0;q<4;q++){const A=c[q],B=c[(q+1)%4];if(A[2]>=0)pts.push([A[0]*S,A[1]*S,0]);if((A[2]>=0)!=(B[2]>=0)){const t=A[2]/(A[2]-B[2]);pts.push([(A[0]+(B[0]-A[0])*t)*S,(A[1]+(B[1]-A[1])*t)*S,A[2]>=0?1:2])}}
pts.forEach(([X,Y],q)=>q?floor.lineTo(X,Y):floor.moveTo(X,Y));floor.closePath();pts.forEach((a,q)=>{const b=pts[(q+1)%pts.length];if(a[2]==1&&b[2]==2){edge.moveTo(a[0],a[1]);edge.lineTo(b[0],b[1])}})}cut(nx)}return{floor,edge}};
/*GENERATORS*/
