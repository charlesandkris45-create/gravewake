
/* =====================================================================
   THE SKILL TREES: three branches of five, a point a level, ranks to 10
   and past it with gear. The Paladin is first; a class with no entry in
   SKT keeps its old skills
   ===================================================================== */
var SKIC=/*SKICONS*/,SKDO={};
const SKM=rk=>1+.15*(rk-1),pc=v=>Math.round(v*100)+'%',ds=v=>+v.toFixed(1)+'x damage';
/* id: name, picture, Faith, seconds, what it does, what the numbers are at a rank */
const SKD={
slam:{n:'Aegis Slam',ic:'slam',cost:12,cd:4,t:'Smash your shield into everything in front of you. It throws them back and stuns them.',v:r=>[ds(2.2*SKM(r)),'Stun '+(1.2+.06*r).toFixed(1)+' s']},
zeal:{n:'Zeal',ic:'zeal',cost:10,cd:1.6,t:'A fast flurry of blows on the enemy nearest you.',v:r=>[(4+Math.floor(r/3))+' hits',ds(.95*SKM(r))+' each']},
charge:{n:'Charge',ic:1,cost:15,cd:4,t:'Rush forward behind your shield and knock aside whatever is in the way.',v:r=>[ds(2*SKM(r)),'Distance '+(270+6*r)]},
cleave:{n:'Holy Cleave',ic:'cleave',cost:16,cd:2.5,t:'One wide, blazing swing that hits everything around you.',v:r=>[ds(2.6*SKM(r)),'Reach '+(128+3*r)]},
judge:{n:'Judgment',ic:3,cost:25,cd:5,t:'A great sword of light drops on your enemy and strikes all around it.',v:r=>[ds(3.2*SKM(r)),'Reach 110']},
hammer:{n:'Blessed Hammer',ic:0,cost:9,cd:.8,t:'Hammers of light spiral outward from you, striking all they pass.',v:r=>[(2+Math.floor(r/5))+' hammers',ds(1.3*SKM(r))+' a hit']},
bolt:{n:'Holy Bolt',ic:'bolt',cost:5,cd:.45,t:'A quick shot of light. The undead take half as much again.',v:r=>[ds(1.9*SKM(r)),'Undead '+ds(2.85*SKM(r))]},
holy:{n:'Consecrate',ic:2,cost:28,cd:9,t:'Holy ground burns monsters that stand on it, and heals and protects you.',v:r=>[ds(1.2*SKM(r))+' a second','Reach '+(118+4*r),'Lasts 5 s']},
ward:{n:'Divine Shield',ic:'shield',cost:25,cd:16,t:'A bubble of light that soaks up blows until it breaks or fades.',v:r=>['Soaks '+pc(.35+.06*(r-1))+' of your health','Lasts 7 s']},
fist:{n:"Heaven's Fist",ic:'fist',cost:36,cd:9,t:'A fist of light slams down from the sky, then bolts fly out in every direction.',v:r=>[ds(5*SKM(r)),'Reach '+(130+2*r),(8+Math.floor(r/3))+' bolts']},
light:{n:'Holy Light',ic:'light',aura:'#ffd860',t:'You slowly heal, and the undead near you burn.',v:r=>['Heals '+(.6+.2*r).toFixed(1)+'% a second','Undead '+ds(.4*SKM(r))+' a second']},
fire:{n:'Holy Fire',ic:'fire',aura:'#ff7a1e',t:'Scorches every enemy that comes close.',v:r=>[ds(.6*SKM(r))+' a second','Reach '+(150+3*r)]},
cold:{n:'Holy Cold',ic:'cold',aura:'#6cc8ff',t:'Enemies near you move and strike more slowly. Bosses are slowed half as much.',v:r=>['Slows '+pc(slowOf(r)),'Reach '+(190+3*r)]},
might:{n:'Might',ic:'might',aura:'#ff5a3a',t:'Everything you do hits harder.',v:r=>['+'+pc(.1+.04*(r-1))+' damage']},
retri:{n:'Retribution',ic:'retri',aura:'#c86cff',t:'Whatever strikes you is struck back.',v:r=>[ds(.8*SKM(r))+' back at them']}};
const slowOf=r=>1-1/(1.3+.07*r);
var SKT={Paladin:[['Combat','#e0a040',['slam','zeal','charge','cleave','judge']],['Holy','#ffe08a',['hammer','bolt','holy','ward','fist']],['Auras','#b98aff',['light','fire','cold','might','retri']]]};
const SKALL=()=>SKT[cls]?SKT[cls].flatMap(b=>b[2]):[],skBase=id=>p.st?.r?.[id]||0,gearSk=id=>p.eq.reduce((a,i)=>a+(i?.sk&&(i.sk.k==id||i.sk.k=='all'&&(!i.sk.c||i.sk.c==cls))?i.sk.n:0),0),skRank=id=>{const b=skBase(id);return b?b+gearSk(id):0};
const skPic=id=>{const c=SKD[id].ic;return typeof c=='number'?SKPIC[SKD[id].cl||'Paladin']?.[c]||'':SKIC[c]},skSpent=()=>Object.values(p.st.r).reduce((a,b)=>a+b,0);
function skPoints(){return p.st?p.lv+(p.bonus||0)-skSpent():0}
const skOpen=id=>{for(const b of SKT[cls]){const i=b[2].indexOf(id);if(i>=0)return i==0||skBase(b[2][i-1])>0}return false};
const auraOn=()=>SKT[cls]&&p.st?.aura&&skBase(p.st.aura)?p.st.aura:null,SKCD={};
/* the four buttons show the skills he put on them */
function skBar(){for(let i=0;i<4;i++){const id=p.st.bar[i],d=id&&SKD[id];C.sk[i]=d?[d.n,d.cost,d.cd]:['Empty',0,0];cds[i]=id?Math.max(0,((SKCD[id]||0)-performance.now())/1000):0}SKBARK=''}
let SKBARK='';
function skInit(){if(!SKT[cls])return;C={...CL[cls],sk:CL[cls].sk.map(k=>[...k])};let fresh=false;
if(!p.st){fresh=p.lv>1||p.rank.some(v=>v)||p.tree.some(v=>v>=0);const back=p.rank.reduce((a,r)=>a+25*r*(r+1),0);p.gold+=back;p.rank=[0,0,0,0];p.tree=[-1,-1,-1,-1];p.passive=[0,0,0];p.st={r:{},bar:[null,null,null,null],aura:null}}
for(const k in SKCD)delete SKCD[k];skBar();p.hp=Math.min(p.hp,maxHp());return fresh}
{const s0=start;start=function(n){s0(n);if(skInit()){save();say('You have a new skill tree. All your points are ready to spend')}}}
{const r0=reset0;reset0=function(){r0();if(p){p.soak=0;p.chg=null}for(const k in SKCD)delete SKCD[k];if(p?.st&&SKT[cls])skBar()}}
/* learning, and taking it all back at the trainer */
function skLearn(id){if(!skOpen(id)||skPoints()<1||skBase(id)>=10)return;p.st.r[id]=skBase(id)+1;if(p.st.r[id]==1&&!SKD[id].pas){if(SKD[id].aura){if(!p.st.aura)p.st.aura=id}else{const i=p.st.bar.indexOf(null);if(i>=0&&!p.st.bar.includes(id))p.st.bar[i]=id}}skBar();save();sfx('level')}
function skPut(id,i){const b=p.st.bar,o=b.indexOf(id),was=b[i];if(o==i){b[i]=null}else{if(o>=0)b[o]=was;b[i]=id}skBar();save()}
function skTrainer(m,el,done){const n=skPoints(),sp=skSpent(),c=sp*15;el(m,'button','wide',`Skill tree (${n} point${n==1?'':'s'} to spend)`,()=>treeScreen(trainer));el(m,'button','wide',sp?`Take back all ${sp} points (${c} gold)`:'No points spent yet',()=>{p.gold-=c;p.st={r:{},bar:[null,null,null,null],aura:null};skBar();p.hp=Math.min(p.hp,maxHp());done('Every point is yours to spend again.')},!sp||p.gold<c)}

