/* =====================================================================
   BUILD 51: ACT TWO, THE FROZEN ROAD. Stillbone, the Winterwood, the Frozen
   Abbey and the White Waste, and Hroth at the end of it. The pictures live in
   act2.js and are only fetched when somebody is about to go north
   ===================================================================== */
const northOpen=()=>!!p&&(!!p.tale?.p?.last||!!p.still);
/* does this place lie on the road that starts in Stillbone */
const cold60=w=>w>=49&&w<=60,nTown=w=>cold60(w)?1:/* whoever stands past the first act lives past it, however he got there: his pictures have to be fetched too */ORD(w)>ORD(48)?Math.max(1,actW(w)-1):0;
/* four acts, four towns */
const TNAMES=['Hollowmere','Stillbone','Quenchwell','Lastlight'],TSAY=['Hollowmere. It smells of rain.','Stillbone. Mind the bones.','Quenchwell. Keep to the water.','Lastlight. Somebody has kept the lamp lit.'],TKEEP=[null,{smith:'brynja',trainer:'sigge',merchant:'hask',alch:'runa'},{smith:'marga',trainer:'voss',merchant:'pim',alch:'senna'},{smith:'nails',trainer:'oswin',merchant:'penny',alch:'lull'}];
const townOpen=n=>!n||n==1&&northOpen()||n>1&&northOpen()&&!!(p.tale?.b?.[n==2?60:28]||ORD(p.best||0)>ORD(n==2?60:28)||p.north==n);
const A2={ok:0,wait:[],on:0};
/* act2.js calls this with everything in it */
window.ACT2=function(d){const im=k=>IM(d.pic[k]);addSheet('north',d.pic.north,d.map.north);
FG.norse=d.map.norse;FGI.norse=im('norse');A2.mob=d.map.mob2;A2.mobI=im('mob2');FG.mini2=d.map.mini2;FGI.mini2=im('mini2');FG.g_hroth=d.map.g_hroth;FGI.g_hroth=im('g_hroth');
A2.town=im('town');A2.ribs=im('ribs');A2.R=d.map.still.ribs;A2.F=d.map.still.fires;A2.rel=d.map.relics2;A2.relI=im('relics2');for(const k in d.face)QFACE[k]=d.face[k];LAIRIM.hroth=[im('lair'),im('lairhall')];
B3.mother=B3.abbot='mini2';B3.hroth='g_hroth';
const all=[SHEETS.north,FGI.norse,A2.mobI,FGI.mini2,FGI.g_hroth,A2.town,A2.ribs,A2.relI,...LAIRIM.hroth];Promise.all(all.map(i=>i.decode().catch(()=>0))).then(()=>{for(const k of['mother','abbot','hroth']){const n=B3[k],r=FG[n][k+'_idle'][0][0],c=MS[k];c.width=r[2];c.height=r[3];c.getContext('2d').drawImage(FGI[n],r[0],r[1],r[2],r[3],0,0,r[2],r[3])}
A2.ok=1;for(const f of A2.wait.splice(0))try{f()}catch(e){oops(e)}})};
function a2Load(f){if(A2.ok)return f&&f();if(f)A2.wait.push(f);if(A2.on)return;A2.on=1;const s=document.createElement('script');s.src='act2.js';s.onerror=()=>{A2.on=0;s.remove();const n=A2.wait.length;A2.wait=[];coldOff();if(n&&p)say('The road north could not be loaded. Try again in a moment')};document.head.append(s)}
/* a short wait, only if the pictures are not here yet */
const cold=document.createElement('div');cold.style.cssText='position:fixed;inset:0;z-index:31;display:none;place-items:center;background:#060a14;color:#dcebff;font:30px "Grenze Gotisch",serif;text-align:center';cold.textContent='The road north\u2026';document.body.append(cold);
const coldOff=()=>{cold.style.display='none';HELD=0};
function a2Need(f){if(A2.ok)return f();cold.style.display='grid';HELD=1;a2Load(()=>{coldOff();f()})}

