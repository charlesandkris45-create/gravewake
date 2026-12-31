/* =====================================================================
   BUILD 134: 86 one of a kind items and 8 mythics (Grok's list, checked
   against the game). Twelve old ones no longer drop; whoever has one keeps it
   ===================================================================== */
for(const k of['moon','giant','last','harvest','ghost','heart','miser','root','quick','widow'])UNQ[k].old=1;
for(const k in UNQ)if(/^(Last Ember|The Last Ember|Mail of the Drowned King)$/.test(UNQ[k].n))UNQ[k].old=1;
Object.assign(UNQ,{
bone:{n:'Boneflayer',s:0,m:{dmg:1.2,leech:1.5,crit:1},pow:'Every eighth kill, your next hit chains to another enemy. For each 100 kills with it, one more, up to five'},
hollow:{n:'Hollowfang',s:0,f:2,m:{dmg:1.2,crit:1.3,mana:1.2},pow:'One in five hits calls up jaws that bite. Each bite makes that enemy take 5% more damage, up to 25%'},
ashcl:{n:'Ashbrand Cleaver',s:0,f:1,m:{dmg:1.2,crit:1.4,fire:1.5},pow:'Your critical hits set enemies on fire. If they die burning, they explode'},
reaver:{n:'Grave Reaver',s:0,m:{dmg:1.2,wound:1.3,life:1.1},pow:'Hitting next to a corpse pulls it into the weapon. Each one makes you hit 3% harder, up to 30%, until you leave the area or die'},
split:{n:'Soulsplitter',s:0,f:2,m:{dmg:1.1,leech:1.6,cdr:1.2},pow:'A kill splits the soul. Half heals you, half flies into the next enemy'},
ossu:{n:'Ossuary Edge',s:0,m:{dmg:1.3,crit:1.2,boss:1.3},pow:'Every five kills, your next hit does double damage'},
rime:{n:'Rimefang',s:0,f:1,m:{dmg:1.2,cold:1.6,aspd:1.1},pow:'Each hit builds frost. At four, it shatters and freezes everything around the enemy'},
brand:{n:'Cinderbrand',s:0,m:{dmg:1.1,fire:2,crit:1.2},pow:'Your critical hits leave a burning crater'},
voidc:{n:'Voidclaw',s:0,f:2,m:{dmg:1.2,cdr:1.3,mana:1.3},pow:'One in five hits drags a nearby enemy to you and slows it'},
wplate:{n:'Wraithplate',s:1,m:{armor:1.6,res:1.5,hp:1.2},pow:'One in eight blows is swallowed and thrown back as a ghostly bolt'},
tabard:{n:'The Undying Tabard',s:1,m:{hp:1.7,regen:1.5,armor:1.1},pow:'Under half life, you heal 2% a second and cannot be stunned'},
forge:{n:'Emberforged Cuirass',s:1,m:{armor:1.5,fire:1.8,hp:1.2},pow:'Fire on the ground heals you, and while you stand in it you attack 15% faster'},
cryptw:{n:'Cryptwarden\u2019s Mail',s:1,m:{armor:1.6,hp:1.4,thorns:1.3},pow:'Every 4 seconds a nearby corpse is eaten to give you a short barrier'},
harness:{n:'Hellbound Harness',s:1,m:{dmg:1.2,crit:1.2,hp:1.2},pow:'You hit 25% harder. Every 10 seconds an enemy is marked. Kill it within 6 seconds or it burns you'},
chapel:{n:'Chapel Ward',s:1,m:{armor:1.5,hp:1.5,res:1.3},pow:'Stand still for 2 seconds and the next blow does nothing'},
shroud:{n:'Abyssal Shroud',s:1,m:{dodge:1.6,rollc:1.4,dmg:1},pow:'For a moment after you dodge nothing can hit you, and your next hit does double damage'},
halo:{n:'The Cracked Halo',s:2,m:{cdr:1.7,mana:1.4,dmg:1},pow:'Skills cost 20% less, but you take 10% more damage'},
cowl:{n:'Gravewatcher\u2019s Cowl',s:2,f:2,m:{cdr:1.3,hp:1.3,mana:1.2},pow:'Your summons explode when they fall, and slow whatever is near'},
acrown:{n:'Ashen Crown',s:2,m:{fire:1.8,hp:1.3,leech:1.4},pow:'Every fifth kill lets off a ring of fire that also heals you'},
bell:{n:'The Silent Bell',s:2,m:{armor:1.4,cdr:1.3,res:1.3},pow:'Every 10 seconds in a fight, a pulse hurts and slows every enemy near you'},
bargain:{n:'Demon\u2019s Bargain',s:2,m:{dmg:1.1,crit:1.3,life:1.3},pow:'For every 5% of life you are missing, you get 1% more critical chance'},
howl:{n:'Howling Veil',s:2,m:{cold:1.6,spd:1.2,hp:1.3},pow:'You leave a trail of freezing wind that slows enemies'},
hcrown:{n:'Hellforged Crown',s:2,m:{fire:1.8,dmg:1.1,hp:1.1},pow:'Killing demons and the undead builds a fire around you that burns what comes near'},
price:{n:'Bloodprice Band',s:3,m:{leech:1.6,dmg:1.1,pot:1.5},pow:'One in ten kills gives you back a potion, for 5% of the life you have'},
twing:{n:'The Twin Graves',s:3,m:{rollc:1.5,crit:1.2,dmg:1},pow:'When you dodge, a ghost of you stays behind and strikes once'},
cloop:{n:'Cinderloop',s:3,m:{fire:2,crit:1.2,dmg:1},pow:'Your hits have a 15% chance to set enemies on fire. Burning enemies take 20% more damage'},
vsig:{n:'Void Signet',s:3,m:{cdr:1.4,mana:1.4,dmg:1},pow:'One in six skills drags an enemy to you and slows it'},
tithe:{n:'The Last Tithe',s:3,m:{gold:2.2,find:1.6,hp:1.1},pow:'For every 1,000 gold you have spent in town, you hit 0.5% harder, up to 15%'},
sign:{n:'The Sexton\u2019s Signet',s:3,m:{blast:1.5,dmg:1,leech:1.2},pow:'When you kill, the corpses near you explode'},
ipact:{n:'Infernal Pact',s:3,m:{dmg:1.2,fire:1.6,crit:1},pow:'You hit 30% harder. Every 10 seconds in a fight, fire takes 8% of your life'},
bloop:{n:'Brimstone Loop',s:3,m:{hp:1.6,res:1.4,fire:1.2},pow:'A blow that would kill you bursts into fire and leaves you with 1 life. Works again once you have been to town'},
hward:{n:'Heart of the Warden',s:4,m:{hp:1.7,armor:1.4,regen:1.2},pow:'A blow that would take you under 30% life does nothing, and for 3 seconds nothing can hurt you. Once every 90 seconds'},
pitw:{n:'Pitwalker\u2019s Locket',s:4,m:{fire:1.7,spd:1.1,dmg:1},pow:'Standing on burning ground makes you stronger and faster by the second, up to 40%'},
relic:{n:'The Echoing Relic',s:4,m:{cdr:1.6,mana:1.4,dmg:1},pow:'One in five skills goes off a second time, at 60% strength'},
brim:{n:'Brimstone Heart',s:4,m:{res:1.6,fire:1.7,hp:1.2},pow:'Nothing can slow you, and the frozen things of the north burn when they strike you'},
cage:{n:'Soul Cage',s:4,f:3,m:{cdr:1.4,hp:1.3,mana:1.3},pow:'Your skeletons, golems and hounds do 25% more damage and explode when they fall'},
wlock:{n:'Winter\u2019s Locket',s:4,m:{res:1.8,cold:1.4,hp:1.3},pow:'When the frozen things of the north strike you, 30% of the blow is healed at once'},
pitb:{n:'Blood of the Pit',s:4,m:{dmg:1.1,leech:1.5,hp:1.2},pow:'Under half life, each kill gives back 6% of your life'},
claws:{n:'Corpsehand Claws',s:5,m:{wound:1.6,aspd:1.1,life:1.3},pow:'Next to a corpse, or on a dying enemy, you attack 40% faster and each hit heals you a little'},
fists:{n:'Stormfists',s:5,m:{zap:1.5,dmg:1.1,aspd:1},pow:'Every third hit calls lightning on the weakest enemy near you'},
touch:{n:'The Butcher\u2019s Touch',s:5,m:{wound:1.7,crit:1.2,dmg:1},pow:'A hit that leaves an enemy under 10% life kills it. Not bosses'},
agrip:{n:'Ashen Grip',s:5,m:{fire:2,dmg:1.1,crit:1},pow:'Your hits leave the ground burning behind the enemy'},
phant:{n:'Phantom Wraps',s:5,m:{rollc:1.5,crit:1.2,spd:1},pow:'For 2 seconds after you dodge, your attacks reach a third further'},
eflask:{n:'The Endless Flask',s:6,m:{pot:1.8,mana:1.4,hp:1.2},pow:'Any potion also gives 15% of your power back and a barrier for 2 seconds'},
noose:{n:'Gallows Noose',s:6,m:{hp:1.4,crit:1.1,kb:1.5},pow:'Three in ten of your kills hang in the air, then drop and stun what is near'},
wsash:{n:'Wyrmblood Sash',s:6,m:{fire:1.8,pot:1.5,hp:1.2},pow:'A potion wraps you in fire for 5 seconds'},
nine9:{n:'The Ninefold Chain',s:6,m:{crit:1.4,armor:1.4,life:1.3},pow:'Every ninth hit on the same enemy is always critical and heals you'},
abyss:{n:'Abyssal Girdle',s:6,m:{hp:1.4,dmg:1,armor:1.3},pow:'With three or more enemies near you, you take 15% less damage and do 15% more'},
magma:{n:'Magma Girdle',s:6,m:{fire:1.7,pot:1.4,armor:1.3},pow:'A potion leaves a pool of fire under you'},
gwalk:{n:'Gravewalkers',s:7,m:{spd:1.3,leech:1.4,hp:1.2},pow:'Walking over a corpse eats it. For 3 seconds you are 25% faster and hit 15% harder'},
cstride:{n:'Cinderstride',s:7,m:{fire:1.8,rollc:1.4,spd:1},pow:'Your dodge leaves the ground burning for 4 seconds'},
silent:{n:'The Silent Step',s:7,m:{crit:1.4,dodge:1.4,spd:1},pow:'Stand still for a second and a half. Your next hit is always critical, and nothing can hit you for a moment'},
hellm:{n:'Hellmarch Greaves',s:7,m:{spd:1.2,armor:1.4,dodge:1.2},pow:'The longer you fight without being hit, the faster you move, up to 30%'},
wmarch:{n:'Wraithmarch Boots',s:7,m:{rollc:1.6,spd:1.2,crit:1},pow:'Dodge through an enemy to mark it. It takes 25% more damage for 4 seconds'},
emberw:{n:'Emberwalkers',s:7,m:{spd:1.3,fire:1.6,hp:1.1},pow:'The longer a fight lasts, the faster you move, up to 25%'},
/* the eight mythics */
hcr:{n:'The Hollow Crown',s:2,my:1,m:{dmg:1.8,crit:1.6,cdr:1.6,armor:1.6},pow:'Under 40% life you hit 80% harder and cannot be stunned, but your full life is a quarter smaller'},
bpact:{n:'Brimstone Pact',s:4,my:1,m:{fire:3,dmg:1.7,crit:1.5,hp:1.5},pow:'Your fire burns 35% hotter, one in four hits sets enemies on fire, and burning enemies take 20% more damage'},
gking:{n:'Grave King\u2019s Mantle',s:1,f:3,my:1,m:{hp:2.2,armor:1.8,cdr:1.6,dmg:1.5},pow:'Your skeletons, golems and hounds do 40% more damage and have 30% more life'},
lbell:{n:'The Last Bell',s:0,my:1,m:{dmg:2,boss:1.8,crit:1.6,hp:1.6},pow:'Every 12 seconds your next hit rings a bell that does heavy damage and stuns everything near for 1.5 seconds. You attack 20% slower'},
abarg:{n:'Ashen Bargain',s:3,my:1,m:{crit:2,dmg:1.8,life:1.6,leech:1.6},pow:'Critical hits heal you for 6% of what they do. Every 8 seconds in a fight you lose 3% of your life'},
wrel:{n:'Wraithstep Relic',s:7,my:1,m:{spd:1.7,dodge:1.6,dmg:1.6,hp:1.5},pow:'After you dodge, nothing can hit you for 1.5 seconds and your next hit does double damage. Your dodge takes 40% longer to come back'},
pcage:{n:'Pitheart Cage',s:5,my:1,m:{wound:2,dmg:1.7,crit:1.5,leech:1.7},pow:'Enemies under 40% life take 25% more damage from you and explode when they die'},
secho:{n:'The Silent Choir\u2019s Echo',s:6,my:1,m:{hp:2,dmg:1.6,mana:1.8,armor:1.5},pow:'Every 8 seconds in a fight, three ghost flames hunt your enemies and heal you'}});
Object.assign(WPUNQ,{hollow:'skull',split:'crescent',voidc:'crystal',ashcl:'axe_ember',rime:'axe_blue'});Object.assign(METUNQ,{bone:'steel',reaver:'blue',ossu:'gold',brand:'ember',lbell:'gold'});Object.assign(STAFFUNQ,{bone:'skull',reaver:'crescent',ossu:'skull',brand:'crystal',lbell:'crescent'});
/* the weapons anyone can use are a sword, an axe or a staff, whichever is his */
{const m0=modText;modText=function(i){let t=m0(i);const q=i.uniq&&UNQ[i.uniq];if(!q)return t;if(q.my)t='<small style="color:#ff5a68">Mythic. Only one at a time</small><br>'+t;if(i.uniq=='tithe')t+=`<br><small>Now: +${(tithe()*100).toFixed(1)}%</small>`;if(i.uniq=='bone')t+=`<br><small>${i.kn||0} kills</small>`;return t}}
window.MYOK=(it,w)=>{if(!it.uniq||!UNQ[it.uniq]?.my)return true;const o=p.eq.findIndex((q,i)=>i!=w&&q?.uniq&&UNQ[q.uniq]?.my);if(o<0)return true;if(p.bag.length>=35-(p.eq[w]?0:1))return false;p.bag.push(p.eq[o]);p.eq[o]=null;return true};

