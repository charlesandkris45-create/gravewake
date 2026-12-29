/* =====================================================================
   ACTS TWO AND THREE: six lands more, each with its own set of pieces.
   A land's pictures come in when he is near it and go when he has left
   ===================================================================== */
const RMETA=/*RMETA*/{}/*END*/,RKS={},RSP={},RNAME={winter:1,waste:1,ruins:1,crystal:1,abbey:1,forge:1},ROF=w=>w>=49&&w<=52?'winter':w>=57&&w<=59?'waste':w>=20&&w<=24?'ruins':w>=29&&w<=33?'crystal':w>=53&&w<=56?'abbey':w>=25&&w<=27?'forge':'';
for(const r in RMETA)for(const k in RMETA[r].m)if(!/^(crystal|abbey|forge)$/.test(r)){RSP[k]=r;KITD.z[k]=RMETA[r].z[k]}
const RWAIT={};window.RKIT=(r,d)=>{const K={im:new Image(),t:{}};K.im.src=d.p;for(const k in d.t){K.t[k]=new Image();K.t[k].src=d.t[k]}Promise.all([K.im,...Object.values(K.t)].map(i=>i.decode().catch(()=>{}))).then(()=>{RKS[r]=K;const q=RWAIT[r]||[];delete RWAIT[r];q.forEach(f=>f())})};
const rNeed=(r,f)=>{if(!r||RKS[r])return f&&f();if(RWAIT[r]){f&&RWAIT[r].push(f);return}RWAIT[r]=f?[f]:[];const go=()=>{const s=document.createElement('script');s.src='kit_'+r+'.js';s.onload=()=>s.remove();s.onerror=()=>{s.remove();setTimeout(go,4000)};document.head.append(s)};go()},rAll=(L,f)=>{L=[...new Set(L.filter(Boolean))].filter(r=>!RKS[r]);let n=L.length;if(!n)return f();L.forEach(r=>rNeed(r,()=>{if(!--n)f()}))};window.LRNEED=rAll;window.LRROF=ROF;
const RIMG=r=>RKS[r]?.im||NIL0,NIL0=document.createElement('canvas');NIL0.width=NIL0.height=1;
/* outdoors: what the sections hold */
const RG={
 winter:{lamp:'lampW',tree:a=>a<.42?'pineW1':a<.66?'pineW2':a<.8?'deadW1':a<.88?'deadW2':'pineW1',low:['bushW1','bushW1','rockW1','rockW2','bushW1'],edge:['bushW1','rockW2','logW','bushW1'],side:['logW','rockW2'],trail:[[['chest',0,-20],['rockW2',-90,-60]],[['sledW',30,-60]],[['peltW',10,-70],['logW',-110,10]],[['xsW',-60,-50],['xsW',40,-60],['boneW',-10,20]],[['deadW2',0,-50]],[['trapW',-20,-30],['boneW',70,10]]],
  ts:{gr:.7,mo:.62,di:.6,st:.3},q:[206,212,226],lit:'#8a5a2c',mask:(n1,n2,n3,e,d)=>[(n1-.42)*3.4-Math.max(0,e-190)/260,(120-e)/28,(44-e-(n3-.5)*260)/18]},
 waste:{lamp:'flagX',nolit:1,sparse:1,tree:(a,d)=>d<120?(a<.34?'rockX4':a<.52?'rockX2':a<.66?'spireX':a<.8?'rockX3':'bushX1'):a<.3?'rockX4':a<.5?'spireX':a<.6?'bushX1':a<.7?'rockX2':'',low:['bushX1','rockX3','rockX2','bushX1','spearX'],edge:['bushX1','boneX','bushX1','rockX3'],side:['spearX','shieldX'],trail:[[['chest',0,-20],['cairnX',-90,-60]],[['wagonX',30,-60]],[['deadX',10,-60],['swordX',-90,-20]],[['horseX',-10,-40]],[['boneX',-60,-30],['spearX',60,-50]]],
  ts:{gr:.7,mo:.6,di:.62,st:.3},q:[204,214,234],lit:'#5a6a8a',mask:(n1,n2,n3,e,d)=>[(n1-.55)*4,(86-e)/20,(n3-.56)*7-Math.max(0,110-e)/60]},
 ruins:{lamp:'lampR',sparse:1,tree:(a,d)=>d<150?(a<.30?'rockR4':a<.42?'rockR1':a<.56?'wallR':a<.72?'deadR1':a<.84?'houseR':'rockR2'):a<.24?'rockR4':a<.38?'houseR':a<.52?'deadR1':a<.6?'rockR2':'',low:['rockR1','beamR','rockR2','barrelR','boneR'],edge:['beamR','boneR','rockR1','barrelR'],side:['wallR','cartR'],trail:[[['chest',0,-20],['beamR',-90,-60]],[['cartR',30,-60]],[['stallR',10,-70],['barrelR',-120,10]],[['ashR',-10,-50]],[['statR',0,-60]],[['fireR',10,-20],['beamR',-90,-30]]],
  ts:{gr:.6,mo:.6,di:.4,st:.62},q:[214,200,196],lit:'#9a4a1c',mask:(n1,n2,n3,e,d)=>[(n1-.60)*6-Math.max(0,150-e)/50,(122-e)/22,(n3-.50)*9-Math.max(0,165-d)/40]}};
