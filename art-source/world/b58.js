
/* =====================================================================
   BUILD 58: every act has monsters of its own. The same five, as the crystal,
   the fire, the abyss and hell made them. Each set is a file of its own,
   fetched when he comes near and let go of when he is far away
   ===================================================================== */
const MTH={crys:{w:[29,35],c:'#7ad8ff',n:{walker:'a Crystal Husk',scrapper:'a Shard Reaper',cimp:'a Glass Imp',crawler:'a Geode Spider',stalker:'a Prism Wraith'}},burn:{w:[20,28],c:'#ff7a30',n:{walker:'a Cinder Walker',scrapper:'an Ashbone Reaper',cimp:'an Ember Imp',crawler:'a Magma Spider',stalker:'a Smoke Wraith'}},void:{w:[36,42],c:'#c05aff',n:{walker:'a Watcher\u2019s Husk',scrapper:'a Hollow Bone',cimp:'a Deep Imp',crawler:'an Eye Crawler',stalker:'a Deep Stalker'}},hell:{w:[43,47],c:'#ff5a2a',n:{walker:'a Damned One',scrapper:'a Horned Legionnaire',cimp:'a Pit Fiend',crawler:'a Hell Spider',stalker:'a Tormentor'}}};
let MSET='';const MGOT={},mthOf=w=>Object.keys(MTH).find(k=>w>=MTH[k].w[0]&&w<=MTH[k].w[1])||(w==61?'hell':'');
window.MOBSET=(k,d)=>{const i=IM(d.p);i.decode().then(()=>{MGOT[k]={m:d.m,i,ok:1}}).catch(()=>{delete MGOT[k]})};
function mthLoad(k){if(!k||MGOT[k])return;MGOT[k]={ok:0};const s=document.createElement('script');s.src='mob_'+k+'.js';s.onload=()=>s.remove();s.onerror=()=>{s.remove();delete MGOT[k]};document.head.append(s)}
setInterval(()=>{if(!p||titleOn)return;const w=inTown&&!HOLD?0:wave,A=mthOf(w),B=mthOf(NX(w)),C=mthOf(PV(w));if(w){mthLoad(A);if(!A||MGOT[A]?.ok)mthLoad(B||mthOf(NX(NX(w))))}for(const k in MGOT)if(MGOT[k].ok&&k!=MSET&&w&&![A,B,C,mthOf(NX(NX(w)))].includes(k))delete MGOT[k]},900);
{const m0=mobSkin;mobSkin=function(){const k=inTown||practice||cold60(wave)?'':mthOf(wave),want=k&&MGOT[k]?.ok?k:'';if(want!=MSET){MSET=want;MOBN=-1}if(!want)return m0();if(MOBN==want)return;MOBN=want;const g=MGOT[want];FG.mob=g.m;FGI.mob=g.i;for(const q in MOBPX)delete MOBPX[q];/* spikes and horns do not make him a smaller man */for(const q of MOBS)MOBPX[q]=MOB1[q+'_idle'][0][1][3];MOBSTEP.crawler=.1;delete FGD.mob;Object.assign(FOE,MTH[want].n);Object.assign(BITE,BITE1)}}
/* what burns, burns; what is glass, breaks */
{const f0=foes;foes=function(){f0();if(!MSET||!SKR())return;const t=performance.now();if(MSET=='burn')for(const e of en){if(e.b||e.nu||e.type=='crawler'||!(e.hp>0)||e.idle||e.inv>0||e.wait2>0||Math.abs(e.x-p.x)>620||Math.abs(e.y-p.y)>420)continue;const s=e.seed*9||1,Y=e.y+e.s*.8-e.ht*(e.type=='crawler'?.62:.84);flamePic(e.x-Math.cos(e.hd||0)*4,Y+7,e.ht*.40+3*Math.sin(t/80+s),s,.85)}}}
{const h0=hit;hit=function(e,d){const a=e.hp;h0(e,d);if(!MSET||a<=0||e.hp>0||e.b||!SKR())return;if(MSET=='burn')anim('mblast',{x:e.x,y:e.y-e.ht*.3,w:74,d:.45});else if(MSET=='crys'){zpuff(2,e.x,e.y,.8);for(let i=0;i<7;i++)burst({x:e.x,y:e.y-e.ht*.4},i%2?'#dff6ff':'#7ad8ff',1,190)}else zpuff(MSET=='void'?4:0,e.x,e.y,.75)}}
