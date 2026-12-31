/* =====================================================================
   BUILD 132, GEAR: 60 kinds of gear with a bonus of their own, names worth
   reading, 14 more bonuses, 27 more one of a kind finds, 4 more powers for
   each class and 4 more small sets. Old items stay just as they were
   ===================================================================== */
{const PIC2=/*PICS*/{},PIM2={};for(const k in PIC2)PIM2[k]=IM(PIC2[k]);
Object.assign(MODS,{boss:['% damage to bosses',4,.2],wound:['% damage to wounded enemies',4,.2],aspd:['% attack speed',3,.1],cold:['% chance to chill',5,.1],zap:['% chance lightning leaps from a hit',3,.08],blast:['% chance the dead explode',4,.1],dodge:['% chance to take no damage',1.5,.045],thorns:[' damage back when struck',7,1.4],leech:[' life for each kill',2,.3],mana:[' '+'power for each kill',1.5,.04],pot:['% stronger potions',7,.3],xp:['% more experience',3,.12],find:['% better finds',4,.2],rollc:['% faster dodge',4,.15]});
/* name, bonus, level it starts to turn up */
const BASE={sword:[['Short Sword','aspd',1],['Broadsword','dmg',1],['Falchion','wound',8],['War Sword','boss',15],['Rune Blade','cdr',22],['Headsman\u2019s Sword','crit',30]],
axe:[['Hatchet','aspd',1],['War Axe','dmg',1],['Cleaver','wound',8],['Bearded Axe','boss',15],['Bone Axe','leech',22],['Headsman\u2019s Axe','crit',30]],
staff:[['Ash Staff','cdr',1],['Bone Staff','dmg',1],['Thorn Staff','thorns',8],['Rune Staff','mana',15],['Soul Staff','leech',22],['Elder Staff','boss',30]],
1:[['Leather Jerkin','spd',1],['Chain Shirt','armor',1],['Bone Plate','thorns',8],['Grave Robe','cdr',12],['Blood Plate','hp',20],['Crypt Plate','res',30]],
2:[['Iron Cap','armor',1],['Cowl','cdr',1],['Horned Helm','dmg',8],['Bone Mask','crit',12],['Great Helm','hp',20],['Gilded Helm','res',30]],
3:[['Copper Band','gold',1],['Bone Ring','life',1],['Ruby Ring','fire',8],['Sapphire Ring','mana',12],['Emerald Ring','regen',20],['Soul Signet','crit',30]],
4:[['Wooden Idol','xp',1],['Tooth Necklace','dmg',1],['Silver Locket','hp',8],['Blood Vial','leech',12],['Raven Talisman','find',20],['Ember Pendant','fire',30]],
5:[['Cloth Wraps','aspd',1],['Leather Gloves','crit',1],['Chain Gloves','armor',8],['Bone Claws','wound',12],['Gauntlets','dmg',20],['Grave Mitts','life',30]],
6:[['Rope Belt','pot',1],['Leather Belt','hp',1],['Chain Belt','armor',8],['Bone Belt','thorns',12],['War Belt','regen',20],['Shadow Sash','mana',30]],
7:[['Rag Shoes','rollc',1],['Leather Boots','spd',1],['Chain Boots','armor',8],['Bone Greaves','thorns',12],['War Greaves','hp',20],['Shadow Boots','dodge',30]],
9:[['Buckler','dodge',1],['Kite Shield','armor',1],['Tower Shield','hp',8],['Bone Shield','thorns',12],['Ward','res',20],['War Shield','dmg',30]]};
const baseOf=i=>{if(!i?.bt)return null;const[a,b]=i.bt.split('.');return BASE[a]?.[b]||null},
PRE={dmg:'Cruel',hp:'Stout',armor:'Ironbound',crit:'Keen',cdr:'Swift',life:'Thirsting',spd:'Fleet',fire:'Smoldering',regen:'Mending',gold:'Greedy',kb:'Crushing',res:'Warded',boss:'Kingslayer\u2019s',wound:'Merciless',aspd:'Quick',cold:'Frozen',zap:'Crackling',blast:'Bursting',dodge:'Shrouded',thorns:'Barbed',leech:'Hungering',mana:'Charged',pot:'Brewer\u2019s',xp:'Scholar\u2019s',find:'Lucky',rollc:'Nimble'},
SUF={dmg:'of Wrath',hp:'of the Ox',armor:'of Iron',crit:'of the Hawk',cdr:'of Haste',life:'of the Leech',spd:'of the Hare',fire:'of Cinders',regen:'of Mending',gold:'of Greed',kb:'of the Ram',res:'of Warding',boss:'of the Slayer',wound:'of Slaughter',aspd:'of Frenzy',cold:'of Winter',zap:'of Storms',blast:'of Ruin',dodge:'of Mist',thorns:'of Thorns',leech:'of Feasting',mana:'of the Well',pot:'of the Still',xp:'of Learning',find:'of the Magpie',rollc:'of the Fox'},
NA=['Dread','Grave','Blood','Bone','Ash','Raven','Hollow','Grim','Plague','Wraith','Iron','Doom','Night','Rot','Skull','Sorrow','Black','Pale','Cinder','Crow','Widow','Carrion','Gloom','Vile','Death','Ghoul','Storm','Bitter'],
NB={0:['Bite','Edge','Song','Reaver','Fang','Call','Bane','Spite'],1:['Shell','Hide','Shroud','Ward','Cage','Mantle','Coat','Husk'],2:['Crown','Visor','Brow','Gaze','Veil','Skull','Crest','Hood'],3:['Loop','Coil','Knot','Eye','Oath','Circle','Turn','Whorl'],4:['Heart','Tear','Beads','Locket','Star','Charm','Noose','Ember'],5:['Grasp','Claw','Fist','Touch','Grip','Knuckle','Talon','Hold'],6:['Cord','Lash','Girdle','Chain','Buckle','Strap','Clasp','Bind'],7:['Stride','Track','March','Step','Tread','Spur','Trail','Path'],9:['Wall','Guard','Bulwark','Aegis','Rampart','Watch','Face','Gate']},
famOf=i=>i.s?i.s:wpFam(i)=='sword'?'sword':wpFam(i)=='axe'?'axe':'staff';
function giveBase(it){if(it.ch||it.uniq||it.bt||it.s==null||it.s==10)return;const f=famOf(it),L=BASE[f];if(!L)return;const lv=lvNow(),ok=L.map((b,i)=>i).filter(i=>lv>=L[i][2]),i=ok[R()*ok.length|0]??0,k=L[i][1];it.bt=f+'.'+i;it.im={[k]:one(k,(MODS[k][1]+MODS[k][2]*lv)*(.55+R()*.25))};it.mods=it.mods||{};if(it.rar>1&&!it.set)it.nm=[R()*NA.length|0,R()*8|0]}
{const n0=nameOf;nameOf=i=>{const b=baseOf(i);if(!b||i.uniq||i.ch||i.set)return n0(i);if(i.mw)return MWN[i.mw]+' '+b[0];if(!i.rar)return b[0];if(i.nm)return NA[i.nm[0]]+' '+NB[i.s][i.nm[1]];const K=Object.keys(i.mods||{});return(PRE[K[0]]?PRE[K[0]]+' ':'')+b[0]+(SUF[K[1]]?' '+SUF[K[1]]:'')}}
{const a=picOf,b=imgOf,k=i=>i.ch||i.s===0||i.s==9?'':i.uniq?PIC2[i.uniq]?i.uniq:'':PIC2[i.bt]&&!i.set?i.bt:'';picOf=i=>{const q=k(i);return q?PIC2[q]:a(i)};imgOf=i=>{const q=k(i);return q?PIM2[q]:b(i)}}
{const m0=modText;modText=function(i){const b=baseOf(i),t=m0(i);if(!b||i.ch)return t;const h=(i.nm||i.set?`<small>${RN[i.rar]} ${b[0]}</small><br>`:'')+Object.entries(i.im||{}).map(([k,v])=>`<span style="color:#d8cfae">+${v}${MODS[k][0]}</span>`).join('<br>');return h+(t?(t.startsWith('<br>')?'':'<br>')+t:'')}}

/* ---- one of a kind. "f" is who can swing it ---- */
Object.assign(UNQ,{
moon:{n:'Moonreaver',s:0,f:1,m:{dmg:1.3,crit:1.2,cold:1.2},pow:'Every fifth hit throws out a ring of cold that hurts and chills everything around the enemy'},
oath:{n:'Oathkeeper',s:0,f:1,m:{dmg:1.1,hp:1.5,boss:1.3},pow:'One in eight hits calls down holy light, which burns the enemy and heals you'},
widow:{n:'Widowmaker',s:0,f:1,m:{crit:1.6,dmg:1.1,aspd:1.2},pow:'You hit 75% harder on anything that has not been hurt yet'},
harvest:{n:'The Red Harvest',s:0,f:1,m:{dmg:1.2,leech:1.8,wound:1.3},pow:'Each kill makes you hit 4% harder, up to 40%. It fades 6 seconds after your last kill'},
whisper:{n:'Whisperbone',s:0,f:2,m:{dmg:1.2,mana:1.6,cdr:1.2},pow:'Enemies you kill let go of a soul that flies into the next one'},
shard:{n:'Shardfall',s:0,f:2,m:{dmg:1.2,zap:1.4,crit:1.2},pow:'One in six hits bursts into lightning that leaps to four more enemies'},
saint:{n:'The Saint\u2019s Ruin',s:1,m:{hp:1.6,armor:1.6,regen:1.4},pow:'With three or more enemies around you, you take 30% less damage'},
mirror:{n:'Mirrorplate',s:1,m:{armor:1.5,dodge:1.6,res:1.6},pow:'One in six blows passes straight through you'},
plague:{n:'The Plague Coat',s:1,m:{hp:1.6,life:1.3,res:1.2},pow:'Everything near you rots and loses health'},
veil:{n:'Veil of the Quiet Dead',s:2,m:{hp:1.4,dodge:1.4,cdr:1.2},pow:'Under 35% life, you take half damage'},
last:{n:'Helm of the Last Stand',s:2,m:{armor:1.5,hp:1.3,life:1.3},pow:'The less life you have, the harder you hit, up to 60%'},
seer:{n:'The Blind Seer',s:2,m:{cdr:1.4,crit:1.3,mana:1.4},pow:'Skills cost a third less'},
blood:{n:'Bloodpact Band',s:3,m:{dmg:1.2,crit:1.2,leech:1.5},pow:'You hit 35% harder, but you take 15% more damage'},
winter:{n:'Winter\u2019s Promise',s:3,m:{cold:1.6,res:1.4,hp:1},pow:'One in seven hits freezes an enemy solid. Bosses only slow down'},
miser:{n:'The Miser\u2019s Loop',s:3,m:{gold:2.5,find:1.5,crit:1},pow:'Each 1,000 gold you carry makes you hit 1% harder, up to 30%'},
pack:{n:'Ring of the Pack',s:3,m:{dmg:1,aspd:1.2,spd:1},pow:'Each enemy near you makes you hit 5% harder, up to 40%'},
heart:{n:'Heart of the Pit',s:4,m:{hp:1.8,life:1.3,dmg:.9},pow:'Each kill heals 4% of your life'},
sand:{n:'Hourglass of Ash',s:4,m:{cdr:1.5,rollc:1.6,crit:1},pow:'For 3 seconds after you dodge, you hit 45% harder'},
choir:{n:'The Silent Choir',s:4,m:{dmg:1,mana:1.5,regen:1.4},pow:'Every 5 seconds in a fight, a ring of ghost fire bursts out of you'},
quick:{n:'Quickhand Wraps',s:5,m:{crit:1.4,dmg:1,life:1.2},pow:'You attack 30% faster'},
static:{n:'Stormhand Gauntlets',s:5,m:{zap:1.8,dmg:1,cdr:1},pow:'When you are struck, lightning strikes everyone around you'},
giant:{n:'The Giant\u2019s Fists',s:5,m:{hp:1.4,kb:2,dmg:1.1},pow:'One in seven hits cracks the ground and hurts everything around the enemy'},
flask:{n:'The Bottomless Flask',s:6,m:{pot:2,hp:1.3,regen:1.3},pow:'Half of the potions you drink are not used up'},
chain:{n:'The Gallows Chain',s:6,m:{armor:1.6,thorns:1.6,hp:1.1},pow:'Enemies close to you are chilled and slow'},
nine:{n:'Belt of Nine Lives',s:6,m:{hp:1.5,rollc:1.8,dodge:1.2},pow:'Your dodge is ready again in half the time'},
ghost:{n:'Ghostwalkers',s:7,m:{spd:1.4,dodge:1.5,cdr:1},pow:'For 2 seconds after you dodge, you run 45% faster'},
root:{n:'Rootbreaker Greaves',s:7,m:{hp:1.5,armor:1.5,spd:1},pow:'Nothing can slow you or hold you still'}});
Object.assign(WPUNQ,{moon:'axe_blue',oath:'sword_gold',widow:'sword_blue',harvest:'axe_ember',whisper:'skull',shard:'crystal'});
const uqFits=u=>{const q=UNQ[u],f=q.f;return!q.old&&(!f||(f==3?cls=='Necromancer':(f==1)==(cls=='Paladin'||cls=='Barbarian')))};
{const m0=mkUniq;mkUniq=function(it,u){if(!u&&!it.uniq&&it.s!=9){const A=Object.keys(UNQ).filter(k=>UNQ[k].s==it.s&&uqFits(k)),M=A.filter(k=>UNQ[k].my),L=M.length&&lvNow()>=18&&R()<.08?M:A.filter(k=>!UNQ[k].my);u=L[R()*L.length|0]}m0(it,u);if(it.uniq){delete it.bt;delete it.im;delete it.nm;if(it.s===0)delete it.wk}return it};
const n0=newUniq;newUniq=function(u){if(!uqFits(u)){const L=Object.keys(UNQ).filter(k=>uqFits(k)&&!UNQ[k].my);u=L[R()*L.length|0]}return n0(u)}}

/* ---- four more powers for each class ---- */
CL.Sorcerer.leg.push('Chilled and frozen enemies take 35% more damage','One in seven hits brings down a small meteor','Your dodge leaves a burst of frost behind','Each kill gives back 8 Mana');
CL.Barbarian.leg.push('The less life you have, the harder you hit, up to 50%','A kill makes you attack 30% faster for 3 seconds','You land from a dodge with a slam','One in seven hits makes an enemy bleed badly');
CL.Necromancer.leg.push('Enemies you kill let go of a soul that hunts the next one','Each of your dead makes you hit 5% harder, up to 40%','Your dodge leaves a burst of grave rot behind','Each kill heals 3% of your life');
CL.Paladin.leg.push('One in seven hits calls down light that heals you','When you are struck, a shield of light covers you for 2 seconds, once every 12','You land from a dodge in a burst of holy light','You hit 30% harder on bosses and the undead');

/* ---- four small sets anyone can wear ---- */
Object.assign(SETS,{Crowkin:{slots:[2,5,7],two:'+15% attack speed',three:'One in six hits sends lightning leaping'},Ironvow:{slots:[1,6,7],two:'+12% max health',three:'You take 15% less damage'},Plaguebearer:{slots:[3,4,5],two:'One in five of the dead explode',three:'+18% damage'},Nightstalker:{slots:[2,3,7],two:'Your dodge is ready 25% sooner',three:'You hit 40% harder for 3 seconds after a dodge'}});
const SMALL=['Crowkin','Ironvow','Plaguebearer','Nightstalker'],st2=(n,k)=>setE(p.eq,n)>=k;
{const h0=hpMul;hpMul=function(E){return h0(E)+(setE(E,'Ironvow')>=2?.12:0)};const d0=dmgMul;dmgMul=function(E){return d0(E)+(setE(E,'Plaguebearer')>=3?.18:0)}}

/* ---- what is found from now on ---- */
{const e0=enrich;enrich=function(it){it=e0(it)||it;if(it.ch||it.uniq)return it;if(it.rar==2&&!it.set&&!it.bt&&it.s!=9&&R()<.16){const L=SMALL.filter(k=>SETS[k].slots.includes(it.s));if(L.length){it.set=L[R()*L.length|0];const K=Object.keys(it.mods||{});for(const k of K.slice(2))delete it.mods[k]}}
if(it.rar==3&&it.cl&&it.leg<4&&R()<.5)it.leg+=4;giveBase(it);return it}
const i0=item;item=function(e){let a=i0(e);const f=Math.min(100,mod('find'));if(p?.eq&&f&&R()<f/180){const b=i0(e);if(b.rar>a.rar||b.rar==a.rar&&score(b)>score(a))a=b}return a}}

/* ---- what it all does ---- */
let PR2=0;const G2={n:0,harv:0,harvT:0,quick:0,rolled:0,shield:0,t:{}},now3=()=>performance.now(),every=(k,ms)=>{const t=now3();if(t-(G2.t[k]||-1e9)<ms)return false;G2.t[k]=t;return true},
later2=(t,f)=>vLater(t,null,()=>{const o=PR2;PR2=1;try{f()}finally{PR2=o}}),
heal2=v=>{if(p.hp>0)p.hp=Math.min(maxHp(),p.hp+v)},ring2=(o,r,c)=>anim('shock',{x:o.x,y:o.y+10,r,c,d:.4}),
leap2=(e,n,w)=>{const o={x:e.x,y:e.y};later2(.03,()=>{let a=o;const L=inReach(o,210).filter(q=>q!=e&&!q.idle).sort((a,b)=>D(o,a)-D(o,b)).slice(0,n);for(const q of L){anim('zap',{x:a.x,y:a.y-24,x2:q.x,y2:q.y-20,d:.26});a={x:q.x,y:q.y};hit(q,w)}if(L.length)sfx('cast')})},
burst2=(o,kind,c,r,w,f)=>{o={x:o.x,y:o.y};later2(.06,()=>{boom({x:o.x,y:o.y-14},kind,r*1.7,0,.4);ring2(o,r,c);for(const q of inReach(o,r)){if(f)f(q);hit(q,w)}})},
soul2=(e,w)=>{const o={x:e.x,y:e.y};later2(.12,()=>{const q=inReach(o,280).filter(a=>!a.idle).sort((a,b)=>D(o,a)-D(o,b))[0];if(!q)return;anim('zap',{x:o.x,y:o.y-20,x2:q.x,y2:q.y-20,d:.3});boom({x:q.x,y:q.y-18},'soul',110,0,.4);hit(q,w)})},
low2=()=>1-Math.max(0,Math.min(1,p.hp/maxHp())),near2=()=>{if(every('near',200))G2.near=inReach(p,190).filter(e=>!e.idle).length;return G2.near||0},rolled2=s=>now3()-G2.rolled<s*1000,
aspd2=E=>Math.min(75,aspX(E)+modE(E,'aspd')+(E.some(i=>i?.uniq=='quick')?30:0)+(setE(E,'Crowkin')>=2?15:0));
{const h0=hit;hit=function(e,d){if(!p?.eq||inTown||!(e.hp>0)||e.inv>0||PR2>1)return h0(e,d);const m=mod;let k=1;const lost=low2();
if(e.b)k+=m('boss')/100;if(e.max&&e.hp<e.max/2)k+=m('wound')/100;if(e.max&&e.hp>=e.max&&has('widow'))k+=.75;if(has('harvest')&&now3()<G2.harvT)k+=Math.min(.4,G2.harv*.04);if(has('last'))k+=.6*lost;if(has('blood'))k+=.35;if(has('miser'))k+=Math.min(.3,(p.gold||0)/1e5);if(has('pack'))k+=Math.min(.4,near2()*.05);if(rolled2(3)){if(has('sand'))k+=.45;if(st2('Nightstalker',3))k+=.4}
if(cls=='Sorcerer'&&leg(4)&&(e.frz>0||e.cold>now3()))k+=.35;if(cls=='Barbarian'&&leg(4))k+=.5*lost;if(cls=='Necromancer'&&leg(5))k+=Math.min(.4,mins.filter(q=>q.hp>0).length*.05);if(cls=='Paladin'&&leg(7)&&(e.b||UNDEAD[e.type]))k+=.3;
h0(e,d*k);if(PR2||!every('hit',45))return;const w=power(),live=e.hp>0,o={x:e.x,y:e.y};G2.n++;
if(live&&R()*100<m('cold'))chillE(e,4);if(R()*100<m('zap')&&every('zap',220))leap2(e,2,w*.6);
if(has('moon')&&G2.n%5==0&&every('moon',350))burst2(o,'ice','#9adcff',105,w*.9,q=>chillE(q,5));
if((has('oath')&&R()<1/8||cls=='Paladin'&&leg(4)&&R()<1/7)&&every('oath',350)){burst2(o,'holy','#ffe08a',80,w*1.3);heal2(maxHp()*.03)}
if((has('shard')||st2('Crowkin',3))&&R()<1/6&&every('shard',300))leap2(e,4,w*.8);if(has('winter')&&live&&R()<1/7){if(e.b)chillE(e,6);else e.frz=Math.max(e.frz||0,1.3)}
if(has('giant')&&R()<1/7&&every('giant',400)){burst2(o,'hit','#c8a070',110,w*1.1);vShake(.15)}
if(cls=='Sorcerer'&&leg(5)&&R()<1/7&&every('met',450)){anim('meteor',{...o,d:.46});later2(.44,()=>{boom({x:o.x,y:o.y-18},'fire',150);anim('scorch',{x:o.x,y:o.y+4,r:50,hot:'#ff8a1e',d:1.4});for(const q of inReach(o,84))hit(q,w*1.5);sfx('hit')})}
if(cls=='Barbarian'&&leg(7)&&live&&R()<1/7){e.burn=3;e.bdps=Math.max(e.bdps||0,w*.8);chips(e.x,e.y-20,8,['#a01818','#5a0c0c'],.7,5)}}}
{const d0=die;die=function(e){const x0=p?.ux||0;d0(e);if(!p?.eq||inTown)return;const xp=mod('xp');if(xp&&p.ux>x0)p.ux+=Math.max(1,Math.round((p.ux-x0)*xp/100));
const lc=mod('leech'),mn=mod('mana')+(cls=='Sorcerer'&&leg(7)?8:0);if(lc)heal2(lc);if(mn)p.r=Math.min(100,p.r+mn);if(has('heart'))heal2(maxHp()*.04);if(cls=='Necromancer'&&leg(7))heal2(maxHp()*.03);
const t=now3();G2.harv=t<G2.harvT?Math.min(10,G2.harv+1):1;G2.harvT=t+6000;if(cls=='Barbarian'&&leg(5))G2.quick=t+3000;if(PR2)return;const w=power();
if(has('whisper')||cls=='Necromancer'&&leg(4)){if(every('soul',140))soul2(e,w*1.2)}if(R()*100<mod('blast')+(st2('Plaguebearer',2)?20:0)&&every('blast',160))burst2(e,'fire','#ff8a3a',95,w*1.1)}}
{const s0=SOAK;SOAK=function(v){if(!(v>0)||!p?.eq||inTown)return s0(v);const a=WHO?.e,dg=Math.min(35,mod('dodge'))+(has('mirror')?16:0);if(R()*100<dg){if(every('dg',160))fx.push({x:p.x,y:p.y-46,txt:'Missed',c:'#c8dcff',t:.55});return 0}
let k=1;if(has('saint')&&near2()>=3)k*=.7;if(has('veil')&&p.hp<maxHp()*.35)k*=.5;if(has('blood'))k*=1.15;if(st2('Ironvow',3))k*=.85;v=s0(v*k);
if(v>0){const th=mod('thorns');if(th&&a?.hp>0&&every('th',200))later2(.01,()=>{if(a.hp>0)hit(a,th*(1+p.lv*.03))});if(has('static')&&every('static',700)){const w=power(),L=inReach(p,190).filter(e=>!e.idle).slice(0,6);later2(.02,()=>{for(const e of L)if(e.hp>0){anim('zap',{x:p.x,y:p.y-24,x2:e.x,y2:e.y-20,d:.24});hit(e,w*.9)}});if(L.length)sfx('cast')}
if(cls=='Paladin'&&leg(5)&&every('ward',12000)){p.ward=Math.max(p.ward||0,2);ring2(p,90,'#ffe08a')}}return v}}
{const r0=roll;roll=function(){const a=p?.roll>0;r0();if(a||!(p?.roll>0))return;G2.rolled=now3();p.rollCd*=1-Math.min(.6,mod('rollc')/100+(has('nine')?.5:0)+(st2('Nightstalker',2)?.25:0));if(!leg(6))return;const w=power()*1.3,C6={Sorcerer:['ice','#9adcff',q=>chillE(q,6)],Barbarian:['hit','#c8a070'],Necromancer:['soul','#7ae05a',q=>{q.burn=3;q.bdps=Math.max(q.bdps||0,w*.3)}],Paladin:['holy','#ffe08a']}[cls],q=p;if(cls=='Sorcerer'||cls=='Necromancer')burst2(q,C6[0],C6[1],115,w,C6[2]);else later2(ROLL,()=>{burst2(q,C6[0],C6[1],115,w);vShake(.15)})}}
{const d0=drink;drink=function(i){const n=p?.pots?.[i],h=p?.hp,r=p?.r;d0(i);if(!p?.eq||!(p.pots[i]<n)&&p.hp==h&&p.r==r)return;const k=mod('pot')/100;if(p.hp>h)p.hp=Math.min(maxHp(),p.hp+(p.hp-h)*k);if(p.r>r)p.r=Math.min(100,p.r+(p.r-r)*k);if(p.pots[i]<n&&has('flask')&&R()<.5){p.pots[i]++;save()}}}
{const c0=cast;cast=function(i){const r=p?.r;c0(i);if(p?.eq&&has('seer')&&p.r<r)p.r+=(r-p.r)/3}}
{const m0=mod;mod=function(k){return m0(k)+(k=='spd'&&p?.eq&&has('ghost')&&rolled2(2)?45:0)}}
{let at=0;const u0=update;update=function(dt){const fast=()=>{if(p&&p.atk>at+.2&&p.atk>.3)p.atk/=1+(aspd2(p.eq)+(now3()<G2.quick?30:0))/100;at=p?.atk||0};if(p?.eq)fast();if(p?.eq&&!inTown&&run&&has('root'))p.slow=p.root=0;u0(dt);if(!p?.eq)return;fast();if(inTown||!run||p.dying>0)return;if(has('root'))p.slow=p.root=0;
if(has('chain')&&every('chain',500))for(const e of inReach(p,150))if(!e.idle)chillE(e,3,1);if(has('plague')&&every('plague',500)){const L=inReach(p,130).filter(e=>!e.idle);if(L.length){PR2++;try{for(const e of L)hit(e,power()*.22)}finally{PR2--}ring2(p,120,'#7ae03a')}}
if(has('choir')&&inReach(p,200).some(e=>!e.idle)&&every('choir',5000))burst2(p,'soul','#5affa0',190,power()*1.6)}}

/* ---- the pages that show it ---- */
const XS=[['Damage to bosses','boss','%'],['Damage to wounded','wound','%'],['Attack speed bonus','aspd','%'],['Chance to chill','cold','%'],['Leaping lightning','zap','%'],['The dead explode','blast','%'],['Chance to take no damage','dodge','%',35],['Damage back','thorns',''],['Life for each kill','leech',''],['Power for each kill','mana',''],['Potion strength','pot','%'],['More experience','xp','%'],['Better finds','find','%'],['Faster dodge','rollc','%',60]];
window.XSTAT=E=>XS.map(([n,k,u,c])=>[n,k=='aspd'?aspd2(E):Math.min(c||1e9,modE(E,k)),u]);
{const s0=statRows;statRows=function(){const T=s0(),S=statsWith(p.eq),X=XS.map(([n,k,u])=>[n,S.find(r=>r[0]==n)[1],u]).filter(a=>a[1]),a=aspd2(p.eq);for(const r of T[0][1])if(r[0]=='Attack speed'&&a){r[1]=(1/.55*(1+a/100)).toFixed(1)+' a second';r[3]='+'+a+'%'}if(X.length)T.push(['From your gear',X.map(([n,v,u])=>[n,v+u,'0'+u,'+'+v+u,''])]);return T}}
{const c0=capRows;capRows=function(){const S=statsWith(p.eq),g=n=>S.find(r=>r[0]==n)[1];return[...c0(),['Attack speed bonus',g('Attack speed bonus')+'%','60%',''],['Chance to take no damage',g('Chance to take no damage')+'%','35%',''],['Faster dodge',g('Faster dodge')+'%','60%','']]}}
/*GROK*/
window.GEAR2={uqFits,SMALL,BASE,G3}}
