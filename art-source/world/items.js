
/* =====================================================================
   THINGS WORTH KEEPING: charms that work from the bag, one of a kind
   finds, plain gear worked up by the smith, and the alchemist's bench
   ===================================================================== */
const IPIC=/*ICONS3*/;const picI={};for(const k in IPIC)picI[k]=IM(IPIC[k]);
SL[10]='Charm';GEAR[10]=IPIC.ch1;
function picOf(i){return i.ch?IPIC['ch'+i.ch]:i.uniq?IPIC[UNQ[i.uniq].pic||i.uniq]:GEAR[i.s]}
const imgOf=i=>i.ch?picI['ch'+i.ch]:i.uniq?picI[i.uniq]:GI[i.s];
const isize=i=>i?.ch||1;function bagUse(){let n=0;for(const i of p.bag)n+=isize(i);return n}
function hasRoom(i){return bagUse()+isize(i)<=BAG}
const atBest=f=>{const w=wave;wave=Math.max(1,p.best+1);try{return f()}finally{wave=w}},lvNow=()=>Math.min(lvOf(wave),60),one=(k,v)=>k=='life'||k=='regen'||k=='crit'||k=='cdr'?Math.max(.5,Math.round(v*2)/2):Math.max(1,Math.round(v));

SFX.roar=()=>{tone(150,.5,'sawtooth',.09,0,62);tone(104,.6,'square',.05,.03,48);noise(.5,.16,700);noise(.25,.1,1600,.05)};
/* ---- charms ---- */
const CHZ=['','Small','Medium','Big'],CHM={hp:[4,.45],dmg:[1,.03],armor:[1.5,.15],crit:[.5,.02],cdr:[.5,.02],life:[.4,.03],spd:[1,.02],fire:[1.5,.25],regen:[.5,.05],gold:[2,.1],res:[1.4,.04]},CHN={hp:'of the Ox',dmg:'of Wrath',armor:'of Iron',crit:'of the Hawk',cdr:'of Haste',life:'of the Leech',spd:'of the Hare',fire:'of Cinders',regen:'of Mending',gold:'of Greed',res:'of Warding'},CHCAP={spd:15,cdr:15,crit:20,res:30};
function charm(z,rar){z=z||(R()<.6?1:R()<.72?2:3);rar=rar||(R()<.24?2:1);const it={s:10,ch:z,rar,v:Math.round(z*(4+lvNow()*.3)),mods:{}};chRoll(it);
if(z==3&&SKT[cls]&&(rar==2||R()<.3))it.sk={k:'@'+(R()*3|0),n:1,c:cls};return it}
function chRoll(it){const n=[0,1,2,2][it.ch]+(it.rar==2&&it.ch<3?1:0),K=Object.keys(CHM),f=[0,1,1.25,1.7][it.ch];it.mods={};for(let i=0;i<n;i++){const k=K.splice(R()*K.length|0,1)[0];it.mods[k]=one(k,(CHM[k][0]+CHM[k][1]*lvNow())*f*(.8+R()*.45))}}
/* everything the charms in the bag add up to */
function charmMod(k){let n=0;if(p?.bag)for(const i of p.bag)if(i.ch&&i.mods?.[k])n+=i.mods[k];return Math.min(n,CHCAP[k]||1e9)}
const chName=i=>`${CHZ[i.ch]} charm ${CHN[Object.keys(i.mods)[0]]||''}`;
const skSource=()=>{const L=p.eq.filter(Boolean);for(const i of p.bag)if(i.ch)L.push(i);return L};
function gearSkN(id){let n=0;for(const i of skSource()){const s=i.sk;if(!s)continue;if(s.k==id||s.k=='all'&&(!s.c||s.c==cls)||s.k[0]=='@'&&s.c==cls&&SKT[cls]?.[+s.k[1]]?.[2].includes(id))n+=s.n}return n}

