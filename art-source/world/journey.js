
/* =====================================================================
   THE JOURNEY: one walkable world. Every wave is a place on the road from
   town to the end. A hero keeps one world for good: each place is made from
   the hero's own seed, so it looks the same every time you come back.
   Within one sitting the monsters you killed stay dead.
   ===================================================================== */
const ZS=new Map(),WPW=[10,20,25,30,38,45,60,69,75],LASTW=76;
const wd=()=>p.world||(p.world={seed:Math.random()*4294967296>>>0,wps:[],deep:0});
const seeded=n=>{let a=n>>>0;return()=>{a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}};
const placeName=w=>w>=76?'The Gate of Hell':(w<=WOODS?ACTS[5]:areaOf(w)?ACTS[areaOf(w).act]:ACTS[6]).n;
const areaTitle=w=>w>=39&&w<=45?'The Buried Forge':w>=70&&w<76?'Hell':placeName(w).replace(/^(?!The )/,'The ');
const bossWave=w=>w%5==0||w==LASTW;
let TRAVEL=false,moving=false;
const veil=document.createElement('div');veil.id='veil';document.body.append(veil);
/* keep what happened in a place */
function keepZone(o){ZS.set(o.wave,{hero:saveKey,en:o.en.filter(e=>e.hp>0),drops:o.drops,corpses:o.corpses,CHEST:o.CHEST,finds:o.RM.finds,seen:o.RM.seen,total:o.RM.total,q:o.RM.qdone,boss:o.RM.bossDone})}
const keepHere=()=>{if(WORLD&&RM&&!inTown)keepZone({wave,en,drops,corpses,CHEST,RM})};
/* fade out, change the place, fade in */
function fade(f){if(moving)return;moving=true;run=0;joy=null;keys={};noWay();MOUSE.down=false;veil.className='on';setTimeout(()=>{try{f()}finally{requestAnimationFrame(()=>requestAnimationFrame(()=>{veil.className='';moving=false}))}},260)}
function arrive(w,how){const w0=wd(),fresh=!WORLD;TRAVEL=true;RNG=seeded(w0.seed+w*7919);try{if(fresh)enter(w);else{wave=w;spawn()}}finally{RNG=Math.random;TRAVEL=false}
const z=ZS.get(w),old=z&&z.hero==saveKey;if(old){en=z.en;drops=z.drops;corpses=z.corpses;CHEST=z.CHEST;if(CHEST)CHEST={...CHEST,bg:RM.bg};if(z.finds)RM.finds=z.finds;RM.total=z.total;RM.qdone=z.q;RM.bossDone=z.boss}
/* the way back, and the waypoint */
if(!RM.back){const s={x:p.x,y:p.y};RM.back={x:s.x,y:s.y+46};if(blocked(RM.back))RM.back={...s};RM.back.dn=1;RM.start=RM.start||s}
if(WPW.includes(w))RM.wp=wpSpot();
if(how=='back'){const d=RM.grid?RM.door:{x:RM.w/2,y:70};p.x=d.x;p.y=d.y+(RM.grid?74:80)}else if(how=='wp'&&RM.wp){p.x=RM.wp.x;p.y=RM.wp.y+44}else if(RM.back.south){p.x=RM.back.x;p.y=RM.back.y-86}else if(RM.grid){p.x=RM.back.x;p.y=RM.back.y+60}
p.map=RM;p.gx=null;fix(p,14);for(const m of mins){m.x=p.x;m.y=p.y;m.gx=null}RM.arm=0;
if(RM.grid){reveal();if(old&&z.seen){RM.seen.set(z.seen);RM.fogAt=null}}
w0.deep=Math.max(w0.deep,w);inTown=false;run=1;$('menu').style.display='none';if(how!='fwd'&&how!='wp'){areaCard.className=''}save()}
function goZone(w,how='fwd'){fade(()=>{keepHere();if(!inTown&&!practice)bank(1);arrive(w,how)})}
function walkHome(note,at){fade(()=>{keepHere();bank(1);if(at)tpos={x:at[0],y:at[1]};reset0();town(note)})}
/* a free spot for the waypoint, beside where you come in */
function wpSpot(){const s=RM.grid?RM.start:{x:p.x,y:p.y};for(const r of[150,120,190,90])for(const a of[Math.PI,0,Math.PI+.5,-.5,Math.PI-.5,.5,-1.57]){const X=s.x+Math.cos(a)*r,Y=s.y+Math.sin(a)*r*.8,o={x:X,y:Y};if(RM.grid?stands(X,Y,40)&&Math.hypot(X-RM.chest.x,Y-RM.chest.y)>90&&Math.hypot(X-RM.back.x,Y-RM.back.y)>110:!blocked({x:X-50,y:Y})&&!blocked({x:X+50,y:Y}))return o}return{x:s.x,y:s.y-40}}
/* the map makers: come in from the south, leave to the north */
const southWay=(g,soft,i,j)=>{for(let y=j;y<GR-2;y++)for(let a=-1;a<=1;a++){g[y*GC+i+a]=1;if(soft)soft[y*GC+i+a]=1}};
/* every step in the world */
{const u0=update;update=function(dt){if(WORLD&&p.dying>0&&!RM.lost){RM.lost=1;keepHere()}u0(dt);if(!run||moving||!p)return;
if(inTown){if(p.x>1496&&p.y>770)goZone(1);return}
if(!WORLD||p.dying>0||p.hp<=0)return;
const boss=bossWave(wave)&&en.find(e=>e.b&&!e.lair&&!e.sum),n=leftToKill();open=!boss;
if(bossWave(wave)&&!boss&&!RM.bossDone){RM.bossDone=1;p.best=Math.max(p.best,Math.floor(Math.min(wave,75)/5)*5);p.hp=Math.min(maxHp(),p.hp+maxHp()*.25);if(!RM.qdone){RM.qdone=1;questEvent('clear')}say(wave==LASTW?'It is over. Walk out, the town is safe':'The way on is open');save()}
if(!RM.qdone&&RM.total&&n<=doorAt()){RM.qdone=1;p.hp=Math.min(maxHp(),p.hp+maxHp()*.25);questEvent('clear')}
const dn=RM.grid?Math.hypot(p.x-RM.door.x,p.y-RM.door.y):p.y<90&&Math.abs(p.x-RM.w/2)<50?0:999,db=Math.hypot(p.x-RM.back.x,p.y-RM.back.y);
if(db>105&&dn>70)RM.arm=1;
if(RM.wp){const w=RM.wp,d=Math.hypot(p.x-w.x,p.y-w.y);if(d<64&&!wd().wps.includes(wave)){wd().wps.push(wave);bank(1);sfx('legend');anim('flash2',{x:w.x,y:w.y-10,r:150,c:'#4aa0ff',d:.7});say('Waypoint found. You can come back here from town')}
if(wpGo&&d<60){wpGo=0;return wpMenu()}if(wpGo&&!WAY)wpGo=0}
if(dn<46){if(open)return wave>=LASTW?walkHome('The town is safe. For now.'):goZone(wave+1);if(msgT<=0)say('Defeat '+NAMES[boss.type]+' to pass')}
if(RM.arm&&db<40)return wave==1?walkHome('Home again.',[1440,838]):goZone(wave-1,'back')}}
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
SPOTS.push([757,572,'Use the waypoint',()=>wpMenu()]);NPC.push([757,505]);
/* the road out of town, past the dungeon gate */
{const a=WALK.findIndex(q=>q[0]==1380&&q[1]==740);WALK.splice(a,1,[1385,745],[1405,800],[1540,812],[1540,872],[1370,868],[1240,838])}
let roadPic=null;function road(){if(roadPic||!WIM.width)return roadPic;const c=document.createElement('canvas'),P=2;c.width=130;c.height=80;const g=c.getContext('2d',{willReadFrequently:true}),pat=(k,f)=>{const[a,b,w,h]=WD[k],q=document.createElement('canvas');q.width=w;q.height=h;q.getContext('2d').drawImage(WIM,a,b,w,h,0,0,w,h);g.fillStyle=g.createPattern(q,'repeat');g.fillRect(0,0,130,80)};
const G=[];for(const k of['g0','cob','dirt']){g.clearRect(0,0,130,80);pat(k);G.push(g.getImageData(0,0,130,80))}const o=g.createImageData(130,80);for(let y=0;y<80;y++)for(let X=0;X<130;X++){const n=(y*130+X)*4,q=(vn(X/6,y/5)-.5)*12,mid=42-X*.02,d=Math.abs(y-mid)+q,far=X/130,src=d<13?(vn(X/9+3,y/7)>.45?G[1]:G[2]):G[0],al=Math.min(1,Math.max(0,(X-8-(d<13?0:34)+q*2.2)/30))*Math.min(1,Math.max(0,(y-(X>88?2:22)+q*2)/16));for(let i=0;i<3;i++)o.data[n+i]=src.data[n+i]*(d>12&&d<15?.55:.78);o.data[n+3]=255*(al>.5?1:al>.25&&(X+y)%2?1:0)}g.putImageData(o,0,0);return roadPic=c}
{const f0=townFx;townFx=function(){const r=road();if(r){x.imageSmoothingEnabled=false;x.drawImage(r,1276,764,260,160);for(const[k,X,Y,z,f]of[['bush',1448,928,.8,0],['pine',1512,934,.95,0],['oak',1530,806,.8,1],['bush',1470,800,.62,1]])wsp(k,X,Y,z,f);wsp('z_sgn',1392,812,.72)}f0();glowAt(1388,790,70,'#ffb04a',.22);
x.font="22px 'Grenze Gotisch',serif";x.textAlign='center';x.lineWidth=5;x.strokeStyle='#0c0810';x.fillStyle='#ffe2a0';x.strokeText('To the Gloomwood',1428,752);x.fillText('To the Gloomwood',1428,752)}}
/* signs, waypoints and the way back, drawn on the ground */
const sayAt=(t,X,Y)=>{x.font="20px 'Grenze Gotisch',serif";x.textAlign='center';x.lineWidth=5;x.strokeStyle='#0c0810';x.fillStyle='#ffe2a0';x.strokeText(t,X,Y);x.fillText(t,X,Y)};
{const r0=room;room=function(){r0();if(!WORLD||!RM.back)return;const t=performance.now(),b=RM.back,near2=(o,d)=>Math.hypot(o.x-p.x,o.y-p.y)<d;
glowAt(b.x,b.y,70,'#ffd98a',.22+.06*Math.sin(t/400));for(let i=0;i<3;i++){const u=(t/1400+i/3)%1,s=b.south||b.dn?1:-1;x.globalAlpha=Math.sin(u*Math.PI)*.9;x.strokeStyle='#ffe2a0';x.lineWidth=4;x.beginPath();x.moveTo(b.x-12,b.y+s*(-26+u*34));x.lineTo(b.x,b.y+s*(-17+u*34));x.lineTo(b.x+12,b.y+s*(-26+u*34));x.stroke()}x.globalAlpha=1;
if(near2(b,240))sayAt(wave==1?'Back to town':areaTitle(wave-1)==areaTitle(wave)?'Back':'Back to '+areaTitle(wave-1).replace('The ','the '),b.x,b.y+(b.south||b.dn?58:-44));
const d=RM.grid?RM.door:{x:RM.w/2,y:110};if(near2(d,300))sayAt(wave>=LASTW?'Home':areaTitle(wave+1)==areaTitle(wave)?'Onward':'To '+areaTitle(wave+1).replace('The ','the '),d.x,(RM.grid?RM.top:90)+62);
if(RM.wp){const w=RM.wp,on=wd().wps.includes(wave);if(on){glowAt(w.x,w.y-10,130,'#4aa0ff',.45+.1*Math.sin(t/300));glowAt(w.x,w.y-30,60,'#8ad0ff',.3)}wsp(on?'z_wp1':'z_wp0',w.x,w.y+30,1);if(on)for(let i=0;i<8;i++){const u=(t/1800+i/8)%1,a=i*2.4;x.globalAlpha=Math.sin(u*Math.PI);x.fillStyle='#c8ecff';x.fillRect(w.x+Math.cos(a)*40,w.y+6+Math.sin(a)*14-u*70,3,5)}x.globalAlpha=1;if(near2(w,170))sayAt(on?'Tap to travel':'Waypoint',w.x,w.y-58)}}}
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
f=minFrame(e.type,kind,i,N);if(!f)return;const k=ht/f.ph,W=f.width*k,H=f.height*k;x.save();x.translate(X+dx,Y+dy);x.scale(left?-1:1,sy);x.globalAlpha=al;x.drawImage(f,-W/2,-H,W,H);x.restore()}
/* regular monsters fall over when they die */
function fallen(c){const u=12-c.t,q=Math.min(1,u*3.4),e=1-(1-q)*(1-q),dir=c.left?1:-1,hop=Math.sin(Math.min(1,u*3.4)*Math.PI)*10;if(c.type=='crawler'||c.type=='stalker')return mon(c.type,c.x-dir*e*14,c.y+c.s*.8,c.ht,c.left,{sy:c.type=='crawler'?1-e*1.55:1-e*.85,al:Math.min(c.type=='stalker'?.5:.8,c.t/3),dy:c.type=='crawler'?-e*c.ht*.5-hop:0});
mon(c.type,c.x-dir*e*c.ht*.22,c.y+c.s*.8-e*c.ht*.1,c.ht,c.left,{rot:-dir*e*1.42,dy:-hop,al:Math.min(.85,c.t/3)})}

/* the hero remembers which map he stands on; that must never go into the save file */
{const s0=start;start=function(n){s0(n);const m=p.map;delete p.map;Object.defineProperty(p,'map',{value:m,writable:true,enumerable:false,configurable:true});save()}}

/* the imp's picture carries a sliver of the spider beside it; clean it once */
{const c0=()=>{const im=MS.cimp;if(!im.width||im.getContext)return;const c=document.createElement('canvas');c.width=im.width;c.height=im.height;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(im,0,0);const I=g.getImageData(0,0,c.width,c.height),d=I.data;for(let y=0;y<c.height;y++)for(let X=Math.floor(c.width*.86);X<c.width;X++){const n=(y*c.width+X)*4;if(y>c.height*.5)d[n+3]=0}g.putImageData(I,0,0);MS.cimp=c};if(MS.cimp.width)c0();else MS.cimp.addEventListener('load',c0,{once:true})}