/* ---- casting ---- */
const UNDEAD={walker:1,scrapper:1,stalker:1,captain:1,warden:1,herald:1,varkhul:1,morveth:1,waker:1},stun=(e,t)=>{if(e.hp>0)e.stun=Math.max(e.stun||0,e.b?t*.3:t)},knock=(e,a,v)=>{if(e.b!=2&&!(e.inv>0))e.kb={vx:Math.cos(a)*(e.b?v*.35:v),vy:Math.sin(a)*(e.b?v*.35:v),t:.34}};
{const h0=hit;hit=function(e,d){if(CUR?.holy&&UNDEAD[e.type])d*=1.5;h0(e,d)}}
{const c0=cast;
/* an old skill, with its picture and moves, at the strength asked for */
const old=(i,m)=>{const k=[C.sk[i],p.rank[i],p.r,cds];C.sk[i]=[k[0][0],0,1];p.rank[i]=(m-1)/.2;cds=[0,0,0,0];try{c0(i)}finally{C.sk[i]=k[0];p.rank[i]=k[1];p.r=k[2];cds=k[3]}};
cast=function(i){if(!SKT[cls]||!p?.st||DEATH&&!inTown)return c0(i);if(!run||inTown||p.dying>0)return;const id=p.st.bar[i];if(!id)return treeScreen();if(cds[i]>0||p.chg)return;const s=SKD[id];if(p.r<s.cost)return say('Not enough '+C.res);
const r=skRank(id);if(!r)return;if(atCursor(()=>skDo(id,r,old))===false)return;p.r=Math.max(0,p.r-s.cost);const cd=(s.cdf?s.cdf(r):s.cd)*(1-cdr());cds[i]=cd;SKCD[id]=performance.now()+cd*1000}}
function skDo(id,r,old){const m=SKM(r),d=power()*m,t=near(p,450),a=t?Math.atan2(t.y-p.y,t.x-p.x):p.face||0,aim=t?{x:t.x,y:t.y}:{x:p.x+Math.cos(a)*170,y:p.y+Math.sin(a)*170};
if(t)p.left=t.x<p.x;const pose=(k,T)=>{p.sk=k;p.castT=T;p.swT=-1};
if(SKDO[id])return SKDO[id]({r,m,d,t,a,aim,pose,old});
if(id=='slam'){pose(1,.45);sfx('swing');const o={x:p.x+Math.cos(a)*58,y:p.y+Math.sin(a)*46};anim('aegis',{x:p.x,y:p.y,a,d:.42});vLater(.12,null,()=>{for(const e of inReach(o,112)){hit(e,d*2.2);stun(e,1.2+.06*r);knock(e,Math.atan2(e.y-p.y,e.x-p.x),720)}anim('shock',{x:o.x,y:o.y+10,r:150,c:'#ffd35a',dust:1,d:.42});boom({x:o.x,y:o.y-20},'holy',150,0,.32);vShake(.28);sfx('boom')});return}
if(id=='zeal'){const n=4+Math.floor(r/3),gap=Math.max(.05,.5/n);p.castT=0;for(let k=0;k<n;k++)vLater(.02+k*gap,null,()=>{const c=inReach(p,98).sort((x1,y1)=>D(p,x1)-D(p,y1)),e=c[0];p.atkT=.34;p.swT=-1;if(!e){anim('slash3',{x:p.x+Math.cos(a)*48,y:p.y-26+Math.sin(a)*30,a:a+(k%2?1:-1)*.9,d:.2});return}anim('slash3',{x:e.x,y:e.y-e.ht*.42,a:Math.atan2(e.y-p.y,e.x-p.x)+(k%2?1:-1)*1.1,d:.22});hit(e,power()*.95*m);if(k%2==0)sfx('swing')});return}
if(id=='charge'){pose(1,.34);p.chg={a:mouseLive()||!joy?a:Math.atan2(joy.dy,joy.dx),t:(270+6*r)/900,d:d*2,seen:new Set(),st:leg(1)};p.ward=Math.max(p.ward||0,.35);sfx('swing');return}
if(id=='cleave'){pose(0,.42);const R0=128+3*r;sfx('swing');anim('cleave',{x:p.x,y:p.y-14,r:R0,a:a-2.2,d:.42});vLater(.13,null,()=>{for(const e of inReach(p,R0))hit(e,d*2.6);anim('shock',{x:p.x,y:p.y+12,r:R0*1.05,c:'#ffb93a',d:.34});vShake(.18);sfx('hit')});return}
if(id=='judge')return old(3,m*1.28);
if(id=='hammer'){pose(0,.3);const n=(2+Math.floor(r/5))*(leg(0)?2:1),o=R()*6.283;for(let k=0;k<n;k++)FLY.push({kind:'hammer',cx:p.x,cy:p.y,x:p.x,y:p.y,a:o+k*6.283/n,go:0,d:d*1.3,r:34,f:{holy2:1},hit:new Map(),T:0});sfx('cast');return}
if(id=='bolt'){pose(0,.24);skBolt(p,a,d*1.9,.95);sfx('cast');return}
if(id=='holy'){const n=zones.length;old(2,m);for(const z of zones.slice(n))z.r+=(4*r-2)*(leg(2)?2:1);return}
if(id=='ward'){pose(2,.5);p.soak=p.soakMax=maxHp()*(.35+.06*(r-1));p.soakT=7;p.soakAt=performance.now();anim('shock',{x:p.x,y:p.y+12,r:90,c:'#ffe08a',d:.4});sfx('level');return}
if(id=='fist'){pose(2,.6);const o={x:aim.x,y:aim.y},q=130+2*r,n=8+Math.floor(r/3);anim('mark2',{...o,r:q,d:.5});anim('hfist',{...o,d:.95});vLater(.46,null,()=>{for(const e of inReach(o,q)){hit(e,d*5);stun(e,1)}boom({x:o.x,y:o.y-24},'holy',330,0,.6);anim('shock',{x:o.x,y:o.y+8,r:q*1.25,c:'#ffd35a',dust:1,d:.5});anim('scorch',{x:o.x,y:o.y+4,r:q*.6,hot:'#ffd35a',d:1.4});for(let k=0;k<n;k++)skBolt(o,k*6.283/n+.2,d*.8,.5);vShake(.5);sfx('boom')})}}
function skBolt(o,a,d,t){sh.push({x:o.x,y:o.y,vx:Math.cos(a)*540,vy:Math.sin(a)*540,d,t,seen:new Set(),kind:'holy',big:12,fx:{holy:1}})}
/* a hero in a holy bubble, or with Retribution up */
function SOAK(v){if(!p?.st||!SKT[cls])return v;v=soakX(v);if(auraOn()=='retri'&&WHO?.e&&WHO.e.hp>0&&!(WHO.e.rtAt>performance.now()-220)){const e=WHO.e;e.rtAt=performance.now();const w=power()*.8*SKM(skRank('retri'));vLater(.01,null,()=>{if(e.hp>0){anim('spikes3',{x:e.x,y:e.y+e.s*.5,d:.4,h:e.ht*.6});hit(e,w)}})}
if(p.soak>0){const a=Math.min(p.soak,v);p.soak-=a;p.soakHit=performance.now();if(p.soak<=0)soakEnd(1);return v-a}return v}
function soakEnd(broke){p.soak=0;anim('shock',{x:p.x,y:p.y+4,r:broke?130:70,c:'#ffe08a',d:.35});if(broke){for(let i=0;i<16;i++)burst({x:p.x,y:p.y-34},'#ffe9a0',1,260);sfx('hit')}}
{const d0=dmgMul;dmgMul=function(E){return d0(E)+(p?.st&&auraOn()=='might'?.1+.04*(skRank('might')-1):0)}}
{const u0=update;update=function(dt){u0(dt);if(!p?.st||!SKT[cls]||inTown||!run||p.dying>0)return;
const c=p.chg;if(c){c.t-=dt;let L=900*dt,X=p.x,Y=p.y;while(L>0){const s=Math.min(12,L);L-=s;p.x+=Math.cos(c.a)*s;p.y+=Math.sin(c.a)*s;fix(p,14)}p.face=c.a;p.left=Math.cos(c.a)<0;p.castT=.2;p.sk=1;p.ghosts=(p.ghosts||[]).concat({x:X,y:Y,t:.16});chips(p.x,p.y+12,2,['#a89078','#ffe08a'],.3,3);
let wall=Math.hypot(p.x-X,p.y-Y)<900*dt*.35;for(const e of en)if(e.hp>0&&!c.seen.has(e)&&D(p,e)<e.s+42){c.seen.add(e);const q=Math.atan2(e.y-p.y,e.x-p.x);hit(e,c.d);knock(e,q,640);if(c.st)stun(e,2);if(e.b)wall=true}
if(c.t<=0||wall){p.chg=null;p.castT=.12;anim('shock',{x:p.x+Math.cos(c.a)*24,y:p.y+12,r:120,c:'#ffd35a',dust:1,d:.36});vShake(.22);sfx('boom')}}
if(p.soak>0&&(p.soakT-=dt)<=0)soakEnd(0);
const A=auraOn();if(A){const r=skRank(A);if(A=='light')p.hp=Math.min(maxHp(),p.hp+maxHp()*(.006+.002*r)*dt);p.auT=(p.auT||0)-dt;if(p.auT<=0){p.auT=.5;const w=power()*SKM(r);
if(A=='light')for(const e of inReach(p,180))if(UNDEAD[e.type]&&!e.idle)hit(e,w*.2);
if(A=='fire')for(const e of inReach(p,150+3*r))if(!e.idle){hit(e,w*.3);if(e.hp>0){e.burn=Math.max(e.burn||0,.7);e.bdps=Math.max(e.bdps||0,w*.15)}}
if(A=='cold'){const s=slowOf(r);for(const e of inReach(p,190+3*r)){e.cold=performance.now()+650;e.coldBy=e.b?s*.5:s}}}}}}
{const t0=think;think=function(e,dt){if(e.stun>0){e.stun-=dt;return}t0(e,e.cold>performance.now()?dt*(1-e.coldBy):dt)}}