/* ---- the road ---- */
ACTS.push({n:'The Winterwood',tint:'#7f92c0',trim:'#4a6a9a',glow:'#ffb04a'},{n:'The Frozen Abbey',tint:'#8a9cc0',trim:'#4a6a9a',glow:'#8ad0ff'},{n:'The White Waste',tint:'#93a6d0',trim:'#5a7ab0',glow:'#8ad0ff'});
Object.assign(MINIW,{52:'mother',56:'abbot'});GREATS[60]='hroth';BOSSW.push(52,56,60);ZONES.push([49,52],[53,56],[57,60]);MIX.push(null,null,null);
WPW.push(49,52,53,56,57,59);
ZNAME.push('The North Road','Snapped Pines','The Quiet Trapline','The Den','The Abbey Doors','The Frozen Choir','The Scriptorium','The Abbot\u2019s Table','The Long White','The Spear Field','The Bone Drift','The Stand');
Object.assign(STORY,{49:['The Winterwood','The snow came in harvest time, all in one night. The wolves came after it.'],53:['The Frozen Abbey','Nobody is dead in here. They are still sitting at prayer.'],57:['The White Waste','Nothing has crossed this and come back. The tracks only go one way.'],60:['The Stand','He is not hunting you. He is standing in the road.']});
const nx=(L,z)=>L.map(k=>Array.isArray(k)?k:[k,z||1]);
AREAS.push(
{from:49,to:52,act:10,kind:'out',cold:1,ground:['n_sn0','n_sn1','n_sn2','n_sn3'],trail:'n_str',stones:'n_pth',tint:'#97a3cc',glow:'#ffb04a',void:'#070a12',motes:['#eaf2ff','#c8d8f4'],
rows:null,big:[['n_rack',1.2,2,1,0],['n_sled',1.15,2,1,1],['n_rock3',1,2,1,0],['n_moss0',1,2,1,0],['n_log0',1,2,1,1],['n_log1',1,2,1,1],['n_rib1',1.05,1,1,0]],decal:['bone0','bone1'],nDecal:1,lamp:['n_lmp',.95,150,78,10],
tall:['n_pn0','n_pn1','n_pn2','n_pn0','n_pn1','n_pn0','n_dead0','n_dead1','n_pn2'],short:['n_bush','n_bush','n_thorn','n_stump','n_snag','n_rock0','n_rock1','n_rock2'],lone:['n_pn1','n_dead2','n_dead3','n_pn0'],gap:62,
front:['n_gfr',11],door:['n_pst','n_pst',1],bar:['n_fe0',1.1],exitWave:52,exit:['n_mac','n_mau',1,14]},
{from:53,to:56,act:11,kind:'in',cold:2,floor:['n_f0','n_f1','n_f2','n_f3','n_f4','n_f5'],floorRare:['n_x0','n_x1','n_x3','n_f6'],wall:['n_aw0','n_aw1'],wallRich:['n_aw2','n_aw3','n_aw4','n_aw5','n_ab0','n_ab1','n_aw6'],rim:['#151a26','#3c4a62','#0b0e16','#66789a'],glow:'#8ad0ff',tint:'#a2b0d4',motes:['#dceaff','#a8c8f0'],void:'#05070d',
swap:{altar:[['n_altar',1]],alt1:[['n_alt1',1]],organ:[['n_organ',1]],pew:[['n_pew',1]],pew1:[['n_pew1',1]],col:[['n_col',1]],col1:[['n_col1',1]],braz:[['n_cdl',1.1,130,24]],desk:[['n_desk',1]],desk1:[['n_desk1',1],['n_sar',.95]],lect:[['n_lect',1]],bar0:[['n_bar0',1]],bar1:[['n_bar1',1]],bar2:[['n_cof',.95]],crate:[['n_crate',1]],crate1:[['n_coo',.95],['n_ctd',.95,120,50]]},
decal:['bone1','rub','rub'],door:['n_cgt','n_cgo',1]},
{from:57,to:60,act:12,kind:'out',cold:3,wet:1,hot:'#24506e',liquid:'n_wa',glint:'#e4f6ff',ground:['n_sn0','n_sn1','n_sn2','n_sn3'],trail:'n_sn1',stones:'n_sn2',tint:'#a9b5da',glow:'#8ad0ff',void:'#080c16',motes:['#f4f8ff','#c8dcf8'],bridge:['#5a6684','#6c7a9a','#4c5672','#a8b8d8','#1a2134'],
rows:[['n_spr',1],['n_spr',.9],['n_hs5',.9],['n_spr',1.05]],rowGap:.72,big:[['n_rib0',1.25,1,1,0],['n_rib1',1.25,1,1,0],['n_skl',1.1,2,1,0],['n_ctd',1,2,1,0,130,60],['n_cs2',1,1,1,0],['n_sled',1.1,2,1,1]],decal:['bone0','bone1','rub'],nDecal:2,lamp:null,
tall:['n_cs1','n_cs3','n_cs2','n_cs3','n_cs1',['n_rib0',1.3],'n_cs3'],short:['n_cs2','n_rock0','n_rock2','n_rock3','n_snag',['n_spr',.95]],lone:['n_cs1','n_tr0','n_cs3'],gap:66,
front:['n_fac',11],door:['n_pst','n_pst',1],bar:['n_fe0',1.2],exitWave:59,exit:['n_cgt','n_cgo',1.1]});