const RKIND={
 /* winterwood */wcabin:{n:'The Trapper\u2019s Cabin',clear:[[0,0,490]],props:[['houseW',-.02,-.24],['peltW',.34,-.10],['logW',-.3,.04],['fireW',.14,.16],['sledW',-.3,.24]]},
 wden:{n:'A Wolf Den',clear:[[0,0,470]],props:[['denW',0,-.26],['boneW',-.2,.04],['boneW',.22,.12],['boneW',.02,.24],['rockW1',.36,-.1]]},
 wcamp:{n:'A Cold Camp',clear:[[0,0,480]],props:[['fireW',0,.02],['peltW',-.26,-.22],['sledW',.28,-.18],['logW',.22,.18],['logW',-.24,.16]]},
 wtraps:{n:'The Trapline',clear:[[0,0,470]],props:[['trapW',-.24,-.12],['trapW',.2,.04],['trapW',-.08,.24],['peltW',.3,-.24],['boneW',.05,-.1],['peltW',-.32,-.3]]},
 wsnap:{n:'The Snapped Pines',clear:[[0,0,480]],props:[['deadW2',-.28,-.2],['deadW2',.28,-.1],['deadW2',-.06,-.36],['logW',.1,.2],['logW',-.26,.2]]},
 wgraves:{n:'The Travelers\u2019 Graves',clear:[[0,0,470]],props:[['xsW',-.3,-.2],['xsW',-.14,-.24],['xsW',.02,-.26],['xsW',.18,-.24],['xsW',.34,-.2],['xsW',-.2,.02],['xsW',.22,.02],['lampW',0,-.02]]},
 warch:{n:'The Old Way Arch',clear:[[0,0,470]],props:[['archW',0,-.3],['rockW1',-.32,-.12],['rockW2',.3,-.08],['xsW',.26,.2]]},
 wclear:{n:'The White Clearing',clear:[[0,0,520]],props:[['rockW1',-.34,.18],['deadW1',.3,-.2],['logW',-.2,-.3]]},
 wdead:{n:'The End of the Trail',clear:[[0,0,390]],props:[['deadW2',.12,-.22],['chest',0,-.04],['rockW2',-.2,.14]]},
 /* the waste */xribs:{n:'The Great Ribs',clear:[[0,0,540]],props:[['ribsX',-.06,-.22],['boneX',.24,.02],['boneX',-.26,.16],['skullX',.36,-.24]]},
 xskull:{n:'The Beast\u2019s Skull',clear:[[0,0,500]],props:[['skullX',0,-.2],['boneX',-.26,.06],['spearX',.28,-.02],['spearX',-.3,-.2]]},
 xtower:{n:'The Last Watchtower',clear:[[0,0,500]],props:[['towerX',0,-.22],['wagonX',.32,.02],['shieldX',-.26,.04],['flagX',-.3,-.2],['deadX',.12,.18]]},
 xrune:{n:'The Rune Stones',clear:[[0,0,500]],props:[['runeX',0,-.34],['runeX',-.28,-.14],['runeX',.28,-.14],['runeX',-.2,.2],['runeX',.2,.2]]},
 xspears:{n:'The Field of Spears',clear:[[0,0,510]],props:[['spearX',-.3,-.22],['spearX',-.08,-.32],['spearX',.18,-.26],['spearX',.34,-.06],['shieldX',-.24,.08],['deadX',.22,.16],['flagX',.02,-.12],['swordX',-.1,.26]]},
 xfallen:{n:'The Fallen Company',clear:[[0,0,490]],props:[['deadX',-.26,-.14],['deadX',.26,-.2],['horseX',.08,.12],['wagonX',-.06,-.32],['shieldX',.32,.12],['swordX',-.3,.2]]},
 xcairns:{n:'The Cairns',clear:[[0,0,480]],props:[['cairnX',-.26,-.2],['cairnX',.04,-.3],['cairnX',.3,-.12],['cairnX',-.2,.18],['swordX',.16,.12]]},
 xspires:{n:'The Ice Teeth',clear:[[0,0,490]],props:[['spireX',-.28,-.24],['spireX',.3,-.2],['rockX3',.06,-.32],['rockX3',-.3,.14],['rockX3',.28,.2]]},
 xdead:{n:'The End of the Trail',clear:[[0,0,390]],props:[['rockX4',.18,-.26],['chest',0,-.04],['cairnX',-.2,.1]]},
 /* the burning town */rsquare:{n:'The Dead Square',clear:[[0,0,530]],props:[['wellR',0,.02],['stallR',-.3,-.2],['stallR',.3,-.2],['cartR',.28,.16],['barrelR',-.3,.14]]},
 rhouse:{n:'A Burning House',clear:[[0,0,490]],props:[['houseR',-.02,-.26],['beamR',-.28,.02],['barrelR',.3,-.02],['cartR',.24,.18]]},
 rmarket:{n:'The Merchants\u2019 Row',clear:[[0,0,510]],props:[['stallR',-.3,-.24],['stallR',.02,-.3],['stallR',.32,-.2],['barrelR',-.3,.08],['cartR',.3,.14],['ashR',-.04,.2]]},
 rashes:{n:'The People of Ash',clear:[[0,0,480]],props:[['ashR',-.24,-.18],['ashR',.24,-.12],['ashR',-.02,.16],['statR',0,-.36],['boneR',.3,.16]]},
 rstatue:{n:'The Weeping Knight',clear:[[0,0,480]],props:[['statR',0,-.24],['wallR',-.32,-.2],['wallR',.32,-.2],['fireR',-.2,.12],['fireR',.2,.12]]},
 rarch:{n:'The Fallen Quarter',clear:[[0,0,490]],props:[['archR',0,-.32],['wallR',-.34,-.16],['wallR',.34,-.16],['beamR',-.16,.18],['boneR',.2,.14]]},
 rsteps:{n:'The Broken Steps',clear:[[0,0,480]],props:[['stepR',0,-.26],['statR',-.32,-.14],['rockR2',.3,-.08],['boneR',.1,.18]]},
 rwell:{n:'The Boiling Well',clear:[[0,0,460]],props:[['wellR',0,-.16],['deadR1',-.3,-.24],['barrelR',.26,-.08],['rockR2',.28,.18]]},
 rdead:{n:'The End of the Street',clear:[[0,0,390]],props:[['wallR',.02,-.28],['chest',0,-.04],['beamR',-.2,.14]]}};
