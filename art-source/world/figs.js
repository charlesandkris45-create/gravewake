
/* =====================================================================
   FIGURES: built once as solid figures and pictured from every side
   ===================================================================== */
const FG={pal:/*PALJ*/,folk:/*FOLKJ*/},FGI={pal:IM('/*PALI*/'),folk:IM('/*FOLKI*/')},FGD={};
const shadeSheet=n=>{const i=FGI[n];if(!i.width)return null;return FGD[n]||(FGD[n]=halfDark(i))};
function halfDark(i){const c=document.createElement('canvas');c.width=Math.ceil(i.width/2);c.height=Math.ceil(i.height/2);const g=c.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(i,0,0,i.width/2,i.height/2);g.globalCompositeOperation='source-in';g.fillStyle='#04050a';g.fillRect(0,0,c.width,c.height);return c}
/* s: size, feet at X,Y */
function figure(n,r,X,Y,s,al=1,shade=.4){const im=FGI[n];if(!im.width||!r)return;x.save();x.translate(X,Y);if(shade){const d=shadeSheet(n);x.save();x.transform(1,0,-.62,.3,0,0);x.globalAlpha=shade*al;x.drawImage(d,r[0]/2,r[1]/2,r[2]/2,r[3]/2,-r[4]*s,-r[5]*s,r[2]*s,r[3]*s);x.restore()}x.globalAlpha=al;x.drawImage(im,r[0],r[1],r[2],r[3],-r[4]*s,-r[5]*s,r[2]*s,r[3]*s);x.restore()}
const sideOf=(a,n)=>((Math.round(Math.atan2(Math.cos(a),Math.sin(a))/6.28319*n)%n)+n)%n;
/* the paladin: sixteen sides. He turns by stepping through them */
const FIGPX=118;
function figHero(a,H,al,leap,dy){const t=performance.now(),F=FG.pal,E=(l,n)=>Math.max(0,Math.min(1,1-l/n));if(!FGI.pal.width)return false;
let want=p.face??1.2;if(a=='atk'||a=='cast'){const T=a=='atk'?p.atkT:p.castT;if(!(p.swT>=T)){const e=inTown?null:ATKE||near(p,a=='atk'?C.range+20:420);p.swA=e?Math.atan2(e.y-p.y,e.x-p.x):mouseLive()?aimAngle():want}p.swT=T;want=p.swA}else p.swT=-1;
if(p.hd==null)p.hd=want;const dt=Math.min(.05,(t-(p.hdAt||t))/1000);p.hdAt=t;let d=((want-p.hd+Math.PI)%6.28319+6.28319)%6.28319-Math.PI;p.hd+=Math.sign(d)*Math.min(Math.abs(d),dt*(a=='atk'?26:15));
let L=F.idle,i=Math.floor(t/800)%2;if(a=='walk'){L=F.walk;i=Math.floor((p.stride||0)/(H*.125))%8}if(a=='atk'){const q=E(p.atkT,.4);L=F.atk;i=q<.2?0:q<.34?1:q<.55?2:q<.8?3:4}
if(a=='cast'){const q=E(p.castT,.55);if(p.sk===0){L=F.atk;i=q<.25?0:q<.4?1:q<.65?2:q<.85?3:4}else if(p.sk===1){L=F.atk;i=q<.6?2:4}else{L=F.cast;i=Math.floor(t/130)%2}}
if(a=='hurt'){L=F.hurt;i=0}if(a=='die'){L=F.die;i=p.dying>.95?0:1}if(a=='spin'){L=F.atk;i=2;p.hd=t/60%6.28}
const s=H*1.1/FIGPX,Y=-leap+3;figure('pal',L[i][sideOf(p.hd,16)],0,Y,s,al,a=='die'?.2:.42*(1-Math.min(.7,leap/H)));return true}