/* ---- which town is home. Everything in it is swapped over at once ---- */
const isNorth=()=>!!p?.north&&A2.ok;let TNOW=0;
const N_TF=[['brynja',430,790,1],['sigge',866,552,1],['hask',1500,770,1],['runa',1508,480,1],['eyvind',1336,424,1],['inga',1080,740],['man',660,935,1],['dog',1130,800],['dog',720,820]].map(([k,X,Y,post],i)=>({k,who:k=='man'?'joss':k=='dog'?undefined:k,x:X,y:Y,hx:X,hy:Y,post,a:1.57,t:1+i*1.3,ph:i,mode:'idle',i:30+i}));
const N_SPOTS=[[470,452,'Open the Stash',()=>stash()],[757,624,'Rest at the fire and switch character',()=>{save();heroes()}],[985,688,'Use the waypoint',()=>wpMenu()]],N_NPC=[[470,410],[757,530],[985,654]];
const N_WALK=N_TF.filter(f=>f.who).map(f=>{const s=[f.x,f.y+24,'Talk to ',()=>qTalk(f.who),f.who],n=[f.x,f.y-45];N_SPOTS.push(s);N_NPC.push(n);return[f,s,n]});
const T0={S:[...SPOTS],N:[...NPC],W:[...WALK],B:[...BLOCK],K:[...FOLK],T:[...TF]},T1={S:N_SPOTS,N:N_NPC,K:[],T:N_TF,
W:[[230,440],[560,428],[720,474],[1000,474],[1040,345],[1336,345],[1346,130],[1438,130],[1448,365],[1548,392],[1720,560],[1900,600],[1900,740],[1690,765],[1580,835],[1480,860],[1330,815],[1200,850],[1110,880],[1100,1006],[640,1006],[590,905],[520,850],[410,800],[300,775],[190,760],[60,725],[60,600],[205,500]],
B:[[160,490,500,745],[460,560,560,662],[220,200,575,424],[772,300,948,468],[860,632,904,674],[1066,632,1114,674],[679,500,835,594],[1412,600,1668,738],[1550,340,1732,522],[1722,300,2048,530],[1080,415,1226,462],[1700,560,1848,656],[1655,680,1756,756],[728,915,906,1012],[1210,300,1320,358],[1476,300,1590,358],[445,405,500,432]]};
const RIBS=[['rib0',596,512],['rib2',572,868],['rib1',1262,560],['rib3',1352,776]];for(const[k,X,Y]of RIBS)T1.B.push([X-38,Y-22,X+38,Y+8]);
function setTown(n){n=n&&A2.ok?1:0;if(n==TNOW)return;tpDrop();const A=n?T0:T1,B=n?T1:T0,put=(a,b)=>a.splice(0,a.length,...b);A.S=[...SPOTS];A.N=[...NPC];A.T=TF.filter(f=>f!=TOB);put(SPOTS,B.S);put(NPC,B.N);put(WALK,B.W);put(BLOCK,B.B);put(FOLK,B.K);put(TF,B.T);TNOW=n;if(!walkable2(tpos))tpos={x:757,y:602}}
/* you always come home beside the waypoint, and in Stillbone it lies somewhere else */
const homeAt=()=>{if(TNOW&&Math.abs(tpos.x-757)<4&&Math.abs(tpos.y-602)<6)tpos={x:985,y:726}};
const walkable2=o=>{const w=inTown;inTown=true;try{return walkable(o.x,o.y)}finally{inTown=w}};
const townPic=()=>TNOW>1?twPic():TNOW?A2.town:TOWN;
{const t0=town;town=function(n){if(p&&!TRIAL)setTown(p.north);homeAt();t0(n)};const l0=tpLeave;tpLeave=function(){if(p)setTown(TRIAL?nTown(wave):p.north);l0()}}
{const a0=arrive;arrive=function(w,how){if(p){p.north=nTown(w);if(p.north)p.still=1}a0(w,how)};const g0=goZone;goZone=function(w,how){if(nTown(w)&&!A2.ok)return a2Need(()=>goZone(w,how));return g0(w,how)};const e0=enter;enter=function(w,test){if(!test&&nTown(w)&&!A2.ok)return a2Need(()=>enter(w,test));return e0(w,test)}}
{const s0=start;start=function(n){s0(n);if(!p)return;if((p.tale?.b?.[48]||p.tale?.p?.last)&&ORD(p.best||0)<ORD(48))p.best=48;if(p.north&&!A2.ok){setTown(0);a2Need(()=>{setTown(p.north);if(inTown){tpos={x:757,y:602};homeAt();p.x=tpos.x;p.y=tpos.y;p.gx=null}})}else setTown(p.north);if(northOpen()||p.tale?.b?.[19])setTimeout(()=>a2Load(),2500)}}
{const h0=hereBack;hereBack=function(h){let N=cold60(h.w);try{N=N||!!JSON.parse(localStorage.getItem(h.k)).p.north}catch(e){}if(N&&!A2.ok){a2Need(()=>{try{h0(h)}catch(e){oops(e);BACKTO=null;title()}});return true}return h0(h)}}
/* between the towns */
function ride(n){const m=$('menu');wpShut();m.style.display='none';a2Need(()=>fade(()=>{tpDrop();for(const k of[...LIVE.keys()])dropZone(k);p.north=n;if(n)p.still=1;setTown(n);tpos=n>1?{x:985,y:726}:n?{x:760,y:890}:{x:757,y:640};reset0();town(TSAY[n]);save()}))}
let hush=0;Object.defineProperty(SHOPS,'joss',{get:()=>hush?undefined:TNOW?()=>ride(0):northOpen()?()=>ride(1):undefined});Object.defineProperty(SHOPN,'joss',{get:()=>TNOW?'Ride back to Hollowmere':'Ride north to Stillbone'});
/* he talks before he drives */
{const q0=qTalk;qTalk=function(w){const go=w=='joss'&&!qFor(w)&&SHOPS.joss;if(!go)return q0(w);hush=1;try{q0(w)}finally{hush=0}const t=$('menu').querySelector('.t');if(t){const b=document.createElement('button');b.innerHTML='<b>'+SHOPN.joss+'</b>';b.onclick=go;t.prepend(b)}}}