/* ---- one of a kind ---- */
const UNQ={
rift:{n:'Riftcaller',s:0,m:{dmg:1.1,cdr:1.4,spd:1},sk:['tele',3]},
cinder:{n:'Cinderfang',s:0,m:{dmg:1.4,fire:2,crit:1},sk:['fwall',4]},
tooth:{n:'Gravetooth',s:0,m:{dmg:1.2,life:1.5,hp:1},sk:['rskel',4]},
drown:{n:'Mail of the Drowned King',s:1,m:{hp:2,res:2,regen:1.5},sk:['farmor',4]},
thorn:{n:'Thornmail of Esk',s:1,m:{armor:2,hp:1.5,regen:1},pow:'Whatever strikes you is struck back twice as hard as your own blow'},
crown:{n:'Crown of the Hollow Moon',s:2,m:{gold:2,crit:1.4,cdr:1},sk:['gaze',5]},
stag:{n:'Staghelm of the Old Wood',s:2,m:{hp:1.5,dmg:1,armor:1.2},sk:['roar',4]},
ember:{n:'The Last Ember',s:3,m:{dmg:1,fire:1.5,crit:1},pow:'One in four enemies you kill bursts into flame and burns those around it'},
twin:{n:'Twinsoul Ring',s:3,m:{cdr:1.2,hp:1,dmg:.8},pow:'One in six skills you use is ready again at once'},
storm:{n:'Eye of the Storm',s:4,m:{dmg:1,crit:1.3,cdr:1},sk:['tstorm',4]},
dawn:{n:'Locket of the Second Dawn',s:4,m:{hp:1.6,regen:1.6,res:1.3},pow:'A blow that would kill you leaves you with 40% of your life instead. It needs two minutes to wake again'},
digger:{n:"Gravedigger's Grip",s:5,m:{armor:1.5,life:1.3,hp:1},sk:['golem',4]},
butcher:{n:"Butcher's Mitts",s:5,m:{dmg:1.3,crit:1.3,life:1},pow:'You hit half as hard again on anything under a third of its health'},
wyrm:{n:'Wyrmhide Girdle',s:6,m:{hp:1.6,armor:1.4,res:1.5},pow:'Any potion fills both health and power, and shields you for 4 seconds'},
ash:{n:'Ashwalkers',s:7,m:{spd:1.4,fire:1.5,res:1.2},pow:'You leave burning footprints'},
stride:{n:'Stormstride Boots',s:7,m:{spd:2,crit:1,cdr:.8},pow:'When you dodge, lightning leaps to the enemies around you'}};
const UCOL='#d08cff',has=u=>p?.eq?.some(i=>i?.uniq==u),NEWMODS={dmg:1.1};
function mkUniq(it,u){const L=Object.keys(UNQ).filter(k=>UNQ[k].s==it.s);u=u||it.uniq||L[R()*L.length|0];const q=UNQ[u];it.uniq=u;it.s=q.s;it.rar=3;delete it.leg;delete it.cl;delete it.set;it.mods={};for(const k in q.m){const[,b,per]=MODS[k];it.mods[k]=one(k,(b+per*lvNow())*q.m[k]*(.9+R()*.25))}it.sk=q.sk?{k:q.sk[0],n:q.sk[1],lend:1}:undefined;return it}
function newUniq(u){const it={s:UNQ[u].s,rar:3,v:Math.round((5+lvOf(wave))*2.3)};return mkUniq(it,u)}
{const e0=enrich;enrich=function(it){it=e0(it)||it;if(it.rar==3&&!it.set&&!it.ch&&(it.uniq||R()<.3))mkUniq(it);return it}}
/* a skill lent by what he wears: anyone can put it on a button */
const lends=()=>[...new Set(p?.eq?.filter(i=>i?.sk?.lend).map(i=>i.sk.k)||[])],lent=id=>!!p?.eq?.some(i=>i?.sk?.lend&&i.sk.k==id);
let LENTAT='';
function lendSync(){if(!p?.st||!SKT[cls])return;const L=lends(),s=cls+saveKey+L.join();for(const id of L){const c=SKD[id].cl;if(typeof SKD[id].ic=='number'&&c&&!SKPIC[c])try{buildPics(c)}catch(e){}}if(s==LENTAT)return;LENTAT=s;const b=p.st.bar;for(let i=0;i<4;i++)if(b[i]&&!skBase(b[i])&&!L.includes(b[i]))b[i]=null;skBar()}
{const b0=skBar;skBar=function(){if(p?.st)for(let i=0;i<4;i++){const id=p.st.bar[i];if(id&&!skBase(id)&&!lent(id))p.st.bar[i]=null}b0()}}
{const s0=start;start=function(n){s0(n);LENTAT='';lendSync()}}
/* a lent skill always shows: any that is not on the four buttons gets a purple one of its own */
const gearRow=document.createElement('div');gearRow.id='gearRow';document.getElementById('tpBtn').after(gearRow);let GEARK='';
const gearFree=()=>p?.st&&SKT[cls]?lends().filter(id=>!p.st.bar.includes(id)).slice(0,5):[];
function castGear(id){if(!run||inTown||!p?.st||p.dying>0||DEATH||!gearFree().includes(id))return;/* it borrows the first button for a moment */const b=p.st.bar,o=b[0],c=cds[0],k=C.sk[0],d=SKD[id];b[0]=id;cds[0]=Math.max(0,((SKCD[id]||0)-performance.now())/1000);C.sk[0]=[d.n,d.cost,d.cd];try{cast(0)}finally{b[0]=o;cds[0]=c;C.sk[0]=k}}
{const h0=hud;hud=function(){h0();const L=inTown||DEATH?[]:gearFree(),pics=L.map(id=>skPic(id)?1:0).join(''),k=L.join()+cls+pics;if(k!=GEARK){GEARK=k;gearRow.innerHTML='';for(const id of L){const c=SKD[id].cl;if(!skPic(id)&&c)try{buildPics(c)}catch(e){}const e=document.createElement('button');e.innerHTML=`<img src="${skPic(id)}" alt=""><span></span>`;e.setAttribute('aria-label',SKD[id].n+', from your gear');e.onpointerdown=v=>{v.preventDefault();v.stopPropagation();castGear(id)};e.sk=id;gearRow.append(e)}}
for(const e of gearRow.children){const w=((SKCD[e.sk]||0)-performance.now())/1000,t=w>0?String(Math.ceil(w)):'',o=w>0||p.r<SKD[e.sk].cost?'.5':'1';if(e.lastChild.textContent!=t)e.lastChild.textContent=t;if(e.style.opacity!=o)e.style.opacity=o}}}
addEventListener('keydown',e=>{const n='6789'.indexOf(e.key);if(n>=0&&!e.repeat&&e.target.tagName!='INPUT'){const id=gearFree()[n];if(id)castGear(id)}});
/* Teleport for those who never learned it */
{const t0=SKDO.tele;SKDO.tele=function(o){if(cls=='Sorcerer')return t0(o);const a=joy&&Math.hypot(joy.dx,joy.dy)>6?Math.atan2(joy.dy,joy.dx):o.t?o.a+Math.PI:p.face??o.a,f={x:p.x,y:p.y};let to=null;for(let d=180;d>=30&&!to;d-=10){const q={x:p.x+Math.cos(a)*d,y:p.y+Math.sin(a)*d};if(okAt(q.x,q.y))to=q}if(!to){say('No room to blink there');return false}p.x=to.x;p.y=to.y;fix(p,14);o.pose(2,.25);for(const m of mins)if(ALLYK[m.al]){m.x=p.x+R()*50-25;m.y=p.y+R()*40-20;m.gx=null}anim('tgo',{...f,d:.2});anim('tland',{x:p.x,y:p.y,d:.34});sfx('cast')}}
/* what the others do */
{const h0=hit;hit=function(e,d){if(e.max&&e.hp<e.max/3&&has('butcher'))d*=1.5;h0(e,d)}}
{const s0=SOAK;SOAK=function(v){v=s0(v);if(has('thorn')&&WHO?.e?.hp>0&&!(WHO.e.thAt>performance.now()-220)){const e=WHO.e;e.thAt=performance.now();const w=power()*2;vLater(.01,null,()=>{if(e.hp>0){anim('spikes3',{x:e.x,y:e.y+e.s*.5,d:.4,h:e.ht*.6});hit(e,w)}})}
if(v>=p.hp&&p.hp>0&&has('dawn')&&!(p.dawnAt>Date.now()-12e4)){p.dawnAt=Date.now();p.ward=Math.max(p.ward||0,2);boom({x:p.x,y:p.y-24},'holy',260,0,.5);anim('shock',{x:p.x,y:p.y+10,r:210,c:'#ffb0c8',dust:1,d:.6});say('The locket flares. Not yet');sfx('legend');return p.hp-maxHp()*.4}return v}}
{const d0=die;die=function(e){d0(e);if(!e.sum&&!e.emb&&has('ember')&&R()<.25){const o={x:e.x,y:e.y},w=power()*1.8;vLater(.12,{burn:1},()=>{boom({x:o.x,y:o.y-14},'fire',170,0,.4);anim('scorch',{x:o.x,y:o.y+4,r:56,hot:'#ff8a1e',d:1});for(const q of inReach(o,96)){q.emb=1;hit(q,w);q.emb=0}sfx('boom')})}finds(e)}}
{const c0=cast;cast=function(i){const id=p?.st?.bar?.[i],a=SKCD[id];c0(i);if(id&&SKCD[id]!==a&&has('twin')&&R()<1/6){SKCD[id]=0;cds[i]=0;anim('shock',{x:p.x,y:p.y+10,r:80,c:'#5ae0ff',d:.35});sfx('magic')}}}
{const d0=drink;drink=function(i){if(!has('wyrm'))return d0(i);const n=p.pots[i],r=p.r;if(!run||inTown||p.dying>0||!n||p.hp>=maxHp()&&p.r>=100)return;const h=p.hp;if(i)p.r=Math.min(p.r,99);else p.hp=Math.min(p.hp,maxHp()-1);d0(i);p.hp=Math.min(maxHp(),Math.max(p.hp,h+maxHp()*.5));p.r=Math.min(100,Math.max(p.r,r+60));p.ward=Math.max(p.ward||0,4);anim('shock',{x:p.x,y:p.y+10,r:90,c:'#6ae07a',d:.4})}}
{const r0=roll;roll=function(){const a=p?.roll>0;r0();if(!a&&p?.roll>0&&has('stride')){const L=inReach(p,190).filter(e=>!e.idle).slice(0,6);for(const e of L){anim('zap',{x:p.x,y:p.y-24,x2:e.x,y2:e.y-20,d:.24});hit(e,power()*1.4)}if(L.length)sfx('cast')}}}
{const u0=update;update=function(dt){u0(dt);if(!p?.st||inTown||!run||p.dying>0||!has('ash'))return;const q=p.ashAt;if(!q||D(q,p)>30){p.ashAt={x:p.x,y:p.y};if(q&&D(q,p)<120&&mins.filter(m=>m.ash).length<26)mins.push({al:'fw',ash:1,x:q.x,y:q.y+6,t:2.4,age:0,d:power()*.28,cd:.1,s:R()*9})}}}
NOSAVE.add?.('ashAt');