/* the people of the town, and their animals */
const TF=[['woman',820,700],['man',470,740],['elder',640,935],['woman',1080,520],['man',1010,820],['guard',1165,488,1],['dog',500,830],['dog',900,680],['cat',470,660]].map(([k,X,Y,post],i)=>({k,x:X,y:Y,hx:X,hy:Y,post,a:1.57,t:1+i*1.3,ph:i,mode:'idle',i:10+i}));
let roomy2=(X,Y)=>free(X,Y)&&free(X-16,Y)&&free(X+16,Y)&&free(X,Y-12)&&free(X,Y+10);const tfPath=(a,b)=>{const d=Math.hypot(b.x-a.x,b.y-a.y),n=Math.ceil(d/14);for(let i=1;i<=n;i++)if(!roomy2(a.x+(b.x-a.x)*i/n,a.y+(b.y-a.y)*i/n))return false;return true};
let tfAt=0;function townWalk(){const now=performance.now(),dt=Math.min(.05,(now-tfAt)/1000);tfAt=now;for(const f of TF){const d=Math.hypot(p.x-f.x,p.y-f.y),pet=f.k=='dog',cat=f.k=='cat';if(f.post){f.a=d<130?Math.atan2(p.y-f.y,p.x-f.x):2.2;continue}
if(cat&&d<74&&f.mode!='walk'){f.t=0;f.run=1}else if(!cat&&d<58&&f.mode=='walk'&&!pet){f.mode='idle';f.t=1.6}
if(f.mode=='walk'){const dx=f.to.x-f.x,dy=f.to.y-f.y,l=Math.hypot(dx,dy),v=(f.run?120:pet?62:cat?34:f.k=='elder'?19:30)*dt;f.a=Math.atan2(dy,dx);if(l<=v){f.mode='idle';f.run=0;f.t=(pet?1:2.5)+Math.random()*(cat?9:5)}else{f.x+=dx/l*v;f.y+=dy/l*v;f.ph+=v}}
else{if(d<95&&!cat)f.a=Math.atan2(p.y-f.y,p.x-f.x);if((f.t-=dt)<=0){f.t=.4;for(let k=0;k<12;k++){const a=Math.random()*7,r=60+Math.random()*(pet?230:170);let q={x:f.x+Math.cos(a)*r,y:f.y+Math.sin(a)*r*.7};if(pet&&d<330&&d>95&&Math.random()<.5)q={x:p.x+Math.cos(a)*56,y:p.y+Math.sin(a)*40};if(cat&&f.run&&Math.hypot(q.x-p.x,q.y-p.y)<150)continue;if(roomy2(q.x,q.y)&&tfPath(f,q)&&!TF.some(o=>o!=f&&Math.hypot(o.x-q.x,o.y-q.y)<44)){f.to=q;f.mode='walk';break}}}}}}
/* each figure walks at the speed its feet move */
const STEPPX={woman:5.2,elder:5,trainer:5.2,dog:6.2,cat:4.2};
function folkFig(f){const t=performance.now(),F=FG.folk,k=f.k,W=F[k+'_walk'],I=F[k+'_idle'];if(!W)return;if(k=='smith'&&f.mode=='work'&&!f.near){const q=swing(t),r=F.smith_work[Math.round(q*7)][0];figure('folk',r,f.x,f.y,1.06,1,.36);if(q>.9){const u=(t%SWING)/SWING-.71;if(u>0&&u<.2)for(let i=0;i<7;i++){const a=-2.8+i*.42,l=u*190*(.6+(i*37%10)/16);x.globalAlpha=1-u*5;x.fillStyle=i%2?'#ffd86a':'#ff8a2a';x.fillRect(Math.round(f.x+58+Math.cos(a)*l),Math.round(f.y-34+Math.sin(a)*l+u*u*500),2,2)}x.globalAlpha=1}return}
let a=f.a;if(f.im){/* the three shopkeepers */if(f.lx!=null&&Math.hypot(f.x-f.lx,f.y-f.ly)>.02){a=Math.atan2(f.y-f.ly,f.x-f.lx);f.gone=(f.gone||0)+Math.hypot(f.x-f.lx,f.y-f.ly)}else if(f.near)a=Math.atan2(p.y-f.y,p.x-f.x);else if(f.mode!='walk')a=k=='merchant'?1.57:1.3;else a=f.sa??1.57;f.lx=f.x;f.ly=f.y;if(f.sa==null)f.sa=a;let d=((a-f.sa+Math.PI)%6.28319+6.28319)%6.28319-Math.PI;f.sa=isFinite(d)?f.sa+d*.18:1.57;a=f.sa}else{if(f.sa==null)f.sa=a;let d=((a-f.sa+Math.PI)%6.28319+6.28319)%6.28319-Math.PI;f.sa+=d*.16;a=f.sa;f.gone=f.ph}
const go=f.mode=='walk',L=go?W[Math.floor((f.gone||0)/(STEPPX[k]||7))%8]:I[Math.floor(t/430+f.i)%4];figure('folk',L[sideOf(a,8)],f.x,f.y,k=='dog'||k=='cat'?1.05:1.06,1,.36)}
folkDraw=folkFig;folk=front=>{if(!front){folkMove();townWalk()}for(const f of[...FOLK,...TF].sort((a,b)=>a.y-b.y))if((f.y>p.y+14)==front)folkFig(f)};