/* ---- Stillbone ---- */
Object.assign(WHO1,{brynja:['Brynja Coldhand','Brynja','the smith'],sigge:['Old Sigge','Sigge','who hunted it'],hask:['Hask','Hask','the trapper'],runa:['Runa','Runa','the bone-reader'],eyvind:['Eyvind','Eyvind','the watchman'],inga:['Inga','Inga','who feeds the dogs']});
for(const s of N_SPOTS)if(s[4]){s[2]='Talk to '+WHO1[s[4]][1];s.length=4}
Object.assign(SHOPS,{brynja:()=>smith(),sigge:()=>trainer(),hask:()=>merchant(),runa:()=>alch()});Object.assign(SHOPN,{brynja:'Use the forge',sigge:'Train',hask:'Trade',runa:'See the bench'});
Object.assign(CHAT,{brynja:['Iron does not freeze. It just stops forgiving you.'],sigge:['I threw one good spear in my life. It walked off with it.'],hask:['Fur, teeth, traps. If it bit somebody, I sell it.'],runa:['She died standing up, you know. We only live here because she let us.'],eyvind:['Look at the ribs, not the trees. When the ribs hum, something is coming.','The wind has not changed in forty days.'],inga:['That one is Butter. The other one is also Butter.','The dogs won\u2019t look north.']});
{const c=CHAT.joss;Object.defineProperty(CHAT,'joss',{get:()=>TNOW?['Coldest harvest I ever hauled through. Say when, and we go back.']:northOpen()?['Road north is ice all the way. Good. Ice I can drive on.']:c})}
{const w0=townWalk;townWalk=function(){w0();if(!TNOW)return;const i=TF.indexOf(TOB);if(i>=0)TF.splice(i,1);for(const[f,s,n]of N_WALK){s[0]=f.x;s[1]=f.y+24;n[0]=f.x;n[1]=f.y-45}}}
{const f0=folkFig;folkFig=folkDraw=function(f){if(!TNOW||!FG.norse[f.k+'_idle'])return f0(f);if(!townSees(f.x,f.y-40,90))return;const a=FG.folk,b=FGI.folk;FG.folk=FG.norse;FGI.folk=FGI.norse;x.save();x.translate(f.x,f.y);x.scale(.77,.77);x.translate(-f.x,-f.y);try{f0(f)}finally{x.restore();FG.folk=a;FGI.folk=b}}}
const snowFall=(n,wind,al=1)=>{const t=performance.now(),k=Math.max(.6,Math.min(1,innerHeight/520)),W=innerWidth/k+80,H=innerHeight/k+80,m=(v,q)=>((v%q)+q)%q;x.save();for(let i=0;i<n;i++){const d=.5+(i%5)/5,s=1+(i%3),X=m(i*397.3+t*.02*wind*d+Math.sin(t/1300+i)*20-p.x*d*.25,W)-W/2,Y=m(i*211.7+t*(.035+.03*d)-p.y*d*.25,H)-H/2;x.globalAlpha=al*(.25+.12*(i%4));x.fillStyle='#eaf2ff';if(wind>5)x.fillRect(p.x+X,p.y+Y,s*3.4,Math.max(1,s*.7));else x.fillRect(p.x+X,p.y+Y,s,s)}x.restore()};
const ribDraw=front=>{for(const[k,X,Y]of RIBS){if((Y>p.y+4)!=front||!townSees(X,Y-200,260))continue;const r=A2.R[k],l=X-r[4],T=Y-r[5],in_=front&&p.x>l-14&&p.x<l+r[2]+14&&p.y>T+30;if(!front||1){x.save();x.globalAlpha=in_?.5:1;x.drawImage(A2.ribs,r[0],r[1],r[2],r[3],l,T,r[2],r[3]);x.restore()}}};
{const f0=townFx;townFx=function(){if(!TNOW)return f0();const t=performance.now();wpSign(985,660);fnd('chest',472,428,.8);
A2.F.forEach(([X,Y,k,r],i)=>{if(townSees(X,Y,r))glowAt(X,Y,r*.8,'#ff9a3a',k*(.17+.03*Math.sin(t/190+i*2)+.02*Math.sin(t/71+i)))});
if(townSees(757,538,160)){flame(x,743,552,17);flame(x,773,556,15);flame(x,757,542,21);for(let i=0;i<9;i++){const u=(t/3100+i/9)%1;x.globalAlpha=(1-u)*.8;x.fillStyle=i%3?'#ff9a4a':'#ffe0a0';x.fillRect(757+Math.sin(i*4+t/600)*(8+u*26),528-u*130,2,2)}x.globalAlpha=1}
if(townSees(1392,340,120)){const u=(t/1400)%1;for(let i=0;i<3;i++){const v=(u+i/3)%1,Y=430-v*230;x.globalAlpha=Math.sin(v*3.14)*.75;x.strokeStyle='#ffd98a';x.lineWidth=5;x.lineCap='round';x.beginPath();x.moveTo(1376,Y+11);x.lineTo(1392,Y);x.lineTo(1408,Y+11);x.stroke()}x.globalAlpha=1;sayAt('North to the Winterwood',1392,452)}
if(townSees(800,980,60))sayAt('Joss drives you south to Hollowmere',806,1012);if(HOLD)drawTP(TPT[0],TPT[1]);ribDraw(false)};
const g0=folk;folk=function(front){g0(front);if(TNOW==1&&front){ribDraw(true);snowFall(90,1,.9)}}}
{const u0=update;update=function(dt){const n=TNOW;u0(dt);if(n==1&&p&&inTown&&run&&!moving&&p.y<172&&p.x>1330&&p.x<1450)goZone(49)}}

