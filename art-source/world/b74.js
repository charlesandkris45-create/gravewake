/* ---- the test room: a bare floor with a grid, any monster on demand, and a board that keeps the numbers ---- */
{
let want=0,src='A normal attack',cur=null,bk=[],bkT=0,shown='',last=null,boss=null,wait=0;
const O={still:0,imm:0},on=()=>!!LAB&&!inTown&&RM?.arena=='test',HOME=10;window.ARNW=null;
const fresh=()=>({hit:0,by:'',crit:0,dps:0,dby:'',tot:0,kills:0,sk:{},boss:{}});let R_=fresh();
const key=()=>'gw_arena_'+cls,keep=()=>{try{localStorage.setItem(key(),JSON.stringify(R_))}catch(e){}},fetchR=()=>{R_=fresh();try{Object.assign(R_,JSON.parse(localStorage.getItem(key())||'{}'))}catch(e){}bk=[];cur=null};
const num=n=>n<1e6?Math.round(n).toLocaleString('en-US'):n<1e9?(n/1e6).toFixed(2)+' million':n<1e12?(n/1e9).toFixed(2)+' billion':(n/1e12).toFixed(2)+' trillion',secs=t=>t<60?t.toFixed(1)+' s':Math.floor(t/60)+' m '+Math.round(t%60)+' s';
const nm=k=>NAMES[k].split(',')[0];
/* ---- every hit and every tick of fire, rot and blood comes through here ---- */
const count=(d,crit)=>{if(!(d>0))return;R_.tot+=d;bk[0]=(bk[0]||0)+d;const S=R_.sk[src]||(R_.sk[src]={b:0,t:0});S.t+=d;if(d>S.b)S.b=d;if(crit&&d>R_.crit)R_.crit=d;if(d>R_.hit){R_.hit=d;R_.by=src}if(!cur||cur.n!=src)cur={n:src,b:0,t:0};cur.t+=d;if(d>cur.b)cur.b=d};
/* a blow that lands later still belongs to the skill that threw it */
let inU=0,inL=0;window.ARNS=(s,fn)=>{if(!fn)return on()?src:'';const o=src;src=s;inL++;try{fn()}finally{src=o;inL--}};
const deals=id=>{try{const k=ds(1).replace(/[\d.,]+/g,'').trim();return SKD[id].v(10).some(t=>k&&String(t).includes(k))}catch(e){return true}};
window.ARNHIT=(e,d,crit)=>{if(!on()||e.sum)return;const o=src,A=inU&&!inL&&!CUR&&p.auT===.5&&auraOn();if(A)src=SKD[A].n;count(d,crit);src=o;if(e==boss?.e&&!boss.t0)boss.t0=performance.now()};
const DOT={'#ff9a30':1,'#c080ff':1,'#ff5a4a':1};
{const h0=hit;hit=function(e,d){if(!O.imm&&!e.dum||!on()||!(e.hp>0))return h0(e,d);const h=e.hp;e.hp=1e14;h0(e,d);e.hp=h}}
{const d0=die;die=function(e){if(!on()||e.type=='waker'&&e.b&&!e.sum&&(e.wph||1)<3)return d0(e);const n=drops.length;practice=true;try{d0(e)}finally{practice=false}drops.length=Math.min(drops.length,n);if(e.sum||e.arnD)return;e.arnD=1;R_.kills++;if(e==boss?.e){const t=(performance.now()-(boss.t0||performance.now()))/1000;boss.dead=t;const o=R_.boss[e.type];if(!o||t<o)R_.boss[e.type]=t;say(nm(e.type)+' fell in '+secs(t))}keep()}}
{const t0=think;think=function(e,dt){if(!on())return t0(e,dt);if(e.dum)return;if(O.still&&!e.sum){if(e.ps)e.ps=null;return}if(!e.aw)return t0(e,dt);const w=wave;wave=e.aw;try{t0(e,dt)}finally{wave=w}}}
{const a0=allyTick;allyTick=function(m,dt){if(!on())return a0(m,dt);const s=src;src='Your minions';try{a0(m,dt)}finally{src=s}}}
{const u0=update;update=function(dt){if(!on())return u0(dt);for(const e of en){if((O.imm||e.dum)&&!e.sum&&e.hp>0)e.hp=e.max;if(e.dum){e.x=e.dum.x;e.y=e.dum.y;e.kb=null;e.gx=null}}const a=fx.slice(-1)[0],run0=run;inU=1;try{u0(dt)}finally{inU=0}if(!on())return;if(run0){for(const f of fx)if(!f.arn){f.arn=1;if(f.txt!=null&&DOT[f.c]&&+f.txt>0)count(+f.txt,0)}
bkT+=dt;if(bkT>=.5){bkT%=.5;const v=bk.reduce((s,q)=>s+(q||0),0)/5;if(v>R_.dps){R_.dps=v;R_.dby=src}bk.unshift(0);bk.length=Math.min(bk.length,10)}}}}
{const l0=labCast;labCast=function(id){if(on()&&run){if(!SKD[id].aura&&deals(id))src=SKD[id].n}l0(id)}}
{const l0=labSet;labSet=function(k){if(on()&&run)src=k?BTNSET[k]:SETPOW[cls][0];l0(k)}}
{const c0=cast;cast=function(i){if(DEATH&&on())src=RMOVE[i]?.[0]||src;return c0(i)}}
/* ---- the room itself ---- */
const S_=590,C_=ARS/2,shape=a=>S_/Math.max(Math.abs(Math.cos(a)),Math.abs(Math.sin(a)));
function floorPic(){const c=document.createElement('canvas');c.width=c.height=ARS;const g=c.getContext('2d'),A=C_-S_,B=S_*2;g.fillStyle='#15171c';g.fillRect(0,0,ARS,ARS);g.fillStyle='#3a3f48';g.fillRect(A-14,A-14,B+28,B+28);g.fillStyle='#565d69';g.fillRect(A-14,A-14,B+28,4);g.fillStyle='#2b2f37';g.fillRect(A,A,B,B);const n=20,s=B/n;
for(let j=0;j<n;j++)for(let i=0;i<n;i++)if(i+j&1){g.fillStyle='#30343d';g.fillRect(A+i*s,A+j*s,s,s)}
for(let i=0;i<=n;i++){const m=i%5==0;g.fillStyle=m?'#6a7484':'#414854';const w=m?2:1;g.fillRect(A+i*s-w/2,A,w,B);g.fillRect(A,A+i*s-w/2,B,w)}
g.strokeStyle='#7d8798';g.lineWidth=2;for(const r of[118,295]){g.globalAlpha=.55;g.beginPath();g.arc(C_,C_,r,0,7);g.stroke()}g.globalAlpha=1;g.fillStyle='#9aa6ba';g.fillRect(C_-13,C_-1,26,2);g.fillRect(C_-1,C_-13,2,26);return c}
let FLOOR=null;
{const r0=room;room=function(){if(!on())return r0();x.fillStyle='#15171c';x.fillRect(-900,-700,ARS+1800,ARS+1400);x.drawImage(FLOOR||(FLOOR=floorPic()),0,0)}}
{const w0=wayOut;wayOut=function(c){if(!on())w0(c)}}
{const t0=tend;tend=function(dt){if(!on())t0(dt)}}
{const m0=mobSkin;mobSkin=function(){if(!on()||!ARNW)return m0();const w=wave;wave=ARNW;try{m0()}finally{wave=w}}}
{const a0=arrive;arrive=function(w,how){const Z=LIVE.get(HOME);if(Z?.RM.arena=='test'){LIVE.delete(HOME);ZS.delete(HOME)}if(!want){ARNW=null;return a0(w,how)}want=0;LIVE.delete(HOME);ZS.delete(HOME);a0(HOME,'wp');en=[];drops=[];corpses=[];mins=[];const q=LIVE.get(HOME);if(q){q.en=en;q.drops=drops;q.corpses=corpses;q.CHEST=null}CHEST=null;
Object.assign(RM,{arena:'test',w:ARS,h:ARS,necks:[],reach:Array.from({length:360},(_,i)=>shape(i*Math.PI/180)),back:{x:-9999,y:-9999},wp:null,bossDone:1,qdone:1,nb:{},finds:[]});tale().b[HOME]=1;p.x=C_;p.y=C_+150;p.gx=null;p.root=p.slow=0;areaCard.className='';boss=null;ARNW=null;src='A normal attack';fetchR();say('Test room. Tap Monsters to pick one');shown='';
setTimeout(()=>{if(last&&on()&&last.auto){last.auto=0;last.f()}},60)}}
{const l0=labStart;labStart=function(c){if(on()&&!tmUp)want=1;l0(c)}}
const goIn=c=>{want=1;labStart(c)};
/* ---- putting things in it ---- */
const wipe=()=>{for(const e of en)e.hp=0;en=[];eb=[];hz=[];corpses=[];drops=[];boss=null;if(p)p.deb={}};
const at=(w,f)=>{const o=wave;wave=w;try{return f()}finally{wave=o}};
/* ask for its pictures, and wait until they are here */
function bring(w,ready,f){const my=++wait;ARNW=w;const t0=performance.now(),go=()=>{if(my!=wait||!on())return;if(ready()||performance.now()-t0>15000){f();return}if(msgT<=0)say('Getting it ready\u2026');setTimeout(go,60)};nTown(w)?a2Need(go):go()}
const add1=(e,w)=>{e.aw=w;e.idle=0;fix(e,e.s);if(!en.includes(e))en.push(e);anim('shock',{x:e.x,y:e.y+e.s*.6,r:e.s*1.6,c:'#9ab4ff',d:.4});return e};
const spotAt=(i,n)=>{const a=-Math.PI/2+(n>1?(i/(n-1)-.5)*2.2:0)+R()*.2,d=250+R()*110;return[Math.max(160,Math.min(ARS-160,p.x+Math.cos(a)*d)),Math.max(160,Math.min(ARS-160,p.y+Math.sin(a)*d))]};
const NOTE={};
function pick(name,f){last={name,f:()=>{wipe();f()},auto:0};if(!on()){last.auto=1;want=1;const c=cls;tmShut();labStart(c);return}tmShut();last.f()}
const homeOf=k=>ROAD.filter(w=>BOSSAT(w)==k).pop();
const putBoss=k=>pick(nm(k),()=>{const w=homeOf(k),big=k=='waker'?'waker1':k;bring(w,()=>!BIGB[big]||bigOk(big),()=>{const e=at(w,()=>foe(k,bossKind(w),C_,C_-190));if(p.y<C_+20)Object.assign(p,{x:C_,y:C_+150,gx:null});add1(e,w);boss={e,t0:0};sfx('boom');say(NAMES[k])})});
const PACK=[['Skeletons and walkers','Gloomwood',8,''],['The frozen dead','The north',52,''],['Cinder dead','The ash',22,'burn'],['Crystal dead','The far side',31,'crys'],['The hollow','The deep',38,'void'],['The damned','Hell',45,'hell']];
const putPack=(P,n)=>pick(P[0],()=>bring(P[2],()=>!P[3]||MGOT[P[3]]?.ok,()=>{const T=['walker','scrapper','cimp','crawler','stalker'];for(let i=0;i<n;i++)add1(at(P[2],()=>foe(T[i%5],0,...spotAt(i,n))),P[2])}));
const BW={hulk:11,golem:22,imp:22,ash:25,hound:25,scorp:31,watcher:38,ram:45,yeti:52};
const putBeast=k=>pick(BST[k].n,()=>bring(BW[k],()=>BGOT[k]==2,()=>{const e=at(BW[k],()=>foe('walker',0,...spotAt(0,1)));add1(bstTurn(e,k),BW[k])}));
const putElite=t=>pick(t+' elite',()=>bring(8,()=>1,()=>{const e=at(8,()=>foe('walker',0,...spotAt(0,1)));let q=null;for(let i=0;i<400&&!q;i++){const c=Object.assign({},e);elite(c,1);if(c.elite==t)q=c}add1(q||e,8)}));
/* a straw man on a post: never dies, never hits back, never moves, and takes no extra from holy blows */
let DPIC=null;function dumPic(){if(DPIC)return DPIC;const c=document.createElement('canvas');c.width=44;c.height=54;const g=c.getContext('2d'),B=(X,Y,w,h,q)=>{g.fillStyle=q;g.fillRect(X,Y,w,h)},O2=(X,Y,w,h,q)=>{B(X-1,Y-1,w+2,h+2,'#17100b');B(X,Y,w,h,q)};
O2(14,49,16,4,'#4a3422');B(14,49,16,1,'#6a4c30');O2(20,34,4,16,'#6a4a2c');B(20,34,1,16,'#8a6640');O2(4,18,36,4,'#6a4a2c');B(4,18,36,1,'#8a6640');O2(13,15,18,21,'#b08a48');O2(15,3,14,12,'#c0985a');
for(let i=0;i<120;i++){const X=13+(i*7)%18,Y=15+(i*11)%21;B(X,Y,1,2,i%3?'#8e6c34':'#d2ac64')}for(let i=0;i<40;i++)B(15+(i*5)%14,4+(i*7)%10,1,1,i%2?'#9a7642':'#dcb878');
for(const[X,w]of[[2,5],[37,5]])for(let i=0;i<w;i++)B(X+i,17-(i%2),1,7+(i%3),i%2?'#d2ac64':'#a88444');B(13,19,18,2,'#5a3a22');B(13,31,18,2,'#5a3a22');B(16,13,12,2,'#5a3a22');
g.fillStyle='#8a2420';g.beginPath();g.arc(22,26,5,0,7);g.fill();g.fillStyle='#e0d0a8';g.beginPath();g.arc(22,26,3,0,7);g.fill();B(21,25,2,2,'#8a2420');B(18,7,2,2,'#17100b');B(24,7,2,2,'#17100b');B(19,11,6,1,'#17100b');return DPIC=c}
{const m0=minion;minion=function(e,X,Y,ht,left,o){if(!e.dum)return m0(e,X,Y,ht,left,o);const P=dumPic(),k=3,w=P.width*k,h=P.height*k,q=e.hurt>0?Math.sin(performance.now()/26)*.07:0;x.save();x.imageSmoothingEnabled=false;x.fillStyle='#0007';x.beginPath();x.ellipse(e.x+10,e.y+26,46,13,0,0,7);x.fill();x.translate(e.x,e.y+30);x.rotate(q);x.drawImage(P,-w/2,-h,w,h);if(e.hurt>0){x.globalCompositeOperation='lighter';x.globalAlpha=.35;x.drawImage(P,-w/2,-h,w,h)}x.restore()}}
const putDummy=()=>pick('Training dummy',()=>bring(8,()=>1,()=>{const X=Math.max(200,Math.min(ARS-200,p.x)),Y=p.y>330?p.y-120:p.y+120,e=at(8,()=>foe('crawler',0,X,Y));e.wolf=0;e.s=26;e.ht=110;e.max=e.hp=1e6;e.v=e.dmg=0;e.dum={x:X,y:Y};add1(e,8)}));
/* ---- the page in the test menu ---- */
window.ARNTAB=(H,B,E,bd)=>{const here=on();let g=H(here?'You are in the test room as the '+cls:'Pick a hero, and the test room opens');for(const c of Object.keys(CL))B(g,c,here&&cls==c?'In the room now':'Every skill at rank 10',()=>{if(here&&cls==c)return tmShut();last=null;goIn(c)},here&&cls==c?'me':'');
g=H('Just hit something');B(g,'Training dummy','Never dies, never hits back',putDummy);g=H('Fight a boss');for(const k of[...new Set(ROAD.map(BOSSAT).filter(Boolean))])B(g,nm(k),R_.boss[k]!=null&&here?'Fastest: '+secs(R_.boss[k]):bossKind(homeOf(k))==2?'Great boss':'Mini boss',()=>putBoss(k),bossKind(homeOf(k))==2?'bs':'');
g=H('A pack of ten');for(const P of PACK)B(g,P[0],P[1],()=>putPack(P,10));B(g,'A crowd of thirty','Skeletons and walkers',()=>putPack(PACK[0],30));
g=H('One elite');for(const t in TRAITS)B(g,t,'',()=>putElite(t));
g=H('One great beast');for(const k in BST)B(g,BST[k].n.replace(/^an? /,''),'',()=>putBeast(k));
g=H('Rules');const T=(n,s,v,f)=>B(g,n,(v?'On. ':'Off. ')+s,()=>{f();tmDraw()},'sw'+(v?' on':''));T('Monsters stand still','They do not move or attack',O.still,()=>O.still^=1);T('Monsters never die','Hit one for as long as you like',O.imm,()=>O.imm^=1);T('You can be hurt','You lose life when they hit you',here&&!TM.god,()=>{if(on())TM.god^=1;else tmNote='Go into the test room first.'});
if(here){const L=Object.entries(R_.sk).sort((a,b)=>b[1].b-a[1].b);if(L.length){H('What each skill did');E(bd,'div','arnT',L.map(([n,s])=>`<span>${n}</span><span>best hit ${num(s.b)}</span><span>${num(s.t)} in all</span>`).join(''))}B(H('Done?'),'Back to my own hero','',labEnd)}};
/* ---- the board on the screen ---- */
document.head.insertAdjacentHTML('beforeend',`<style>#arn{position:fixed;display:none;left:calc(122px + env(safe-area-inset-left));top:calc(74px + env(safe-area-inset-top));z-index:2;width:224px;pointer-events:none}body.arn:not(.front):not(.wpo) #arn{display:block}
#arn .b{display:flex;gap:4px;margin-bottom:5px}#arn .b button{pointer-events:auto;flex:1;height:34px;margin:0;padding:0 4px;border:1px solid #5a6474;border-radius:6px;background:#181b22ee;color:#e4e9f2;font:600 12.5px/1 system-ui}#arn .b button:active{background:#33405a}
#arn .t{background:#101218c8;border:1px solid #3c4450;border-radius:7px;padding:6px 9px;font:12.5px/1.35 system-ui;color:#aeb6c4;font-variant-numeric:tabular-nums}#arn .t div{display:flex;justify-content:space-between;gap:8px;white-space:nowrap}#arn .t b{color:#fff;font-weight:600}#arn .t .h b{color:#ffd34d;font-size:18px;line-height:1.2}#arn .t i{font-style:normal;display:block;color:#8a93a4;font-size:11.5px;text-align:right;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}#arn .t .l{border-top:1px solid #3c4450;margin-top:4px;padding-top:4px}
#menu.tmn .arnT{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:5px 12px;color:#d8ccb8;font:14px/1.3 system-ui;text-align:left}#menu.tmn .tb{gap:3px}#menu.tmn .tb button{min-height:38px;padding:4px 11px}</style>`);
const box=document.createElement('div');box.id='arn';box.innerHTML='<div class="b"><button>Monsters</button><button>Again</button><button>Clear</button><button>Reset</button></div><div class="t"></div>';document.body.append(box);
[()=>tmOpenAt('arena'),()=>last?last.f():tmOpenAt('arena'),()=>{wait++;wipe()},()=>{R_=fresh();bk=[];cur=null;keep();say('Numbers cleared')}].forEach((f,i)=>{const b=box.querySelectorAll('button')[i];b.onpointerdown=e=>{e.stopPropagation()};b.onclick=e=>{e.stopPropagation();if(run)f()}});
let hT=0;{const h0=hud;hud=function(){h0();const o=on();document.body.classList.toggle('arn',o&&!!run);if(!o)return;$('left').textContent='';{const i=$('info');if(i.textContent!='Test room')i.textContent='Test room'}const t=performance.now();if(t-hT<200)return;hT=t;const now5=bk.reduce((s,q)=>s+(q||0),0)/5,row=(a,b,c)=>`<div class="${c||''}"><span>${a}</span><b>${b}</b></div>`;
let H=row('Biggest hit',num(R_.hit),'h')+(R_.by?`<i>${R_.by}</i>`:'')+row('Damage a second',num(now5))+row('Best damage a second',num(R_.dps))+row('All damage',num(R_.tot))+row('Kills',num(R_.kills));
if(cur)H+=row(cur.n,'','l')+row('Best hit',num(cur.b))+row('In all',num(cur.t));
if(boss){const e=boss.e,s=boss.dead!=null?boss.dead:boss.t0?(t-boss.t0)/1000:0;H+=row(nm(e.type),boss.dead!=null?'dead':Math.max(0,Math.ceil(e.hp/e.max*100))+'%','l')+row('Time',secs(s))+(boss.dead==null?row('Life left',num(Math.max(0,e.hp))):'')}
if(H!=shown){shown=H;box.lastChild.innerHTML=H}}}
setInterval(()=>{if(on())keep()},4000);setInterval(()=>{if(!run||!on())document.body.classList.remove('arn')},100);{const d0=tmDraw;tmDraw=function(){document.body.classList.remove('arn');return d0()}}
window.ARN={putDummy,O,on,putBoss,putPack,putBeast,putElite,PACK,rec:()=>R_,boss:()=>boss,wipe};
}