/* =====================================================================
   THINGS WORTH A LOOK: barrels, crates, sacks, rubble and broken chests.
   Click one and see. Sometimes dust, sometimes treasure
   ===================================================================== */
const CACHE=['barrel','barrel','crate','crate','rubble','rubble','sack','chest'],DUST=['Nothing but dust','Empty. Someone got here first','Only rat bones','Rotten through. Nothing left'];
{const r0=rollFinds;rollFinds=function(){r0();for(const f of RM.finds)if(f.kind=='chest'){f.kind='cache';f.look=R()<.5?'chest':'rubble';f.luck=1}
const n=4+(R()*4|0),L=RM.rooms;for(let k=0,m=0;k<160&&m<n;k++){const q=L[R()*L.length|0],X=(q.x0+1+R()*Math.max(1,q.w-2))*TS,Y=(q.y0+1+R()*Math.max(1,q.h-2))*TS;if(![[0,0],[44,0],[-44,0],[0,34],[0,-40]].every(([a,b])=>stands(X+a,Y+b,12))||RM.finds.some(f=>Math.hypot(f.x-X,f.y-Y)<230)||RM.start&&Math.hypot(RM.start.x-X,RM.start.y-Y)<180||RM.door&&Math.hypot(RM.door.x-X,RM.door.y-Y)<200)continue;RM.finds.push({x:X,y:Y,seed:R()*9,kind:'cache',look:CACHE[R()*CACHE.length|0]});m++}}}
{const d0=drawFinds;drawFinds=function(){const t=performance.now();for(const f of RM.finds||[])if(f.kind=='cache'&&Math.abs(f.x-p.x)<900&&Math.abs(f.y-p.y)<640){const im=FGI.folk,r=FG.folk[f.look][f.done?1:0][0],near=!f.done&&Math.hypot(f.x-p.x,f.y-p.y)<150,sh=f.done&&f.at?Math.max(0,1-(t-f.at)/260):0;x.fillStyle='#0007';x.beginPath();x.ellipse(f.x,f.y+2,34,11,0,0,7);x.fill();if(near)glowAt(f.x,f.y-18,64,'#ffd98a',.24+.08*Math.sin(t/260));figure('folk',r,f.x+Math.sin(t/14)*3*sh,f.y,1,f.done?.86:1,.34);
if(near){const u=(t/1500+f.seed)%1;if(u<.35){const s=Math.sin(u/.35*3.14)*4;x.fillStyle='#fff3c8';x.fillRect(f.x+8-s,f.y-36,s*2+1,1.5);x.fillRect(f.x+8,f.y-36-s,1.5,s*2+1)}}}d0()}}
function openCache(f){if(f.done)return;f.done=1;f.at=performance.now();sfx('chest');if(p.x!=f.x)p.face=Math.atan2(f.y-p.y,f.x-p.x);chips(f.x,f.y-14,f.look=='rubble'?16:12,f.look=='rubble'?['#8a8a8e','#5a5a60','#b8b8bc']:f.look=='sack'?['#7a5a3a','#a08058']:['#8a6038','#5a3a20','#b88a52'],.9,6);
const lv=Math.round(lvOf(wave)),q=R()-(f.luck?.12:0)-(f.look=='chest'?.08:0),gold=n=>{p.ug+=n;return n},put=it=>{it.x=f.x+(R()-.5)*30;it.y=f.y+44;drops.push(it);sfx(it.set?'legend':['drop','magic','rare','legend'][it.rar])};
if(q<.09){let b=null;for(let k=0;k<14;k++){const it=item({x:0,y:0,b:3});if(!b||score(it)>score(b)&&it.rar>=b.rar)b=it;if(b.rar==3||b.set)break}gold(20+lv*4);put(b);anim('flash2',{x:f.x,y:f.y-20,r:150,c:colorOf(b),d:.6});say('Well hidden. This is the good stuff')}
else if(q<.34){put(item({x:0,y:0,b:3}));say('Something useful in here')}
else if(q<.68){const n=gold(6+Math.round(lv*(.8+R()*1.6)));say(n+' gold');if(R()<.4)drops.push({x:f.x+26,y:f.y+40,pot:R()<.5?0:1})}
else{say(DUST[R()*DUST.length|0]);if(R()<.4)gold(1+(R()*4|0))}}
const worldAt=e=>{const k=Math.max(.65,Math.min(1,innerHeight/520)),[X,Y]=unTilt(e.clientX,e.clientY);return{x:p.x+(X-innerWidth/2)/k,y:p.y+(Y-innerHeight/2)/k}};
const cacheNear=(o,r)=>{let b=null,bd=r;for(const f of RM?.finds||[])if(f.kind=='cache'&&!f.done){const d=Math.hypot(f.x-o.x,(f.y-16-o.y)*1.1);if(d<bd){bd=d;b=f}}return b};
let goCache=null;{const D0=cv.onpointerdown;cv.onpointerdown=e=>{goCache=null;if(run&&p&&!inTown&&!FL&&!(p.dying>0)&&!e.button){const f=cacheNear(worldAt(e),40);if(f&&!(e.pointerType=='mouse'&&en.some(q=>q.hp>0&&D(q,f)<50))){if(Math.hypot(f.x-p.x,f.y-p.y)<105){openCache(f);return}if(e.pointerType=='mouse'){goTo({x:f.x,y:f.y+30});goCache=f;return}}}return D0(e)};
const u0=update;update=function(dt){u0(dt);if(goCache&&!inTown&&p){if(goCache.done||!WAY&&Math.hypot(goCache.x-p.x,goCache.y-p.y)>=105)goCache=null;else if(Math.hypot(goCache.x-p.x,goCache.y-p.y)<78){noWay();openCache(goCache);goCache=null}}};
const a0=airSwing;airSwing=function(){const f=!FL&&cacheNear({x:p.x,y:p.y-10},84);a0();if(f)openCache(f)}}