/* ---- pictures in the fight ---- */
const FISTIM=IM('/*FISTI*/');
UNDER.mark2=(a,q)=>{x.save();x.globalAlpha=.2+q*.35;x.translate(a.x,a.y);x.scale(1,.66);dot({x:0,y:0},a.r*q,'#ffcf4a');x.globalAlpha=.9;x.strokeStyle='#fff0b0';x.lineWidth=3;x.beginPath();x.arc(0,0,a.r,0,7);x.stroke();x.rotate(q*2);for(let i=0;i<8;i++){x.rotate(.7854);x.fillStyle='#ffe9a0';x.fillRect(-2,-a.r*.94,4,a.r*.16)}x.restore()};
OVER.hfist=(a,q)=>{const land=.47,u=Math.min(1,q/land),f=q>land?1-(q-land)/(1-land):1,H=150,w=H*(FISTIM.width||62)/(FISTIM.height||110),Y=a.y+6-(1-u*u*u)*520;x.save();x.globalCompositeOperation='lighter';for(const[k,c,al]of[[1.9,'#ffb020',.28],[1.1,'#ffd860',.45],[.45,'#ffffff',.55]]){x.globalAlpha=al*f*Math.min(1,u*2);const g=x.createLinearGradient(0,a.y-560,0,a.y);g.addColorStop(0,c+'00');g.addColorStop(.35,c);g.addColorStop(1,c);x.fillStyle=g;x.fillRect(a.x-w*k/2,a.y-560,w*k,560)}x.restore();glowAt(a.x,Y-H*.4,130,'#ffcf50',.7*f);if(FISTIM.width){x.globalAlpha=Math.min(1,f*2.2);x.drawImage(FISTIM,a.x-w/2,Y-H,w,H)}};
OVER.aegis=(a,q)=>{const e=1-Math.pow(1-Math.min(1,q*2.2),3),al=Math.min(1,(1-q)*2);x.save();x.translate(a.x+Math.cos(a.a)*(26+34*e),a.y-24+Math.sin(a.a)*(18+26*e));x.globalCompositeOperation='lighter';for(let i=0;i<3;i++){x.globalAlpha=al*(.75-i*.2);x.strokeStyle=['#fff','#ffe08a','#ffa020'][i];x.lineWidth=(16-i*2)*(1-q)+3;x.save();x.scale(1,.72);x.beginPath();x.arc(-Math.cos(a.a)*30,-Math.sin(a.a)*30,40+e*44+i*9,a.a-.95,a.a+.95);x.stroke();x.restore()}x.restore();glowAt(a.x+Math.cos(a.a)*62,a.y-24+Math.sin(a.a)*46,70,'#ffd35a',al*.7)};
OVER.slash3=(a,q)=>{const L=62,al=1-q,u=Math.min(1,q*2.4);x.save();x.translate(a.x,a.y);x.rotate(a.a);x.globalCompositeOperation='lighter';for(const[w,c,k]of[[15,'#ff9a20',.4],[8,'#ffd860',.8],[3,'#fff',1]]){x.globalAlpha=al*k;x.fillStyle=c;x.beginPath();x.moveTo(-L*.5,0);x.quadraticCurveTo(-L*.5+L*u*.5,-w-8,-L*.5+L*u,0);x.quadraticCurveTo(-L*.5+L*u*.5,w*.2-6,-L*.5,0);x.fill()}x.restore()};
OVER.cleave=(a,q)=>{const s=Math.min(1,q*1.9),al=Math.min(1,(1-q)*2.2),n=26;x.save();x.translate(a.x,a.y);x.scale(1,.62);x.globalCompositeOperation='lighter';x.lineCap='butt';for(let i=0;i<n;i++){const u=i/n,b=a.a+s*6.6-u*3.1;if(b<a.a)break;x.globalAlpha=al*(1-u)*.8;x.strokeStyle=a.red?(i<3?'#fff':i<11?'#ff9a60':'#e03414'):i<3?'#fff':i<11?'#ffe08a':'#ff9a20';x.lineWidth=a.r*.34*(1-u*.6);x.beginPath();x.arc(0,0,a.r*.8,b-.1195,b);x.stroke()}x.restore()};
OVER.spikes3=(a,q)=>{const g=q<.25?q/.25:1-(q-.25)/.75*.4,al=Math.min(1,(1-q)*2);x.globalAlpha=al;for(let i=0;i<5;i++){const X=a.x+(i-2)*13,h=a.h*g*(i%2?.7:1);x.fillStyle='#2a0a3a';x.beginPath();x.moveTo(X-6,a.y+2);x.lineTo(X+(i-2)*4,a.y-h-2);x.lineTo(X+6,a.y+2);x.fill();x.fillStyle=i%2?'#a050e0':'#d8a0ff';x.beginPath();x.moveTo(X-3.5,a.y);x.lineTo(X+(i-2)*4,a.y-h);x.lineTo(X+2,a.y);x.fill()}};
{const s0=shot;shot=function(s){if(s.kind!='holy')return s0(s);const X=s.x,Y=s.y-24,a=Math.atan2(s.vy,s.vx),t=performance.now();x.save();x.translate(X,Y);x.rotate(a);x.globalCompositeOperation='lighter';const g=x.createLinearGradient(-64,0,8,0);g.addColorStop(0,'#ffb02000');g.addColorStop(1,'#ffd860');x.fillStyle=g;x.beginPath();x.moveTo(-64,0);x.lineTo(2,-9);x.lineTo(2,9);x.fill();x.restore();glowAt(X,Y,34,'#ffcf50',.9);x.save();x.translate(X,Y);x.rotate(t/160);x.fillStyle='#fffbe0';for(let i=0;i<4;i++){x.rotate(1.5708);x.beginPath();x.moveTo(-3.5,0);x.lineTo(0,-15);x.lineTo(3.5,0);x.fill()}x.restore();return true}}
/* the ring under him, one look for each aura */
function auraRing(A){const c=SKD[A].aura,t=performance.now(),X=p.x,Y=p.y+14,r=62+Math.sin(t/420)*3;x.save();x.translate(X,Y);x.scale(1,.42);x.globalCompositeOperation='lighter';const g=x.createRadialGradient(0,0,r*.2,0,0,r*1.25);g.addColorStop(0,c+'00');g.addColorStop(.7,c+'44');g.addColorStop(1,c+'00');x.fillStyle=g;x.fillRect(-90,-90,180,180);x.strokeStyle=c;x.globalAlpha=.85;x.lineWidth=3;x.beginPath();x.arc(0,0,r,0,7);x.stroke();x.lineWidth=1.5;x.beginPath();x.arc(0,0,r*.78,0,7);x.stroke();x.rotate(t/2600);
for(let i=0;i<8;i++){x.rotate(.7854);x.save();x.translate(0,-r*.89);x.fillStyle=c;if(A=='light'){x.fillRect(-1.5,-8,3,16);x.fillRect(-6,-4,12,3)}else if(A=='fire'){x.beginPath();x.moveTo(-5,7);x.quadraticCurveTo(-4,-3,0,-11);x.quadraticCurveTo(4,-3,5,7);x.fill()}else if(A=='cold'){for(let k=0;k<3;k++){x.rotate(1.047);x.fillRect(-1,-8,2,16)}}else if(A=='might'){x.beginPath();x.moveTo(-5,6);x.lineTo(0,-10);x.lineTo(5,6);x.lineTo(0,2);x.fill()}else{x.beginPath();x.moveTo(-4,4);x.lineTo(0,-17);x.lineTo(4,4);x.fill()}x.restore()}x.restore();
/* what drifts up out of it */for(let i=0;i<7;i++){const u=(t/1500+i*.143)%1,a=i*2.4+Math.floor(t/1500+i*.143)*1.7,q=46*(.5+.5*Math.sin(i*5.1));x.globalAlpha=Math.sin(u*Math.PI)*.8;x.fillStyle=i%3?c:'#fff';const k=A=='cold'?2:3;x.fillRect(Math.round(X+Math.cos(a)*q+Math.sin(u*6+i)*4),Math.round(Y+Math.sin(a)*q*.42-u*(A=='cold'?26:52)),k,k)}x.globalAlpha=1}
{const h0=hero;hero=function(H){const A=!inTown&&p&&!(p.dying>0)&&!(p.roll>0)?auraOn():null;if(A){x.save();auraRing(A);x.restore()}h0(H);
if(!inTown&&p?.soak>0){const t=performance.now(),g=Math.min(1,(t-p.soakAt)/180),k=p.soak/p.soakMax,hit2=Math.max(0,1-(t-(p.soakHit||0))/200),end=p.soakT<1.2?.6+.4*Math.sin(t/60):1,rx=H*.52*g+hit2*3,ry=H*.66*g+hit2*3,X=p.x,Y=p.y-H*.42;x.save();x.translate(X,Y);x.scale(1,ry/rx);x.globalCompositeOperation='lighter';const q=x.createRadialGradient(0,0,rx*.45,0,0,rx);q.addColorStop(0,'#ffd86000');q.addColorStop(.82,'#ffcf5038');q.addColorStop(1,'#fff0b0b0');x.globalAlpha=end*(.55+.45*k);x.fillStyle=q;x.beginPath();x.arc(0,0,rx,0,7);x.fill();x.strokeStyle='#fff3c0';x.lineWidth=2+hit2*4;x.stroke();x.globalAlpha=end*.7;x.strokeStyle='#fff';x.lineWidth=4;x.lineCap='round';x.beginPath();x.arc(0,0,rx*.84,-2.6,-1.9);x.stroke();x.restore()}}}
{const f0=foes;foes=function(){f0();const t=performance.now();for(const e of en){if(e.hp<=0)continue;const top=e.y+e.s*.8-e.ht;if(e.stun>0)for(let i=0;i<3;i++){const a=t/210+i*2.094,X=e.x+Math.cos(a)*17,Y=top-4+Math.sin(a)*5;x.save();x.translate(X,Y);x.rotate(t/300+i);x.fillStyle='#5a3a00';x.fillRect(-5,-2.5,10,5);x.fillRect(-2.5,-5,5,10);x.fillStyle='#ffe25a';x.fillRect(-4,-1.5,8,3);x.fillRect(-1.5,-4,3,8);x.restore()}
if(e.cold>t){x.save();x.globalAlpha=.5;x.strokeStyle='#8fdcff';x.lineWidth=2;x.beginPath();x.ellipse(e.x,e.y+e.s*.8,e.ht*.26,e.ht*.09,0,0,7);x.stroke();x.fillStyle='#dff6ff';for(let i=0;i<3;i++){const u=(t/900+i*.33+(e.seed||0))%1;x.globalAlpha=1-u;x.fillRect(e.x+Math.sin(i*2.1+u*5)*e.ht*.22,e.y-e.ht*.5+u*e.ht*.5,3,3)}x.restore()}}}}

