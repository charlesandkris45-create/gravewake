
/* =====================================================================
   THE OTHER THREE TREES: Sorcerer, Necromancer, Barbarian
   ===================================================================== */
const wallMax=r=>3+Math.floor(r/4);
Object.assign(SKIC,/*SKICONS2*/);FG.sum=/*SUMJ*/;FGI.sum=IM('/*SUMI*/');
{const S='Sorcerer',N='Necromancer',B='Barbarian',A=(cl,o)=>{for(const k in o){o[k].cl=cl;if(o[k].ic==null)o[k].ic=k}Object.assign(SKD,o)},ea=v=>ds(v)+' each';
A(S,{
fball:{n:'Fireball',ic:0,cost:14,cd:.8,t:'A ball of fire that bursts on whatever it hits.',v:r=>[ds(2.5*SKM(r)),'Blast 70']},
fwall:{n:'Fire Wall',cost:22,cd:5,t:'A line of flames rises in front of your enemies and burns all who cross it.',v:r=>[ds(1.3*SKM(r))+' a second','Lasts '+(4+.2*r).toFixed(1)+' s']},
fhydra:{n:'Fire Hydra',cost:22,cd:1.2,t:'A three-headed hydra that spits bursting fire. You can have three hydras out, in any mix.',v:r=>[ds(1.1*SKM(r))+' a shot','Lasts '+(10+.5*r)+' s']},
fnova:{n:'Fire Nova',cost:24,cd:5,t:'A ring of fire bursts out all around you.',v:r=>[ds(2.4*SKM(r)),'Reach '+(170+4*r)]},
meteor:{n:'Meteor',cost:36,cd:7,t:'A burning rock falls from the sky and leaves the ground on fire.',v:r=>[ds(5*SKM(r)),'Reach '+(130+2*r)]},
ibolt:{n:'Ice Bolt',cost:6,cd:.45,t:'A quick shard of ice that slows what it hits.',v:r=>[ds(1.8*SKM(r)),'Slows '+pc(slowOf(r))]},
farmor:{n:'Frozen Armour',cost:20,cd:12,t:'Ice covers you. You take less damage, and whatever strikes you is chilled and cut.',v:r=>['Takes off '+pc(1-1/(1.18+.04*r)),ds(.6*SKM(r))+' back','Lasts '+(20+r)+' s']},
ihydra:{n:'Ice Hydra',cost:22,cd:1.2,t:'A hydra that spits ice and slows your enemies.',v:r=>[ds(.95*SKM(r))+' a shot','Slows '+pc(slowOf(r)),'Lasts '+(10+.5*r)+' s']},
orb:{n:'Frozen Orb',cost:30,cd:4,t:'A slow, spinning ball that sprays shards of ice everywhere.',v:r=>[ds(.55*SKM(r))+' a shard','Slows '+pc(slowOf(r))]},
blizz:{n:'Blizzard',cost:38,cd:8,t:'A storm of ice falls on your enemies.',v:r=>[ds(1.1*SKM(r))+' a shard','Reach '+(150+4*r),'Lasts '+(5+.15*r).toFixed(1)+' s']},
cbolt:{n:'Charged Bolt',cost:9,cd:.6,t:'Little sparks skitter along the ground.',v:r=>[(3+Math.floor(r/2))+' sparks',ea(1*SKM(r))]},
tele:{n:'Teleport',ic:3,cost:14,cd:3,cdf:r=>Math.max(.5,3.2-.2*r),t:'Blink away in the direction you are moving.',v:r=>['Every '+Math.max(.5,3.2-.2*r).toFixed(1)+' s']},
lhydra:{n:'Lightning Hydra',cost:22,cd:1.2,t:'A hydra whose lightning jumps from one enemy to the next.',v:r=>[ds(.8*SKM(r))+' a strike','Jumps '+(2+Math.floor(r/5)),'Lasts '+(10+.5*r)+' s']},
chain:{n:'Chain Lightning',ic:2,cost:22,cd:2.5,t:'Lightning that bounces through a whole pack.',v:r=>[ds(1.9*SKM(r))+' each','Up to 5 enemies']},
tstorm:{n:'Thunderstorm',cost:35,cd:20,t:'A storm follows you and strikes your enemies by itself.',v:r=>[ds(2.2*SKM(r))+' a bolt','Lasts '+(14+r)+' s']}});
A(N,{
bspear:{n:'Bone Spear',ic:2,cost:12,cd:.9,t:'A spear of bone goes through every enemy in its path.',v:r=>[ds(2.2*SKM(r))]},
pnova:{n:'Poison Nova',cost:26,cd:6,t:'A ring of poison that eats away at everything around you.',v:r=>[ds(5*SKM(r))+' over 5 s','Reach '+(190+4*r)]},
bwall:{n:'Bone Wall',cost:12,cd:1,t:'A wall of bone bursts up and holds monsters back until they smash through it.',v:r=>['Up to '+wallMax(r)+' walls',ds(1.2*SKM(r)),pc(.22*SKM(r))+' of your health a piece','Lasts '+(5+.4*r).toFixed(1)+' s']},
orain:{n:'Ossuary Rain',cost:22,cd:3.5,t:'Fling a body into the air. It bursts and rains bone on your enemies.',v:r=>[ds(4*SKM(r)),'Reach '+(130+3*r)]},
cexp:{n:'Corpse Explosion',ic:1,cost:12,cd:.8,t:'Blow up the bodies near you, up to four at once.',v:r=>[ds(2.2*SKM(r))+' a body']},
rskel:{n:'Raise Skeleton',ic:0,cost:18,cd:2.5,t:'Two skeletons rise and fight for you until they fall. Cast it again to raise more or mend them.',v:r=>['Up to '+(2+Math.floor(r/2)),ds(.7*SKM(r))+' a blow']},
smage:{n:'Skeleton Mage',cost:22,cd:3,t:'A mage of bone that throws bolts from the back.',v:r=>['Up to '+(1+Math.floor(r/3)),ds(.9*SKM(r))+' a bolt']},
golem:{n:'Golem',cost:30,cd:6,t:'A giant to stand in their way. Bone is toughest, blood heals you, iron strikes back.',v:r=>[ds(1.9*SKM(r))+' a blow',pc(2.2*SKM(r))+' of your health']},
hound:{n:'Grave Hound',cost:20,cd:4,t:'A pack of skeletal dogs that run your enemies down.',v:r=>[(2+Math.floor(r/4))+' hounds',ds(.75*SKM(r))+' a bite']},
revive:{n:'Revive',cost:30,cd:2,t:'A fallen monster gets up and fights for you until it is killed.',v:r=>['Up to '+(1+Math.floor((r-1)/3)),ds(1.1*SKM(r))+' a blow']},
amp:{n:'Amplify Damage',ic:'amp',cost:10,cd:1,t:'Cursed monsters take more damage from everything.',v:r=>['+'+pc(.3+.05*(r-1))+' damage','Reach '+(170+5*r),'8 s']},
weak:{n:'Weaken',cost:10,cd:1,t:'Cursed monsters hit you far more softly.',v:r=>['Takes off '+pc(1-1/(1.3+.07*r)),'Reach '+(170+5*r),'8 s']},
gaze:{n:'Hollow Gaze',cost:14,cd:2,t:'Cursed monsters may drop extra loot when they die.',v:r=>[(8+1.5*(r-1)).toFixed(1)+'% chance','Reach '+(170+5*r),'8 s']},
decrep:{n:'Decrepify',cost:14,cd:2,t:'Slows cursed monsters to a crawl. Bosses are slowed half as much.',v:r=>['Slows '+pc(1-1/(1.9+.12*r)),'Reach '+(170+5*r),'6 s']},
pact:{n:'Grave Pact',cost:28,cd:12,t:'Cursed monsters turn on each other for a few seconds. Bosses are too strong for it.',v:r=>[ds(1.2*SKM(r))+' a blow',(3+.15*r).toFixed(1)+' s']}});
A(B,{
bcleave:{n:'Cleave',cost:10,cd:.9,t:'A wide swing through everything in front of you.',v:r=>[ds(2.1*SKM(r)),'Reach '+(116+2*r)]},
leap:{n:'Leap',ic:1,cost:15,cd:4,t:'Jump into a pack and smash down, stunning all around you.',v:r=>[ds(2.2*SKM(r)),'Stun 1.2 s']},
dswing:{n:'Double Swing',cost:8,cd:.7,t:'Two fast blows, one after the other, on up to three enemies.',v:r=>[ds(1.5*SKM(r))+' a blow']},
whirl:{n:'Whirlwind',ic:0,cost:30,cd:4,t:'Spin through your enemies and hit everything you touch.',v:r=>[ds(2.8*SKM(r))+' a second','2.5 s']},
split:{n:'Earthsplitter',ic:3,cost:25,cd:4,t:'Slam the ground and crack it open in a long line.',v:r=>[ds(3*SKM(r))]},
howl:{n:'Howl',cost:10,cd:10,t:'Monsters around you run in fear.',v:r=>[(2.5+.15*r).toFixed(1)+' s','Reach '+(240+6*r)]},
ishout:{n:'Iron Shout',cost:15,cd:12,t:'Your skin turns hard as iron and you take less damage.',v:r=>['Takes off '+pc(1-1/(1.25+.06*r)),'Lasts '+(18+r)+' s']},
roar:{n:'Battle Roar',ic:2,cost:15,cd:9,t:'Monsters around you take more damage from everything.',v:r=>['+'+pc(.25+.04*(r-1))+' damage','7 s']},
bcall:{n:'Bloodcall',cost:20,cd:14,t:'Heals you for every monster near you.',v:r=>['Heals '+(3+.4*r).toFixed(1)+'% for each','Reach '+(230+5*r)]},
whorn:{n:'War Horn',cost:30,cd:28,t:'Blow the horn. You hit harder, move faster and strike true for a short time.',v:r=>['+'+pc(.2+.03*(r-1))+' damage','+15% speed, +8% crit',(12+.3*r).toFixed(1)+' s']},
blust:{n:'Bloodlust',pas:1,t:'Every blow you strike fills your rage faster.',v:r=>['+'+(2+1.2*r).toFixed(1)+' Rage a blow']},
frenz:{n:'Frenzy',pas:1,t:'You swing faster the more rage you have.',v:r=>['Up to +'+(25+5*r)+'% attack speed']},
unstop:{n:'Unstoppable',pas:1,t:'While you are full of rage nothing can slow or hold you, and you take less damage.',v:r=>['From '+Math.max(35,85-4*r)+' Rage','Takes off '+pc(1-1/(1.08+.02*r))]},
ramp:{n:'Rampage',pas:1,t:'Every kill fills your rage and heals you.',v:r=>['+'+(3+.5*r)+' Rage','Heals '+(1+.15*r).toFixed(1)+'%']},
zerk:{n:'Berserk',cost:30,cd:8,t:'Let all of your rage out at once. The more you have, the harder it hits.',v:r=>['Up to '+ds(7*SKM(r)),'Reach '+(155+3*r)]}});
Object.assign(SKT,{[S]:[['Fire','#ff8a30',['fball','fwall','fhydra','fnova','meteor']],['Cold','#7ccfff',['ibolt','farmor','ihydra','orb','blizz']],['Lightning','#b9a0ff',['cbolt','tele','lhydra','chain','tstorm']]],
[N]:[['Bone and Poison','#b8e070',['bspear','pnova','bwall','orain','cexp']],['Summoning','#5fe0a0',['rskel','smage','golem','hound','revive']],['Curses','#d080ff',['amp','weak','gaze','decrep','pact']]],
[B]:[['Combat','#e0a060',['bcleave','leap','dswing','whirl','split']],['Warcries','#ffd070',['howl','ishout','roar','bcall','whorn']],['Fury','#ff6048',['blust','frenz','unstop','ramp','zerk']]]})}
const chillE=(e,r,t=2)=>{if(!(e.hp>0))return;const s=slowOf(r);e.cold=performance.now()+t*1000;e.coldBy=e.b?s*.5:s},now2=()=>performance.now()/1000;
{const h0=hit;hit=function(e,d){if(e.ampT>0)d*=1+e.ampK;const a=e.hp;h0(e,d);const f=CUR?.chl;if(f&&e.hp>0)chillE(e,f)}}

