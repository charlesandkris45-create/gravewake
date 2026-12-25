
/* =====================================================================
   BUILD 65: the burning lands and hell stand in real stone. The pictures
   are modelled (art-source/world/scenery) and take the places of the old
   ones; the lava is a crust with fire under it
   ===================================================================== */
const SCN={};let SCI=null;
window.SCENE=d=>{const lv=IM(d.lava),gr=IM(d.grime);Promise.all([lv.decode(),gr.decode()]).then(()=>{LAVP=lv;GRIME=gr;if(RM)RM.lava=null}).catch(()=>0);const i=IM(d.p);i.decode().then(()=>{i.zk=1/d.k;for(const k in d.m){SCN[k]=[i,d.m[k]];delete PSH[k]}SCI=i;for(const o of RM?.props||[])hookSwap(o)}).catch(()=>0)};
{const s0=sprOf;sprOf=k=>SCN[k]||s0(k)}
setTimeout(()=>{const s=document.createElement('script');s.src='scene.js';document.head.append(s)},1100);
/* the Field of Hooks has hooks in it */
const hookSwap=o=>{if(!SCN.z_hook||wave!=44||o.wall||o.hk)return;o.hk=1;const n=Math.abs(Math.floor(o.x*7+o.y*13))%100;if(/^h_st/.test(o.k)&&n<62||o.k=='z_erb'||o.k=='z_es2'&&n<20||o.k=='z_esp'&&n<50){o.k=n%4?'z_hook':'z_ecg';o.z=(o.z||1)*(/^h_st/.test(o.k)?1:1.05)}};
{const g0=ground;let W0=null;ground=function(){if(wave==44&&RM?.props&&W0!=RM&&SCN.z_hook){W0=RM;for(const o of RM.props)hookSwap(o)}g0()}}
/* black crust, broken into plates of every size (scenery/bake.js paints it); the old lava until it has loaded */
let LAVP=null,GRIME=null;{const l0=lavaTile;lavaTile=function(){if(!LAVP)return l0();if(hellCut.lavaS)return hellCut.lava;const N=320,q=document.createElement('canvas'),c=document.createElement('canvas');q.width=q.height=N;q.getContext('2d').drawImage(LAVP,0,0);c.width=c.height=N*2;const h=c.getContext('2d');h.imageSmoothingEnabled=false;h.drawImage(q,0,0,N*2,N*2);hellCut.lavaS=q;return hellCut.lava=c}}
/* the ground of those lands: the same earth, but walked on, burnt and split. One big patch of wear laid over the small tiles so nobody sees them repeat */
{const p0=patOf,memo={};patOf=function(g,k){if(!GRIME)return p0(g,k);if(k=='z_vlv'||k=='z_elv'){lavaTile();return g.createPattern(hellCut.lavaS,'repeat')}if(!/^z_(v|e|f)(g\d|tr|pt|st)/.test(k))return p0(g,k);if(!memo[k]){const c=document.createElement('canvas');c.width=c.height=512;const q=c.getContext('2d');q.fillStyle=p0(q,k);q.fillRect(0,0,512,512);q.globalCompositeOperation='multiply';q.drawImage(GRIME,0,0);q.globalCompositeOperation='destination-in';q.fillStyle=p0(q,k);q.fillRect(0,0,512,512);q.globalCompositeOperation='source-over';memo[k]=c}return g.createPattern(memo[k],'repeat')}}