/* ---- what monsters carry besides gear ---- */
const MATN=['Iron scrap','Arcane dust','Soul ember','Dark heart'],MATC=['#c8ccd6','#7adcff','#ffa04a','#ff5a5a'],mats=()=>p.mat||(p.mat=[0,0,0,0]),gain=(L,note)=>{const M=mats(),t=[];L.forEach((n,i)=>{if(n){M[i]+=n;t.push(`${n} ${MATN[i].toLowerCase()}`)}});if(note&&t.length)say('Found '+t.join(', '));return t.join(', ')};
function finds(e){if(e.sum||practice)return;const put=it=>{it.x=e.x+R()*40-20;it.y=e.y+14;fix(it,10);drops.push(it);sfx(it.rar==2?'rare':'magic')};const q=R();
if(e.b==2){gain([0,3,1,1],1);if(q<.6)put(charm(q<.25?3:q<.45?2:1))}else if(e.b){gain([1,2,R()<.5?1:0,R()<.2?1:0],1);if(q<.3)put(charm())}else if(e.elite){gain([1,1,0,0]);if(q<.1)put(charm())}else if(q<.007*worth(e))put(charm());else if(q>.96)gain([1,0,0,0])}

/* ---- breaking down and building up ---- */
const salv=i=>i.ch?[0,i.ch*i.rar,0,0]:i.uniq?[0,6,3,0]:i.set?[2,5,2,0]:[[2,0,0,0],[2,2,0,0],[2,4,0,0],[2,4,2,0]][i.rar].map((n,k)=>k==0?n+(i.mw||0):n),can=(L,g=0)=>L.every((n,i)=>mats()[i]>=n)&&p.gold>=g,pay=(L,g=0)=>{L.forEach((n,i)=>mats()[i]-=n);p.gold-=g},
askM=(L,g)=>L.map((n,i)=>n?`<i class="mt"><img src="${IPIC['m'+i]}" alt="${MATN[i]}">${n}</i>`:'').join('')+(g?`<i class="mt g"><img src="${UIP.gold}" alt="Gold">${g}</i>`:''),gp=n=>Math.round(n*(1+atBest(lvNow)*.08)/5)*5;
const matRow=()=>`<div class="mats">${mats().map((n,i)=>`<span title="${MATN[i]}"><img src="${IPIC['m'+i]}" alt=""><b style="color:${MATC[i]}">${n}</b><small>${MATN[i]}</small></span>`).join('')}</div>`;
/* plain gear: four steps, and he picks the bonus each time */
const MWN=['','Fine','Strong','Superior','Masterwork'],MWM=[3,5,8,12],mwOk=i=>i&&!i.ch&&i.rar==0&&!i.set&&!i.uniq;
function mwCard(box,it,act,redo){const n=it.mw||0;if(n>=4){act('Masterwork. It cannot get any finer',()=>{},1);return}
if(!it.of||it.of.length<3){const K=Object.keys(MODS).filter(k=>!it.mods?.[k]&&k!='kb');it.of=[];atBest(()=>{for(let i=0;i<3;i++){const k=K.splice(R()*K.length|0,1)[0];it.of.push([k,one(k,(MODS[k][1]+MODS[k][2]*lvNow())*(1.05+R()*.2))])}});save()}
const c=[MWM[n],0,n==3?1:0,0],g=gp(40*(n+1)),h=document.createElement('p');h.className='mwh';h.innerHTML=`Work it into a <b>${MWN[n+1]}</b> piece, step ${n+1} of 4. Pick its bonus. ${askM(c,g)}`;box.append(h);
for(const[k,v]of it.of)act(`+${v}${MODS[k][0]}`,()=>{pay(c,g);it.v0=it.v0||it.v-(it.plus||0)*2;it.v+=Math.max(1,Math.round(it.v0*.2));it.mw=n+1;it.mods=it.mods||{};it.mods[k]=v;delete it.of;sfx(n==3?'legend':'rare');redo(n==3?'A masterwork. Nobody else has one like it.':'Finer than before.')},!can(c,g))}