const G3={inv:0,dbl:0,mark:null,fire:0,nk:0,ok:0,lift:[],wind:[],burn:0,hf:0,hfT:0,fight:0,safe:0,still:0,gw:0,ward:0,pit:0,aura:0,ch:0,reav:0,rmap:null,wq:0,tw:null},gone2=s=>{G3.inv=Math.max(G3.inv,now3()+s*1000)},
wornU=u=>p.eq.find(i=>i?.uniq==u),tithe=()=>Math.min(.15,Math.floor((p.spent||0)/1000)*.005),fight2=()=>{if(every('fg',220))G3.fg=inReach(p,300).some(e=>!e.idle);return G3.fg},
north=e=>!!e&&(wave>=49&&wave<=60||/^(hroth|abbot|yeti|troll|morveth)$/.test(e.type)),demon=e=>UNDEAD[e.type]||e.type=='cimp'||/^(burn|void|hell)$/.test(MSET),
bar2=(v,s)=>{if(p.soak>v)return;p.soak=p.soakMax=v;p.soakT=s;p.soakAt=now3()},
lit2=(e,k=.55)=>{if(e.hp>0){e.burn=Math.max(e.burn||0,3);e.bdps=Math.max(e.bdps||0,power()*k*(has('bpact')?1.35:1))}},
patch2=(X,Y,t,k=.4)=>{if(mins.filter(m=>m.g3).length<16)mins.push({al:'fw',ash:1,g3:1,x:X,y:Y,t,age:0,d:power()*k,cd:.1,s:R()*9})},
pits2=(X,Y,t,k)=>{for(const[a,b]of[[0,0],[-30,4],[30,4],[-14,-16],[15,17]])patch2(X+a,Y+b,t,k)},
drag2=(c)=>{const e=inReach(c,300).filter(q=>!q.b&&!q.idle&&D(q,p)>70).sort((a,b)=>D(p,a)-D(p,b))[0];if(!e)return;const d=D(p,e),m=Math.min(150,d-58);e.x+=(p.x-e.x)/d*m;e.y+=(p.y-e.y)/d*m;fix(e,e.s);anim('zap',{x:p.x,y:p.y-24,x2:e.x,y2:e.y-20,d:.25});chillE(e,6,3)},
near3=(r=60)=>corpses.find(c=>!(c.hang>0)&&D(c,p)<r),eat3=c=>{const i=corpses.indexOf(c);if(i<0)return;corpses.splice(i,1);boom({x:c.x,y:c.y-10},'soul',90,0,.35)},
flame3=(e,w,h)=>{later2(.05,()=>{if(!(e.hp>0))return;anim('zap',{x:p.x,y:p.y-30,x2:e.x,y2:e.y-20,d:.32});boom({x:e.x,y:e.y-18},'soul',110,0,.4);hit(e,w);if(h)heal2(maxHp()*h)})},
onFire=()=>now3()-G3.fire<700||mins.some(m=>m.al=='fw'&&m.age>0&&D(m,p)<40)||hz.some(h=>h.pool&&/^#ff[5-9a]/i.test(h.c||'')&&D(p,h)<h.r);
function aspX(E){return(E.some(i=>i?.uniq=='lbell')?-20:0)+(E===p.eq?(has('forge')&&G3.onF?15:0)+(has('claws')&&(G3.dy>now3()||near3())?40:0):0)}
{const h0=hpMul;hpMul=function(E){return h0(E)-(E.some(i=>i?.uniq=='hcr')?.25:0)}}
{const m0=mod;mod=function(k){let v=m0(k);if(!p?.eq||inTown)return v;if(k=='crit'&&has('bargain'))v+=20*low2();else if(k=='fire'&&has('bpact'))v*=1.35;else if(k=='spd')v+=(has('hellm')?Math.min(30,G3.safe*2.5):0)+(has('emberw')?Math.min(25,G3.fight*2):0)+(G3.gw>now3()?25:0)+(has('pitw')?G3.pit*.5:0);return v}}
{const h0=hit;hit=function(e,d){if(!p?.eq||inTown||!(e.hp>0)||e.inv>0||PR2>1)return h0(e,d);const t=now3(),b0=e.hp,bn=!PR2&&G3.nk>=8&&has('bone');let k=1,fc=0;
if(has('hollow')&&e.hfg)k+=e.hfg*.05;if(has('reaver'))k+=G3.reav*.03;if(has('harness'))k+=.25;if(has('ipact'))k+=.3;if(has('tithe'))k+=tithe();if(has('abyss')&&near2()>=3)k+=.15;if(G3.gw>t)k+=.15;if(has('pitw'))k+=G3.pit*.01;if((has('cloop')||has('bpact'))&&e.burn>0)k+=.2;if(has('bpact')&&CUR?.burn)k+=.35;if(e.wmk>t)k+=.25;if(has('hcr')&&p.hp<maxHp()*.4)k+=.8;if(has('pcage')&&e.max&&e.hp<e.max*.4)k+=.25;
if(!PR2){if(G3.dbl>t){G3.dbl=0;k*=2;ring2(e,60,'#d8c8ff')}if(has('ossu')&&G3.ok>=5){G3.ok=0;k*=2;ring2(e,70,'#efe6c8')}if(has('silent')&&G3.still>1.5){fc=1;G3.still=0;gone2(.8)}if(has('nine9')){e.n9=(e.n9||0)+1;if(e.n9%9==0){fc=1;heal2(maxHp()*.025);ring2(e,50,'#ffe07a')}}}
if(fc)window.FCRIT=1;window.LCRIT=false;try{h0(e,d*k)}finally{window.FCRIT=0}const cr=window.LCRIT,did=Math.max(0,b0-Math.max(0,e.hp));
if(has('touch')&&!e.b&&e.hp>0&&e.max&&e.hp<e.max*.1){e.hp=.01;PR2++;try{h0(e,9)}finally{PR2--}}
if(has('abarg')&&cr&&every('abh',60))heal2(Math.min(maxHp()*.06,did*.06));if(PR2||!every('hit3',45))return;const w=power(),live=e.hp>0,o={x:e.x,y:e.y};G3.hx=(G3.hx||0)+1;if(live&&e.max&&e.hp<e.max*.3)G3.dy=t+700;
if(has('claws')&&(G3.dy>t||near3()))heal2(maxHp()*.005);
if(bn){G3.nk=0;leap2(e,1+Math.min(4,Math.floor((wornU('bone')?.kn||0)/100)),w*1.2)}
if(has('hollow')&&R()<.2&&every('hf',250)){if(live)e.hfg=Math.min(5,(e.hfg||0)+1);later2(.12,()=>{boom({x:o.x,y:o.y-18},'soul',120,0,.35);anim('spikes3',{x:o.x,y:o.y+8,d:.35,h:44});if(e.hp>0)hit(e,w*.9)})}
if(cr&&live&&has('ashcl')){lit2(e);e.ashx=t+3200}if(cr&&has('brand')&&every('brand',900))pits2(o.x,o.y+6,3,.35);
if(has('reaver')&&G3.reav<10&&every('reav',300)){const c=near3(110);if(c){eat3(c);G3.reav++}}
if(has('rime')&&live){e.rf=(e.rf||0)+1;if(e.rf>=4){e.rf=0;burst2(o,'ice','#9adcff',105,w*1.2,q=>{q.b?chillE(q,6):q.frz=Math.max(q.frz||0,1.2)})}}
if(has('voidc')&&R()<.2&&every('drag',500))drag2(p);if((has('cloop')&&R()<.15||has('bpact')&&R()<.25)&&live)lit2(e);
if(has('fists')&&G3.hx%3==0){const q=inReach(p,300).filter(a=>!a.idle).sort((a,b)=>a.hp/a.max-b.hp/b.max)[0];if(q)later2(.03,()=>{anim('zap',{x:q.x+8,y:q.y-190,x2:q.x,y2:q.y-10,d:.24});if(q.hp>0)hit(q,w*.9)})}
if(has('agrip')&&every('agr',700)){const a=Math.atan2(o.y-p.y,o.x-p.x);patch2(o.x+Math.cos(a)*24,o.y+Math.sin(a)*18+6,2.4,.32);patch2(o.x+Math.cos(a)*50,o.y+Math.sin(a)*36+6,2.4,.32)}
if(has('lbell')&&every('lbell',12000)){sfx('level');vShake(.3);burst2(o,'holy','#ffd87a',230,w*4,q=>stun(q,1.5))}}}
{const d0=die;die=function(e){const wasB=e.burn>0,low=p&&p.hp<maxHp()*.5;d0(e);if(!p?.eq||inTown)return;const w=power(),t=now3(),o={x:e.x,y:e.y};G3.nk++;G3.ok++;const bf=wornU('bone');if(bf)bf.kn=(bf.kn||0)+1;
if(has('split')){heal2(maxHp()*.015);if(!PR2&&every('spl',140))soul2(e,w*1.1)}if(has('ashcl')&&wasB&&e.ashx>t&&every('ashx',140))burst2(o,'fire','#ff8a3a',100,w*1.2);if(has('acrown')&&++G3.ac%5==0){burst2(p,'fire','#ff7a2a',170,w*1.6);heal2(maxHp()*.05)}
if(has('hcrown')&&demon(e)){G3.hf=t<G3.hfT?Math.min(6,G3.hf+1):1;G3.hfT=t+8000}if(has('price')&&R()<.1){const i=[0,1].filter(i=>p.pots[i]<2)[0];if(i!=null){p.pots[i]++;p.hp=Math.max(1,p.hp*.95);sfx('pick')}}
if(has('sign')&&PR2<2&&every('sign',250)){const L=corpses.filter(c=>D(c,p)<230&&!(c.hang>0)&&c.t<11.6).slice(0,3);for(const c of L){eat3(c);burst2(c,'soul','#b8e07a',85,w*.7)}}
if(has('pitb')&&low)heal2(maxHp()*.06);if(has('pcage')&&every('pcx',130))burst2(o,'fire','#ff3a4a',100,w*1.1);
if(has('noose')&&!e.b&&R()<.3){const c=corpses.at(-1);if(c&&Math.hypot(c.x-e.x,c.y-e.y)<4)G3.lift.push({c,y:c.y,t:0})}}}
{G3.ac=0;const s0=SOAK;SOAK=function(v){if(!(v>0)||!p?.eq||inTown)return s0(v);const t=now3(),W=WHO,a=W?.e||W?.by,pool=!!W?.pool;if(G3.inv>t)return 0;if(pool&&/^#ff[5-9a]/i.test(W.c||'')){G3.fire=t;if(has('forge'))return-Math.max(0,Math.min(v,maxHp()-p.hp))}
if(!pool&&has('wplate')&&R()<1/8&&a){if(a.hp>0)flame3(a,power()*1.6);ring2(p,60,'#9ab8ff');return 0}if(!pool&&has('chapel')&&G3.ward){G3.ward=0;G3.still=0;ring2(p,90,'#fff0b0');sfx('hit');return 0}
let k=1;if(has('halo'))k*=1.1;if(has('abyss')&&near2()>=3)k*=.85;v=s0(v*k);if(!(v>0))return v;G3.safe=0;
if(!pool&&a&&north(a)){if(has('wlock'))v*=.7;if(has('brim')&&a.hp>0)lit2(a,.8)}
if(has('hward')&&p.hp-v<maxHp()*.3&&every('hward',90000)){gone2(3);burst2(p,'holy','#ffe08a',190,power()*2);say('The Warden stands with you');sfx('legend');return 0}
if(v>=p.hp&&p.hp>0&&has('bloop')&&!p.bloopU){p.bloopU=1;gone2(1.2);burst2(p,'fire','#ff7a2a',240,power()*4);vShake(.4);say('Not yet. The ring burns out');sfx('legend');return p.hp-1}return v}}
{const r0=roll;roll=function(){const a=p?.roll>0,o=p&&{x:p.x,y:p.y};r0();if(a||!(p?.roll>0)||!p.eq)return;const t=now3(),w=power();if(has('wrel')){p.rollCd*=1.4;gone2(1.5);G3.dbl=t+4000}if(has('shroud')){gone2(.8+ROLL);G3.dbl=t+4000}
if(has('twing')){(p.ghosts=p.ghosts||[]).push({...o,t:.6});later2(.28,()=>{boom({x:o.x,y:o.y-20},'soul',150,0,.4);ring2(o,90,'#c0d0f0');for(const q of inReach(o,95))hit(q,w*1.5)})}if(has('cstride'))pits2(o.x,o.y+6,4,.35);if(has('phant'))G3.phT=t+2000}}
{const d0=drink;drink=function(i){const n=p?.pots?.[i],h=p?.hp,r=p?.r;d0(i);if(!p?.eq||inTown||!(p.pots[i]<n)&&p.hp==h&&p.r==r)return;if(has('eflask')){p.r=Math.min(100,p.r+15);bar2(maxHp()*.25,2)}if(has('wsash'))G3.aura=now3()+5000;if(has('magma'))pits2(p.x,p.y+6,5,.45)}}
{let deep=0;const c0=cast;cast=function(i){const id=p?.st?.bar?.[i],a=SKCD[id],cd0=cds[i],r=p?.r;c0(i);if(!p?.eq||inTown||deep||!(cds[i]>0)||cds[i]===cd0)return;if(has('halo')&&p.r<r)p.r+=(r-p.r)*.2;
if(has('vsig')&&R()<1/6)drag2(p);if(has('relic')&&R()<.2&&!DEATH){const go=(n)=>later2(.42,()=>{if(inTown||!run||p.dying>0)return;const k=SKCD[id],c=cds[i],q=p.r;deep=1;G3.echo=now3()+900;try{delete SKCD[id];cds[i]=0;p.r=100;c0(i)}finally{deep=0;p.r=q;cds[i]=c;if(k!=null)SKCD[id]=k}anim('shock',{x:p.x,y:p.y+10,r:90,c:'#8ab8ff',d:.35})});go()}}}
{const a0=allyTick;allyTick=function(m,dt){const k=m.m;m.m*=(has('cage')?1.25:1)*(has('gking')?1.4:1);const dead=m.hp<=0;a0(m,dt);m.m=k;if(dead&&!m.xd){m.xd=1;fall3(m)}};const f0=fxTick;fxTick=function(m,dt){const t=m.t;f0(m,dt);if(m.al=='hyd'&&t>0&&m.t<=0&&!m.xd){m.xd=1;fall3(m)}};const y0=ally;ally=function(...a){const q=y0(...a);if(q&&has('gking')){q.max*=1.3;q.hp=q.max}return q}}
function fall3(m){if(!has('cage')&&!has('cowl')||inTown)return;burst2({x:m.x,y:m.y},'soul','#7ae05a',100,power()*(has('cage')?1.4:1),has('cowl')?q=>chillE(q,6,3):null)}
{const u0=update;update=function(dt){if(!p?.eq){return u0(dt)}const x0=p.x,y0=p.y,st=p.hp<maxHp()*(has('hcr')?.4:.5)&&(has('hcr')||has('tabard'));if(!inTown&&run){if(st&&!p.webbed)p.root=0;if(has('brim'))p.slow=0;
const far=C.range0||(C.range0=C.range);C.range=has('phant')&&G3.phT>now3()?far*1.35:far}u0(dt);const t=now3();if(inTown){p.bloopU=0;G3.reav=0;G3.mark=null;G3.lift=[];G3.pit=0;return}if(!run||p.dying>0){G3.reav=0;return}
if(G3.rmap!==RM){G3.rmap=RM;G3.reav=0;G3.lift=[];G3.mark=null;G3.wind=[]}if(st&&!p.webbed)p.root=0;if(has('brim'))p.slow=0;const mv=Math.hypot(p.x-x0,p.y-y0)>.3;G3.still=mv?0:G3.still+dt;if(has('chapel')&&G3.still>2&&!G3.ward){G3.ward=1;ring2(p,60,'#fff0b0')}
const F=fight2();G3.fight=F?G3.fight+dt:Math.max(0,G3.fight-dt*4);G3.safe=F?G3.safe+dt:Math.max(0,G3.safe-dt*4);if(every('onf',200)){G3.onF=(has('forge')||has('pitw'))&&onFire();if(has('pitw'))G3.pit=G3.onF?Math.min(40,G3.pit+2):0}
if(has('tabard')&&p.hp<maxHp()*.5)heal2(maxHp()*.02*dt);
if(p.roll>0&&has('wmarch'))for(const e of inReach(p,46))if(!(e.wmk>t+3500)){e.wmk=t+4000;ring2(e,46,'#b0c0ff')}
if(has('gwalk')&&every('gwk',120)){const c=near3(34);if(c){eat3(c);G3.gw=t+3000}}
if(has('cryptw')&&F&&every('cry',4000)){const c=near3(210);if(c){eat3(c);bar2(maxHp()*.14,3)}else G2.t.cry=t-3400}
if(has('howl')&&mv){const q=G3.wq;if(!q||D(q,p)>46){G3.wq={x:p.x,y:p.y};G3.wind.push({x:p.x,y:p.y+4,t:t+2600});if(G3.wind.length>14)G3.wind.shift()}}if(G3.wind.length&&every('wnd',260)){G3.wind=G3.wind.filter(q=>q.t>t);for(const q of G3.wind)for(const e of inReach(q,56))if(!e.idle)chillE(e,5,1)}
if(F){if(has('bell')&&every('bell',10000)&&every('bl0',400))burst2(p,'holy','#c0d0e8',210,power()*1.3,q=>chillE(q,6,2.5));if(has('ipact')&&every('ipt',10000)){p.hp=Math.max(1,p.hp-maxHp()*.08);boom({x:p.x,y:p.y-20},'fire',110,0,.4)}if(has('abarg')&&every('abt',8000))p.hp=Math.max(1,p.hp-maxHp()*.03);
if(has('secho')&&every('sec',8000)){const L=inReach(p,340).filter(e=>!e.idle);for(let i=0;i<3&&L.length;i++){const e=L[i%L.length];later2(.12*i,()=>flame3(e,power()*1.7,.02))}}
if(has('harness')&&!G3.mark&&every('hrn',10000)){const L=inReach(p,330).filter(e=>!e.idle);if(L.length)G3.mark={e:L[R()*L.length|0],t:t+6000}}}
if(G3.mark){const m=G3.mark;if(!(m.e.hp>0))G3.mark=null;else if(t>m.t){G3.mark=null;p.hp=Math.max(1,p.hp-maxHp()*.12);boom({x:p.x,y:p.y-20},'fire',170,0,.5);sfx('hurt')}}
const A=(has('hcrown')&&t<G3.hfT?G3.hf*.07:0)+(G3.aura>t?.45:0);if(A&&every('aur',500)){PR2++;try{for(const e of inReach(p,125))if(!e.idle){hit(e,power()*A);lit2(e,.2)}}finally{PR2--}ring2(p,118,'#ff7a2a')}
for(const L of G3.lift){L.t+=dt;L.c.hang=1;const u=L.t/1.5;L.c.y=L.y-(u<1?46*Math.min(1,u*3):Math.max(0,46*(1-(L.t-1.5)*9)));if(L.t>1.62&&!L.d){L.d=1;L.c.y=L.y;L.c.hang=0;const o={x:L.c.x,y:L.y};burst2(o,'hit','#c8a070',95,power()*.8,q=>stun(q,1.4))}}if(G3.lift.length)G3.lift=G3.lift.filter(L=>!L.d)}}
/* a skill's echo is weaker, and what is unseen looks it */
{const h0=hit;hit=function(e,d){return h0(e,G3.echo>now3()&&CUR?d*.6:d)};const H0=hero;hero=function(q){const t=now3(),g=!inTown&&p?.eq&&G3.inv>t;if(!g){H0(q)}else{x.save();const a=x.globalAlpha;x.globalAlpha=a*.55;x.filter='none';H0(q);x.restore()}
if(!p?.eq||inTown)return;if(G3.wind.length){x.save();for(const w of G3.wind){const u=(w.t-t)/2600;if(u<=0)continue;x.globalAlpha=u*.3;x.strokeStyle='#cfeaff';x.lineWidth=2;for(let i=0;i<2;i++){x.beginPath();x.ellipse(w.x+Math.sin(t/200+i*2+w.x)*7,w.y-6-i*9,24-i*6,8-i*2,0,t/300+i,t/300+i+3.6);x.stroke()}}x.restore()}
const m=G3.mark;if(m?.e.hp>0){const e=m.e,u=(m.t-t)/6000;x.save();x.strokeStyle='#ff3a2a';x.lineWidth=3;x.globalAlpha=.85;x.beginPath();x.ellipse(e.x,e.y+e.s*.5,e.s+16,(e.s+16)*.42,0,0,6.283*Math.max(0,u));x.stroke();x.restore()}}}
setInterval(()=>{if(!p?.eq)return;if(inTown&&G3.key==saveKey&&p.gold<G3.g)p.spent=(p.spent||0)+G3.g-p.gold;G3.g=p.gold;G3.key=saveKey},300);
document.head.insertAdjacentHTML('beforeend','<style>.tmn .tb{overflow-y:auto!important;padding-bottom:58px!important}.tmn .tb button{padding-top:5px!important;padding-bottom:5px!important;min-height:0!important}</style>');
/* ---- the test menu: every unique, mythic, new set and kind of gear, one tap each. It is put on at once, what was worn goes in the bag ---- */
window.TMUQ=(H,B,does,E,bd)=>{const wearT=(it,w)=>{it.test=1;w=w??(it.s==3&&p.eq[3]&&!p.eq[8]?8:it.s);if(it.uniq&&UNQ[it.uniq].my)p.eq.forEach((q,i)=>{if(i!=w&&q?.uniq&&UNQ[q.uniq]?.my){if(p.bag.length<35)p.bag.push(q);p.eq[i]=null}});const o=p.eq[w];if(o&&p.bag.length<35)p.bag.push(o);p.eq[w]=it},best=f=>atBest(f),
one1=(g,k)=>{const q=UNQ[k],ok=uqFits(k);B(g,q.n,ok?ucText(k):'For the '+(q.f==1?'Barbarian and Paladin':q.f==2?'Sorcerer and Necromancer':'Necromancer')+' only',ok?does(()=>wearT(best(()=>newUniq(k))),q.n+' is on. What you wore is in your bag.'):()=>{},wornU(k)?'me':ok?q.my?'bs':'':'')},
ucText=k=>UNQ[k].pow||'Lets any class use '+(SKD[UNQ[k].sk?.[0]]?.n||'another skill'),K=Object.keys(UNQ).filter(k=>!UNQ[k].old);
let g=H('Mythics. Tap one to put it on');for(const k of K.filter(k=>UNQ[k].my))one1(g,k);
for(const s of[0,1,2,3,4,5,6,7]){g=H(['Weapons','Armor','Helms','Rings','Amulets','Gloves','Belts','Boots'][s]);for(const k of K.filter(k=>UNQ[k].s==s&&!UNQ[k].my))one1(g,k)}
g=H('Small sets');for(const n of['Gravewarden','Emberbrand',...SMALL])B(g,n,SETS[n].slots.map(s=>SL[s]).join(', '),does(()=>{for(const s of SETS[n].slots)wearT(best(()=>{const it=enrich({s,rar:2,v:Math.round((5+lvOf(wave))*2),set:n});it.set=n;return it}),s)},'The '+n+' set is on.'));
g=H('Random finds');B(g,'Fill my bag','Whatever a boss might drop',does(()=>{let n=0;while(p.bag.length<30&&n++<60){const it=best(()=>item({x:0,y:0,b:2}));for(const k of['x','y','t','got','hold'])delete it[k];it.test=1;p.bag.push(it)}},'Your bag is full of finds.'));B(g,'Take everything off','It goes in your bag',does(()=>{p.eq.forEach((q,i)=>{if(q&&p.bag.length<35){p.bag.push(q);p.eq[i]=null}})},'You wear nothing.'));B(g,'Empty my bag','Throws away what is in it',does(()=>p.bag=[],'Your bag is empty.'))};