/* ===== the portal from your book: torn open, dark inside, burning at the rim ===== */
const TPS=IM('/*TPSHEET*/');
drawTP=function(X,Y,age=9){const t=performance.now(),u=Math.min(1,age*2.2),s=u<1?1-Math.pow(1-u,3):1;x.save();x.fillStyle='#0009';x.beginPath();x.ellipse(X,Y+4,40,11,0,0,7);x.fill();glowAt(X,Y-46,120,'#2a62ff',(.4+.07*Math.sin(t/230))*s);glowAt(X,Y+4,86,'#3a74ff',.34*s);if(TPS.width){const n=Math.floor(t/85)%12,h=132*s,w=96*(.35+.65*s);x.imageSmoothingEnabled=false;x.drawImage(TPS,n*96,0,96,132,X-w/2,Y+10-h,w,h)}
for(let i=0;i<9;i++){const q=(t/1700+i/9)%1,a=i*2.4;x.globalAlpha=Math.sin(q*Math.PI)*.9*s;x.fillStyle=i%3?'#4a8cff':'#cfe6ff';x.fillRect(Math.round(X+Math.cos(a+q*2)*(30-q*8)),Math.round(Y-6-q*112),2,2)}x.restore()};

/* ===== what killed you ===== */
const FOE={walker:'a Skeleton',scrapper:'a Bone Scrapper',cimp:'a Red Imp',crawler:'a Venom Spider',stalker:'a Shadow Stalker'},BITE={walker:'It clawed you down up close.',scrapper:'It rushed in and tore into you.',cimp:'It swooped in and slashed you.',crawler:'It bit you, and the venom did the rest.',stalker:'It struck from the shadows.'};
const tagAll=e=>{if(!e)return;for(const h of hz)if(!h.by)h.by=e;for(const b of eb)if(!b.by)b.by=e};
{const t0=think;think=function(e,dt){t0(e,dt);tagAll(e)};const d0=die;die=function(e){d0(e);for(const h of hz)if(!h.by){h.by=e;h.burst=1}}}
let deathGo=0;const deathBox=document.createElement('div');deathBox.id='deathBox';document.body.append(deathBox);
function deathWords(){const w=WHO||{},e=w.by||w.e,nm=e?(e.b?NAMES[e.type]||'a boss':(e.elite?'a '+e.elite+' '+(FOE[e.type]||'monster').replace(/^an? /,''):FOE[e.type]||'a monster')):'the dark';
const how=!e?'You could not go on.':w.pool?'You stood too long in what it left burning on the ground.':w.burst?'It blew up as it died and took you with it.':w.vx!=null?'Its shot hit you from a distance.':w.r!=null||w.x2!=null?'You were caught in its attack on the ground.':w.dash?'It charged and ran you down.':e.b?'It cut you down up close.':BITE[e.type]||'It cut you down up close.';return[nm,how]}
function deathScreen(){if(deathBox.classList.contains('on'))return;const[nm,how]=deathWords(),lost=Math.floor((p.ug||0)/2);deathBox.innerHTML=`<h1>You have died</h1><p class="by">Slain by <b>${nm}</b></p><p>${how}</p><p class="sm">${practice||TRIAL?'This was a test, so nothing is lost.':`${areaTitle(wave)}, wave ${wave}. Your gear is safe${lost?', but you lose '+lost+' of the gold you were carrying':''}.`}</p><button>Return to town</button>`;deathBox.classList.add('on');deathBox.lastChild.onclick=()=>{deathBox.classList.remove('on');document.body.classList.remove('dead');deathGo=1}}
{const h0=hud;hud=function(){h0();const d=!inTown&&p&&p.dying>0;document.body.classList.toggle('dead',!!d);if(!d)deathBox.classList.remove('on')}}

