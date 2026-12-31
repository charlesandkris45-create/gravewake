/* =====================================================================
   THE NECROMANCER'S SKILL TREES (build 142)
   ===================================================================== */
{const me=()=>cls==NEC&&on(),ess=v=>{if(v>0)p.r=Math.min(100,p.r+v)},ang=(a,b)=>Math.atan2(b.y-a.y,b.x-a.x),SUM={skel:'rskel',mage:'smage',golem:'golem',hound:'hound',rev:'revive'},BONES=new Set(['','bspear','spl','spike','bwall','orain','marrow','cexp','rskel','smage','golem','hound','revive']),
eat=n=>{if(F(1))ess(Math.min(12,6*n))},psn=(e,d,t)=>{if(e.hp>0){e.rot=Math.max(e.rot>0?e.rot:0,t);e.rotD=Math.max(e.rotD||0,d)}},
gas=(o,r,t,d,sl)=>{if(PCL.length>9)PCL.shift();PCL.push({x:o.x,y:o.y,r,t,d,k:.3,sl});anim('pcloud',{x:o.x,y:o.y,r,d:t})},
pop=(o,r,w,id)=>{boom({x:o.x,y:o.y-14},'soul',r*1.9,0,.42);bones(o.x,o.y,8);anim('shock',{x:o.x,y:o.y+8,r:r*1.05,c:'#54e08a',dust:1,d:.4});AS(id,()=>{for(const e of inReach(o,r))hit(e,w)});sfx('boom')},
ampSet=(e,t)=>{const r=Math.max(1,skRank('amp')),k=.3+.05*(r-1)+(N('amp',C1)?.08:0)+(N('amp',D2)?.06:0);e.ampK=e.ampT>0?Math.max(e.ampK||0,k):k;e.ampT=Math.max(e.ampT>0?e.ampT:0,t)},
more=(s,o,k=1)=>{const b=Math.atan2(s.vy,s.vx)+o,v=Math.hypot(s.vx,s.vy),z={...s,vx:Math.cos(b)*v,vy:Math.sin(b)*v,seen:new Set(),d:s.d*k,fx:{...s.fx}};sh.push(z);return z};
let mgC=0,mgN=0,cxN=0,ordT=[];
{const s0=softP;softP=(e,id='')=>{if(cls!=NEC)return s0(e,id);let k=1;if(e.rot>0&&N('pnova',TOP))k+=.12;if(e.decT>0){if(N('decrep',A))k+=.15;if(N('decrep',A2)&&BONES.has(id))k+=.1}if(id=='pact'&&e.pactT>0&&N('pact',TOP))k+=.15;return k}}
/* small orbs that lie on the ground until he walks over them */
const orbAt=(o,k,v)=>{if(ORBS.length>14)ORBS.shift();ORBS.push({x:o.x+R()*24-12,y:o.y+8,k,v,t:20,s:R()*9})};

/* ---- the skills ---- */
const W=(id,f)=>{const o=SKDO[id];SKDO[id]=function(q){return me()&&IDS.includes(id)?f(q,z=>o.call(SKDO,{...q,...z})):o.call(SKDO,q)}};
W('bspear',(q,go)=>{const n=sh.length;go({m:q.m*(N('bspear',C1)?1.18:1)});const M=sh.slice(n),v=N('bspear',C3)?1.15:1;for(const s of M){s.vx*=v;s.vy*=v;if(N('bspear',C2))s.big=(s.big||6)*2+8;s.fx={...(s.fx||{}),bk:'bspear'};if(N('bspear',D1))s.fx.spl={d:s.d*.5,n:0}}
if(N('bspear',A)&&M.length==1)for(const o of[-1,1])more(M[0],o*(N('bspear',A2)?.34:.13));
if(N('bspear',TOP))for(const s of sh.slice(n))s.fin=s=>FLY.push({kind:'spear',x:s.x,y:s.y,a:0,v:540,far:0,go:0,back:1,d:s.d*.55,r:28,f:{bk:'bspear'},hit:new Map(),T:0})});
W('pnova',({r,d},go)=>{const q0=190+4*r,q=q0*(N('pnova',C3)?1.2:1),t=5+(N('pnova',C2)?1:0),w=d*(N('pnova',C1)?1.2:1),o={x:p.x,y:p.y};go({r:(q-190)/4,d:w});const mark=e=>{if(e.rot>0){e.rot=Math.max(e.rot,t-.3);if(N('pnova',D1))e.npl=w}};L8(.5,'pnova',()=>{for(const e of inReach(o,q+20))mark(e)});
if(N('pnova',A))gas(o,q*.7,3.4,w*.2,N('pnova',A2)?.15:0);
if(N('pnova',D2))corpses.filter(c=>D(c,o)<q).slice(0,5).forEach((c,i)=>L8(.25+i*.06,'pnova',()=>{const z={x:c.x,y:c.y};anim('pring',{x:z.x,y:z.y+8,r:95,d:.5});for(const e of inReach(z,95)){hit(e,w*.15);psn(e,w*.3,t);mark(e)}}))});
W('bwall',({r,d,aim},go)=>{const S0=new Set(mins);/* one more may stand: the oldest is not counted */let hid=[];if(N('bwall',C3)){const L=[...new Set(mins.filter(m=>m.al=='bw'&&!m.rk).map(m=>m.wid))].sort((a,b)=>a-b);if(L.length==wallMax(r)){hid=mins.filter(m=>m.wid==L[0]);for(const m of hid)m.al='bwx'}}try{go()}finally{for(const m of hid)m.al='bw'}
let M=mins.filter(m=>!S0.has(m)&&m.al=='bw');if(!M.length)return;if(N('bwall',TOP)){const T=M[0],c={x:aim.x,y:aim.y};mins=mins.filter(m=>!M.includes(m));M=[];for(let i=0;i<21;i++){const b=i*.2992,o={x:c.x+Math.cos(b)*98,y:c.y+Math.sin(b)*76};if(!okAt(o.x,o.y))continue;const m={...T,...o,age:-i*.008,s:R()*9};mins.push(m);M.push(m)}}
const h=(1+(N('bwall',C1)?.25:0))*(N('bwall',D1)?1.4:1);for(const m of M){m.hp=m.max*=h;if(N('bwall',C2))m.t+=1.5;m.sk1=1;if(N('bwall',A))m.thn=d*.275;m.end=N('bwall',A2)?d*1.2:0;m.brn=N('bwall',D2)?d*1.8:0}});
W('orain',({r,d,aim},go)=>{const q=(130+3*r)*(1+(N('orain',C2)?.2:0)+(N('orain',A)?.25:0)),w=d*(N('orain',C1)?1.2:1),o={x:aim.x,y:aim.y},cu=eqd('orain')&&eqd('amp')&&hasK('amp'),one=z=>{const g=tag('orain',()=>go({r:(q-130)/3,d:w,...z}));return g};if(one()===false)return false;eat(1);
const after=T=>{for(let k=0;k<4;k++)L8(T+.26+k*.15,'orain',()=>{for(const e of inReach(o,q)){if(N('orain',D1))slow(e,.25,2.5);if(cu&&!k)ampSet(e,3)}})};after(.98);
if(N('orain',A2)){L8(1.95,'orain',()=>{for(const e of inReach(o,q))hit(e,w);vShake(.25);sfx('hit')});for(let i=0;i<8;i++){const b=R()*7,k=q*Math.sqrt(R());anim('bfall',{x:o.x+Math.cos(b)*k,y:o.y+Math.sin(b)*k*.75,wait:1.66+i*.02,d:.27,w:24+R()*20})}}
if(N('orain',D2))vLater(1.05,null,()=>{const c={x:o.x,y:o.y,t:1,type:'walker',s:14,ht:60},k=[p.castT,p.sk];corpses.push(c);one({aim:o,pose:()=>{}});p.castT=k[0];p.sk=k[1];const i=corpses.indexOf(c);if(i>=0)corpses.splice(i,1);after(.98)});
if(N('orain',TOP))zone({...o,r:q*.85,t:4,age:-1.75,w:w*.4,id:'marrow',k:'bone',sl:.15})});
W('cexp',({d,m,pose},go)=>{const w=d*2.2*(N('cexp',C1)?1.18:1),rr=100*(N('cexp',C3)?1.15:1),BW=eqd('cexp')&&eqd('bwall')?mins.filter(m=>m.al=='bw'&&!m.rk&&m.age>0&&m.t>.1&&D(m,p)<460&&en.some(e=>e.hp>0&&D(m,e)<e.s+40)):[],ids=new Set(BW.map(m=>m.wid)),L=corpses.slice(0,4).map(c=>({x:c.x,y:c.y}));cxN=0;
if(L.length){if(AS('cexp',()=>{let v;vUnder(N('cexp',C3)?{wide:1.15,bk:'cexp'}:{bk:'cexp'},()=>v=go({m:m*(N('cexp',C1)?1.18:1)}));return v})===false)return false}else if(!BW.length)return go();else{pose(1,.4);sfx('cast')}
if(ids.size){const S=new Set(),X=w*1.4;for(const m of mins)if(m.al=='bw'&&ids.has(m.wid)){m.t=0;m.brn=m.end=0;boom({x:m.x,y:m.y-14},'soul',95,0,.4);bones(m.x,m.y,4);for(const e of inReach(m,78))S.add(e)}L8(.02,'cexp',()=>{for(const e of S)hit(e,X)});vShake(.35);sfx('boom')}
if(L.length&&N('cexp',C2)&&corpses.length){const c=corpses.shift(),o={x:c.x,y:c.y};L.push(o);L8(.06,'cexp',()=>pop(o,rr,w,'cexp'))}
if(N('cexp',A)&&L.length)vLater(.2,null,()=>{let at=L.slice(),n=0;for(let k=0;k<3;k++){const c=corpses.filter(c=>at.some(o=>D(o,c)<185)).sort((a,b)=>Math.min(...at.map(o=>D(o,a)))-Math.min(...at.map(o=>D(o,b))))[0];if(!c)break;corpses.splice(corpses.indexOf(c),1);const o={x:c.x,y:c.y};at.push(o);n++;L8(.02+k*.14,'cexp',()=>pop(o,rr*(N('cexp',A2)?1.2:1),w,'cexp'));if(N('cexp',TOP)&&L.length+n<=4)ess(3)}eat(0)});
if(N('cexp',D1))for(const o of L.slice(0,5))gas(o,78,3,d*.2,N('cexp',D2)?.15:0);if(N('cexp',TOP))ess(Math.min(12,3*L.length));eat(L.length)});
/* life of those who stand up for him */
const vit=k=>(F(3)?1.2:1)*(k=='skel'?(N('rskel',C3)?1.2:1)*(N('rskel',D1)?1.35:1):k=='golem'?(N('golem',C2)?1.25:1)*(N('golem',D1)?1.3:1):k=='rev'?(N('revive',C2)?1.2:1)*(N('revive',A2)?1.3:1):1);
{const a0=ally;ally=function(k,r,m,o){const q=a0(k,r,m,o);if(me()&&q){q.max*=vit(k);q.hp=q.max;if(k=='golem')q.ht*=(N('golem',C3)?1.15:1)*(N('golem',D1)?1.3:1);q.sk1=1}return q}}
const mend=(k,f)=>{const S=mins.filter(m=>m.al==k);f();for(const m of S)if(mins.includes(m))m.hp=m.max*=vit(k)};
W('rskel',({r},go)=>mend('skel',()=>go({r:r+2*((N('rskel',C2)?1:0)+(N('rskel',A)?2:0))})));
W('smage',({r},go)=>mend('mage',()=>go({r:r+(N('smage',D2)?3:0)})));
W('golem',({r,m},go)=>{go();if(N('golem',TOP))ally('golem',r,m*.45,{gt:p.st.gt||'b',x:p.x-50,y:p.y+20,twin:1})});
W('hound',({r},go)=>{go({r:r+4*((N('hound',C2)?1:0)+(N('hound',A)?2:0))});p.hwQ=.8});
W('revive',({r},go)=>{if(go({r:r+(N('revive',A)?3:0)})===false)return false;eat(1)});
/* curses: how far, how long and how strong */
const CIDS={'#ff5a3a':'amp','#8aa8e0':'weak','#ffc040':'gaze','#b060f0':'decrep','#ff70c0':'pact'},wideOf=id=>1+(N(id,id=='pact'?C2:C3)?id=='gaze'?.15:.2:0)+(N(id,D1)?.25:0),longer=id=>id=='pact'?(N(id,C1)?1:0)+(N(id,A)?1.5:0)+(N(id,A2)?1:0):N(id,C2)?id=='decrep'?1.5:2:0;
{const c0=curse;curse=function(o,c,fn){const id=CIDS[c];if(!me()||!id||!IDS.includes(id))return c0(o,c,fn);const add=longer(id),L=F(4)?1.25:1;return c0({...o,r:((170+5*o.r)*wideOf(id)-170)/5},c,e=>{fn(e,o.r);
if(id=='amp'){e.ampT=(8+add)*L;e.ampK=0;ampSet(e,e.ampT);e.cnT=N('amp',A)}
if(id=='weak'){e.weakT=(8+add)*L;if(N('weak',C1))e.weakK=Math.min(.85,e.weakK+.08)}
if(id=='gaze'){e.gazeT=(8+add)*L;e.gazeK+=(N('gaze',C1)?.03:0)+(N('gaze',A)?.02:0)+(N('gaze',A2)&&(e.b||e.elite)?.05:0)}
if(id=='decrep'){const t=(6+add)*L,s=(N('decrep',C1)?.1:0)+(N('decrep',D2)?.08:0);e.decT=t;e.cold=tn()+t*1000;e.coldBy=Math.min(.85,e.coldBy+(e.b?s*.5:s));if(N('decrep',TOP))dot2(e,'wi',o.d*.4,t)}
if(id=='pact'&&!e.b){e.pactT=(e.pactT+add)*L;e.pcD=e.pactD}})}}
/* what he takes off his buttons goes back into the ground */
{const b0=skBar;skBar=function(){b0();if(!me()||LAB||inTown)return;const b=p.st.bar;for(const m of mins)if(m.sk1&&(SUM[m.al]&&!b.includes(SUM[m.al])||m.al=='bw'&&!b.includes('bwall'))){m.t=0;m.brn=m.end=0;m.gn=1;anim('grave',{x:m.x,y:m.y+10,d:.7})}}}

/* ---- those who fight for him ---- */
const near2=m=>mins.some(o=>o!=m&&o.al=='hound'&&o.hp>0&&D(o,m)<130),mgt=m=>{let k=F(2)?.15:0;const a=m.al;if(a=='skel'&&N('rskel',C1))k+=.15;if(a=='mage'&&N('smage',C1))k+=.18;if(a=='golem')k+=(N('golem',C1)?.2:0)+(N('golem',A)?.25:0);if(a=='hound')k+=(N('hound',C1)?.15:0)+(N('hound',A2)&&near2(m)?.1:0);else if(p.hwT>0)k+=.1;if(a=='rev')k+=(N('revive',C1)?.15:0)+(N('revive',D1)?.25:0);return 1+k};
{const a0=allyTick;allyTick=function(m,dt){if(!me())return a0(m,dt);const n=LT.length,k=m.m,x1=m.al=='skel'&&N('rskel',A2)?.1:m.al=='golem'&&N('golem',D2)?.15:m.al=='rev'&&N('revive',D2)?.2:0;ALLYK.mage.reach=N('smage',C3)?345:300;ALLYK.hound.v=N('hound',C3)?310:270;m.m=k*mgt(m);m.cd-=dt*x1;try{a0(m,m.al=='rev'&&N('revive',C3)?dt*1.1:dt)}finally{m.m=k}for(const q of LT.slice(n))q.f={...(q.f||{}),mi:m,bk:SUM[m.al]}}}
const fell=m=>{const o={x:m.x,y:m.y},w=power()*m.m*mgt(m);if(F(6)&&ready('dp',1))heal(.04);if(m.al=='skel'&&N('rskel',TOP))L8(.02,'rskel',()=>pop(o,92,w*1.3,'burst'));if(m.al=='rev'&&N('revive',TOP))L8(.02,'revive',()=>{pop(o,110,w*1.4,'burst');vShake(.15)})};

/* ---- blows and kills ---- */
{const h0=hit;hit=function(e,d){if(!me()||inTown)return h0(e,d);const C0=CUR,id=HS||C0?.bk||'',m=C0?.mi,al=e.hp>0&&!(e.inv>0),b4=Math.max(0,e.hp)+(e.shield||0);h0(e,d*softP(e,id));if(!al)return;const done=b4-Math.max(0,e.hp)-(e.shield||0),t=tn();
if(F(0)&&!m&&id!='smage'&&id!='pact'&&id!='burst')p.eoh=Math.min(2,(p.eoh||0)+.5);
if(e.ampT>0&&N('amp',TOP))hcap('bp',done*.015/maxHp(),.08);
if(e.gazeT>0&&N('gaze',TOP)&&R()<.08){ordT=ordT.filter(q=>q>t-6e4);if(ordT.length<5||R()<.2){ordT.push(t);const l=R()<.5;orbAt(e,l?'l':'e',l?.04:12)}}
if(C0?.sl2&&e.hp>0)slow(e,C0.sl2,2);
if(C0?.spl&&!C0.spl.n){C0.spl.n=1;const a=ang(p,e),w=C0.spl.d;for(const k of[-.7,0,.7])sh.push({x:e.x,y:e.y,vx:Math.cos(a+k)*420,vy:Math.sin(a+k)*420,d:w,t:.55,seen:new Set([e]),kind:'bone',pierce:1,fx:{bk:'spl'}})}
if(id=='spl'&&N('bspear',D2)&&R()<.2){spike(e.x,e.y+8,44);zone({x:e.x,y:e.y+8,r:34,t:4,w:power()*SKM(skRank('bspear'))*.5,id:'spike',k:'bone'})}
if(m){if(m.al=='skel'&&N('rskel',D2)&&!(m.btA>t)){m.btA=t+400;hcap('bt',.01,.06)}if(m.al=='golem'&&N('golem',A2)&&R()<.15)stun(e,.8);
if(m.al=='hound'){if(N('hound',D1))psn(e,power()*m.m*.22,3);if(e.pactT>0&&eqd('pact')&&eqd('hound')&&ready('ph',.5))heal(.02);if(N('hound',TOP)&&!(m.bsA>t)){m.bsA=t+900;const a=ang(m,e),w=power()*m.m*.4;for(const k of[-.5,.5])sh.push({x:e.x,y:e.y,vx:Math.cos(a+k)*390,vy:Math.sin(a+k)*390,d:w,t:.4,seen:new Set([e]),kind:'bone',pierce:1,fx:{bk:'shard'}})}}}}
const d0=die;die=function(e){const src=HS||CUR?.bk||'',T={rot:e.rot>0&&e.npl,amp:e.ampT>0&&e.cnT&&N('amp',A),gz:e.gazeT>0};d0(e);if(!me()||inTown||e.sum||e.hp>0||e.kd)return;e.kd=1;const o={x:e.x,y:e.y},by=(r,n)=>inReach(o,r).filter(q=>q!=e).sort((a,b)=>D(o,a)-D(o,b)).slice(0,n);
if(F(5)&&R()<.15){const c=corpses.at(-1);if(c)corpses.push({...c,x:c.x+R()*36-18,y:c.y+R()*24-12})}
if(T.rot&&N('pnova',D1))for(const q of by(150,1)){psn(q,T.rot*.4,4);q.npl=T.rot;anim('pcloud',{x:q.x,y:q.y,r:70,d:.9})}
if(T.amp)for(const q of by(200*(N('amp',A2)?1.4:1),2)){if(q.ampT>6)continue;q.ampK=0;ampSet(q,8);q.cnT=1;anim('skull',{e:q,x:q.x,y:q.y,d:.8})}
if(T.gz&&N('gaze',D2)&&R()<.2)orbAt(o,'l',.1);
if(src=='cexp'&&eqd('cexp')&&eqd('rskel')&&hasK('rskel')&&cxN<2&&!practice&&R()<.25){cxN++;const r=skRank('rskel');vLater(.4,null,()=>{if(me())ally('skel',r,SKM(r),{x:o.x,y:o.y})})}}}
{const o0=mod;mod=function(k){const v=o0(k);return k=='spd'&&me()&&!inTown&&p.gsN>0?v+10:v};
const s0=soakX;soakX=function(v){const e=WHO?.e;if(me()&&e?.weakT>0){const m=(N('weak',A2)?.1:0)+(N('weak',D2)?.15:0);if(m&&R()<m){fx.push({x:p.x,y:p.y-78,txt:'Missed',c:'#c8d8ff',t:.7});return 0}}return s0(v)};
const t0=think;think=function(e,dt){if(!me())return t0(e,dt);if(e.weakT>0){const k=(N('weak',A)?.15:0)+(N('weak',TOP)?.15:0);if(k){if(e.cd>0)e.cd+=dt*k;if(e.b)dt*=1-k*.5}}if(e.pactT>0&&!e.b){e.pactD=(e.pcD||e.pactD)*(N('pact',D2)&&e.hp<e.max*.4?1.2:1);return AS('pact',()=>t0(e,dt))}t0(e,dt)};
const p0=skPut;skPut=function(id,i){p0(id,i)};
const r0=reset0;reset0=function(){r0();ORBS=[];ordT=[];if(p)p.hwT=p.hwQ=p.eoh=p.gsN=0}}

/* ---- pressing a button ---- */
{const c0=cast;cast=function(i){if(!me()||inTown||!run||p.dying>0)return c0(i);const id=p.st.bar[i],b=cds[i];c0(i);if(!id||p.st.bar[i]!=id||!(cds[i]>Math.max(0,b)))return;if((id=='orain'||id=='pact')&&N(id,C3)){const g=cdr();cds[i]*=(1-Math.max(g,Math.min(.4,g+.1)))/(1-g);SKCD[id]=tn()+cds[i]*1000}}}

/* ---- moment by moment ---- */
{const u0=update;update=function(dt){if(!me()||inTown||!run||p.dying>0)return u0(dt);if(MP!=RM){MP=RM;ZB=[];CR=[];SH2=[];PU=[];ORBS=[]}
const M=mins.filter(m=>ALLYK[m.al]&&m.hp>0),BW=mins.filter(m=>m.al=='bw'&&(m.end||m.brn));u0(dt);if(inTown||p.dying>0||MP!=RM)return;const t=tn();
for(const m of M)if(!(m.hp>0)&&!m.fl&&!m.gn){m.fl=1;fell(m)}
for(const m of BW)if(!m.fl&&!m.gn&&(m.t<=0||m.hp<=0)){m.fl=1;const w=m.hp<=0?m.brn:m.end,o={x:m.x,y:m.y};if(w)L8(.01,'bwall',()=>{chips(o.x,o.y-14,7,['#efe6c8','#a59a7c','#6a6048'],.8,6);for(const e of inReach(o,66))if(!(e.bxT>tn())){e.bxT=tn()+200;hit(e,w)}})}
/* bolts of the mages */for(const s of sh.slice())if(s.kind=='soulb'&&!s.nu1){const deck=[s];let n=(N('smage',C2)?1:0)+(N('smage',A)?1:0);if(N('smage',A2)&&++mgC%4==0)n++;s.nu1=1;if(N('smage',C3))s.t*=1.15;for(let i=0;i<n;i++)deck.push(more(s,(i%2?-1:1)*(.14+.12*(i>>1))));for(const q of deck){q.nu1=1;q.fx={...(q.fx||{}),bk:'smage'};if(N('smage',D1))q.fx.sl2=.2;if(++mgN%5==0&&N('smage',TOP)){q.pierce=1;q.d*=1.8;q.big=18}}}
for(const c of PCL)if(c.sl)for(const e of inReach(c,c.r))slow(e,c.sl,.4);
if(p.eoh>0){const v=Math.min(p.eoh,2*dt);p.eoh-=v;ess(v)}
/* the pack howls */if(p.hwT>0)p.hwT-=dt;if(N('hound',D2)){if(p.hwQ>0)p.hwQ-=dt;else{const L=mins.filter(m=>m.al=='hound'&&m.hp>0);if(L.length&&near(p,420)){p.hwQ=10;p.hwT=4;for(const m of L.slice(0,4))anim('cry',{x:m.x,y:m.y,d:.5});anim('shock',{x:p.x,y:p.y+10,r:200,c:'#7fe0b0',dust:1,d:.5});sfx('magic')}}}
p.gsN=F(7)&&(mins.some(m=>FIGHTS(m)&&D(m,p)<150)||corpses.some(c=>D(c,p)<120))?1:0;
/* orbs */for(const o of ORBS){o.t-=dt;if(D(o,p)<38){o.t=0;if(o.k=='l')heal(o.v);else ess(o.v);boom({x:o.x,y:o.y-8},o.k=='l'?'blood':'soul',60,0,.3);fx.push({x:p.x,y:p.y-70,txt:o.k=='l'?'+ Life':'+ Essence',c:o.k=='l'?'#ff8a7a':'#8affb0',t:.7});sfx('pick')}}ORBS=ORBS.filter(o=>o.t>0);
groundTick(dt,t);en=en.filter(e=>e.hp>0)}}
{const g0=ground;ground=function(){g0();if(inTown||!ORBS.length)return;const t=tn();for(const o of ORBS){const Y=o.y-9+Math.sin(t/260+o.s)*3,c=o.k=='l'?['#ff2a22','#7a0a0a','#ffb0a0']:['#30e07a','#0a4a26','#d0ffe0'],al=o.t<3?.45+.45*Math.sin(t/90):1;x.save();x.globalAlpha=.5*al;x.fillStyle='#000';x.beginPath();x.ellipse(o.x,o.y+4,9,3.5,0,0,7);x.fill();x.globalAlpha=al;glowAt(o.x,Y,30,c[0],.55*al);const g=x.createRadialGradient(o.x-2.5,Y-3,.5,o.x,Y,8.5);g.addColorStop(0,c[2]);g.addColorStop(.35,c[0]);g.addColorStop(1,c[1]);x.fillStyle=g;x.beginPath();x.arc(o.x,Y,8,0,7);x.fill();x.restore()}}}
}