/* ---- it is cold out there ---- */
const coldAt=()=>!inTown&&(RM?.area?.cold||(RM?.arena=='hroth'?4:0));
{const m0=motes;motes=function(){const c=coldAt();if(!c||c==2)return m0();if(OPT.motes)snowFall(c==1?80:130,c==1?1.5:9)}}
{const h0=hero;hero=function(H){h0(H);if(inTown||!p||coldAt()!=4&&coldAt()!=3&&coldAt()!=1)return;/* breath */const t=performance.now(),u=(t/2600)%1;if(u<.5){x.globalAlpha=(.5-u)*.34;x.fillStyle='#e8f2ff';x.beginPath();x.arc(p.x+10+u*22,p.y-52-u*14,4+u*13,0,7);x.fill();x.globalAlpha=1}}}
/* the monsters up here are other monsters */
const MOB1=FG.mob,MOB1I=FGI.mob,FOE1={...FOE},BITE1={...BITE};let MOBN=0;
function mobSkin(){const n=A2.ok&&(!inTown&&(practice?RM?.arena=='hroth':cold60(wave)))?1:0;if(n==MOBN)return;MOBN=n;FG.mob=n?A2.mob:MOB1;FGI.mob=n?A2.mobI:MOB1I;for(const k in MOBPX)delete MOBPX[k];MOBSTEP.crawler=n?.2:.1;delete FGD.mob;Object.assign(FOE,n?{walker:'a Frozen Walker',scrapper:'an Ice Scrapper',cimp:'a Frost Imp',crawler:'a Grave Wolf',stalker:'a Snow Stalker'}:FOE1);Object.assign(BITE,n?{crawler:'It went for your throat.'}:BITE1)}
{const d0=draw;draw=function(...a){if(p)mobSkin();return d0(...a)}}
{const f0=foe;foe=function(type,b,X,Y){const e=f0(type,b,X,Y);if(!b&&type=='crawler'&&(cold60(wave)||RM?.arena=='hroth')){e.v*=1.3;e.wolf=1;e.ht*=1.12}return e}}