for(const k in RKIND)KIND[k]=RKIND[k];Object.assign(NM,Object.fromEntries(Object.entries(RKIND).map(([k,v])=>[k,v.n])));
Object.assign(SET,{49:['warch',['wcamp','wcabin','wclear','wgraves','wsnap','wtraps']],50:['wsnap',['wcabin','wclear','wden','wcamp','wgraves','wtraps']],51:['wtraps',['wcabin','wden','wcamp','wclear','wsnap','wgraves']],52:['wden',['wtraps','wclear','wsnap','wcabin','wcamp']],
57:['xtower',['xcairns','xspires','xfallen','xrune','xribs','xspears']],58:['xspears',['xfallen','xcairns','xskull','xrune','xtower','xspires']],59:['xribs',['xskull','xspires','xspears','xfallen','xcairns','xrune']],
20:['rarch',['rhouse','rwell','rashes','rstatue','rmarket']],21:['rhouse',['rashes','rmarket','rwell','rsquare','rstatue']],22:['rmarket',['rsquare','rhouse','rstatue','rashes','rwell']],23:['rsquare',['rstatue','rsteps','rmarket','rhouse','rashes']],24:['rstatue',['rsteps','rarch','rhouse','rashes','rwell']]});
CHN.push([49,50,51,52],[57,58,59],[20,21,22,23,24],[29,30,32],[33],[53,54,55,56],[25,26,27]);
/* the way out of the last of each: what stands there, how far down, half its width, how deep */
Object.assign(ENDW,{52:['denW',400,250,210,1.62],59:['tusk',330,190,110,1],24:['stepR',420,190,150,1.5]});
const RSTART={49:'',57:'',20:'archR'};

let TICK9=0;function* kwait(r){let k=TICK9,t=performance.now();while(!RKS[r]){yield;if(TICK9!=k){k=TICK9;t=performance.now()}else if(performance.now()-t>90)break}}