/* ---- Sorcerer ---- */
const hydra=(el,r,m,aim)=>{const H=mins.filter(q=>q.al=='hyd');if(H.length>=3)H[0].t=0;const o={x:aim.x,y:aim.y};const q=Math.min(1,170/(D(p,o)||1));o.x=p.x+(o.x-p.x)*q;o.y=p.y+(o.y-p.y)*q;fix(o,20);mins=mins.filter(q=>q.t>0);mins.push({al:'hyd',el,x:o.x,y:o.y,t:10+.5*r,r,m,cd:.55,age:0});anim('grave',{x:o.x,y:o.y+6,d:.8});anim('shock',{x:o.x,y:o.y+6,r:80,c:{f:'#ff8a30',i:'#8fdcff',l:'#b9a0ff'}[el],dust:1,d:.4})};
Object.assign(SKDO,{
fball({m,old}){old(0,m)},
fwall({r,m,d,a,aim,pose}){pose(2,.45);const n=9,b=a+1.5708;for(let i=0;i<n;i++){const u=(i-(n-1)/2)*34,o={x:aim.x+Math.cos(b)*u,y:aim.y+Math.sin(b)*u*.85};if(!okAt(o.x,o.y))continue;mins.push({al:'fw',x:o.x,y:o.y,t:4+.2*r+Math.abs(u)*.002,age:-Math.abs(u)*.0022,d:d*.455,cd:.1+i*.03,s:R()*9})}sfx('cast')},
fhydra({r,m,aim,pose}){pose(2,.5);hydra('f',r,m,aim);sfx('cast')},ihydra({r,m,aim,pose}){pose(2,.5);hydra('i',r,m,aim);sfx('cast')},lhydra({r,m,aim,pose}){pose(2,.5);hydra('l',r,m,aim);sfx('cast')},
fnova({r,d,pose}){pose(1,.5);const q=170+4*r,o={x:p.x,y:p.y};anim('fring',{...o,y:o.y+8,r:q,d:.5});for(const e of inReach(o,q))vLater(.32*Math.min(1,D(o,e)/q),{burn:1},()=>{if(e.hp>0)hit(e,d*2.4)});boom({x:o.x,y:o.y-16},'fire',190);vShake(.25);sfx('boom')},
meteor({r,d,aim,pose}){pose(0,.6);const q=130+2*r,n=leg(0)&&0?3:1,o={x:aim.x,y:aim.y};anim('mark',{...o,r:q,d:.7});anim('meteor',{...o,wait:.12,d:.58});vLater(.7,{burn:1},()=>{area(o,q,d*5);boom({x:o.x,y:o.y-24},'fire',360,0,.6);anim('scorch',{x:o.x,y:o.y+4,r:q*.75,hot:'#ff8a1e',d:2.2});anim('shock',{x:o.x,y:o.y+8,r:q*1.3,c:'#ff8a1e',dust:1,d:.45});throwRocks(o.x,o.y,14,null,240);for(let i=0;i<7;i++){const a=i*.9+R(),k=q*(.25+R()*.45);mins.push({al:'fw',x:o.x+Math.cos(a)*k,y:o.y+Math.sin(a)*k*.75,t:2.2+R(),age:0,d:d*.25,cd:.3+R()*.2,s:R()*9})}vShake(.5);sfx('boom')})},
ibolt({r,d,a,pose}){pose(0,.24);sh.push({x:p.x,y:p.y,vx:Math.cos(a)*560,vy:Math.sin(a)*560,d:d*1.8,t:.95,seen:new Set(),kind:'icebolt',big:12,fx:{chl:r}});sfx('cast')},
farmor({r,pose}){pose(1,.45);p.farm=20+r;p.farmR=r;anim('frost',{x:p.x,y:p.y+10,r:90,d:.6});sfx('level')},
orb({r,d,a,pose}){pose(0,.4);mins.push({al:'orb',x:p.x+Math.cos(a)*24,y:p.y+Math.sin(a)*20,a,t:1.9,age:0,d:d*.55,r,cd:0,q:0});sfx('cast')},
blizz({r,d,aim,pose}){pose(1,.55);mins.push({al:'bz',x:aim.x,y:aim.y,rad:(150+4*r)*(leg(1)?1.6:1),t:5+.15*r,age:0,d:d*1.1,r,cd:.1});sfx('cast')},
cbolt({r,d,a,pose}){pose(0,.3);const n=3+Math.floor(r/2);for(let i=0;i<n;i++){const q=a+(i-(n-1)/2)*Math.min(.34,2.4/n);sh.push({x:p.x,y:p.y+10,vx:Math.cos(q)*250,vy:Math.sin(q)*250,d,t:1.5+R()*.4,seen:new Set(),kind:'spark',big:12,w0:q,fx:{}})}sfx('cast')},
tele({m,old}){const f={x:p.x,y:p.y},n=new Set(AN),G=(p.ghosts||[]).slice(),F=fx.slice();old(3,m);fx=F;/* no trail and no pillars: a flash where he left, a small ring of lightning where he lands */
p.ghosts=G;p.blink=0;AN=AN.filter(a=>n.has(a)||a.k!='beam');minsFollow(f);anim('tgo',{...f,d:.2});anim('tland',{x:p.x,y:p.y,d:.34})},
chain({m,old}){old(2,m*1.055)},
tstorm({r,pose}){pose(1,.6);p.tst=14+r;p.tstR=r;p.tstK=.2;anim('shock',{x:p.x,y:p.y+12,r:140,c:'#b9a0ff',d:.5});sfx('cast')},

/* ---- Necromancer ---- */
bspear({m,old}){old(2,m)},
pnova({r,d,pose}){pose(3,.5);const q=190+4*r,o={x:p.x,y:p.y};anim('pring',{x:o.x,y:o.y+8,r:q,d:.65});for(const e of inReach(o,q))vLater(.45*Math.min(1,D(o,e)/q),null,()=>{if(e.hp>0){hit(e,d*.3);e.rot=5;e.rotD=Math.max(e.rotD||0,d*.5)}});sfx('boom')},
bwall({r,m,d,a,aim,pose}){pose(3,.45);const W=[...new Set(mins.filter(q=>q.al=='bw').map(q=>q.wid))],wid=performance.now(),hp=maxHp()*.22*m;/* one too many: the oldest crumbles */if(W.length>=wallMax(r)){const old=Math.min(...W);for(const q of mins)if(q.wid==old)q.t=Math.min(q.t,.3)}const b=a+1.5708,k=Math.min(1,.62),c={x:p.x+(aim.x-p.x)*k,y:p.y+(aim.y-p.y)*k};for(let i=0;i<9;i++){const u=(i-4)*27,o={x:c.x+Math.cos(b)*u,y:c.y+Math.sin(b)*u*.85};if(!okAt(o.x,o.y))continue;mins.push({al:'bw',x:o.x,y:o.y,wid,hp,max:hp,t:5+.4*r,age:-Math.abs(u)*.0016,s:R()*9});for(const e of inReach(o,30))if(!(e.bwAt>now2()-.5)){e.bwAt=now2();hit(e,d*1.2);knock(e,a,420)}}vShake(.2);sfx('boom')},
orain({r,d,aim,pose}){const c=corpses.filter(c=>D(c,p)<430&&!c.used).sort((x1,y1)=>D(x1,aim)-D(y1,aim))[0];if(!c){say('No bodies nearby');return false}pose(3,.55);corpses.splice(corpses.indexOf(c),1);const o={x:aim.x,y:aim.y},q=130+3*r;const B0=.98;chips(c.x,c.y,14,['#efe6c8','#a59a7c','#54e08a'],1,6);boom({x:c.x,y:c.y-14},'soul',110,0,.4);anim('shock',{x:c.x,y:c.y+8,r:92,c:'#54e08a',dust:1,d:.45});anim('ossup',{x:c.x,y:c.y,x2:o.x,y2:o.y-135,d:B0});anim('osspath',{x:c.x,y:c.y+6,x2:o.x,y2:o.y,r:q,d:1.75});sfx('magic');vShake(.12);
/* it gathers over them, then lets go */vLater(B0-.03,null,()=>{boom({x:o.x,y:o.y-135},'soul',210,0,.45);anim('shock',{x:o.x,y:o.y-128,r:120,c:'#b8ffd0',d:.3});vShake(.22);sfx('boom')});
for(let i=0;i<30;i++){const a=R()*7,k=q*Math.sqrt(R()),X=o.x+Math.cos(a)*k,Y=o.y+Math.sin(a)*k*.75;anim('bfall',{x:X,y:Y,wait:B0+i*.019,d:.27,w:20+R()*20});if(i%3==0)vLater(B0+.25+i*.019,null,()=>{chips(X,Y,5,['#efe6c8','#c8bd9a','#8a7f60'],.55,5);anim('shock',{x:X,y:Y+4,r:34,c:'#d8ccb0',dust:1,d:.28})})}
for(let k=0;k<4;k++)vLater(B0+.25+k*.15,null,()=>{for(const e of inReach(o,q))hit(e,d);vShake(.16+.05*k);sfx('hit')});vLater(B0+.72,null,()=>anim('shock',{x:o.x,y:o.y+8,r:q*1.15,c:'#d8ccb0',dust:1,d:.45}))},
cexp({m,old}){if(!corpses.length){say('No bodies nearby');return false}old(1,m*1.1)},
rskel({r,m,pose}){pose(0,.5);const max=(2+Math.floor(r/2))*(leg(0)?2:1),A=mins.filter(q=>q.al=='skel');for(const q of A)q.hp=q.max=ahp('skel',m);for(let i=0;i<2&&A.length+i<max;i++)ally('skel',r,m,{wait:i*.12});sfx('cast')},
smage({r,m,pose}){pose(0,.5);const max=(1+Math.floor(r/3))*(leg(0)?2:1),A=mins.filter(q=>q.al=='mage');for(const q of A)q.hp=q.max=ahp('mage',m);if(A.length<max)ally('mage',r,m);sfx('cast')},
golem({r,m,pose}){pose(0,.6);mins=mins.filter(q=>q.al!='golem');ally('golem',r,m,{gt:p.st.gt||'b'});vShake(.25);sfx('boom')},
hound({r,m,pose}){pose(0,.5);mins=mins.filter(q=>q.al!='hound');const n=(2+Math.floor(r/4))*(leg(0)?2:1);for(let i=0;i<n;i++)ally('hound',r,m,{wait:i*.09});sfx('cast')},
revive({r,m,aim,pose}){const c=corpses.filter(c=>FG.mob?.[c.type+'_idle']&&D(c,p)<430).sort((x1,y1)=>D(x1,aim)-D(y1,aim))[0];if(!c){say('No body to bring back');return false}pose(3,.6);corpses.splice(corpses.indexOf(c),1);const max=1+Math.floor((r-1)/3),A=mins.filter(q=>q.al=='rev');if(A.length>=max){const w=A.sort((a,b)=>a.hp-b.hp)[0];w.hp=0}ally('rev',r,m,{type:c.type,x:c.x,y:c.y,ht:KIND[c.type][3]*1.08});anim('skull',{e:{x:c.x,y:c.y,s:16,ht:60,hp:1},x:c.x,y:c.y,d:.9});sfx('magic')},
amp(o){curse(o,'#ff5a3a',(e,r)=>{e.ampT=8;e.ampK=.3+.05*(r-1)})},
weak(o){curse(o,'#8aa8e0',(e,r)=>{e.weakT=8;e.weakK=1-1/(1.3+.07*r);if(leg(3))e.frz=Math.max(e.frz||0,2)})},
gaze(o){curse(o,'#ffc040',(e,r)=>{e.gazeT=8;e.gazeK=.08+.015*(r-1)})},
decrep(o){curse(o,'#b060f0',(e,r)=>{e.cold=performance.now()+6000;const s=1-1/(1.9+.12*r);e.coldBy=e.b?s*.5:s;e.decT=6})},
pact(o){curse(o,'#ff70c0',(e,r)=>{if(e.b)return;e.pactT=3+.15*r;e.pactD=o.d*1.2})},

/* ---- Barbarian ---- */
bcleave({r,d,a,pose}){pose(0,.36);const q=116+2*r;sfx('swing');anim('cleave',{x:p.x,y:p.y-14,r:q,a:a-2.6,red:1,d:.36});vLater(.11,null,()=>{for(const e of inReach(p,q+20)){const w=Math.atan2(e.y-p.y,e.x-p.x)-a;if(Math.abs(Math.atan2(Math.sin(w),Math.cos(w)))<1.45||D(p,e)<44)hit(e,d*2.1)}vShake(.14);sfx('hit')})},
leap({m,old}){old(1,m*1.1)},
dswing({d,a}){p.castT=0;for(let k=0;k<2;k++)vLater(.03+k*.17,null,()=>{p.atkT=.34;p.swT=-1;sfx('swing');const L=inReach(p,104).sort((x1,y1)=>D(p,x1)-D(p,y1)).slice(0,3);if(!L.length)anim('slash3',{x:p.x+Math.cos(a)*50,y:p.y-26+Math.sin(a)*32,a:a+(k?-1:1)*.9,d:.22});for(const e of L){anim('slash3',{x:e.x,y:e.y-e.ht*.42,a:Math.atan2(e.y-p.y,e.x-p.x)+(k?-1:1)*1.1,d:.22});hit(e,d*1.5)}})},
whirl({m,old}){old(0,m);p.rank[0]=(m-1)/.2},
split({m,old}){old(3,m*1.2)},
howl({r,pose}){pose(2,.5);roarFx('#ffb060',0,'howl');for(const e of inReach(p,240+6*r))if(!e.b){e.fear=2.5+.15*r;e.atk=0}},
ishout({r,pose}){pose(2,.5);roarFx('#c8d8f0',0,'iron');p.ish=18+r;p.ishR=r},
roar({r,pose}){pose(2,.5);roarFx('#ff6a3a');for(const e of inReach(p,280)){e.ampT=7;e.ampK=.25+.04*(r-1)}},
bcall({r,pose}){pose(2,.5);roarFx('#ff4050',0,'blood');const L=inReach(p,230+5*r);for(const e of L.slice(0,14))anim('bdrain',{x:e.x,y:e.y-20,d:.6});p.hp=Math.min(maxHp(),p.hp+maxHp()*(.03+.004*r)*L.length);if(!L.length)say('No monsters near enough')},
whorn({r,pose}){pose(2,.6);roarFx('#ffd070',0,'horn');roarFx('#ffd070',.18,'');p.horn=12+.3*r;p.hornR=r;if(leg(2))p.hp=Math.min(maxHp(),p.hp+maxHp()*.5)},
zerk({r,d,pose}){const u=p.r/100,q=155+3*r;pose(0,.5);p.r=30;p.zerkT=.5;sfx('boom');vLater(.12,null,()=>{for(const e of inReach(p,q)){hit(e,d*(2+5*u));knock(e,Math.atan2(e.y-p.y,e.x-p.x),520)}boom({x:p.x,y:p.y-24},'fire',300+120*u);for(let i=0;i<2+2*u;i++)anim('shock',{x:p.x,y:p.y+10,r:q*(.8+i*.3),c:i%2?'#ffb060':'#ff3a1a',dust:1,wait:i*.07,d:.5});for(let i=0;i<12;i++)spike(p.x+Math.cos(i*.524)*q*.6,p.y+12+Math.sin(i*.524)*q*.42,30+R()*22);vShake(.3+.4*u)})}});
const roarFx=(c,w=0,k='roar')=>{anim('cry',{x:p.x,y:p.y,d:.6,wait:w});anim('shock',{x:p.x,y:p.y+12,r:230,c,dust:1,wait:w,d:.55});vShake(.18);if(k)shout(k)};
function curse({r,aim,pose},c,fn){pose(3,.45);const q=170+5*r,o={x:aim.x,y:aim.y};anim('hexring',{x:o.x,y:o.y+8,r:q,d:.6});anim('shock',{x:o.x,y:o.y+8,r:q*1.05,c,d:.5});let n=0;for(const e of inReach(o,q)){e.idle=0;fn(e,r);if(n++<10)anim('skull',{e,x:e.x,y:e.y,d:.8})}sfx('magic')}