/* the alchemist */
let ALP=0;const alch=()=>{ALP=0;openInv('alch','Tap an item in your bag to break it down or change its bonuses.')};
function alchPane(m,el,done){el(m,'div','matw',matRow());const B=(t,d,c,g,fn,off)=>el(m,'button','wide alb',`<b>${t}</b><small>${d}</small><span>${askM(c,g)}</span>`,()=>{pay(c,g);fn()},off||!can(c,g)),full=n=>bagUse()+n>BAG;
if(ALP==1){el(m,'div','wsub','Which piece should I make?');const g=el(m,'div','grid g-stock g-make');for(let s=0;s<8;s++)el(g,'button','cell',`<img src="${GEAR[s]}" alt="${SL[s]}">`,()=>{const c=[8,6,1,0],q=gp(120);if(!can(c,q)||full(1))return;pay(c,q);const it=atBest(()=>enrich({s,rar:2,v:Math.round((3+lvOf(wave)+R()*4)*1.8)}));p.bag.push(it);ALP=0;sfx('rare');done('Made: '+nameOf(it)+'.')});el(m,'button','wide','Never mind',()=>{ALP=0;done('')});return}
const junk=p.bag.filter(i=>!i.ch&&!i.set&&i.rar<2&&!i.mw),J=junk.reduce((a,i)=>salv(i).map((n,k)=>n+a[k]),[0,0,0,0]);
el(m,'button','wide alb',`<b>Break down all common and magic gear</b><small>${junk.length?junk.length+' item'+(junk.length>1?'s':'')+' in your bag. Worked pieces and charms are safe':'None in your bag'}</small><span class="get">${junk.length?askM(J):''}</span>`,()=>{p.bag=p.bag.filter(i=>!junk.includes(i));const t=gain(J);sfx('chest');done('You got '+t+'.')},!junk.length);
B('Make a small charm','It works from inside your bag',[0,6,0,0],gp(60),()=>{const it=atBest(()=>charm(1));p.bag.push(it);sfx('magic');done('Made: '+nameOf(it)+'.')},full(1));
for(const z of[1,2]){const L=p.bag.filter(i=>i.ch==z).sort((a,b)=>a.rar-b.rar||a.v-b.v).slice(0,3);if(L.length>2)B(`Melt 3 ${CHZ[z].toLowerCase()} into 1 ${CHZ[z+1].toLowerCase()}`,'Takes your weakest charms',[0,3*z,z-1,0],gp(60*z),()=>{p.bag=p.bag.filter(i=>!L.includes(i));const it=atBest(()=>charm(z+1,L.some(i=>i.rar>1)?2:0));p.bag.push(it);sfx('rare');done('Made: '+nameOf(it)+'.')})}
el(m,'button','wide alb',`<b>Make a rare item</b><small>You choose the kind</small><span>${askM([8,6,1,0],gp(120))}</span>`,()=>{ALP=1;done('')},!can([8,6,1,0],gp(120))||full(1));
B('Call up a unique item','Whichever one it may be',[10,20,5,1],gp(400),()=>{const K=Object.keys(UNQ),it=atBest(()=>newUniq(K[R()*K.length|0]));p.bag.push(it);sfx('legend');done('It is '+nameOf(it)+'!')},full(1))}
function alchCard(it,k,i,act,done,sel){if(k!='bag')return;const S=salv(it),dear=it.rar>2||it.set||it.uniq||it.mw>1||it.ch>1;
if(it.rar>0||it.ch){const c=it.uniq||it.rar==3?[0,8,1,0]:[0,it.ch?2*it.ch:4,0,0],g=gp(it.rar==3?150:60);act(`Roll its bonuses again ${askM(c,g)}`,()=>{pay(c,g);atBest(()=>{if(it.ch)chRoll(it);else if(it.uniq)mkUniq(it);else{const n=Object.keys(it.mods||{}).length,K=Object.keys(MODS);it.mods={};for(let j=0;j<n;j++){const q=K.splice(R()*K.length|0,1)[0];it.mods[q]=one(q,(MODS[q][1]+MODS[q][2]*lvNow())*(.75+R()*.6)*(it.rar==3?1.3:1))}}});sfx('magic');done('Changed.',1)},!can(c,g))}
act(sel.sure?'Tap again to break it down for good':`Break it down for ${askM(S)}`,()=>{if(dear&&!sel.sure){sel.sure=1;return inv()}p.bag.splice(i,1);const t=gain(S);sfx('chest');done('You got '+t+'.')})}

/* the card for a charm, and the words for the rest */
const ucWords=i=>i.uniq?(i.sk?.lend?`<br><span style="color:${UCOL}">Lets any class use <b>${SKD[i.sk.k].n}</b> at rank ${i.sk.n}. ${SKD[i.sk.k].t}</span>`:'')+(UNQ[i.uniq].pow?`<br><span style="color:${UCOL}">${UNQ[i.uniq].pow}.</span>`:''):'';
{const m0=modText;modText=function(i){if(i.sk?.lend){const s=i.sk;i={...i,sk:undefined};return m0(i)}if(i.sk?.k?.[0]=='@')return m0({...i,sk:undefined})+`<br><span style="color:#6ea8ff"><b>+${i.sk.n} to ${SKT[i.sk.c]?.[+i.sk.k[1]]?.[0]||''} skills</b> (${i.sk.c})</span>`;return m0(i)}}
const chDesc=i=>`<b style="color:${colorOf(i)}">${nameOf(i)}</b><br>${modText(i)}<br><small>Works just by being in your bag. Takes ${i.ch} space${i.ch>1?'s':''}.</small>`;
{const c0=compare;compare=function(it){if(!it.ch)return c0(it);const t=Object.keys(CHM).map(k=>[k,charmMod(k)]).filter(a=>a[1]),n=p.bag.filter(i=>i.ch).length;return`<div>${chDesc(it)}</div>`+(n?`<p class="chs"><small>All ${n==1?'your charm gives':n+' charms in your bag give'}</small><br>${t.map(([k,v])=>`+${+v.toFixed(1)}${MODS[k][0]}${CHCAP[k]&&v>=CHCAP[k]?' (the most charms can give)':''}`).join('<br>')}</p>`:'')}}