/* ---- the three who hold the road ---- */
Object.assign(NAMES,{mother:'Ashmaw, the Pack Mother',abbot:'The Frozen Abbot',hroth:'Hroth, the White Hunger'});Object.assign(KIND,{mother:[1.1,78,1.05,118],abbot:[1,46,1,134,1],hroth:[1.5,58,1.12,238]});
Object.assign(TH,{mother:{c:'#cfe0ff',d:'#0c1018',g:'#8ab0e8'},abbot:{c:'#bfe8ff',d:'#081018',g:'#5ab8ff'},hroth:{c:'#e8f2ff',d:'#0a1018',g:'#9ac8ff'}});Object.assign(CHIP,{mother:['#dfe8f8','#8a94a8','#4a5068'],abbot:['#d8f6ff','#5ab0e8','#ffffff'],hroth:['#f0f6ff','#a8b8d4','#6a7a98']});VOID.hroth='#060a12';
Object.assign(B3Z,{mother:1.0,abbot:1.1,hroth:.92});Object.assign(B3ST,{mother:.2,abbot:.13,hroth:.19});B3FLOAT.abbot=5;B3SINK.push('abbot');UNDEAD.abbot=1;for(const k of['mother','abbot','hroth']){MS[k]=document.createElement('canvas');MS[k].width=MS[k].height=1}
ARENAS.hroth={shape:a=>.82+.057*Math.sin(a*2+.5)+.043*Math.sin(a*5+1)+.019*Math.sin(a*9),name:'The Stand'};
{const pack=(e,n)=>{for(let i=0;i<n&&en.length<13;i++){const a=i*6.283/n+R(),X=e.x+Math.cos(a)*150,Y=e.y+Math.sin(a)*115,m=foe('crawler',0,X,Y);m.sum=1;m.wait2=.5;fix(m,m.s);en.push(m);anim('snowup',{x:m.x,y:m.y+8,d:.7})}},
jut=(e,a,n,r0,w,m)=>{for(let i=1;i<=n;i++)later(e,i*.075,()=>circle(e,e.x+Math.cos(a)*(r0+i*66),e.y+Math.sin(a)*(r0+i*66),w,.8,m))},
rush=(e,spd,stun)=>charge(e,spd,stun);
const D={mother:[['rush',.6,e=>{rush(e,560,.5);later(e,1.25,()=>e.hp<e.max/2&&!e.dash&&rush(e,560,.4))}],['call',.6,e=>pack(e,3)],['slam',.7,e=>{const a=aim(e);for(const s of[-.55,0,.55])circle(e,e.x+Math.cos(a+s)*96,e.y+Math.sin(a+s)*96,66,.75,1.25)}]],
abbot:[['throw',.35,e=>{fan(e,3,.22,270,'#9fe0ff',{r:8});if(e.hp<e.max/2)later(e,.4,()=>fan(e,4,.22,240,'#9fe0ff',{r:8}))}],['call',.6,e=>{const X=p.x,Y=p.y,o=R()*6;for(let i=0;i<7;i++){const a=o+i*.785;circle(e,X+Math.cos(a)*118,Y+Math.sin(a)*96,46,.9+i*.05,1.1)}}],['slam',.9,e=>{for(const s of[-.4,.4])jut(e,aim(e)+s,6,10,42,1.1)}],['call',.5,e=>{for(let i=0;i<3;i++){const a=R()*7,m=foe(i?'walker':'stalker',0,e.x+Math.cos(a)*110,e.y+Math.sin(a)*90);if(en.length>11)break;m.sum=1;m.wait2=.6;fix(m,m.s);en.push(m);anim('icejut',{x:m.x,y:m.y+10,z:.7,d:.9})}}]],
/* Hroth: he charges, he digs, he shakes the ice loose, he howls. Hurt, he does each of them twice */
hroth:[['rush',.6,e=>{rush(e,640,.6);if(e.hp<e.max/2)later(e,1.3,()=>!e.dash&&rush(e,680,.5))}],
['slam',.85,e=>{circle(e,p.x,p.y,130,.95,1.5);const n=e.hp<e.max/2?8:5,o=R()*6;later(e,.95,()=>{for(let i=0;i<n;i++)jut(e,o+i*6.283/n,5,60,40,1)})}],
['throw',.4,e=>{fan(e,7,.2,280,'#cfe8ff',{r:9});if(e.hp<e.max/2)later(e,.5,()=>nova(e,14,210,'#cfe8ff'))}],
['call',.8,e=>{vShake(.45);sfx('roar');p.slow=Math.max(p.slow||0,1.6);pack(e,e.hp<e.max/2?4:3)}],
['jump',1.15,e=>{const X=p.x,Y=p.y;circle(e,X,Y,150,1.15,1.7);later(e,1.15,()=>{e.x=X;e.y=Y;fix(e,e.s);const a=R()*6;for(let i=0;i<9;i++)if(i%3)circle(e,X+Math.cos(a+i*.698)*220,Y+Math.sin(a+i*.698)*180,54,.7,1)})}]]};
for(const k in D){MOVE[k]=D[k].map(m=>[m[0],m[1]]);MOVES[k]=D[k].map(([ps,w,f],i)=>e=>{const o=BM;BM=k+i;e.mv={pose:ps,w,t:0};try{if(k=='hroth'&&!e.did&&e.hp<e.max/2){e.did=1;vShake(.6);sfx('boom');anim('shock',{x:e.x,y:e.y+14,r:320,c:'#dcebff',dust:1,d:.7});for(let i=0;i<12;i++)anim('icejut',{x:e.x+Math.cos(i*.524)*150,y:e.y+Math.sin(i*.524)*115,z:.8,wait:i*.02,d:1});say('He will not leave the road')}f(e)}finally{BM=o}})}}
OVER.icejut=function(a,q){const s=AK[(a.sd??(a.sd=Math.abs(a.x*7|0)%3))==1?'n_cs3':a.sd?'n_cs1':'n_cs2'];if(!s||!s[0].width)return;const u=q<.14?1-Math.pow(1-q/.14,3):q>.7?1-(q-.7)/.3:1,z=a.z||.8,[i,b,w,h]=s[1];x.save();x.beginPath();x.rect(a.x-90,a.y-240,180,246);x.clip();x.drawImage(s[0],i,b,w,h,a.x-w*z/2,a.y+4-h*z*u,w*z,h*z);x.restore()};
OVER.snowup=function(a,q){for(let i=0;i<14;i++){const k=i*.449,r=10+q*46*(.6+i%3*.3);x.globalAlpha=(1-q)*.8;x.fillStyle=i%2?'#eef4ff':'#a8b8d8';x.fillRect(a.x+Math.cos(k)*r,a.y+Math.sin(k)*r*.5-Math.sin(q*3.14)*26*(1+i%3*.4),4,4)}x.globalAlpha=1};
const COLDB={mother:1,abbot:1,hroth:1};
{const i0=impact;impact=function(h){const k=bossOf(h.art);if(!COLDB[k])return i0(h);const o={x:h.x,y:h.y},big=h.r>90;chips(h.x,h.y,big?14:7,CHIP[k],h.r/100,big?9:6);p.shake=Math.max(p.shake||0,big?.32:.1);anim('flash2',{...o,r:h.r,c:'#9ac8ff',d:.22});anim('scorch',{...o,r:h.r*.9,hot:'#4a86b8',d:1.2});if(k=='mother'){anim('snowup',{...o,d:.6});return}if(big){anim('shock',{...o,r:h.r*1.2,c:'#dcebff',dust:1,d:.45});for(let i=-1;i<2;i++)anim('icejut',{x:h.x+i*48,y:h.y+(i?16:0),z:i?.7:1,d:.85})}else anim('icejut',{...o,y:h.y+10,z:.4+h.r/130,d:.8})}}
{const b0=boltArt;boltArt=function(b){if(!COLDB[bossOf(b.art)])return b0(b);const a=Math.atan2(b.vy,b.vx);glowAt(b.x,b.y,30,'#5ab0ff',.6);x.save();x.translate(b.x,b.y);x.rotate(a);const P=(q,c)=>{x.fillStyle=c;x.beginPath();q.forEach(([X,Y],i)=>x[i?'lineTo':'moveTo'](X,Y));x.fill()};P([[17,0],[2,-6],[-15,0],[2,6]],'#0c2438');P([[14,0],[2,-4],[-12,0]],'#e8f8ff');P([[14,0],[2,4],[-12,0]],'#5ab0e8');x.restore()}}
{const a0=arenaRoom;arenaRoom=function(){a0();if(RM.arena!='hroth')return;const c=ARS/2,t=performance.now();/* his campfire, outside the ring */if(Math.abs(151-p.x)<800&&Math.abs(860-p.y)<560){glowAt(151,852,170,'#ff8a3a',.34+.06*Math.sin(t/190)+.03*Math.sin(t/71));flamePic(139,874,44,1.3,.75);flamePic(163,874,40,3.4,.7);flamePic(151,878,66,5.7,.8)}/* what walked in from the north still smoulders */for(let i=1;i<6;i++){const Y=c-ARR*(.74-.105*i),X=c+(i%2?26:-26);if(Math.abs(X-p.x)>700||Math.abs(Y-p.y)>480)continue;glowAt(X,Y,40,'#e8641a',.2+.07*Math.sin(t/500+i));for(let k=0;k<3;k++){const u=(t/3400+k/3+i*.2)%1;x.globalAlpha=(1-u)*.2;x.fillStyle='#d8dce8';x.beginPath();x.arc(X+Math.sin(k*3+t/900)*8,Y-u*50,5+u*12,0,7);x.fill()}x.globalAlpha=1}}}
/* sound: wind, and what lives in it */
Object.assign(PLACE,{still:[()=>{aBed('white','bandpass',340,1.6,.05,.8,.07,170);aBed('brown','lowpass',420,.4,.04,.4,.06)},[['crackle',.9,2.6],['howl',26,60],['dog',18,44],['gust',9,20]]],snow:[()=>{aBed('white','bandpass',360,1.8,.075,.85,.08,190);aBed('white','bandpass',1500,3,.008,.9,.12,600)},[['howl',10,26],['twig',7,18],['gust',6,14],['crow',20,44]]],abbey:[()=>{aBed('brown','lowpass',240,.5,.08,.4,.05);aBed('white','bandpass',520,4,.026,.85,.06,180);aHum(196,'sine',.006,.06)},[['chant',14,30],['drip',3,9],['crackice',8,18],['gust',14,30],['bell',30,60]]],waste:[()=>{aBed('white','bandpass',300,2.2,.11,.9,.11,170);aBed('white','bandpass',900,5,.02,.95,.16,340)},[['gust',4,9],['crackice',9,22],['howl',20,44],['whisper',22,48]]]});
{const k0=placeKey;placeKey=()=>!p||DEATH||practice?k0():inTown?(TNOW>1?TNOW==2?'forge':'abyss':TNOW?'still':k0()):!cold60(wave)?k0():wave>=57?'waste':wave>=53?'abbey':wave>=49?'snow':k0()}