/* ===== the attack button shows your hero's own swing ===== */
function atkPic(){const c=atkBtn.firstChild,S=SPR[cls],f=S.atk[0],own=FGI[HFIG[cls]]?.width;if(!f.width||atkBtn.cl==cls+!!own)return;atkBtn.cl=cls+!!own;const g=c.getContext('2d'),K={Paladin:['#7a5a1c','#ffe08a'],Barbarian:['#7a2c14','#ffb070'],Sorcerer:['#24407e','#a8d4ff'],Necromancer:['#1e5a3c','#9dffc0']}[cls];g.clearRect(0,0,176,176);const r=g.createRadialGradient(88,76,8,88,92,100);r.addColorStop(0,K[0]);r.addColorStop(1,'#08060a');g.fillStyle=r;g.fillRect(0,0,176,176);
g.lineCap='round';const far=C.range>100;if(!far)for(let i=0;i<20;i++){g.strokeStyle=K[1];g.globalAlpha=.75*(1-i/20);g.lineWidth=20*(1-i/22);g.beginPath();g.arc(82,96,70,.62-i*.105,.72-i*.105);g.stroke()}g.globalAlpha=1;g.imageSmoothingEnabled=false;
if(own){const n=HFIG[cls],q=FG[n].atk[2][3],z=1.62;g.drawImage(FGI[n],q[0],q[1],q[2],q[3],78-q[4]*z,166-q[5]*z,q[2]*z,q[3]*z)}else{const h=far?150:158,w=h*f.width/f.height;g.drawImage(f,(far?96:88)-w*(far?.45:.5),172-h,w,h)}}
{const h0=hud;hud=function(){h0();if(!inTown)atkPic()}}