/* ---- those who fight for him ---- */
const ALLYK={skel:{hp:.5,v:170,d:.7,cd:.85,ht:50,s:11,reach:26},mage:{hp:.36,v:145,d:.9,cd:1.25,ht:50,s:11,reach:300},golem:{hp:2.2,v:125,d:1.9,cd:1.35,ht:92,s:20,reach:36},hound:{hp:.34,v:270,d:.75,cd:.55,ht:38,s:12,reach:26},rev:{hp:.85,v:150,d:1.1,cd:1,ht:66,s:13,reach:26}},FIGHTS=m=>ALLYK[m.al]&&m.hp>0;
/* a teleport goes almost to the top of the screen, over trees and walls, to the farthest open ground that can also be walked to */
const tpFar=()=>Math.max(207,Math.min(460,VHK*.86));
function tpReach(q){if(!RM.grid)return true;const Q=[[Math.floor(p.x/24),Math.floor(p.y/24)]],S=new Set([Q[0].join()]),X=Math.floor(q.x/24),Y=Math.floor(q.y/24);for(let h=0;h<Q.length&&h<1600;h++){const[i,j]=Q[h];if(Math.abs(i-X)<2&&Math.abs(j-Y)<2)return true;for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1]]){const k=(i+a)+','+(j+b);if(!S.has(k)&&onFloor((i+a+.5)*24,(j+b+.5)*24)){S.add(k);Q.push([i+a,j+b])}}}return false}
function tpLand(a){for(let d=tpFar();d>=40;d-=10)for(const o of[0,.12,-.12,.24,-.24]){const q={x:p.x+Math.cos(a+o)*d,y:p.y+Math.sin(a+o)*d};if(okAt(q.x,q.y)&&(see(p,q)||tpReach(q))){p.x=q.x;p.y=q.y;p.gx=null;fix(p,14);return true}}return false}
/* whoever fights for him goes where he goes: hydras, skeletons, mages, golems, hounds and the revived keep their places around him. Walls and storms stay put */
function minsFollow(f){const L=mins.filter(m=>m.t>0&&(!m.al||m.al=='hyd'||ALLYK[m.al]));L.forEach((m,i)=>{const hy=m.al=='hyd',dx=m.x-f.x,dy=m.y-f.y,d=Math.hypot(dx,dy),far=hy?100:80,a0=d>1?Math.atan2(dy,dx):i*2.4,r0=Math.max(hy?50:26,Math.min(far,d));let at=null;
for(const k of[1,.7,.45]){for(const t of[0,.6,-.6,1.2,-1.2,1.9,-1.9,2.6,-2.6,3.14]){const q={x:p.x+Math.cos(a0+t)*r0*k,y:p.y+Math.sin(a0+t)*r0*k};if(okAt(q.x,q.y)&&see(p,q)&&(!hy||!L.some((o,j)=>j<i&&o.al=='hyd'&&D(o,q)<46))){at=q;break}}if(at)break}
at=at||{x:p.x+(i%3-1)*8,y:p.y+6};m.x=at.x;m.y=at.y;m.gx=null;m.map=null;m.tg=null;m.tk=0})}
/* small sheets for those who fight for him, cut ahead of time. The big sheet they come from is 20 MB open, and its shadow as much again: opening both in a fight stopped the game */
const PACKS={hf:['hyd','fhydra'],hi:['hyd','ihydra'],hl:['hyd','lhydra'],sm:['sum','smage'],gb:['sum','golem'],gr:['sum','golem'],gs:['sum','golem'],hd:['sum','hound'],sk:['fx','rskel']},PACKED={};
function packOf(k){if(PACKED[k])return PACKED[k];const n=PACKS[k][0],im=FGI[n];if(!im.width)return null;const at=new Map(),put=[];let X=0,Y=0,h=0;
const cut=r=>{const key=r.join();let q=at.get(key);if(!q){if(X+r[2]+2>1024){X=0;Y+=h+2;h=0}q=[X,Y,...r.slice(2)];at.set(key,q);put.push([r,q]);X+=r[2]+2;h=Math.max(h,r[3])}return q},walk=v=>typeof v[0]=='number'?cut(v):v.map(walk),G={};
for(const key in FG[n])if(key.startsWith(k+'_'))G[key]=walk(FG[n][key]);const c=document.createElement('canvas');c.width=1024;c.height=Y+h;const g=c.getContext('2d');for(const[r,q]of put)g.drawImage(im,r[0],r[1],r[2],r[3],q[0],q[1],r[2],r[3]);const id='pk_'+k;FG[id]=G;FGI[id]=c;FGD[id]=halfDark(c);/* a finished picture is quicker to stamp from than a canvas */if(window.createImageBitmap)for(const T of[FGI,FGD])createImageBitmap(T[id]).then(b=>T[id]=b,()=>{});return PACKED[k]=id}
let packing=0;setInterval(()=>{if(packing||!p?.st||titleOn)return;const k=Object.keys(PACKS).find(k=>!PACKED[k]&&(SKT[cls]?.some(b=>b[2].includes(PACKS[k][1]))||skRank(PACKS[k][1])>0));if(!k){/* the effects sheet is opened once and kept open, or the first fire shot of a fight has to wait for it */const im=FGI.fx;if(im.decode&&im.width&&window.createImageBitmap){packing=1;createImageBitmap(im).then(b=>{FGI.fx=b;packing=0},()=>{})}return}const im=FGI[PACKS[k][0]];packing=1;(im.decode?im.decode():Promise.resolve()).catch(()=>{}).then(()=>{try{packOf(k)}finally{packing=0}})},250);
/* and the explosions and fireballs, one frame at a time */
const WARM=setInterval(()=>{if(!p||titleOn)return;for(const c of['fire','ice','soul','hex','holy','blood'])for(const[n,f]of[['blast',blast],['comet',comet]])if(!BK[n+c]){BAKE1=true;try{f(c)}finally{BAKE1=false}return}clearInterval(WARM)},50);
/* one coloured cut of one drawing, kept, so the same tint is not painted again every frame */
const TCUT=new Map();function tintCut(n,r,col){const k=n+r[0]+','+r[1]+col;let c=TCUT.get(k);if(c)return c;if(TCUT.size>400)TCUT.clear();c=document.createElement('canvas');c.width=r[2];c.height=r[3];const g=c.getContext('2d');g.drawImage(FGI[n],r[0],r[1],r[2],r[3],0,0,r[2],r[3]);g.globalCompositeOperation='source-in';g.fillStyle=col;g.fillRect(0,0,r[2],r[3]);TCUT.set(k,c);return c}
const ahp=(k,m,g)=>maxHp()*ALLYK[k].hp*m*(g=='b'?1.5:1);
function ally(k,r,m,o={}){const a=R()*7,q={al:k,k:1,x:p.x+Math.cos(a)*46,y:p.y+Math.sin(a)*34,t:1e9,cd:.6,age:0,r,m,wait:0,ht:ALLYK[k].ht,...o};fix(q,12);q.hp=q.max=ahp(k,m,q.gt);mins.push(q);anim('grave',{x:q.x,y:q.y+10,wait:q.wait,d:.95});return q}
const allyHurt=(m,d,e)=>{if(!(m.hp>0)||m.age<m.wait+.5)return;m.hp-=d*(e?.weakT>0?1-e.weakK:1);m.hurt=.15;if(m.gt=='s'&&e?.hp>0)vLater(.01,null,()=>{if(e.hp>0){hit(e,power()*.7*m.m);anim('spikes3',{x:e.x,y:e.y+e.s*.5,d:.35,h:e.ht*.5})}})};
function allyTick(m,dt){const K=ALLYK[m.al];m.cd-=dt;m.hurt=(m.hurt||0)-dt;m.sw=(m.sw||0)-dt;if(m.hp<=0){m.t=0;bones(m.x,m.y,m.al=='golem'?14:8);if(m.al=='rev')boom({x:m.x,y:m.y-20},'soul',90);return}if(m.age<m.wait+.6)return;
let far=D(m,p);if(far>640){comeUp(m,0);far=40}
let e=m.tg;if(!(e?.hp>0)||e.inv>0||D(e,p)>470||D(m,e)>460||(m.tk=(m.tk||0)-dt)<=0){m.tk=.4;e=null;let b=1e9;for(const q of en){if(!(q.hp>0)||q.inv>0||q.idle)continue;const u=D(p,q);if(u>430)continue;const w=D(m,q)*(q.foeA&&q.foeA!=m?1.15:1);if(w<b&&w<420){b=w;e=q}}m.tg=e}
let X,Y,stop;if(e){X=e.x;Y=e.y;stop=K.reach+e.s}else{const i=mins.indexOf(m),n=i*2.4;X=p.x+Math.cos(n)*(46+i*5);Y=p.y+Math.sin(n)*(36+i*4);stop=14}
const dx=X-m.x,dy=Y-m.y,d=Math.hypot(dx,dy)||1;
if(e&&d<=stop){m.dir=Math.atan2(dy,dx);if(m.cd<=0){m.cd=K.cd;m.sw=.36;m.sw0=.36;const w=power()*K.d*m.m;vLater(.13,null,()=>{if(!(m.hp>0))return;if(m.al=='mage'){const a=Math.atan2(e.y-m.y,e.x-m.x);sh.push({x:m.x,y:m.y,vx:Math.cos(a)*400,vy:Math.sin(a)*400,d:w,t:.95,seen:new Set(),kind:'soulb',big:10,fx:{}});return}
if(m.al=='golem'){for(const q of inReach({x:m.x+Math.cos(m.dir)*34,y:m.y+Math.sin(m.dir)*28},72)){hit(q,w);if(!q.b)knock(q,m.dir,180)}anim('shock',{x:m.x+Math.cos(m.dir)*38,y:m.y+10+Math.sin(m.dir)*28,r:78,c:{b:'#d8ccb0',r:'#ff4a4a',s:'#c0ccd8'}[m.gt],dust:1,d:.32});if(m.gt=='r'){p.hp=Math.min(maxHp(),p.hp+maxHp()*.03);anim('bdrain',{x:m.x,y:m.y-40,d:.5})}return}
if(e.hp>0&&D(m,e)<stop+34)hit(e,w)})}}
else if(d>stop){const v=(m.al=='rev'?Math.max(150,KIND[m.type][1]*1.3):K.v)*(far>300?1.5:1)*dt,q=Math.min(v,d-stop+1);m.x+=dx/d*q;m.y+=dy/d*q;m.dir=Math.atan2(dy,dx);m.gone=(m.gone||0)+q;m.mvT=performance.now()}
fix(m,12)}
function fxTick(m,dt){
if(m.al=='hyd'){m.t-=dt;m.cd-=dt;m.sw=(m.sw||0)-dt;m.tk=(m.tk||0)-dt;if(m.age>.5&&(m.tk<=0||m.tg&&!(m.tg.hp>0))){m.tk=.12;m.tg=inReach(m,390).filter(q=>!q.idle).sort((a,b)=>D(m,a)-D(m,b))[0]||null}const e=m.tg;if(e){m.dir=Math.atan2(e.y-m.y,e.x-m.x);if(m.cd<=0){m.cd=.85;m.sw=.46;const w=power()*m.m,o={x:m.x+Math.cos(m.dir)*22,y:m.y-14+Math.sin(m.dir)*12};vLater(.1,null,()=>{if(m.el=='l'){let at=o,c=e;const S=new Set();for(let j=0;j<=2+Math.floor(m.r/5)&&c;j++){anim('zap',{x:at.x,y:at.y-20,x2:c.x,y2:c.y-20,d:.22});hit(c,w*.8);S.add(c);at=c;c=inReach(at,190).filter(q=>!S.has(q))[0]}return}
sh.push({x:o.x,y:o.y,vx:Math.cos(m.dir)*430,vy:Math.sin(m.dir)*430,d:w*(m.el=='f'?1.1:.95),t:1,seen:new Set(),kind:m.el=='f'?'fire':'icebolt',big:10,boom:m.el=='f'?46:0,fx:m.el=='f'?{}:{chl:m.r}})})}}}
else if(m.al=='fw'){m.t-=dt;m.cd-=dt;if(m.age>0&&m.cd<=0){m.cd=.35;for(const e of inReach(m,34))if(!(e.fwAt>performance.now()-300)){e.fwAt=performance.now();hit(e,m.d);if(e.hp>0){e.burn=Math.max(e.burn||0,1.2);e.bdps=Math.max(e.bdps||0,m.d*.5)}}}}
else if(m.al=='bw'){m.t-=dt;m.hurt=(m.hurt||0)-dt;if(m.age>0)for(const e of en){if(!(e.hp>0)||e.idle)continue;const dx=e.x-m.x,dy=e.y-m.y,d=Math.hypot(dx,dy)||1,w=e.s+17;if(d>=w+3)continue;
/* great beasts walk straight through; the rest are held, and hack at it */if(e.b){m.hp=0;continue}if(d<w){e.x=m.x+dx/d*w;e.y=m.y+dy/d*w;fix(e,e.s)}e.wl=m;e.wlT=performance.now();if(e.cd<=0&&!(e.stun>0||e.frz>0||e.fear>0)){e.cd=1;e.atk=.35;m.hp-=e.dmg*(e.weakT>0?1-e.weakK:1);m.hurt=.14;chips(m.x,m.y-16,3,['#efe6c8','#a59a7c'],.4,3)}}
if(m.hp<=0&&m.t>0){m.t=0;bones(m.x,m.y,4,0,.7);chips(m.x,m.y-14,8,['#efe6c8','#a59a7c','#6a6048'],.5,4);sfx('hit')}}
else if(m.al=='orb'){m.t-=dt;m.x+=Math.cos(m.a)*165*dt;m.y+=Math.sin(m.a)*165*dt;m.cd-=dt;const F=(a,v,t)=>sh.push({x:m.x,y:m.y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,d:m.d,t,seen:new Set(),kind:'shard',big:9,fx:{chl:m.r}});while(m.cd<=0){m.cd+=.055;m.q+=2.4;F(m.q,360,.5)}if(blocked(m))m.t=0;if(m.t<=0){for(let i=0;i<16;i++)F(i*.3927,420,.55);boom({x:m.x,y:m.y-20},'ice',150);sfx('hit')}}
else if(m.al=='bz'){m.t-=dt;m.cd-=dt;while(m.cd<=0&&m.t>0){m.cd+=.085;const a=R()*7,k=m.rad*Math.sqrt(R());let X=m.x+Math.cos(a)*k,Y=m.y+Math.sin(a)*k*.8;if(R()<.45){const c=inReach(m,m.rad),e=c[R()*c.length|0];if(e){X=e.x+R()*24-12;Y=e.y+R()*16-8}}const o={x:X,y:Y};anim('ifall',{...o,d:.56});vLater(.43,{chl:m.r},()=>{for(const e of inReach(o,40))hit(e,m.d)})}}}
{const u0=update;update=function(dt){u0(dt);if(!p?.st||!SKT[cls]||inTown||!run||p.dying>0)return;
if(mins.some(m=>m.al)){const F=[];for(const m of mins.slice()){if(!m.al)continue;if(ALLYK[m.al]){allyTick(m,dt);F.push(m)}else fxTick(m,dt)}for(let i=0;i<F.length;i++)for(let j=i+1;j<F.length;j++){const a=F[i],b=F[j],dx=b.x-a.x,dy=b.y-a.y,d=Math.hypot(dx,dy)||1,w=(a.ht+b.ht)*.32;if(d<w){const q=(w-d)/d*.12;a.x-=dx*q;a.y-=dy*q;b.x+=dx*q;b.y+=dy*q}}mins=mins.filter(m=>m.t>0)}
for(const e of en){if(e.ampT>0)e.ampT-=dt;if(e.weakT>0)e.weakT-=dt;if(e.gazeT>0)e.gazeT-=dt;if(e.decT>0)e.decT-=dt;if(e.b&&e.hp>0&&!e.idle){e.alK=(e.alK||0)-dt;if(e.alK<=0){e.alK=.9;for(const m of mins)if(FIGHTS(m)&&D(m,e)<e.s+48)allyHurt(m,e.dmg*.8,e)}}}
for(const s of sh)if(s.kind=='spark'){s.w0+=(Math.random()-.5)*9*dt;const a=s.w0+Math.sin(performance.now()/70+s.d+s.x*.05)*.8;s.vx=Math.cos(a)*250;s.vy=Math.sin(a)*250}
if(p.farm>0)p.farm-=dt;if(p.ish>0)p.ish-=dt;if(p.horn>0)p.horn-=dt;if(p.zerkT>0)p.zerkT-=dt;
if(p.tst>0){p.tst-=dt;p.tstK-=dt;if(p.tstK<=0){p.tstK=.75;const c=inReach(p,350).filter(e=>!e.idle),e=c[Math.random()*c.length|0];if(e){anim('zap',{x:e.x+Math.random()*70-35,y:e.y-320,x2:e.x,y2:e.y-10,d:.32});anim('scorch',{x:e.x,y:e.y+6,r:34,d:.9});const w=power()*2.2*SKM(p.tstR);hit(e,w);for(const q of inReach(e,60))if(q!=e)hit(q,w*.5);sfx('hit')}}}
if(cls=='Barbarian'){const b=skRank('blust'),f=skRank('frenz'),u=skRank('unstop');if(b&&p.atk>(p.atkP??0)+.1)p.r=Math.min(100,p.r+2+1.2*b);if(f)p.atk-=dt*(p.r/100)*(.25+.05*f);p.atkP=p.atk;p.unst=u&&p.r>=Math.max(35,85-4*u)?u:0;if(p.unst)p.slow=p.root=0}}}
{const d0=die;die=function(e){d0(e);if(!p?.st)return;if(e.gazeT>0&&!e.sum&&!practice&&Math.random()<e.gazeK){const it=item({x:e.x+18,y:e.y+8,b:4});drops.push(it);sfx('magic');anim('shock',{x:e.x,y:e.y,r:60,c:'#ffc040',d:.4})}
const r=cls=='Barbarian'?skRank('ramp'):0;if(r&&!e.sum){p.r=Math.min(100,p.r+3+.5*r);p.hp=Math.min(maxHp(),p.hp+maxHp()*(.01+.0015*r))}}}
/* what softens a blow */
function soakX(v){const e=WHO?.e;if(e?.weakT>0)v*=1-e.weakK;if(p.farm>0){v/=1.18+.04*p.farmR;if(e?.hp>0&&!(e.faAt>performance.now()-300)){e.faAt=performance.now();chillE(e,p.farmR,2.5);const w=power()*.6*SKM(p.farmR);vLater(.01,null,()=>{if(e.hp>0)hit(e,w)})}}if(p.ish>0)v/=1.25+.06*p.ishR;if(p.unst)v/=1.08+.02*p.unst;return v}
{const d0=dmgMul;dmgMul=function(E){return d0(E)+(p?.horn>0?.2+.03*(p.hornR-1):0)};const m0=mod;mod=function(k){return m0(k)+(p?.horn>0?k=='spd'?15:k=='crit'?8:0:0)}}
{const r0=reset0;reset0=function(){r0();if(p)p.farm=p.ish=p.horn=p.tst=p.unst=p.zerkT=0}}
/* monsters turn on whoever is closest: his skeletons, his golem, or each other */
{const a0=AIMF;AIMF=e=>{const f=e.foeA||(e.wlT>performance.now()-450&&e.wl.t>0?e.wl:null);return f&&f.hp>0?Math.atan2(f.y-e.y,f.x-e.x):a0(e)};
const t0=think;think=function(e,dt){e.foeA=null;if(e.b||e.stun>0||e.kb||e.dash)return t0(e,dt);
if(e.pactT>0){e.pactT-=dt;let o=null,b=280;for(const q of en)if(q!=e&&q.hp>0&&!q.b){const d=D(e,q);if(d<b){b=d;o=q}}if(o){fightIt(e,o,dt,()=>{if(o.hp>0){o.idle=0;hit(o,e.pactD)}});return}}
if(e.idle||e.fear>0)return t0(e,dt);let o=null,b=Math.min(230,D(e,p)-6);for(const m of mins)if(m.k&&m.hp>0&&m.age>m.wait+.5){const d=D(e,m)*(m.al=='golem'?.6:1);if(d<b){b=d;o=m}}
if(!o)return t0(e,dt);fightIt(e,o,dt,()=>allyHurt(o,e.dmg,e))}}
function fightIt(e,o,dt,blow){e.foeA=o;e.atk-=dt;e.inv-=dt;if(e.cold>performance.now())dt*=1-e.coldBy;const dx=o.x-e.x,dy=o.y-e.y,d=Math.hypot(dx,dy)||1;e.left=dx<0;if(d>(o.al?e.s+ALLYK[o.al].s+8:(e.ht+o.ht)*.64+16)){const v=e.v*dt;e.x+=dx/d*v;e.y+=dy/d*v;fix(e,e.s)}else if(e.cd<=0){e.cd=1;e.atk=.35;blow()}}