/* ---- the quests of the north ---- */
Object.assign(RELIC,{psalter:[54,'The Abbot\u2019s Psalter','The last prayer in it is written over and over, smaller every time'],spear:[58,'Sigge\u2019s Spear','A boar spear, frozen into a skull. S. S. is burned into the shaft'],traps:[51,'Hask\u2019s Traps','Every one has been sprung. Nothing is in them'],butter:[50,'Butter','A yellow dog with a rope in her teeth. She licks your hand and bolts for Stillbone'],iron:[57,'Star Iron','It fell out of the sky and it is still warm']});
Q1.push(
{id:'tracks',main:1,n:'The Tracks',who:'eyvind',boss:52,goal:'Kill Ashmaw, the Pack Mother, in the Winterwood',hail:'You walked in from the south? On purpose?',
 say:['The snow came forty days ago, in one night. With it came wolves, more than there are deer to feed.','They are not hunting us. They run past the walls, southward, as if we were not here. Something is behind them. Find the mother of the pack. If she is running too, I want to know.'],
 seen:'That is her pelt under your nails. You have met Ashmaw already.',end:'She was running, wasn\u2019t she? So it is what I thought. In forty years I have never seen a wolf afraid.',rw:{pt:1}},
{id:'psalter',main:1,n:'A Prayer for Snow',who:'runa',it:'psalter',boss:56,goal:'Find the abbot\u2019s psalter in the Frozen Abbey, then put the abbot to rest',hail:'The bones hum when you walk. Come here, let me listen.',
 say:['There is an abbey on the road. Forty monks. The night it froze they were all singing. We heard it from here.','Snow does not come in harvest time by itself. Somebody asked for it. Bring me what they were singing from.'],
 seen:'You have been in the abbey. There is frost in your eyelashes and it is not melting.',end:'He asked for winter. Not as a curse. Listen: \u201cLet the road be closed. Let nothing warm come down it.\u201d He froze himself and forty brothers to shut a door.',rw:{hp:30}},
{id:'spear',main:1,n:'The One That Walked Off',who:'sigge',it:'spear',goal:'Find Sigge\u2019s spear in the White Waste',hail:'Sit. Not there, that is the warm side. There.',
 say:['You will meet him out there. Hroth. White, big as a barn, horns like a ram. I hunted him for thirty years and I hit him once.','I found his tracks this week. He used to go everywhere. Now he only walks in a ring, always the same ring, across the road. Find my spear and look at how it lies. Then tell me what he is doing.'],
 seen:'Give me that. No. Hold it. I want to look at it first.',end:'He pulled it out himself and stood it up. Pointing north, you say. That is not an animal losing a spear. That is a warning.',rw:{dmg:5}},
{id:'hroth',main:1,n:'The White Hunger',who:'runa',boss:60,goal:'Face Hroth in the White Waste',hail:'It is his mother we live in. You should know that before you go.',
 say:['These ribs, this roof. She was the last of the big ones. We never told the children that she had a calf.','Hroth stands in the road and nothing gets by him, not us, not the wolves, not the traders. The town is starving behind him. I do not know another way. If there were one, I would send you on it.'],
 seen:'The bones went quiet an hour ago. All of them, at once. So it is done.',end:'He was not keeping us in. He was keeping something out. You saw the footprints. They came from the north, they melted the ice, and they stopped where he stood. Nothing stands there now.',rw:{pt:2,leg:1}},
{id:'traps',n:'Forty Good Traps',who:'hask',home:1,at:48,it:'traps',goal:'Find Hask\u2019s traps in the Winterwood',hail:'You going out? You have hands? Good.',
 say:['I laid forty traps on the quiet line. Forty. Nobody has walked it since the snow. Bring me what is left and I will make it worth the cold.'],seen:'Those are mine. I know my own rust.',end:'All of them sprung, and nothing in one. Something went along and set them off on purpose, so the wolves could get through. What kind of beast does that?',rw:{gold:2600,rare:1}},
{id:'butter',n:'The Third Butter',who:'inga',home:1,at:48,it:'butter',goal:'Find Inga\u2019s dog on the frozen road',hail:'Did you see a dog? A yellow one?',
 say:['There are three dogs. You can only see two. The best one ran after the wolves because she thinks she is one.'],seen:'Butter! She came through the gate all by herself with your smell on her!',end:'She won\u2019t let go of my hood. Here, this was my father\u2019s, he hunted too. You found Butter, so you are a hunter.',rw:{pt:1}},
{id:'iron',n:'Star Iron',who:'brynja',home:1,at:52,it:'iron',goal:'Find the iron that fell in the White Waste',hail:'You carry southern steel. I am sorry for you.',
 say:['Something came down over the waste the night before the snow. It burned all the way to the ground. Sky iron, I would bet my hand on it, and I only have the one I like.'],seen:'It is still warm? Forty days in the snow and still warm? Put it on the anvil. Slowly.',end:'It will not cool. I put it in the drift and the drift boiled. I beat a strip of it into your armor. Whatever threw this did not throw it at you. Yet.',rw:{armor:15,res:5}});
for(const q of Q1)QBY[q.id]=q;Q1.push({id:'foot',act:3,main:1,n:'The Footprints',who:'eyvind',home:1,boss:24,goal:'Follow the melted footprints past the White Waste and kill the Herald',hail:'The tracks. The melted ones. I followed them as far as I dared.',
 say:['They go on past the place where Hroth stood. The snow stops, just like that, at a black line. Then it is ash, and behind the ash a city is burning. It has been burning for three hundred years.','Something is standing on the steps there and calling out a name. Find out whose, and then make it stop.'],
 seen:'There is ash in your hair. You have crossed the black line.',end:'It was announcing him? Like a servant at a door? Then he is not running, and he is not hiding. He wants us to know he is coming home.',rw:{pt:1}});
for(const q of Q1)q.act=q.act||2;mains.splice(0,mains.length,...['graves','ledger','bell','last','tracks','shard','psalter','spear','hroth','foot','hammer','eye','waker'].map(i=>Q1.find(q=>q.id==i)));const homeOf=w=>{if(w!='joss')for(let i=1;i<4;i++)if((i==1?N_TF:TWF[i]).some(f=>f.who==w))return TNAMES[i];return TOWNNM};const TWF={2:[],3:[]};
