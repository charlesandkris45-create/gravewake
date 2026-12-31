/* =====================================================================
   THE BARBARIAN'S SKILL TREES (build 136). Every skill has a tree of its
   own: three powers, two paths he picks one of, and a last one. A point a
   node, six at most in a tree, and a tree only works while its skill is on
   one of his four buttons. The Fury tree is always on.
   p.st.bt[skill] = the nodes he has, a bit each. p.st.bf = Fury, the same
   ===================================================================== */
{/*DATA*/
const NOPIC={ic:{},sq:{}},PB=window.SKART?.bar||NOPIC,PP=window.SKART?.pal||NOPIC,PN=window.SKART?.nec||NOPIC,PS=window.SKART?.sor||NOPIC,B='Barbarian',PAL='Paladin',NEC='Necromancer',SOR='Sorcerer',me=()=>cls==B&&p?.st,tn=()=>performance.now(),C1=0,C2=1,C3=2,A=3,A2=4,D1=5,D2=6,TOP=7,
/* everything that differs from hero to hero. The one being played is laid out in the names below it */
BNAMES={bcleave:'cleave',leap:'leap',dswing:'double_swing',whirl:'whirlwind',split:'earthsplitter',howl:'howl',ishout:'iron_shout',roar:'battle_roar',bcall:'bloodcall',whorn:'war_horn',blust:'bloodlust',frenz:'frenzy',unstop:'unstoppable',ramp:'rampage',zerk:'berserk'},COMBAT=['bcleave','leap','dswing','whirl','split'],
BOPEN={bcleave:1,howl:1,blust:1,leap:2,ishout:4,frenz:6,dswing:8,roar:10,unstop:12,whirl:14,bcall:16,ramp:18,split:20,whorn:22,zerk:24},
DEF={[B]:{ids:Object.keys(BNAMES),names:BNAMES,tree:BTREE,all:BFURY,syn:BSYN,open:BOPEN,pk:PB,nm:'Fury'},[PAL]:{ids:Object.keys(POPEN),names:{},tree:PTREE,all:PFAITH,syn:PSYN,open:POPEN,pk:PP,nm:'Faith',th:'gold'},[NEC]:{ids:Object.keys(NTREE),names:{},tree:NTREE,all:NALL,syn:NSYN,open:NOPEN,pk:PN,nm:'Essence',th:'grave'},[SOR]:{ids:Object.keys(STREE),names:{},tree:STREE,all:SALL,syn:SSYN,open:SOPEN,pk:PS,nm:'Mana',th:'arc'}};
DEF[PAL].ids=['slam','zeal','charge','cleave','judge','hammer','bolt','holy','ward','fist','light','fire','cold','might','retri'];for(const d of Object.values(DEF)){for(const k of d.ids){d.names[k]=k;d.tree[k].forEach((t,i)=>t[2]=k+'_'+i)}d.all.forEach((t,i)=>t[2]='all_'+i)}for(const[c,q]of[[PAL,'P_'],[NEC,'N_'],[SOR,'S_']])for(const k of DEF[c].ids){SKIC[q+k]=DEF[c].pk.sq[k];SKD[k].ic=q+k}
let CD=null,IDS=[],FULLN={},TR={},ALLT=[],SYNS=[],OPEN={},PK=PB;
const on0=()=>{const d=DEF[cls];if(!d)return false;if(d!==CD){CD=d;IDS=d.ids;FULLN=d.names;TR=d.tree;ALLT=d.all;SYNS=d.syn;OPEN=d.open;PK=d.pk}return true},on=()=>on0()&&p?.st,
bits=v=>{let n=0;for(;v;v>>=1)n+=v&1;return n},own=(id,b)=>(p.st.bt?.[id]||0)>>b&1,eqd=id=>!!(on()&&(LAB||p.st.bar.includes(id))),N=(id,b)=>!!(on()&&own(id,b)&&eqd(id)),F=b=>!!(on()&&(p.st.bf||0)>>b&1),
/* a skill is grey until a point is spent on it */hasK=id=>!!((p.st.bk||0)>>IDS.indexOf(id)&1),spent=()=>IDS.reduce((a,k)=>a+bits(p.st.bt?.[k]||0),0)+bits(p.st.bf||0)+bits(p.st.bk||0),wc=()=>F(4)?1.25:1,still=id=>!!(SKD[id].pas||SKD[id].aura);
/* the skill itself grows with him: a rank every four levels, to ten. Gear still adds to it */
const rankOf=()=>Math.min(10,1+Math.floor(p.lv/4));
window.BTXT=()=>TR;window.BT={on:on0,base:id=>p.st?.bk==null?p.st?.bt==null?p.st?.r?.[id]||0:+IDS.includes(id):IDS.includes(id)&&hasK(id)?(still(id)&&!eqd(id)?0:rankOf()):0,spent,up:(id,k)=>id=='leap'&&!k&&N('leap',D1)||id=='charge'&&k==1&&N('charge',TOP)&&(p.agT>tn()||!(ICD.ch2>tn()))?1:-1};
window.BTFULL=()=>{if(!on0()||!p.st)return false;p.st.bt={};for(const k of IDS)p.st.bt[k]=1<<C1|1<<C2|1<<C3|1<<A|1<<A2|1<<TOP;p.st.bf=255;p.st.bk=(1<<IDS.length)-1;return true};
/* no cap. Whoever reaches level 99 gets the last 14 points too, enough for all there is (113) */
{const k0=skPoints;skPoints=function(){return k0()+(on()&&p.lv>=99?14:0)}}
/* the level each skill opens at. One he already has stays his */
const open=id=>hasK(id)||p.lv>=OPEN[id];
const learnK=id=>{if(hasK(id)||!open(id)||skPoints()<1)return false;p.st.bk=(p.st.bk||0)|1<<IDS.indexOf(id);const i=p.st.bar.indexOf(null);if(i>=0&&!p.st.bar.includes(id))p.st.bar[i]=id;skBar();save();sfx('level');return true};
for(const k of DEF[B].ids){SKIC['B_'+k]=PB.sq[k];SKD[k].ic='B_'+k}
/* what he may take next: '' when he can, or why not */
const why=(id,b)=>{const h=k=>own(id,k);if(h(b))return'have';if(!open(id))return'Opens at level '+OPEN[id];if(!hasK(id))return'Learn '+SKD[id].n+' first';if((b==A||b==A2)&&(h(D1)))return'other';if((b==D1||b==D2)&&h(A))return'other';if((b==A||b==D1)&&!(h(C1)||h(C2)||h(C3)))return'Take one of the top three first';if(b==A2&&!h(A)||b==D2&&!h(D1))return'Take '+TR[id][b-1][0]+' first';if(b==TOP&&!(h(A)&&h(A2)||h(D1)&&h(D2)))return'Finish one path first';return skPoints()<1?'No points left':''};
const pathCost=()=>LAB?0:10*p.lv,treeCost=()=>LAB?0:20*p.lv;

/* ---- his save: old points come back, and what he used stays on his buttons ---- */
const sync=()=>{const d=SKD.whirl,c=me()&&own('whirl',C2)&&eqd('whirl')?25.5:30;d.cost=c;/* one aura at a time, and only one that is on a button */if(cls==PAL&&on()&&!LAB&&p.st.bk!=null){const L=p.st.bar.filter(k=>k&&SKD[k]?.aura);if(!L.includes(p.st.aura))p.st.aura=L[0]||null}};
{const b0=skBar;skBar=function(){sync();b0();if(on())p.st.bar.forEach((id,i)=>{if(id&&SKD[id]&&still(id))C.sk[i]=[SKD[id].n,0,0]})}}
{const i0=skInit;skInit=function(){/* the old start empties buttons whose skill has no rank, so keep them aside */const k0=on()&&p.st.bk==null?[...p.st.bar]:null,au=on()&&p.st.aura;let f=i0();if(k0)p.st.bar=k0;if(on()&&p.st.bt==null){const o=Object.keys(p.st.r||{}).filter(k=>p.st.r[k]>0&&IDS.includes(k));p.st.bt={};p.st.bf=0;p.st.r={};delete p.st.up;const b=p.st.bar;for(const k of o)if((SKD[k].pas||SKD[k].aura&&k==au)&&!b.includes(k)){const i=b.indexOf(null);if(i>=0)b[i]=k}p.st.bar=b.map(k=>IDS.includes(k)&&!o.includes(k)?null:k);if(o.length)f=true}
/* build 137: skills are bought. What he used or built on stays his, as far as his points go */if(on()&&p.st.bk==null){p.st.bk=0;const nw=!spent(),b=p.st.bar,dflt=nw&&p.lv<4&&b.join()=='bcleave,leap,whirl,roar';if(!dflt)for(const k of[...IDS.filter(k=>p.st.bt[k]),...b])if(IDS.includes(k)&&!hasK(k)&&(p.st.bt[k]||skPoints()>0))p.st.bk|=1<<IDS.indexOf(k);/* short of points: Fury gives some back */while(skPoints()<0&&p.st.bf)p.st.bf&=p.st.bf-1;while(skPoints()<0){const k=IDS.filter(k=>p.st.bt[k]).pop();if(!k)break;p.st.bt[k]=0}p.st.bar=b.map(k=>IDS.includes(k)&&!hasK(k)?null:k)}if(on())skBar();return f}}
{const s0=skPut;skPut=function(id,i){if(on()&&IDS.includes(id)&&!hasK(id))return;s0(id,i);if(!me())return;const b=p.st.bar;if(!b.includes('ishout'))p.ish=0;if(!b.includes('whorn'))p.horn=p.fbT=0;if(!b.includes('roar')&&p.roarT>0){p.roarT=0;for(const e of en)if(e.rmT){e.rmT=0;e.ampT=0}}if(!b.includes('bcall')&&!b.includes('ishout'))p.gsh=0;p.unst=0}}
{const t0=skTrainer;skTrainer=function(m,el,done){if(!on())return t0(m,el,done);const n=skPoints(),sp=spent(),c=sp*15;el(m,'button','wide',`Skill trees (${n} point${n==1?'':'s'} to spend)`,()=>treeScreen(trainer));el(m,'button','wide',sp?`Take back all ${sp} points (${c} gold)`:'No points spent yet',()=>{p.gold-=c;p.st.bt={};p.st.bf=p.st.bk=0;p.st.bar=p.st.bar.map(k=>IDS.includes(k)?null:k);skBar();save();done('Every point is yours to spend again.')},!sp||p.gold<c)}}

/* ---- what the nodes are made of ---- */
let softP=()=>1,HS='',ZB=[],CR=[],SH2=[],PU=[],MP=null,LAND=0,ICD={},CAPH={},crAt=0,skAt=0,ORBS=[],CK=1;
/* everything a cast sets going carries the skill's name, so its upgrades know their own work */
const tag=(id,fn)=>{const n=LT.length,k=sh.length,S=new Set(mins);const v=AS(id,fn);for(const l of LT.slice(n))l.f={...(l.f||{}),bk:id};for(const s of sh.slice(k))s.fx={...(s.fx||{}),bk:id};return v};
const AS=(id,fn)=>{const o=HS;HS=id;try{return fn()}finally{HS=o}},L8=(t,id,fn)=>vLater(t,{bk:id},()=>AS(id,fn)),ready=(k,s)=>{if(ICD[k]>tn())return false;ICD[k]=tn()+s*1000;return true},
heal=v=>{if(p.hp>0)p.hp=Math.min(maxHp(),p.hp+maxHp()*v)},
/* healing that may only run so fast */hcap=(k,v,m)=>{const t=tn(),c=CAPH[k]||(CAPH[k]={t,v:m});c.v=Math.min(m,c.v+(t-c.t)/1000*m);c.t=t;const g=Math.min(v,c.v);if(g>0){c.v-=g;heal(g)}},
rage=v=>{if(!(v>0))return;if(p.r+v>100&&N('blust',D2))p.boT=4;p.r=Math.min(100,p.r+v)},
gen=()=>(F(0)?.15:0)+(N('bcleave',C3)?.2:0)+(N('dswing',C3)?.15:0)+(N('blust',D1)&&p.hp<maxHp()*.4?.3:0),
bar=(f,t)=>{p.gsh=Math.min(maxHp()*.35,(p.gsh>0?p.gsh:0)+maxHp()*f);p.gshT=Math.max(p.gshT>0?p.gshT:0,t)},
slow=(e,k,s)=>{if(e.b)k=Math.min(k,.2);const t=tn();e.slK=e.slT>t?Math.max(e.slK,k):k;e.slT=Math.max(e.slT||0,t+s*1000)},
tempo=(k,s)=>{if(!ready('tempo'+k,1.5))return;p.st.bar.forEach((id,i)=>{if(!id||id==k||!(cds[i]>0))return;const c=SKD[id].cd||0,n=Math.max(Math.min(cds[i],c*.3),cds[i]-s);cds[i]=n;SKCD[id]=tn()+n*1000})},
pull=(o,r,t,v)=>PU.push({o,r,t,v}),away=(e,v)=>{if(!e.b)knock(e,Math.atan2(e.y-p.y,e.x-p.x),v)};
/* damage that simply runs: it cannot crit and sets nothing off */
function raw(e,d,id){if(!(e.hp>0)||e.inv>0||e.under>0||e.idle&&e.b)return;d*=soft(e,id);if(e.shield>0){const a=Math.min(e.shield,d);e.shield-=a;d-=a}e.hp-=TM.one&&tmIs?1e9:d;window.LCRIT=false;fx.push({x:e.x+R()*16-8,y:e.y-e.s,txt:Math.max(1,Math.round(d)),c:{[PAL]:'#ffc84a',[NEC]:'#8ae06a',[SOR]:'#ffa050'}[cls]||'#ff6a5a',t:.4});if(e.hp<=0)AS(id,()=>die(e))}
const soft=(e,id)=>{if(cls!=B)return softP(e,id);let k=1;if(e.bcT>tn())k+=.25;if(e.bcN)k+=.1*e.bcN;if(e.fear>0&&N('howl',A))k+=.2;return k},
dot2=(e,k,w,t,sl)=>{if(e.hp>0)(e.dts||(e.dts={}))[k]={w,t,sl,k:.5}},
zone=o=>{if(ZB.length>70)ZB.shift();ZB.push({age:0,T:o.t,s:R()*99,...o})},
blast=(o,r,w,id,c='#ff5a2a')=>{boom({x:o.x,y:o.y-14},'blood',r*1.5,0,.4);anim('shock',{x:o.x,y:o.y+8,r,c,dust:1,d:.36});AS(id,()=>{for(const e of inReach(o,r))hit(e,w)})},
onCrack=o=>CR.some(c=>c.P.some(q=>Math.abs(q.x-o.x)<64&&Math.abs(q.y-o.y)<54));

/* ---- the skills ---- */
const W=(id,f)=>{const o=SKDO[id];SKDO[id]=function(q){return cls==B&&p.st?f(q,z=>o.call(SKDO,{...q,...z})):o.call(SKDO,q)}};
function cleave({r,d,a,pose},free){const near1=near(p,190),ck=eqd('split')&&eqd('bcleave')&&(onCrack(p)||near1&&onCrack(near1)),w=d*2.1*(1+(N('bcleave',C1)?.18:0)+(ck?.2:0))*(free?.65:1),q=(150+2*r)*(ck?1.3:1),arc=1.45*(N('bcleave',C2)?1.25:1);pose(0,.36);sfx('swing');anim('cleave',{x:p.x,y:p.y-14,r:q,a:a-(N('bcleave',C2)?2.9:2.6),red:1,d:N('bcleave',C2)?.42:.36});const at={x:p.x,y:p.y};
L8(.11,'bcleave',()=>{for(const e of inReach(p,q+20)){const u=Math.atan2(e.y-p.y,e.x-p.x)-a;if(Math.abs(Math.atan2(Math.sin(u),Math.cos(u)))>=arc&&D(p,e)>=44)continue;hit(e,w);if(e.hp>0&&N('bcleave',D1)){e.bcT=tn()+5000;if(N('bcleave',D2)&&R()<.1)e.bcN=Math.min(e.b?1:2,(e.bcN||0)+1)}}vShake(.14);sfx('hit');
if(N('bcleave',A)&&!free)for(let i=-2;i<=2;i++){const b=a+i*arc*.42;zone({x:at.x+Math.cos(b)*q*.66,y:at.y+8+Math.sin(b)*q*.55,r:44,t:3,w:d*.4,id:'bcleave',k:'blood',bl:N('bcleave',A2)?d*.4:0})}})}
W('bcleave',q=>cleave(q));
W('leap',(q,go)=>{const{d}=q,k=(1+(N('leap',C1)?.2:0))*(N('leap',D1)&&p.lp2>tn()?.7:1),spin=p.spin>0&&eqd('whirl')&&eqd('leap'),rr=100*(N('leap',C3)?1.2:1)*(spin?1.5:1);AS('leap',()=>{go({m:q.m*k});for(const e of inReach(p,rr+20))if(D(p,e)>=100+e.s&&D(p,e)<rr+e.s){hit(e,d*2.2*k);if(!e.b)e.frz=Math.max(e.frz||0,1.2)}});
const o={x:p.x,y:p.y+4};if(N('leap',C2))for(const e of inReach(o,rr+30))if(!e.b&&e.frz>0)e.frz=Math.max(e.frz,1.6);if(spin)vLater(.3,null,()=>{anim('shock',{x:o.x,y:o.y+8,r:rr*1.1,c:'#ffb060',dust:1,d:.5});vShake(.3)});
if(N('leap',A)){zone({...o,r:rr*.9,t:4.3,age:-.3,w:d*.7,id:'leap2',k:'pit',sl:.3});if(N('leap',A2))L8(2.3,'leap2',()=>{blast2(o,rr*2.2);for(const e of inReach(o,rr))hit(e,d*1.5);vShake(.3);sfx('boom')})}
if(N('leap',D2))zone({...o,r:rr*.85,t:4.3,age:-.3,w:d*.8,id:'leap3',k:'fire'})});
W('dswing',({d,a})=>{const sp=N('dswing',C2)?1.15:1,gap=.17/sp,q=152*(N('dswing',TOP)?1.3:1),w=d*(1+(N('dswing',C1)?.18:0));let ok=0;p.castT=0;const cut=(k,mul,last)=>{p.atkT=.34;p.swT=-1;sfx('swing');const L=inReach(p,q).sort((u,v)=>D(p,u)-D(p,v)).slice(0,5),b=L[0]?Math.atan2(L[0].y-p.y,L[0].x-p.x):a;anim('barbx',{a:b,s:k%2?-1:1,r:q+6,d:.3});if(last)anim('cleave',{x:p.x,y:p.y-14,r:q+8,a:b-2.4,red:1,d:.34});if(L.length)ok++;for(const e of L){hit(e,w*mul*(last&&N('dswing',A2)&&e.hp<e.max*.35?1.4:1));spark({x:e.x,y:e.y-e.ht*.4},'burst',34);if(N('dswing',D1))dot2(e,'ds',d*.5,5,N('dswing',D2)?.2:0)}};
for(let k=0;k<2;k++)L8(.03+k*gap,'dswing',()=>cut(k,1.5));if(N('dswing',A))L8(.05+2*gap,'dswing',()=>{if(ok>1)cut(0,1.8,1)})});
W('whirl',(q,go)=>{go();p.wsT=0;p.spinFx={...(p.spinFx||{}),bk:'whirl',dmg:(p.spinFx?.dmg||1)*(N('whirl',C1)?1.2:1)}});
W('split',(q,go)=>{const{d}=q;if(N('split',TOP)&&CR.some(c=>c.age>.6)&&ready('world',6)){const O=CR.filter(c=>c.age>.6),S=new Set();CR=CR.filter(c=>c.age<=.6);AS('split2',()=>{for(const c of O){c.P.forEach((o,i)=>{if(i%3==0)blast2(o,130)});for(const e of en)if(e.hp>0&&!S.has(e)&&c.P.some(o=>D(o,e)<66+e.s)){S.add(e);hit(e,d*2.5)}}});vShake(.5);sfx('boom')}
const n=sh.length;go();const M=sh.slice(n).filter(s=>s.earth);for(const s of M){s.d*=N('split',C1)?1.22:1;s.big*=N('split',C3)?1.2:1;if(N('split',C2))s.t*=1.3;s.fx={...(s.fx||{}),bk:'split'}}
const s=M[0];if(s&&N('split',D1)){const b=Math.atan2(s.vy,s.vx),v=Math.hypot(s.vx,s.vy);for(const o of[-.32,.32]){const c={...s,vx:Math.cos(b+o)*v,vy:Math.sin(b+o)*v,seen:new Set(),t:s.t*.6};sh.push(c);M.push(c)}}
if(N('split',A)||N('split',D2)||N('split',TOP)||eqd('bcleave'))for(const s of M){const c={P:[{x:p.x+s.vx*.05,y:p.y+12+s.vy*.05}],t:N('split',TOP)?6.5:5,age:0,w:d,s:R()*99,k:.5,wd:s.big/26,lava:N('split',D2)};s.ck=c;CR.push(c)}});
W('howl',({r,d,pose})=>{pose(2,.5);roarFx('#ffb060',0,'howl');const q=(240+6*r)*(N('howl',C2)?1.25:1),t=(2.5+.15*r+(N('howl',C1)?1:0))*wc();for(const e of inReach(p,q))if(!e.b){e.fear=t*(N('howl',D2)&&e.hp<e.max*.5?1.3:1);e.atk=0;e.frS=0;if(N('howl',A2)){e.pactT=1.2;e.pactD=d*.8}}});
W('ishout',(q,go)=>{go();p.ish=(18+q.r+(N('ishout',C2)?4:0))*wc();if(N('ishout',C3))bar(.08,p.ish)});
W('roar',({r,pose})=>{pose(2,.5);roarFx('#ff6a3a');const t=(7+(N('roar',C2)?2:0))*wc();p.roarT=t;p.roarX=0;for(const e of inReach(p,280*(N('roar',C3)?1.2:1))){e.ampT=t;e.ampK=.25+.04*(r-1)+(N('roar',C1)?.08:0);e.rmT=tn()+t*1000}});
W('bcall',({r,pose})=>{pose(2,.5);roarFx('#ff4050',0,'blood');const q=(230+5*r)*(N('bcall',C2)?1.2:1),L=inReach(p,q);for(const e of L.slice(0,14))anim('bdrain',{x:e.x,y:e.y-20,d:.6});if(!L.length)return void say('No monsters near enough');
const v=(.03+.004*r)*L.length*(1+(N('bcall',C1)?.25:0)+(p.roarT>0&&eqd('roar')&&eqd('bcall')?.25:0)+(N('bcall',D2)?Math.min(.4,.1*corpses.filter(c=>D(c,p)<q).length):0));
if(N('bcall',A)){heal(v*.6);bar(v*.4,6);p.vtT=N('bcall',A2)?6:0}else heal(v);if(N('bcall',D1))for(const m of mins)if(FIGHTS(m)){m.hp=Math.min(m.max,m.hp+m.max*v*.5);anim('bdrain',{x:m.x,y:m.y-20,d:.5})}
if(N('bcall',TOP))for(const e of L)raw(e,maxHp()*v*.25,'tide')});
W('whorn',(q,go)=>{go();p.horn=(12+.3*q.r+(N('whorn',C2)?3:0))*wc();if(N('whorn',D2))for(const e of inReach(p,260))away(e,620)});
W('zerk',({r,d,pose})=>{const u=Math.min(1,p.r/100),q=(155+3*r)*(N('zerk',C2)?1.2:1),drag=N('zerk',D2),go=()=>{const w=d*(2+5*u)*(1+(N('zerk',C1)?.25:0)+(N('zerk',D1)&&p.hp<maxHp()*.4?.3:0)),L=inReach(p,q);pose(0,.5);for(const e of L){hit(e,w);if(e.hp>0)knock(e,Math.atan2(e.y-p.y,e.x-p.x),520)}boom({x:p.x,y:p.y-14},'fire',185+60*u);anim('shock',{x:p.x,y:p.y+10,r:q*.95,c:'#ff8a3a',dust:1,d:.5});for(let i=0;i<9;i++)spike(p.x+Math.cos(i*.698)*q*.62,p.y+12+Math.sin(i*.698)*q*.44,30+R()*20);vShake(.22+.2*u);
const n=L.reduce((k,e)=>k+(e.hp<=0?e.b?2:1:0),0);if(N('zerk',A)&&n)rage(N('zerk',A2)&&n>1?40:25);if(N('zerk',TOP)&&n>2&&ready('final',12)){const i=p.st.bar.indexOf('zerk');if(i>=0&&cds[i]>0){cds[i]*=.6;SKCD.zerk=tn()+cds[i]*1000}}};
p.r=30;p.zerkT=.5;sfx('boom');if(drag){pull(p,q+150,.32,700);pose(2,.34);anim('bdrag',{x:p.x,y:p.y+8,r:q+150,d:.36})}else pose(0,.5);L8(drag?.33:.12,'zerk',go)});

/* ---- pressing a button ---- */
const WAIT={howl:[C3,.15],bcall:[C3,.15],whorn:[C3,.1],zerk:[C3,.15]};
{const c0=cast;cast=function(i){if(!me()||inTown||!run)return c0(i);const id=p.st.bar[i];if(id&&SKD[id]?.pas)return say(SKD[id].n+' is always working');const b=cds[i];c0(i);if(!id||p.st.bar[i]!=id||!(cds[i]>Math.max(0,b)))return;const w=WAIT[id];if(w&&N(id,w[0])){const g=cdr();cds[i]*=(1-Math.max(g,Math.min(.4,g+w[1])))/(1-g)}if(id=='dswing'&&N(id,C2))cds[i]/=1.15;SKCD[id]=tn()+cds[i]*1000;if(F(3)&&COMBAT.includes(id))p.cmT=3}}

/* ---- blows and kills ---- */
{const h0=hit;hit=function(e,d){if(!me()||inTown)return h0(e,d);const id=HS||CUR?.bk||'',al=e.hp>0&&!(e.inv>0),five=!id&&!CUR&&p.f5c>=4&&N('frenz',D2);if(five)window.FCRIT=1;try{h0(e,d*soft(e))}finally{if(five)window.FCRIT=0}if(!al)return;const t=tn(),cr=window.LCRIT;if(!id&&!CUR)LAND=1;const b=skRank('blust');if(b){const one=2+1.2*b;let v=0;if(cr&&t-crAt>90&&(N('blust',C2)||N('blust',A))){crAt=t;v+=(id?one:14+one)*((N('blust',C2)?.25:0)+(N('blust',A)?.4:0))}if(id&&t-skAt>250&&N('blust',C3)){skAt=t;v+=one}rage(v*(1+gen()))}if(p.r>=95&&N('frenz',TOP))hcap('fz',.008,.06)}}
{const d0=die;die=function(e){const src=HS||CUR?.bk||'',cr=window.LCRIT;d0(e);if(!me()||inTown||e.sum||e.hp>0||e.kd)return;e.kd=1;const t=tn(),o={x:e.x,y:e.y},w=power();
if(F(1))rage(8);if(F(6))heal(.03);if(F(5))tempo('F',.3);
if(cr&&N('blust',A2)&&ready('cv',1))rage(12);
if(e.rmT>t){if(N('roar',A)&&(p.roarX||0)<4){p.roarX=(p.roarX||0)+1;p.roarT+=1;for(const q of en)if(q.rmT>t){q.rmT+=1000;q.ampT+=1}}if(N('roar',A2))rage(6);if(N('roar',D2))heal(.02);if(N('roar',TOP)&&!e.b&&src!='brand')vLater(.08,null,()=>blast(o,96,w*SKM(skRank('roar'))*1.2,'brand'))}
if(e.fear>0&&!(e.frS>t)&&N('howl',TOP)){for(const q of inReach(o,140))if(!q.b&&!(q.fear>0)){q.fear=1.2;q.atk=0;q.frS=t+1400}anim('shock',{x:o.x,y:o.y+8,r:140,c:'#ffb060',d:.35})}
if(src=='bcleave'&&N('bcleave',TOP)&&ready('reap',4))vLater(.16,null,()=>{if(p.dying>0||inTown)return;const r=skRank('bcleave'),q=near(p,220);cleave({r,d:power()*SKM(r),a:q?Math.atan2(q.y-p.y,q.x-p.x):p.face||0,pose:(k,T)=>{p.sk=k;p.castT=T;p.swT=-1}},1)});
if(src=='leap'&&!e.b&&N('leap',TOP))vLater(.34,null,()=>blast(o,92,w*SKM(skRank('leap'))*1.4,'grave','#8a5a3a'));
if(src=='whirl'&&N('whirl',A)&&SH2.length<10)SH2.push({a:R()*6.3,t:N('whirl',A2)?3.5:2,n:N('whirl',A2)?2:1,hit:new Set()});
const r=skRank('ramp');if(r){if(N('ramp',TOP))p.rmN=p.rmT>0?Math.min(4,(p.rmN||0)+1):0;else p.rmN=0;p.rmT=4;const k=(1+.08*p.rmN)*((e.b||e.elite)&&N('ramp',D1)?N('ramp',D2)?1.75:1.5:1),g=3+.5*r,h=.01+.0015*r;rage((g+(N('ramp',C1)?4:0))*k-g);heal((h+(N('ramp',C2)?.02:0))*k-h);if(N('ramp',C3))p.rmS=2;if(N('ramp',A))p.rmB=2}
if(N('whorn',TOP))tempo('whorn',.4);if(p.horn>0&&eqd('whorn')&&eqd('ramp'))p.hrT=3}}
{const m0=dmgMul;dmgMul=function(E){const v=m0(E);if(!me()||inTown)return v;return v+(F(2)?.2*Math.min(1,p.r/100):0)+(p.boT>0?.1:0)+(p.horn>0&&N('whorn',C1)?.05:0)};
const o0=mod;mod=function(k){const v=o0(k);if(k!='spd'&&k!='crit'||!me()||inTown)return v;const h=p.horn>0&&N('whorn',C1)?5:0;if(k=='crit')return v+h;return v+h+(p.cmT>0?12:0)+(p.spin>0&&N('whirl',C3)?12:0)+(p.r>=60&&N('frenz',C3)?10:0)+(N('frenz',D1)?8:0)+(p.unst&&N('unstop',C3)?10:0)+(p.rmS>0?10*(1+.08*(p.rmN||0)):0)+(p.hrT>0?15:0)};
const s0=soakX;soakX=function(v){if(!me())return s0(v);const e=WHO?.e;let r=0;if(p.ish>0&&N('ishout',C1))r+=.06;if(p.fbT>0&&N('whorn',A2))r+=.12;if(p.unst){if(N('unstop',C2))r+=.05;if(N('unstop',D2))r+=.06}if(e&&N('unstop',TOP)&&p.unst){const a=Math.atan2(e.y-p.y,e.x-p.x)-(p.face||0);if(Math.abs(Math.atan2(Math.sin(a),Math.cos(a)))<1.1)r+=.25}
if(p.ish>0&&N('ishout',D2)&&e?.hp>0&&!(e.thAt>tn()-300)){e.thAt=tn();const w=power()*.6*SKM(p.ishR||1);L8(.01,'thorn',()=>{if(e.hp>0){anim('spikes3',{x:e.x,y:e.y+e.s*.5,d:.4,h:e.ht*.6});hit(e,w)}})}
v=s0(v*(1-Math.min(.75,r)));if(v>maxHp()*.2)p.rmN=0;return v};
const t0=think;think=function(e,dt){let k=0;if(e.slT>tn())k=e.slK;if(e.fear>0&&N('howl',D1))k=Math.max(k,.25);if(!k||!on())return t0(e,dt);if(e.fear>0)e.fear-=dt*k;t0(e,dt*(1-k))};
const r0=reset0;reset0=function(){r0();ZB=[];CR=[];SH2=[];PU=[];ICD={};CAPH={};if(p)p.cmT=p.boT=p.fbT=p.vtT=p.rmT=p.rmS=p.rmB=p.rmN=p.hrT=p.f5c=p.fzH=p.fzO=p.wsT=0}}

/* a new level says which skill has opened */
{const u0=update;update=function(dt){const l=p?.lv,h=p;u0(dt);if(p!==h||!on()||LAB||!(p.lv>l))return;if(l<99&&p.lv>=99)return say('Level 99. You have 14 more points, enough to learn it all');const n=IDS.filter(k=>OPEN[k]>l&&OPEN[k]<=p.lv&&!hasK(k));if(n.length){p.st.nw=[...new Set([...(p.st.nw||[]),...n])];say(`Level ${p.lv}. ${n.map(k=>SKD[k].n).join(' and ')} can be learned now`);save()}}}
/* pulls, burning ground and wounds, for any hero */
function groundTick(dt,t){for(const q of PU){q.t-=dt;for(const e of en)if(e.hp>0&&!e.b){const d=D(q.o,e);if(d<q.r+e.s&&d>e.s+34){const v=Math.min(d-e.s-34,q.v*dt);e.x-=(e.x-q.o.x)/d*v;e.y-=(e.y-q.o.y)/d*v;fix(e,e.s)}}}PU=PU.filter(q=>q.t>0);
/* ground he has left behind him */for(const z of ZB){z.age+=dt;z.t-=dt;if(z.age<0||(z.q=(z.q||0)-dt)>0)continue;z.q=.25;for(const e of inReach(z,z.r)){if(e.idle&&e.b)continue;const m=e.zt||(e.zt={});if(z.sl)slow(e,z.sl,.5);if(z.bl)dot2(e,'cl',z.bl,4);if(!(m[z.id]>t-480)){m[z.id]=t;raw(e,z.w*.5,z.id)}}}ZB=ZB.filter(z=>z.t>0);
for(const e of en)if(e.dts&&e.hp>0)for(const k in e.dts){const q=e.dts[k];q.t-=dt;if(q.sl)slow(e,q.sl,.3);if((q.k-=dt)<=0){q.k=.5;raw(e,q.w*.5,'bleed');burst({x:e.x,y:e.y-e.ht*.35},k=='zf'?'#ffb030':'#b01818',2,70)}if(q.t<=0||e.hp<=0){delete e.dts[k];if(e.hp<=0)break}}
}
/* ---- moment by moment ---- */
{const u0=update;update=function(dt){if(!me()||inTown||!run||p.dying>0)return u0(dt);if(MP!=RM){MP=RM;ZB=[];CR=[];SH2=[];PU=[]}
const at=p.atk,ish=p.ish,horn=p.horn;LAND=0;if(p.spin>0){p.wsT=(p.wsT||0)+dt;if(N('whirl',D1))p.tick=(p.tick||0)-dt*Math.min(.24,.08*p.wsT)}
if(p.slow>0&&N('unstop',D1))p.slow-=dt*.25;if(p.ish>0&&N('ishout',TOP))p.slow=p.root=0;u0(dt);if(inTown||p.dying>0||MP!=RM)return;const t=tn();
for(const k of['cmT','boT','fbT','vtT','rmT','rmS','rmB','hrT','fzH','fzO'])if(p[k]>0)p[k]-=dt;
const b=skRank('blust'),f=skRank('frenz'),u=skRank('unstop');
if(LAND&&p.atk>(at||0)+.1){const one=b?2+1.2*b:0;if(p.r>=99.9&&N('blust',D2))p.boT=4;rage((14+one)*gen()+(N('blust',C1)?one*.15:0));if(N('frenz',D2))p.f5c=p.r>=60?(p.f5c>=4?0:(p.f5c||0)+1):0}
/* swinging faster */let s=0;if(p.roarT>0&&N('roar',D1))s+=.15;if(p.fbT>0)s+=.5;if(p.vtT>0&&p.gsh>0)s+=.1;if(f){const hold=(N('frenz',C2)?1.5:0)+(N('frenz',A)?2:0);if(p.r>=(p.fzR||0)||!(p.fzH>0)){p.fzR=p.r;p.fzH=hold}const q=Math.max(p.r,p.fzH>0?p.fzR:0)/100;s+=(q-p.r/100)*(.25+.05*f)+(N('frenz',C1)?.08*q:0);if(N('frenz',A2)){if(p.r>=99&&!p.fzF){p.fzF=1;p.fzO=3}if(p.r<80)p.fzF=0;if(p.fzO>0)s+=.1}}if(s)p.atk-=dt*s;
if(u){let q=Math.max(35,85-4*u);if(N('unstop',C1))q*=.85;if(F(7))q=Math.min(q,60);if(p.r>=q){p.unst=u;p.slow=p.root=0}if(p.unst&&N('unstop',A)&&p.moving){const w=power()*SKM(u)*.3*(1+(N('unstop',A2)?.02*p.r/10:0));for(const e of inReach(p,44))if(!(e.plAt>t-500)){e.plAt=t;AS('thru',()=>hit(e,w));if(e.hp>0)away(e,460);chips(e.x,e.y+6,4,['#a89078','#6a5040'],.4,3)}}}
if(p.spin>0){if(p.wsT>=3&&N('whirl',D2))hcap('ws',.01*dt,.06);if(N('whirl',TOP))for(const e of inReach(p,230))if(!e.b){const d=D(p,e);if(d>e.s+36){e.x-=(e.x-p.x)/d*70*dt;e.y-=(e.y-p.y)/d*70*dt;fix(e,e.s)}}}
if(ish>0&&!(p.ish>0)&&N('ishout',A)){const w=power()*SKM(p.ishR||1)*1.6;blast2(p,250,'#c8d8f0');AS('echo',()=>{for(const e of inReach(p,200)){hit(e,w);away(e,420)}});vShake(.25);sfx('boom');if(N('ishout',A2))bar(.1,4)}
if(horn>0&&!(p.horn>0)&&N('whorn',A)){p.fbT=3;roarFx('#ffd070',0,'')}
const hf=p.ish>0&&N('ishout',D1)?.5*(1-1/(1.25+.06*(p.ishR||1))):0,ho=p.horn>0&&N('whorn',D1);if(hf||ho||p.hadB){p.hadB=hf||ho;for(const m of mins)if(FIGHTS(m)){if(hf&&m.hp<m.hpQ)m.hp+=(m.hpQ-m.hp)*hf;m.hpQ=m.hp;if(ho)m.cd-=dt*.12}}
if(p.rmB>0&&p.moving&&(p.rbK=(p.rbK||0)-dt)<=0){p.rbK=.13;zone({x:p.x,y:p.y+10,r:30,t:2,w:power()*SKM(skRank('ramp'))*.35*(1+.08*(p.rmN||0)),id:'ramp',k:'blood',sl:N('ramp',A2)?.2:0})}
groundTick(dt,t);
for(const s of sh)if(s.ck&&s.t>0){const P=s.ck.P,l=P[P.length-1];if(Math.hypot(s.x-l.x,s.y+12-l.y)>22&&P.length<44)P.push({x:s.x,y:s.y+12})}
for(const c of CR){c.age+=dt;c.t-=dt;const pu=c.age<2&&N('split',A),bu=c.lava&&c.age<4,tk=(c.k-=dt)<=0;if(tk)c.k=.5;if(!pu&&!bu)continue;for(const e of en){if(!(e.hp>0))continue;let q=null,m=130+e.s;for(const o of c.P){const d=D(o,e);if(d<m){m=d;q=o}}if(!q)continue;if(pu&&!e.b){if(m>8){const v=Math.min(m,170*dt);e.x-=(e.x-q.x)/m*v;e.y-=(e.y-q.y)/m*v;fix(e,e.s)}if(tk&&N('split',A2))raw(e,c.w*.3,'abyss')}if(bu&&tk&&m<34*c.wd+e.s)raw(e,c.w*.35,'lava')}}CR=CR.filter(c=>c.t>0);
if(SH2.length){const w=power()*SKM(skRank('whirl'))*.5;for(const q of SH2){q.t-=dt;q.a+=dt*5.2;q.x=p.x+Math.cos(q.a)*84;q.y=p.y+Math.sin(q.a)*58;AS('bone',()=>{for(const e of inReach(q,24))if(q.n>0&&!q.hit.has(e)){q.hit.add(e);q.n--;hit(e,w)}});if(q.n<=0)q.t=0}SH2=SH2.filter(q=>q.t>0)}
en=en.filter(e=>e.hp>0)}}

/* ---- pictures ---- */
/* one worn splash of blood and one burnt pit, painted once */
let SPL=null;function splash(){SPL={};for(const[k,C]of[['blood',['#2a0406','#5a0a0c','#8a1412','#c42a1c']],['pit',['#0a0605','#1c100b','#3a2014','#6a3a1c']],['fire',['#120604','#3a1206','#7a2408','#c8480f']],['gold',['#140c04','#4a2c08','#8a5410','#c8822a']],['bone',['#17150f','#4a4434','#8a8068','#c8bd9a']],['frost',['#0c1a2a','#2a5a80','#6aa8d0','#d8f0ff']]]){const c=document.createElement('canvas');c.width=c.height=192;const g=c.getContext('2d');let sd=k.length*977;const rn=()=>(sd=(sd*16807)%2147483647)/2147483647;C.forEach((q,i)=>{const n=26-i*4;for(let j=0;j<n;j++){const a=rn()*6.283,r=Math.sqrt(rn())*(74-i*13),w=5+rn()*(20-i*4),X=96+Math.cos(a)*r,Y=96+Math.sin(a)*r,G=g.createRadialGradient(X,Y,0,X,Y,w);G.addColorStop(0,q);G.addColorStop(.6,q+'cc');G.addColorStop(1,q+'00');g.fillStyle=G;g.fillRect(X-w,Y-w,w*2,w*2)}});for(let i=0;i<240;i++){g.fillStyle=C[rn()*4|0]+'aa';const a=rn()*6.283,r=60+rn()*32;g.fillRect(96+Math.cos(a)*r,96+Math.sin(a)*r,1+rn()*3,1+rn()*2)}SPL[k]=c}}
const zdraw=z=>{if(z.age<0)return;if(!SPL)splash();const g=Math.min(1,z.age*6)*Math.min(1,z.t*1.6);x.save();x.globalAlpha=g*(z.k=='blood'?.82:.9);x.translate(z.x,z.y);x.scale(1,.62);x.rotate(z.s);const w=z.r*(z.k=='blood'?2.9:2.5)*(.7+.3*Math.min(1,z.age*5));x.drawImage(SPL[z.k],-w/2,-w/2,w,w);x.restore();if(z.k=='gold'){glowAt(z.x,z.y-8,z.r*1.25,'#ffc040',.34*g);for(let i=0;i<5;i++){const a=i*2.4+z.s,r=z.r*(.2+.6*((i*.37)%1));flameAt(z.x+Math.cos(a)*r,z.y+4+Math.sin(a)*r*.6,17+(i*7%5)*3,z.s+i,g*.8)}}if(z.k=='fire'){glowAt(z.x,z.y-10,z.r*1.2,'#ff6a1a',.3*g);for(let i=0;i<9;i++){const a=i*2.4+z.s,r=z.r*(.2+.72*((i*.37)%1));flameAt(z.x+Math.cos(a)*r,z.y+4+Math.sin(a)*r*.6,24+(i*7%5)*5,z.s+i,g*.9)}}};
const cdraw=c=>{const P=c.P,n=P.length;if(n<2)return;const g=Math.min(1,c.t*1.4),j=(i,k)=>{const v=Math.sin((i+1)*127.1+c.s*31.7+k*9)*43758.5;return((v-Math.floor(v))*2-1)*13*(i&&i<n-1?1:0)};x.save();x.lineCap='round';x.lineJoin='round';const hot=c.lava&&c.age<4;for(const[w,col,al]of[[17,'#0a0605',.55],[10,'#050303',.95],[hot?6:3,hot?'#d8480c':'#8a1810',hot?.95:.75],[hot?2.4:1,hot?'#ffc860':'#ff5a30',hot?.95:.6]]){x.globalAlpha=al*g;x.strokeStyle=col;x.lineWidth=w*c.wd;x.beginPath();P.forEach((o,i)=>x[i?'lineTo':'moveTo'](o.x+j(i,0),o.y+j(i,2)*.6));x.stroke();if(w>2){for(let i=2;i<n-1;i+=2){const a=Math.sin(i*7.7+c.s)*3,L=13+6*Math.sin(i*3.1);x.lineWidth=w*c.wd*.45;x.beginPath();x.moveTo(P[i].x+j(i,0),P[i].y+j(i,2)*.6);x.lineTo(P[i].x+Math.cos(a)*L*1.6,P[i].y+Math.sin(a)*L);x.stroke()}}}x.restore();if(hot)for(let i=1;i<n;i+=2)flameAt(P[i].x+j(i,0),P[i].y+5,19+6*Math.sin(i*2.3),i+c.s,g*Math.min(1,4-c.age)*.85)};
{const g0=ground;ground=function(){if(!inTown&&(ZB.length||CR.length)){for(const c of CR)cdraw(c);for(const z of ZB)zdraw(z)}g0()};
const H0=hero;hero=function(H){const L=!inTown&&SH2.length?SH2:0,dr=f=>{if(L)for(const q of L)if(Math.sin(q.a)>0==f&&q.x!=null){glowAt(q.x,q.y-24,26,'#ff3a20',.4);spr2(ART2.bone,q.x,q.y-24,34,q.a*3,Math.min(1,q.t*3))}};dr(false);if(!inTown&&cls==B&&p?.fbT>0)glowAt(p.x,p.y-H*.4,H*.9,'#ffb030',.3);H0(H);dr(true)}}

/*PAL*/
/*NEC*/
/*SOR*/
/*UI*/
}