/* ---- pictures ---- */
UNDER.fring=(a,q)=>{const e=1-Math.pow(1-q,1.7),r=a.r*e,t=performance.now();x.save();x.globalCompositeOperation='lighter';for(const[w,c,k]of[[34,'#ff3a0a',.35],[18,'#ff8a20',.6],[6,'#fff0a0',.9]]){x.globalAlpha=k*Math.min(1,(1-q)*2);x.strokeStyle=c;x.lineWidth=w*(1-q*.6);x.beginPath();x.ellipse(a.x,a.y,r,r*.68,0,0,7);x.stroke()}x.restore();for(let i=0;i<26;i++){const n=i*.2417+a.seed;x.globalAlpha=Math.min(1,(1-q)*2);flame(x,a.x+Math.cos(n)*r,a.y+Math.sin(n)*r*.68,9+Math.sin(i*3+t/60)*4)}x.globalAlpha=1};
UNDER.pring=(a,q)=>{const e=1-Math.pow(1-q,1.6),r=a.r*e;for(let i=0;i<34;i++){const n=i*.1848+a.seed+q;x.globalAlpha=(1-q)*.55;dot({x:a.x+Math.cos(n)*r,y:a.y+Math.sin(n)*r*.7-6},15+Math.sin(i*2.7)*7,['#2fae3a','#7ae04a','#1c6a2a'][i%3])}x.globalAlpha=(1-q)*.9;x.strokeStyle='#c8ff8a';x.lineWidth=3;x.beginPath();x.ellipse(a.x,a.y,r,r*.7,0,0,7);x.stroke()};
UNDER.mark3=(a,q)=>{x.globalAlpha=.7*Math.min(1,q*6,(1-q)*4);x.strokeStyle='#8af0a8';x.lineWidth=2;x.setLineDash([10,8]);x.beginPath();x.ellipse(a.x,a.y,a.r,a.r*.72,q,0,7);x.stroke();x.setLineDash([]);x.globalAlpha*=.25;x.fillStyle='#2f8a50';x.fill()};
/* a jagged line that changes a few times while it lasts */
function jag(P,seed,j,w,c,al){x.globalAlpha=al;x.strokeStyle=c;x.lineWidth=w;x.lineJoin='round';x.beginPath();P.forEach(([X,Y],i)=>{const n=Math.sin((i+1)*127.1+seed*311.7)*43758.5,k=(n-Math.floor(n)-.5)*2*j,q=i==0||i==P.length-1?0:1;x[i?'lineTo':'moveTo'](X+k*q,Y+k*.5*q)});x.stroke()}
OVER.tgo=(a,q)=>{const al=1-q,s=Math.floor(q*4)+a.seed,P=[];for(let i=0;i<8;i++)P.push([a.x,a.y-92+i*15]);x.save();x.globalCompositeOperation='lighter';glowAt(a.x,a.y-28,52,'#a9a0ff',al*.75);jag(P,s,13,7,'#6a58f0',al*.55);jag(P,s,13,2.6,'#ffffff',al);x.restore()};
OVER.tland=(a,q)=>{const al=Math.min(1,(1-q)*1.8),s=Math.floor(q*5)+a.seed,r=20+20*Math.min(1,q*2.6),P=[];for(let i=0;i<=18;i++){const n=i*.349,h=Math.sin(i*7.3+s*3.1)*4.5;P.push([a.x+Math.cos(n)*(r+h),a.y+12+Math.sin(n)*(r+h)*.46])}P[18]=P[0];x.save();x.globalCompositeOperation='lighter';glowAt(a.x,a.y+4,46,'#a9a0ff',al*.5);jag(P,s,3,6,'#6a58f0',al*.55);jag(P,s,3,2.2,'#ffffff',al);for(let i=0;i<4;i++){const n=i*1.57+s*1.3,X=a.x+Math.cos(n)*r,Y=a.y+12+Math.sin(n)*r*.46;jag([[X,Y],[X+Math.cos(n)*5,Y-7],[X+Math.cos(n)*8,Y-15]],s+i,4,1.8,'#d8d0ff',al)}x.restore()};
OVER.fling=(a,q)=>{const X=a.x+(a.x2-a.x)*q,Y=a.y-20+(a.y2-a.y+20)*q-Math.sin(q*Math.PI)*60;glowAt(X,Y,50,'#54e08a',.7);x.save();x.translate(X,Y);x.rotate(q*13);for(let i=0;i<4;i++)spr2(ART2.bone,Math.cos(i*1.57)*11,Math.sin(i*1.57)*9,30,i*.9);x.restore()};
/* the body comes apart: bones whirl up out of it, stream across and gather over the place they will fall */
OVER.ossup=(a,q)=>{const u=q*a.d,T0=performance.now()/1000,c1=v=>Math.max(0,Math.min(1,v)),e2=v=>v*v*(3-2*v),L=c1(u/.4);if(L<1){x.save();x.globalCompositeOperation='lighter';x.globalAlpha=.55*Math.sin(L*3.1416);const g=x.createLinearGradient(0,a.y-130,0,a.y+8);g.addColorStop(0,'#54e08a00');g.addColorStop(1,'#54e08a');x.fillStyle=g;x.beginPath();x.moveTo(a.x-34,a.y+6);x.lineTo(a.x-12,a.y-130);x.lineTo(a.x+12,a.y-130);x.lineTo(a.x+34,a.y+6);x.fill();x.restore()}
for(let i=0;i<13;i++){const li=e2(c1((u-i*.012)/.36)),F=e2(c1((u-.36-i*.016)/.38)),n=i*2.4+T0*11,R1=(36-14*li)*(1-F)+(17+5*Math.sin(i*3))*F,H=li*(62+i*4),X0=a.x+(a.x2-a.x)*F,Y0=a.y-8-H+(a.y2-(a.y-8-H))*F-Math.sin(F*3.1416)*46,X=X0+Math.cos(n)*R1,Y=Y0+Math.sin(n)*R1*(F>.5?.8:.45);if(li<=0)continue;
if(F>.02&&F<.98)for(let j=1;j<4;j++){x.globalAlpha=.28-.07*j;dot({x:X-(a.x2-a.x)*.035*j,y:Y+8*j},7-j,'#54e08a')}x.globalAlpha=1;if(!fxPic(i%5==4?'skull':'bone',n*1.4,X,Y,.62))spr2(ART2.bone,X,Y,30,n*1.4)}
const K=c1((u-.62)/.3);if(K>0)glowAt(a.x2,a.y2,40+46*K,'#54e08a',.85*K);else glowAt(a.x,a.y-30*L,46,'#54e08a',.7*L)};
/* the way it goes, drawn along the ground, and the ring it falls in */
UNDER.osspath=(a,q)=>{const u=q*a.d,g=Math.min(1,u/.5),out=Math.min(1,(1-q)*5),dx=a.x2-a.x,dy=a.y2-a.y,l=Math.hypot(dx,dy),n=Math.floor(l/22);if(u<1.05)for(let i=1;i<n;i++){const v=i/n;if(v>g)break;const b=.35+.65*Math.max(0,1-Math.abs(v-(u*1.6%1.2))*5),A=Math.atan2(dy,dx);x.save();x.translate(a.x+dx*v,a.y+dy*v);x.rotate(A);x.globalAlpha=b*out*Math.min(1,(1.05-u)*5);x.strokeStyle='#8affb0';x.lineWidth=3;x.lineCap='round';x.beginPath();x.moveTo(-4,-5);x.lineTo(3,0);x.lineTo(-4,5);x.stroke();x.restore()}
x.save();x.translate(a.x2,a.y2);x.scale(1,.72);const rr=a.r*(1.25-.25*Math.min(1,u*3));x.globalAlpha=(.1+.16*Math.min(1,u))*out;x.fillStyle='#2f9a58';x.beginPath();x.arc(0,0,rr,0,7);x.fill();x.globalAlpha=.95*out*Math.min(1,u*6);x.strokeStyle='#0a2214';x.lineWidth=6;x.beginPath();x.arc(0,0,rr,0,7);x.stroke();x.strokeStyle='#8affb0';x.lineWidth=2.6;x.stroke();x.rotate(u*1.6);for(let i=0;i<6;i++){x.rotate(1.0472);x.beginPath();x.moveTo(rr-2,-9);x.lineTo(rr-18,0);x.lineTo(rr-2,9);x.stroke()}x.restore()};
OVER.bfall=(a,q)=>{const H=190*(1-q*q);x.globalAlpha=Math.min(1,q*5);if(!fxPic('bone',q*9+a.seed,a.x,a.y-H,a.w/44))spr2(ART2.bone,a.x,a.y-H,a.w,q*9+a.seed);if(q>.9)bones(a.x,a.y,1,0,.6)};
OVER.ifall=(a,q)=>{const u=Math.min(1,q/.78),H=230*(1-u*u);if(q<.78){x.save();x.translate(a.x+H*.28,a.y-H-14);x.rotate(-1.28);x.globalAlpha=Math.min(1,q*6);x.fillStyle='#2f7ad8';x.fillRect(-30,-1.5,60,3);poly([[-20,0],[-4,-6],[18,0],[-4,6]],'#0f2f78');poly([[-18,0],[-4,-5],[16,0]],'#e8f8ff');poly([[-18,0],[-4,5],[16,0]],'#6ab8f8');x.restore()}else{const v=(q-.78)/.22;x.globalAlpha=1-v;for(let i=0;i<6;i++){const n=i*1.047+a.seed;x.fillStyle=i%2?'#d8f4ff':'#7cc8ff';x.fillRect(a.x+Math.cos(n)*(6+v*22)-2,a.y+Math.sin(n)*(4+v*13)-v*10-2,5,5)}glowAt(a.x,a.y,40,'#7cc8ff',(1-v)*.6)}};
OVER.bdrain=(a,q)=>{for(let i=0;i<8;i++){const u=q*1.35-i*.045;if(u<=0||u>=1)continue;const X=a.x+(p.x-a.x)*u+Math.sin(u*8+i+a.seed)*16*(1-u),Y=a.y+(p.y-34-a.y)*u;x.globalAlpha=1-u*.4;x.fillStyle=i%3?'#e02038':'#ff9aa0';x.fillRect(X-3,Y-3,6,6)}};
{const s0=shot;shot=function(s){const X=s.x,Y=s.y-24,a=Math.atan2(s.vy,s.vx),t=performance.now();
if(s.kind=='icebolt'||s.kind=='shard'){const k=s.kind=='shard'?.62:1;glowAt(X,Y,30*k,'#6cc8ff',.7);x.save();x.translate(X,Y);x.rotate(a);x.scale(k,k);x.globalAlpha=.6;x.fillStyle='#7cc8ff';x.beginPath();x.moveTo(-46,0);x.lineTo(0,-5);x.lineTo(0,5);x.fill();x.globalAlpha=1;poly([[-15,0],[-2,-8],[21,0],[-2,8]],'#0f2f78');poly([[-13,0],[-2,-6.5],[19,0]],'#eefaff');poly([[-13,0],[-2,6.5],[19,0]],'#6ab8f8');x.restore();return true}
if(s.kind=='spark'){glowAt(X,Y+20,26,'#8a7aff',.8);x.strokeStyle='#e8e0ff';x.lineWidth=2;x.beginPath();for(let i=0;i<4;i++){const n=i*1.57+Math.sin(t/40+i*3+s.d)*1.1,r=6+Math.abs(Math.sin(t/33+i*2))*13;x.moveTo(X,Y+20);x.lineTo(X+Math.cos(n+.4)*r*.5,Y+20+Math.sin(n+.4)*r*.4);x.lineTo(X+Math.cos(n)*r,Y+20+Math.sin(n)*r*.7)}x.stroke();x.fillStyle='#fff';x.fillRect(X-2,Y+18,4,4);return true}
if(s.kind=='soulb'){glowAt(X,Y,28,'#40e080',.85);x.fillStyle='#d8ffe4';x.beginPath();x.arc(X,Y,5,0,7);x.fill();for(let i=1;i<5;i++){x.globalAlpha=.5-i*.1;dot({x:X-Math.cos(a)*i*8,y:Y-Math.sin(a)*i*8+Math.sin(t/50+i)*2},5-i*.7,'#54e08a')}x.globalAlpha=1;return true}
return s0(s)}}
function flameAt(X,Y,h,s,al){const t=performance.now()/1000;x.save();x.globalCompositeOperation='lighter';for(const[k,c,g]of[[1,'#c8300a',.75],[.74,'#ff7a18',.8],[.46,'#ffd060',.9]]){x.globalAlpha=al*g;x.fillStyle=c;x.beginPath();const w=h*.3*k,H=h*k*(1+.16*Math.sin(t*11+s*3)),q=Math.sin(t*7+s)*h*.11;x.moveTo(X-w,Y);x.quadraticCurveTo(X-w*1.1,Y-H*.45,X+q,Y-H);x.quadraticCurveTo(X+w*1.1,Y-H*.45,X+w,Y);x.quadraticCurveTo(X,Y+w*.45,X-w,Y);x.fill()}x.restore()}
function allyDraw(m){const t=performance.now(),al=m.al,A2=m.age;
if(al=='fw'){if(A2<=0)return;const g=Math.min(1,A2*5,m.t*2);x.fillStyle='#0006';x.beginPath();x.ellipse(m.x,m.y+4,19,7,0,0,7);x.fill();glowAt(m.x,m.y-12,44,'#ff6a1a',.42*g);flameAt(m.x-8,m.y+5,40*g,m.s+2,g*.8);flameAt(m.x+8,m.y+6,46*g,m.s+5,g*.8);flameAt(m.x,m.y+8,58*g,m.s,g);return}
if(al=='bw'){if(A2<=0)return;const g=Math.min(1,A2*9)*Math.min(1,m.t*3);x.fillStyle='#0007';x.beginPath();x.ellipse(m.x,m.y+6,21,8,0,0,7);x.fill();for(let i=0;i<4;i++){const u=Math.sin(m.s+i*2.3),dm=1-Math.max(0,m.hp/m.max),X=m.x+(i-1.5)*8.5+(m.hurt>0?Math.sin(t/14+i)*2:0),h=(46+u*14)*g*(1-dm*(.18+.3*(i%2))),l=u*7+dm*(i%2?9:-7);poly([[X-6.5,m.y+8],[X+l,m.y-h-3],[X+6.5,m.y+8]],'#1a1812');poly([[X-4.8,m.y+7],[X+l,m.y-h],[X+.5,m.y+7]],'#efe6c8');poly([[X+.5,m.y+7],[X+l,m.y-h],[X+4.8,m.y+7]],'#a59a7c')}return}
if(al=='orb'){const Y=m.y-26;glowAt(m.x,Y,78,'#4aa8ff',.75);x.save();x.translate(m.x,Y);for(let i=0;i<8;i++){x.rotate(.785+t/90%.0001);x.save();x.rotate(t/140);poly([[8,-5],[27,0],[8,5]],'#bfe8ff');x.restore()}x.restore();x.fillStyle='#cfeeff';x.beginPath();x.arc(m.x,Y,14,0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(m.x-4,Y-5,5,0,7);x.fill();x.fillStyle='#0005';x.beginPath();x.ellipse(m.x,m.y+8,16,6,0,0,7);x.fill();return}
if(al=='bz'){const g=Math.min(1,A2*4,m.t*2);x.save();x.translate(m.x,m.y);x.scale(1,.8);x.globalAlpha=.16*g;dot({x:0,y:0},m.rad,'#8fd4ff');x.globalAlpha=.55*g;x.strokeStyle='#d8f4ff';x.lineWidth=2;x.beginPath();x.arc(0,0,m.rad,0,7);x.stroke();x.restore();x.globalAlpha=1;return}
if(al=='hyd'){const pk=packOf('h'+m.el);if(!pk)return;const g=Math.min(1,A2*2)*Math.min(1,m.t*2.6),n='h'+m.el,F=FG[pk],a=easeTo(m,'hd',m.dir??1.57,5),L=m.sw>0?F[n+'_atk'][m.sw>.32?0:1]:F[n+'_idle'][Math.floor(t/150+m.x)%F[n+'_idle'].length],s=.94,h=128;glowAt(m.x,m.y-24,64,{f:'#ff6a1a',i:'#4aa8ff',l:'#8a6aff'}[m.el],.4*g);x.fillStyle='#0006';x.beginPath();x.ellipse(m.x,m.y+8,32,12,0,0,7);x.fill();x.save();if(g<1){x.beginPath();x.rect(m.x-120,m.y-220,240,236);x.clip()}figure(pk,L[sideOf(a,8)],m.x,m.y+12+(1-g)*h,s,1,g<1?0:.3);x.restore();return}
/* skeletons, mages, golems, hounds and the revived */
const u=Math.max(0,Math.min(1,(A2-m.wait-.12)/.5)),e=u*u*(3-2*u);if(!u)return;const walk=t-(m.mvT||-9e9)<120,sw=m.sw>0?1-m.sw/.36:-1,rev=al=='rev',pre=al=='skel'?'sk':al=='mage'?'sm':al=='golem'?'g'+m.gt:al=='hound'?'hd':m.type,n=rev?'mob':packOf(pre),F=FG[n];if(!n||!FGI[n].width)return;
const K=F[pre+'_atk'],L=sw>=0?K[Math.min(K.length-1,sw<.3?0:sw<.62?1:2)]:walk?F[pre+'_walk'][Math.floor((m.gone||0)/(m.ht*(al=='hound'?.2:.12)))%8]:F[pre+'_idle'][Math.floor(t/600+m.x)%2],a=easeTo(m,'hd',m.dir??1.57,12),s=rev?mobScale(m.type,m.ht):al=='skel'?m.ht/84:m.ht/F[pre+'_idle'][0][1][3],r=L[sideOf(a,8)],X=m.x+(sw>=0?Math.cos(a)*Math.sin(sw*Math.PI)*8:0),Y=m.y+11;
x.fillStyle='#0006';x.beginPath();x.ellipse(m.x,m.y+10,m.ht*.3,m.ht*.1,0,0,7);x.fill();if(rev||al=='golem')glowAt(m.x,m.y-m.ht*.4,m.ht*.7,rev?'#40e080':{b:'#40e0b0',r:'#ff3030',s:'#ffd860'}[m.gt],.26);x.save();if(u<1){x.beginPath();x.rect(m.x-120,m.y-260,240,272);x.clip()}figure(n,r,X+(u<1?Math.sin(t/25)*1.5:0),Y+(1-e)*m.ht,s,rev?.9:1,u<1?0:.34);
if(rev){x.globalAlpha=.3;x.globalCompositeOperation='lighter';x.drawImage(tintCut(n,r,'#1c9a50'),0,0,r[2],r[3],X-r[4]*s,Y-r[5]*s,r[2]*s,r[3]*s);x.globalCompositeOperation='source-over'}if(m.hurt>.07){x.globalAlpha=.4;x.drawImage(tintCut(n,r,'#fff4e0'),0,0,r[2],r[3],X-r[4]*s,Y-r[5]*s,r[2]*s,r[3]*s)}x.restore();
if(m.hp<m.max||rev||al=='golem'){const w=al=='golem'?44:28,Z=m.y-m.ht-6;x.fillStyle='#0b0708';x.fillRect(m.x-w/2-1,Z-1,w+2,6);x.fillStyle='#54e08a';x.fillRect(m.x-w/2,Z,w*Math.max(0,m.hp/m.max),4)}}
{const s0=skeletons;skeletons=function(){if(!mins.some(m=>m.al))return s0();const M=mins,F=M.filter(m=>!m.al);mins=F;try{if(F.length)s0()}finally{mins=M}for(const m of M.filter(m=>m.al).sort((a,b)=>a.y-b.y)){x.save();try{allyDraw(m)}finally{x.restore()}}}}
{const f0=foes;foes=function(){f0();const t=performance.now();for(const e of en){if(!(e.hp>0))continue;const L=[];if(e.ampT>0)L.push('#ff5a3a');if(e.weakT>0)L.push('#8ab0ff');if(e.gazeT>0)L.push('#ffc040');if(e.decT>0)L.push('#c070ff');if(e.pactT>0)L.push('#ff70c0');if(!L.length)continue;const Y=e.y+e.s*.8-e.ht-20+Math.sin(t/260+(e.seed||0))*2;L.forEach((c,i)=>{const X=e.x+(i-(L.length-1)/2)*12;x.fillStyle='#120a14';x.beginPath();x.moveTo(X,Y-6.5);x.lineTo(X+5.5,Y);x.lineTo(X,Y+6.5);x.lineTo(X-5.5,Y);x.fill();x.fillStyle=c;x.beginPath();x.moveTo(X,Y-4.5);x.lineTo(X+3.8,Y);x.lineTo(X,Y+4.5);x.lineTo(X-3.8,Y);x.fill()})}}}
{const h0=hero;hero=function(H){const on=!inTown&&p?.st&&!(p.dying>0),t=performance.now();if(on&&cls=='Barbarian'){if(p.horn>0)glowAt(p.x,p.y-H*.4,H*.95,'#ffc040',.3+.08*Math.sin(t/120));if(p.unst||p.zerkT>0)glowAt(p.x,p.y-H*.4,H*.9,'#ff2a10',.28+.1*Math.sin(t/90));if(p.ish>0){x.globalAlpha=.55;x.strokeStyle='#c8d8f0';x.lineWidth=3;x.beginPath();x.ellipse(p.x,p.y+14,38,15,0,0,7);x.stroke();x.globalAlpha=1}}
if(on&&p.tst>0){const g=Math.min(1,p.tst*2);x.save();for(let i=0;i<9;i++){const X=p.x+Math.sin(t/900+i*1.7)*14+(i-4)*19,Y=p.y-H*1.9+Math.sin(t/600+i)*4+(i%2)*9;x.globalAlpha=.5*g;dot({x:X,y:Y},22+(i%3)*5,i%2?'#4a4470':'#6a6496')}x.restore();if(p.tstK<.12)glowAt(p.x,p.y-H*1.8,90,'#b9a0ff',.5)}
h0(H);if(on&&p.farm>0){const g=p.farm<2?.5+.5*Math.sin(t/70):1;glowAt(p.x,p.y-H*.4,H*.7,'#4aa8ff',.22*g);for(let i=0;i<5;i++){const a=t/700+i*1.257,X=p.x+Math.cos(a)*30,Y=p.y-H*.38+Math.sin(a)*13;x.save();x.globalAlpha=g*(Math.sin(a)>0?1:.55);x.translate(X,Y);poly([[-5,4],[0,-15],[5,4],[0,8]],'#0f2f78');poly([[-3.6,3],[0,-13],[0,6]],'#eefaff');poly([[0,6],[0,-13],[3.6,3]],'#6ab8f8');x.restore()}}}}

/* a test fight that is won: stay as long as he likes, and go home when he taps the portal or Leave */
function practiceWon(){const R0=RM;eb=[];hz=[];say('You won. Stay as long as you like, then tap the portal to go back');vLater(1.3,null,()=>{if(!practice||RM!==R0||inTown)return;let at=null;for(const r of[96,74,56])for(const a of[-.7,Math.PI+.7,0,Math.PI,.7,Math.PI-.7,-1.57,1.57]){const X=p.x+Math.cos(a)*r,Y=p.y+Math.sin(a)*r*.8;if(!at&&walkable(X,Y))at={x:X,y:Y}}TPR={...(at||{x:p.x,y:p.y}),map:RM,t:performance.now(),free:true,won:1};sfx('portal')})}
{const l0=tpLeave;tpLeave=function(){if(practice&&(TPR?.won||open)){TPR=null;noWay();reset0();practice=false;town('Test fight won. Nothing earned or lost.');return}l0()}}

/* the waypoint in town: a glowing symbol cut into the flat stone, not a standing ring */
function wpSign(X,Y){const t=performance.now(),b=.78+.22*Math.sin(t/620),near=Math.hypot(p.x-X,p.y-Y)<95?1:0;WPN+=(near-WPN)*.08;const k=b+WPN*.35;x.save();glowAt(X,Y,96,'#2f7dff',.3*k);x.translate(X,Y);x.scale(1,.5);x.lineJoin='round';x.lineCap='round';
const cut=(w,c,al)=>{x.strokeStyle=c;x.lineWidth=w;x.globalAlpha=al;x.beginPath();x.arc(0,0,62,0,7);x.moveTo(50,0);x.arc(0,0,50,0,7);x.moveTo(17,0);x.arc(0,0,17,0,7);
/* two crossed triangles, turning to eight small marks between the rings */for(const o of[-1.5708,1.5708]){for(let i=0;i<=3;i++){const a=o+i*2.0944;x[i?'lineTo':'moveTo'](Math.cos(a)*50,Math.sin(a)*50)}}
for(let i=0;i<8;i++){const a=i*.7854+.3927,c1=Math.cos(a),s1=Math.sin(a),q=i%2?3:-3;x.moveTo(c1*53-s1*q,s1*53+c1*q);x.lineTo(c1*56,s1*56);x.lineTo(c1*59-s1*q,s1*59+c1*q)}
/* the eye in the middle */x.moveTo(0,-10);x.lineTo(7,0);x.lineTo(0,10);x.lineTo(-7,0);x.closePath();x.stroke()};
cut(6,'#050914',.75);x.globalCompositeOperation='lighter';cut(8,'#1b55e0',.34*k);cut(3.4,'#3f97ff',.75*k);cut(1.3,'#d6efff',Math.min(1,.8*k));
/* a bright spot runs round the outer ring */for(let i=0;i<2;i++){const a=t/1500+i*3.1416;for(let j=0;j<9;j++){x.globalAlpha=(1-j/9)*.7*k;x.fillStyle='#bfe4ff';x.beginPath();x.arc(Math.cos(a-j*.06)*62,Math.sin(a-j*.06)*62,3.6-j*.28,0,7);x.fill()}}x.restore();
x.save();x.globalCompositeOperation='lighter';for(let i=0;i<9;i++){const u=(t/2600+i/9)%1,a=i*2.4+Math.floor(t/2600+i/9)*1.3;x.globalAlpha=Math.sin(u*3.1416)*.75*k;x.fillStyle=i%3?'#5fb0ff':'#e0f4ff';const s=i%3?2:3;x.fillRect(Math.round(X+Math.cos(a)*54),Math.round(Y+Math.sin(a)*27-u*(30+WPN*22)),s,s)}x.restore()}
let WPN=0;{const f0=townFx;townFx=function(){if(p)wpSign(757,546);f0()}}

/* a phone that cannot keep up at full sharpness is eased down one step. One that can is left alone */
/* two screen dots to a point is as sharp as this art gets; three costs over twice the work */let DCAP=2;var DPR=()=>Math.min(devicePixelRatio||1,OPT.pic=='sharp'?3:OPT.pic=='fast'?1.5:DCAP);
{let n=0,slow=0,l=0;const d0=draw;draw=function(){const t=performance.now(),d=t-l;l=t;if(run&&p&&OPT.pic=='auto'&&OPT.fps==60&&DCAP>1.5&&(devicePixelRatio||1)>1.5&&d<400){n++;if(d>23)slow++;if(n>=120){if(slow>70){if(++SLOWN>=2)DCAP=1.5}else SLOWN=0;n=slow=0}}d0()}}
var SLOWN=0;