/* lent skills in the skill tree */
{const t0=treeScreen;treeScreen=function(back){t0(back);if(!SKT[cls]||!p?.st)return;lendSync();const L=lends(),m=$('menu'),h=m.querySelector('.skh .skp'),card=m.querySelector('.skcard');if(!L.length||!h||!card)return;const w=document.createElement('span');w.className='sklent';w.innerHTML='<small>From gear</small>';h.after(w);
const show=id=>{const d=SKD[id],r=skRank(id);card.innerHTML=`<div class="skc1"><img src="${skPic(id)}" alt=""><div><b>${d.n}</b><span>Rank ${r}, lent by your gear</span></div></div><p>${d.t} <small>${d.cost} ${C.res}, every ${d.cdf?+d.cdf(r).toFixed(1):d.cd} s</small></p><div class="skv now"><small>Now</small>${d.v(r).map(v=>`<span>${v}</span>`).join('')}</div><div class="skbar"><small>${p.st.bar.includes(id)?'On your bar':'It has its own button in the fight. You can also put it on your bar'}</small></div>`;p.st.bar.forEach((o,i)=>{const e=document.createElement('button');e.className=o==id?'on':'';e.innerHTML=(o?`<img src="${skPic(o)}" alt="">`:'')+`<u>${i+1}</u>`;e.onclick=()=>{skPut(id,i);show(id)};card.lastChild.append(e)})};
for(const id of L){const b=document.createElement('button');b.innerHTML=`<img src="${skPic(id)}" alt="${SKD[id].n}">`;b.onclick=()=>show(id);w.append(b)}}}

/* ---- the alchemist's corner of the town ---- */
FG.alch=/*ALCHJ*/;FGI.alch=IM('/*ALCHI*/');const ASIGN=IM('/*ALSIGN*/');UI.alch='/*ALFACE*/';
const AX=1002,AY=812;{const q=TF.find(f=>f.k=='man'&&f.x==1010);if(q){q.x=q.hx=850;q.y=q.hy=850}}
TF.push({k:'alch',x:AX-26,y:AY-20,hx:AX-26,hy:AY-20,post:1,a:1.4,t:1,ph:0,mode:'idle',i:31},{k:'stall',x:AX,y:AY,hx:AX,hy:AY,post:1,a:1.57,t:1,ph:0,mode:'idle',i:32});
/* his bench is wide, so the talk reaches all round it, not just the middle of the front */SPOTS.push([AX+2,AY-14,'Talk to the Alchemist',()=>alch(),64,22]);BLOCK.push([AX-62,AY-36,AX+66,AY+8]);
{const f0=folkFig;folkFig=function(f){if(f.k!='alch'&&f.k!='stall')return f0(f);const t=performance.now();
if(f.k=='alch'){const a=Math.hypot(p.x-f.x,p.y-f.y)<150?Math.atan2(p.y-f.y,p.x-f.x):1.45+Math.sin(t/2600)*.75;if(f.sa==null)f.sa=a;let d=((a-f.sa+Math.PI)%6.28319+6.28319)%6.28319-Math.PI;f.sa+=d*.12;figure('alch',FG.alch.idle[Math.floor(t/420)%4][sideOf(f.sa,8)],f.x,f.y,1.06,1,.36);return}
figure('alch',FG.alch.stall,f.x,f.y,1.1,1,.3);const X=f.x+47,Y=f.y-34;glowAt(X,f.y-2,26,'#ff8a2a',.2+.07*Math.sin(t/130));glowAt(X,Y-8,34,'#8aff3a',.2+.06*Math.sin(t/420));
for(let i=0;i<7;i++){const u=(t/1700+i*.143)%1,s=1.4+(i%3)*.8;x.globalAlpha=Math.sin(u*3.14)*.8;x.fillStyle=i%2?'#b8ff5a':'#6ad82a';x.beginPath();x.arc(X-9+i*3+Math.sin(t/330+i*2)*2.5,Y-u*34,s*(1.2-u*.5),0,7);x.fill()}x.globalAlpha=1;
if(ASIGN.width)x.drawImage(ASIGN,f.x-104,f.y-168,ASIGN.width*.86,ASIGN.height*.86)}}

/* test chest: some of everything */
if(TESTCHEST){const t0=testChest;testChest=function(note){t0(note);const m=$('menu'),x0=[...m.querySelectorAll('button')].filter(q=>q.className!='x')[0];const add=(c,h,s,f)=>{const b=document.createElement('button');b.innerHTML=`<b style="color:${c}">${h}</b><br><small>${s}</small>`;b.onclick=f;x0?x0.before(b):m.append(b)},give=(L,t)=>{L=atBest(()=>L());const n=L.reduce((a,i)=>a+isize(i),0);if(bagUse()+n>BAG)return testChest(`You need ${n} free spaces in your bag for that.`);p.bag.push(...L.map(i=>(i.test=1,i)));save();sfx('legend');testChest(t)};
add('#7adcff','A handful of charms','Two small, one medium and one big with a skill bonus',()=>give(()=>{const b=charm(3,2);return[charm(1),charm(1,2),charm(2),b]},'The charms are in your bag, and they are already working.'));
const U=(n,s,K)=>add(UCOL,n,K.map(k=>UNQ[k].n).join(', '),()=>give(()=>K.map(k=>newUniq(k)),'They are in your bag. Put one on, and any lent skill gets its own button.'));
U('Unique weapons and armor','',['rift','cinder','tooth','drown','thorn','crown','stag']);U('Unique rings, gloves, belt and boots','',['ember','twin','storm','dawn','digger','butcher','wyrm','ash','stride']);
add('#ffa04a','Crafting stuff','60 iron scrap, 60 arcane dust, 15 soul embers and 3 dark hearts, for the blacksmith and the alchemist',()=>{gain([60,60,15,3]);save();sfx('chest');testChest('You have the crafting stuff.')});
add('#dddddd','Three plain white items','To work up at the blacksmith',()=>give(()=>[0,1,2].map(s=>({s,rar:0,v:Math.round(5+lvOf(wave))})),'Take them to the blacksmith and tap one.'))}}