/* ---- the buttons ---- */
const auraBtn=document.createElement('button');auraBtn.id='auraBtn';auraBtn.innerHTML='<img alt="">';auraBtn.setAttribute('aria-label','Change aura');document.getElementById('tpBtn').after(auraBtn);
function nextAura(){if(!p?.st||!SKT[cls]||!run||inTown||p.dying>0)return;const L=SKALL().filter(k=>SKD[k].aura&&skBase(k)),i=L.indexOf(p.st.aura);if(!L.length)return;p.st.aura=L.length==1?(i<0?L[0]:null):L[(i+1)%L.length];p.auT=0;say(p.st.aura?SKD[p.st.aura].n+' aura':'No aura');if(p.st.aura)anim('shock',{x:p.x,y:p.y+12,r:110,c:SKD[p.st.aura].aura,d:.4});sfx('magic');save()}
auraBtn.onpointerdown=e=>{e.preventDefault();e.stopPropagation();nextAura()};addEventListener('keydown',e=>{if(e.target.tagName!='INPUT'&&!e.repeat&&e.key.toLowerCase()=='q')nextAura()});
{const h0=hud;hud=function(){h0();const on=p?.st&&SKT[cls];const has=on&&!inTown&&SKALL().some(k=>SKD[k].aura&&skBase(k));auraBtn.style.display=has?'flex':'none';if(has){const A=auraOn(),k=A||'off';if(auraBtn.k!=k){auraBtn.k=k;auraBtn.firstChild.src=skPic(A||SKALL().find(k=>SKD[k].aura&&skBase(k)));auraBtn.style.borderColor=A?SKD[A].aura:'#555';auraBtn.style.opacity=A?1:.45}}
if(DEATH)SKBARK='';if(!on||DEATH)return;const K=p.st.bar.join()+cls,B=[...$('skills').children];if(SKBARK!=K&&B.every(b=>b.querySelector('img'))){SKBARK=K;B.forEach((b,i)=>{const id=p.st.bar[i],m=b.querySelector('img');b.setAttribute('aria-label',id?SKD[id].n:'Choose a skill');m.style.visibility=id?'':'hidden';if(id)m.src=skPic(id)})}
B.forEach((b,i)=>{if(!p.st.bar[i]){b.lastChild.textContent='+';b.style.opacity=.5}})}}

/* ---- ranks on gear ---- */
{const e0=enrich;enrich=function(it){it=e0(it)||it;if(!SKT[cls]||it.rar<2||it.sk||Math.random()>(it.rar==3?.65:.25))return it;const all=it.rar==3&&Math.random()<.28,L=SKALL();it.sk={k:all?'all':L[Math.random()*L.length|0],n:all?1+(Math.random()<.25):1+(Math.random()*(it.rar==3?3:1.4)|0),c:cls};return it}}
{const m0=modText;modText=function(i){const s=i.sk?`<span style="color:#6ea8ff"><b>+${i.sk.n} to ${i.sk.k=='all'?'all '+i.sk.c+' skills':SKD[i.sk.k].n}</b></span>`:'';const t=m0(i);return s&&t?s+(t[0]=='<'&&t.startsWith('<br>')?'':'<br>')+t:s||t}}

/* ---- the tree ---- */
let SKSEL=null,SKTAP={};/* two quick taps on a skill put a point in it */
function treeArt(c,box,pos){const w=box.clientWidth,h=box.clientHeight,k=Math.min(2,devicePixelRatio||1);c.width=w*k;c.height=h*k;c.style.width=w+'px';c.style.height=h+'px';const g=c.getContext('2d');g.scale(k,k);let sd=7;const rn=()=>(sd=(sd*16807)%2147483647)/2147483647;const T=SKT[cls],cw=w/3;
T.forEach(([n,col,ids],b)=>{const X=b*cw+4,W=cw-8,cx=X+W/2,top=4;const path=(d=0)=>{g.beginPath();g.moveTo(X+d,h-4-d);g.lineTo(X+d,top+34);g.quadraticCurveTo(X+d,top+12+d,cx,top+d);g.quadraticCurveTo(X+W-d,top+12+d,X+W-d,top+34);g.lineTo(X+W-d,h-4-d);g.closePath()};
g.save();path();g.clip();g.fillStyle='#1a171d';g.fillRect(X,0,W,h);
/* cut stone */for(let y=top,r=0;y<h;y+=24,r++)for(let q=X-(r%2)*26;q<X+W;q+=52){const v=20+rn()*13|0;g.fillStyle=`rgb(${v+3},${v},${v+5})`;g.fillRect(q+1,y+1,50,22);g.fillStyle='#ffffff09';g.fillRect(q+1,y+1,50,2);g.fillStyle='#0005';g.fillRect(q+1,y+21,50,2);for(let i=0;i<5;i++){g.fillStyle=rn()<.5?'#0003':'#ffffff08';g.fillRect(q+rn()*50,y+rn()*22,2+rn()*5,1)}}
const q=g.createRadialGradient(cx,h*.42,10,cx,h*.42,h*.62);q.addColorStop(0,col+'3c');q.addColorStop(1,col+'00');g.fillStyle=q;g.fillRect(X,0,W,h);const s=g.createLinearGradient(0,0,0,h);s.addColorStop(0,'#000a');s.addColorStop(.25,'#0000');s.addColorStop(.8,'#0000');s.addColorStop(1,'#0009');g.fillStyle=s;g.fillRect(X,0,W,h);g.restore();
for(const[d,c1,l]of[[0,'#0a0608',6],[1,'#6a4c22',4],[1.5,'#c89a4a',1.6],[6,'#5a4020',1]]){path(d);g.strokeStyle=c1;g.lineWidth=l;g.stroke()}
/* the lines between them light up when they are open */ids.forEach((id,i)=>{if(!i)return;const[x1,y1]=pos(b,i-1,w,h),[x2,y2]=pos(b,i,w,h),lit=skBase(ids[i-1])>0;for(const[l,c1]of lit?[[10,'#000a'],[7,col+'55'],[4,col],[1.5,'#fffbe0']]:[[10,'#000a'],[5,'#4a4048'],[2,'#6a5e66']]){g.strokeStyle=c1;g.lineWidth=l;g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.stroke()}})})}
{const t0=treeScreen;treeScreen=function(back){if(!SKT[cls]||!p?.st)return t0(back);screen('');const m=$('menu');m.classList.add('skt');const close=()=>{m.style.display='none';run=1},E=(q,t,k,h,f)=>{const e=document.createElement(t);if(k)e.className=k;if(h!=null)e.innerHTML=h;if(f)e.onclick=f;q.append(e);return e},again=()=>{const y=m.scrollTop;treeScreen(back);$('menu').scrollTop=y};
const n=skPoints(),T=SKT[cls];if(!SKSEL||!SKD[SKSEL]||!SKALL().includes(SKSEL))SKSEL=T[0][2][0];
const hd=E(m,'div','skh');E(hd,'h1','','Skill tree');E(hd,'b','skp'+(n?' has':''),`${n} point${n==1?'':'s'} to spend`);if(back)E(hd,'button','skb','Back',back);E(hd,'button','x','\u2715',close).setAttribute('aria-label','Close');
const wrap=E(m,'div','skw'),box=E(wrap,'div','skbox'),cv2=E(box,'canvas'),card=E(wrap,'div','skcard');
const pos=(b,i,w,h)=>[b*w/3+Math.max(34,w*.055)+4,46+(h-46-14)*(i+.5)/5];
T.forEach(([name,col,ids],b)=>{const t=E(box,'div','sktt',name);t.style.left=(b+.5)/3*100+'%';t.style.color=col;ids.forEach((id,i)=>{const r=skBase(id),g=r?gearSk(id):0,open=skOpen(id),d=SKD[id],e=E(box,'button','skn'+(r?' on':'')+(open?'':' shut')+(open&&n&&r<10?' can':'')+(SKSEL==id?' sel':''),`<img src="${skPic(id)}" alt=""><u>${r}${g?`<i>+${g}</i>`:''}</u>`,()=>{const t=performance.now(),two=SKTAP.id==id&&t-SKTAP.t<420;SKTAP=two?{}:{id,t};SKSEL=id;if(two)skLearn(id);again()});e.style.setProperty('--c',col);const L=E(box,'span','sknm'+(r?' on':open?' op':''),d.n);L.b=b;L.i=i;L.onclick=()=>e.click();e.setAttribute('aria-label',`${d.n}, rank ${r}${g?' plus '+g:''}${open?'':', locked'}`);e.b=b;e.i=i;if(p.st.aura==id)e.classList.add('live')})});
const place=()=>{if(!box.isConnected)return;const w=box.clientWidth,h=box.clientHeight,s=Math.max(38,Math.min(72,(h-60)/5-9,w/3-24));for(const e of box.querySelectorAll('.skn')){const[X,Y]=pos(e.b,e.i,w,h);e.style.left=X-s/2+'px';e.style.top=Y-s/2+'px';e.style.width=e.style.height=s+'px'}for(const e of box.querySelectorAll('.sknm')){const[X,Y]=pos(e.b,e.i,w,h);e.style.left=X+s/2+20+'px';e.style.top=Y+'px';e.style.width=(e.b+1)*w/3-X-s/2-30+'px'}treeArt(cv2,box,pos)};place();requestAnimationFrame(place);onresize0=place;
const id=SKSEL,d=SKD[id],r=skBase(id),g=gearSk(id),open=skOpen(id),br=T.find(b=>b[2].includes(id)),prev=br[2][br[2].indexOf(id)-1];
E(card,'div','skc1',`<img src="${skPic(id)}" alt=""><div><b>${d.n}</b><span>${r?`Rank ${r}${r&&g?` <i>+${g}</i>`:''} of 10`:'Not learned'}</span></div>`);E(card,'p','',d.t+(d.cost?` <small>${d.cost} ${C.res}, every ${d.cdf?+d.cdf(Math.max(1,r+g)).toFixed(1):d.cd} s</small>`:d.pas?' <small>Always on once you learn it</small>':' <small>Free. One aura at a time</small>'));
const now=r?r+g:0,row=(t,k,c)=>E(card,'div','skv '+c,`<small>${t}</small>`+d.v(k).map(v=>`<span>${v}</span>`).join(''));if(now)row('Now',now,'now');if(r<10)row(now?'Next':'Rank 1',now?now+1:1+g,'next');
const a=E(card,'button','skadd',!open?`Put a point in ${SKD[prev].n} first`:r>=10?'Full rank':n?(r?'Add a point':'Learn it'):'No points left',()=>{skLearn(id);again()});a.disabled=!open||!n||r>=10;
if(r&&d.aura)E(card,'button','skuse'+(p.st.aura==id?' on':''),p.st.aura==id?'Aura is on':'Use this aura',()=>{p.st.aura=p.st.aura==id?null:id;save();again()});
if(r&&id=='golem'){const q=E(card,'div','skbar three','<small>What it is made of</small>');for(const[k,n]of[['b','Bone'],['r','Blood'],['s','Iron']])E(q,'button',(p.st.gt||'b')==k?'on':'',n,()=>{p.st.gt=k;save();again()})}
if(r&&!d.aura&&!d.pas){const q=E(card,'div','skbar','<small>Put it on a button</small>');p.st.bar.forEach((o,i)=>{const e=E(q,'button',o==id?'on':'',(o?`<img src="${skPic(o)}" alt="">`:'')+`<u>${i+1}</u>`,()=>{skPut(id,i);again()});e.setAttribute('aria-label',`Button ${i+1}${o?', now '+SKD[o].n:', empty'}`)})}}}
let onresize0=null;addEventListener('resize',()=>onresize0&&onresize0());

/* test chest: gear that pushes a skill past 10 */
if(TESTCHEST){const t0=testChest;testChest=function(note){t0(note);if(!SKT[cls])return;const m=$('menu'),b=document.createElement('button');b.innerHTML='<b style="color:#6ea8ff">Ring with +4 to all '+cls+' skills</b><br><small>To test ranks past 10</small>';b.onclick=()=>{if(p.bag.length>=BAG)return testChest('Your bag is full.');p.bag.push({s:3,rar:3,v:10,test:1,cl:cls,leg:0,mods:{dmg:5},sk:{k:'all',n:4,c:cls}});save();sfx('legend');testChest('The ring is in your bag. Put it on to feel it.')};const L=[...m.querySelectorAll('button')].filter(q=>q.className!='x');L[0]?L[0].after(b):m.append(b)}}