/* =====================================================================
   THE SOUND OF EACH PLACE: a bed that never stops, and small things
   now and then. All of it made here, nothing to download
   ===================================================================== */
const AMB={key:'',beds:[],next:[],bus:null,wet:null};
function ambSetup(){if(AMB.bus)return;const b=AMB.bus=AC.createGain();b.gain.value=1;/* phone speakers have no deep end: less rumble, more of what they can play */const e1=AC.createBiquadFilter(),e2=AC.createGain();e1.type='lowshelf';e1.frequency.value=230;e1.gain.value=-9;e2.gain.value=.75;b.connect(e1);e1.connect(e2);e2.connect(master);const len=AC.sampleRate*1.7|0,ir=AC.createBuffer(2,len,AC.sampleRate);for(let c=0;c<2;c++){const d=ir.getChannelData(c);let l=0;for(let i=0;i<len;i++){const u=i/len;l+=((Math.random()*2-1)-l)*(.75-.6*u);d[i]=l*Math.pow(1-u,2.6)}}const v=AMB.wet=AC.createConvolver();v.buffer=ir;const g=AC.createGain();g.gain.value=.9;v.connect(g);g.connect(b);
const n=AC.sampleRate*5|0;AMB.white=AC.createBuffer(1,n,AC.sampleRate);AMB.brown=AC.createBuffer(1,n,AC.sampleRate);const w=AMB.white.getChannelData(0),r=AMB.brown.getChannelData(0);let q=0;for(let i=0;i<n;i++){w[i]=Math.random()*2-1;q=(q+.02*w[i])/1.02;r[i]=q*3.5}for(const d of[w,r])for(let i=0;i<4000;i++){const k=i/4000;d[i]=d[i]*k+d[n-4000+i]*(1-k)}AMB.len=(n-4000)/AC.sampleRate}
/* a loop of air: source, filter, loudness, and how slowly it swells */
function aBed(src,type,f,q,v,sw=0,rate=.08,sf=0){const s=AC.createBufferSource(),l=AC.createBiquadFilter(),g=AC.createGain(),o=AC.createGain(),t=AC.currentTime;s.buffer=AMB[src];s.loop=true;s.loopEnd=AMB.len;l.type=type;l.frequency.value=f;l.Q.value=q;g.gain.value=v;o.gain.setValueAtTime(.0001,t);o.gain.linearRampToValueAtTime(1,t+2.5);s.connect(l);l.connect(g);g.connect(o);o.connect(AMB.bus);const all=[s];if(sw||sf)for(const[r,k]of[[rate,1],[rate*2.37,.5]]){const m=AC.createOscillator(),a=AC.createGain(),b=AC.createGain();m.frequency.value=r;a.gain.value=v*sw*k;b.gain.value=sf*k;m.connect(a);a.connect(g.gain);m.connect(b);b.connect(l.frequency);m.start(t);all.push(m)}s.start(t,Math.random()*4);AMB.beds.push({o,all})}
/* a held hum */
function aHum(f,type,v,rate=.1,det=0){const s=AC.createOscillator(),g=AC.createGain(),o=AC.createGain(),l=AC.createBiquadFilter(),m=AC.createOscillator(),a=AC.createGain(),t=AC.currentTime;s.type=type;s.frequency.value=f;s.detune.value=det;l.type='lowpass';l.frequency.value=Math.min(1800,f*5);g.gain.value=v;m.frequency.value=rate;a.gain.value=v*.55;m.connect(a);a.connect(g.gain);o.gain.setValueAtTime(.0001,t);o.gain.linearRampToValueAtTime(1,t+3);s.connect(l);l.connect(g);g.connect(o);o.connect(AMB.bus);s.start(t);m.start(t);AMB.beds.push({o,all:[s,m]})}
/* one short sound: pitch path, shape, how much echo */
function aTone(f0,f1,d,v,{type='sine',at=0,wet=0,dry=1,att=.01,vib=0,vr=5,lp=0,pan=null}={}){const t=AC.currentTime+at,s=AC.createOscillator(),g=AC.createGain(),p2=AC.createStereoPanner?.();s.type=type;s.frequency.setValueAtTime(f0,t);if(f1!=f0)s.frequency.exponentialRampToValueAtTime(f1,t+d);g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v,t+Math.min(att,d*.6));g.gain.exponentialRampToValueAtTime(.0001,t+d);if(vib){const m=AC.createOscillator(),a=AC.createGain();m.frequency.value=vr;a.gain.value=vib;m.connect(a);a.connect(s.frequency);m.start(t);m.stop(t+d)}let h=s;if(lp){const l=AC.createBiquadFilter();l.type='lowpass';l.frequency.value=lp;h.connect(l);h=l}h.connect(g);aOut(g,p2,pan,wet,dry);s.start(t);s.stop(t+d+.05)}
function aOut(g,p2,pan,wet,dry){let e=g;if(p2){p2.pan.value=pan==null?Math.random()*1.4-.7:pan;g.connect(p2);e=p2}if(dry){const a=AC.createGain();a.gain.value=dry;e.connect(a);a.connect(AMB.bus)}if(wet){const a=AC.createGain();a.gain.value=wet;e.connect(a);a.connect(AMB.wet)}}
function aHiss(type,f,q,d,v,{at=0,wet=0,dry=1,att=.005,f1=0,pan=null}={}){const t=AC.currentTime+at,s=AC.createBufferSource(),l=AC.createBiquadFilter(),g=AC.createGain(),p2=AC.createStereoPanner?.();s.buffer=AMB.white;l.type=type;l.frequency.setValueAtTime(f,t);if(f1)l.frequency.exponentialRampToValueAtTime(f1,t+d);l.Q.value=q;g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v,t+Math.min(att,d*.6));g.gain.exponentialRampToValueAtTime(.0001,t+d);s.connect(l);l.connect(g);aOut(g,p2,pan,wet,dry);s.start(t,Math.random()*4);s.stop(t+d+.05)}
const rnd=(a,b)=>a+Math.random()*(b-a),pickA=L=>L[Math.random()*L.length|0];
const SND={
crow(){const n=2+(Math.random()*3|0),pan=rnd(-.9,.9),v=rnd(.022,.05),f=rnd(520,640);for(let i=0;i<n;i++){const at=i*rnd(.34,.42);aTone(f*1.18,f*.82,.26,v,{type:'sawtooth',at,wet:.35,pan,vib:70,vr:62,lp:2300,att:.03});aHiss('bandpass',1500,2.2,.24,v*1.3,{at,wet:.3,pan,att:.03})}},
owl(){const pan=rnd(-.8,.8);[[0,.22],[.34,.16],[.56,.16],[.86,.5]].forEach(([at,d])=>aTone(355,330,d,.045,{at,wet:.6,pan,att:.05,vib:5}))},
twig(){const pan=rnd(-1,1);for(let i=0;i<3;i++)aHiss('bandpass',rnd(1800,3200),3,.03,.1,{at:i*rnd(.03,.09),pan})},
leaves(){aHiss('bandpass',3400,.7,rnd(1.5,3),.03,{att:1,f1:2200})},
drip(){const f=rnd(900,1700),pan=rnd(-.9,.9),v=rnd(.03,.06);aTone(f,f*1.9,.07,v,{wet:1,dry:.4,pan});if(Math.random()<.4)aTone(f*1.2,f*2.1,.06,v*.5,{at:.16,wet:1,dry:.3,pan})},
organ(){const r=pickA([98,110,87.3,73.4]),C=pickA([[1,1.2,1.5,2],[1,1.189,1.5,2.378],[1,1.335,1.6,2]]),d=rnd(5,8);C.forEach((k,i)=>{for(const[h,a]of[[1,.8],[2,.8],[4,.62],[6,.3],[8,.2]])aTone(r*k*h,r*k*h,d,.011*a,{at:i*.12,wet:1,dry:.12,att:1.4,pan:0})})},
chant(){const r=pickA([110,98,130.8]);[0,.02].forEach((at,i)=>aTone(r*(1+i*.004),r*.94,rnd(3,5),.016,{type:'sawtooth',at,wet:1,dry:0,att:1.3,vib:1.5,lp:1100}))},
bell(){const f=pickA([146,130,164]);[[1,1],[2.02,.6],[2.76,.45],[5.4,.2],[.5,.5]].forEach(([k,a])=>aTone(f*k,f*k,5.5/Math.sqrt(k),.035*a,{wet:1,dry:.15,pan:-.3}))},
howl(){const pan=rnd(-.9,.9),f=rnd(300,360);aTone(f,f*1.75,.7,.022,{wet:.9,dry:.2,pan,att:.3,lp:1200,type:'triangle'});aTone(f*1.75,f*1.15,2.1,.028,{at:.62,wet:.9,dry:.2,pan,att:.2,vib:7,lp:1200,type:'triangle'})},
gust(){aHiss('bandpass',420,2.4,rnd(3,5),.09,{att:1.6,f1:800,pan:rnd(-.5,.5)})},
chain(){const pan=rnd(-.9,.9);for(let i=0;i<7+Math.random()*6;i++)aHiss('bandpass',rnd(3200,6200),9,.05,rnd(.05,.12),{at:i*rnd(.05,.1),wet:.7,dry:.3,pan})},
whisper(){const pan=rnd(-1,1);for(let i=0;i<6;i++)aHiss('bandpass',rnd(1400,3600),5,rnd(.1,.24),.05,{at:i*rnd(.13,.2),wet:.8,dry:.25,pan,att:.05})},
moan(){const f=rnd(95,140);aTone(f*1.6,f*1.1,rnd(2.4,3.6),.05,{type:'sawtooth',wet:1,dry:.05,att:.8,vib:5,lp:1000})},
crackle(){/* in town it comes from the campfire, and fades as he walks away */const near=inTown?Math.max(.12,1-Math.hypot(p.x-632,p.y-728)/420):.8,pan=inTown?Math.max(-.8,Math.min(.8,(632-p.x)/400)):rnd(-1,1);for(let i=0;i<2+Math.random()*4;i++)aHiss('bandpass',rnd(1100,2600),.8,rnd(.014,.045),rnd(.018,.055)*near,{at:Math.random()*.9,pan})},
blub(){const f=rnd(60,120),pan=rnd(-.8,.8);for(let i=0;i<1+Math.random()*3;i++)aTone(f*2.4,f*6,.12,.075,{at:i*rnd(.12,.22),pan,lp:1600})},
rumble(){aHiss('lowpass',95,1,rnd(2,3.5),.6,{att:.9,pan:0});aHiss('bandpass',300,1,rnd(2,3),.09,{att:.9,pan:0})},
anvil(){const pan=rnd(-.6,.6),n=pickA([1,2,2,3]);for(let i=0;i<n;i++)for(const[k,a]of[[1,1],[2.76,.7],[5.4,.4],[8.1,.2]])aTone(610*k,608*k,.5/Math.sqrt(k)+.1,.022*a*(i==n-1?1:.7),{at:i*.46,wet:.8,dry:.3,pan,att:.002})},
steam(){aHiss('highpass',3000,.7,rnd(.8,1.6),.045,{att:.12,wet:.4})},
bellows(){aHiss('bandpass',260,1.2,1.5,.2,{att:.7,f1:420});aHiss('bandpass',420,1.2,1.4,.12,{at:1.7,att:.5,f1:220})},
chime(){const S=[523,587,698,784,880,1047,1175,1397],n=2+(Math.random()*4|0);for(let i=0;i<n;i++){const f=pickA(S)*2;aTone(f,f,rnd(1.6,3),.034,{at:i*rnd(.14,.4),wet:1,dry:.3,att:.004});aTone(f*2.76,f*2.76,.7,.005,{at:i*.25,wet:1,dry:.2,att:.003})}},
shimmer(){const f=pickA([392,440,523]);for(const k of[1,1.5,2,3])aTone(f*k,f*k*1.003,rnd(4,6),.014/k**.4,{wet:1,dry:.1,att:2,vib:2,vr:3.2})},
crackice(){const pan=rnd(-1,1);aHiss('bandpass',2600,6,.05,.13,{wet:.9,pan});aTone(2100,700,.09,.025,{at:.03,wet:.9,pan})},
deep(){const f=rnd(46,62),d=rnd(3,5);aTone(f,f*.7,d,.12,{att:1.4,wet:.3,pan:0});for(const k of[6,8,9])aTone(f*k,f*k*.72,d,.011,{att:1.5,wet:1,dry:.1,vib:3,vr:2})},
bubbles(){const pan=rnd(-.9,.9);for(let i=0;i<5+Math.random()*7;i++){const f=rnd(240,620);aTone(f,f*1.8,.06,.03,{at:i*rnd(.05,.12),wet:.7,dry:.5,pan})}},
call(){const f=rnd(120,170);for(const k of[1,2,3])aTone(f*k,f*k*1.8,1.6,.028/k,{wet:1,dry:.08,att:.6,vib:3*k});for(const k of[1,2,3])aTone(f*k*1.8,f*k*.8,2.2,.028/k,{at:1.5,wet:1,dry:.08,att:.3,vib:4})},
scream(){const f=rnd(480,760),pan=rnd(-1,1);aTone(f,f*1.35,.35,.012,{type:'sawtooth',wet:1,dry:0,pan,att:.12,vib:28,vr:9,lp:1500});aTone(f*1.35,f*.6,rnd(1,1.7),.015,{type:'sawtooth',at:.33,wet:1,dry:0,pan,att:.1,vib:24,vr:8,lp:1400})},
drum(){for(const at of[0,.42]){aTone(62,34,.7,.24,{at,wet:.6,pan:0,att:.006});aTone(230,90,.35,.09,{at,wet:.8,pan:0,att:.004})}},
cricket(){const f=rnd(4100,4700),pan=rnd(-.9,.9);for(let i=0;i<3+Math.random()*5;i++)for(let k=0;k<3;k++)aTone(f,f,.035,.009,{at:i*.42+k*.055,pan,att:.008})},
dog(){const pan=rnd(-.9,.9);for(let i=0;i<2;i++)aTone(430,250,.12,.02,{type:'sawtooth',at:i*.27,wet:.7,dry:.2,pan,lp:1100})}};
/* what each place is made of: its beds, then each sound with the seconds between */
const PLACE={
town:[()=>{aBed('brown','lowpass',420,.4,.05,.4,.06);aBed('white','bandpass',900,.6,.008,.6,.1,300)},[['crackle',.9,2.6],['cricket',2,6],['owl',22,50],['dog',30,70]]],
wood:[()=>{aBed('white','bandpass',420,1.1,.05,.75,.07,190);aBed('white','bandpass',2600,.6,.007,.7,.11,700)},[['crow',7,17],['leaves',5,12],['twig',9,22],['owl',20,44],['gust',10,20]]],
nave:[()=>{aBed('brown','lowpass',240,.5,.09,.4,.05);aBed('white','bandpass',620,2.5,.011,.7,.06,160);aHum(55,'sine',.02,.07)},[['organ',10,19],['drip',1.6,5.5],['chant',16,34],['gust',24,48]]],
grave:[()=>{aBed('white','bandpass',300,2.6,.075,.85,.09,150);aBed('white','bandpass',760,5,.03,.9,.13,240)},[['bell',17,36],['howl',18,40],['crow',14,32],['gust',7,16],['whisper',24,48]]],
bones:[()=>{aBed('brown','lowpass',180,.7,.16,.4,.05);aBed('white','bandpass',480,3.5,.03,.75,.08,130)},[['drip',1.3,4.5],['chain',12,28],['moan',14,32],['whisper',12,28]]],
lava:[()=>{aBed('brown','lowpass',130,.7,.26,.35,.09);aBed('white','bandpass',700,.6,.028,.6,.2,240)},[['crackle',.25,.9],['blub',.7,2.4],['rumble',8,18],['steam',7,18]]],
forge:[()=>{aBed('brown','lowpass',320,.6,.17,.3,.24);aBed('white','bandpass',560,.7,.024,.5,.24,160);aHum(58.3,'sawtooth',.012,.3)},[['anvil',3.5,9],['bellows',7,13],['crackle',.6,1.8],['steam',6,15],['chain',16,34]]],
crys:[()=>{aHum(392,'sine',.007,.09);aHum(587,'sine',.0045,.13,4);aHum(196,'sine',.009,.06);aBed('white','bandpass',4200,3,.007,.8,.1,900)},[['chime',2.4,7],['shimmer',8,17],['drip',4,11],['crackice',10,24]]],
abyss:[()=>{aBed('brown','lowpass',150,1,.2,.5,.045);aBed('white','bandpass',430,4,.034,.85,.055,170);aHum(41,'sine',.05,.05);aHum(43.6,'sine',.04,.07)},[['deep',7,15],['bubbles',3.5,10],['call',15,32],['whisper',18,38]]],
hell:[()=>{aBed('brown','lowpass',210,.6,.27,.4,.12);aHum(49,'sawtooth',.018,.08);aBed('white','bandpass',800,.6,.03,.7,.25,350)},[['crackle',.35,1.2],['scream',6,15],['drum',8,18],['rumble',7,15],['chain',16,34]]]};
let placeKey=()=>!p||DEATH?'':inTown?'town':practice?'':wave<=5?'wood':wave<=10?'nave':wave<=14?'grave':wave<=19?'bones':wave<=24?'lava':wave<=28?'forge':wave<=35?'crys':wave<=42?'abyss':'hell';
function ambience(){if(!AC||AC.state!='running')return;if(muted){if(AMB.key)ambStop();return}const front=document.body.className.includes('front')||typeof titleOn!='undefined'&&titleOn,k=front?'':placeKey();ambSetup();const t=AC.currentTime;
if(k!=AMB.key){ambStop();AMB.key=k;if(k){PLACE[k][0]();AMB.next=PLACE[k][1].map(([,a,b])=>t+rnd(.3,1)*b*.6)}}
if(!k)return;AMB.bus.gain.setTargetAtTime((en.some(e=>e.b&&!e.idle)&&!inTown?.45:1)*({nave:1.5,bones:1.6,abyss:1.4,lava:.85,hell:.85}[k]||1),t,.8);PLACE[k][1].forEach(([n,a,b],i)=>{if(t<AMB.next[i])return;AMB.next[i]=t+rnd(a,b);SND[n]()})}
function ambStop(){const t=AC.currentTime;for(const b of AMB.beds){b.o.gain.cancelScheduledValues(t);b.o.gain.setTargetAtTime(.0001,t,.5);for(const s of b.all)s.stop(t+2.6)}AMB.beds=[];AMB.key=''}
setInterval(()=>{try{ambience()}catch(e){}},150);
