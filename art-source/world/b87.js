/* =====================================================================
   BUILD 150: THE MONSTERS OF ACT TWO, drawn anew. Each is a file of its own
   (a2_*.js, art-source/bosses/act2mobs.py), fetched a place early and let go
   of when he is far away. Until one is there, the old drawing stands in.
   Five ways are kept; the left is the right turned round
   ===================================================================== */
const A2F={},A2W={snow:['trapper','soldier','witch','wolf','antler','troll'],crys:['miner','guard','bat','centipede','shroud','shardback']},A2T={snow:{walker:'trapper',scrapper:'soldier',cimp:'witch',crawler:'wolf',stalker:'antler'},crys:{walker:'miner',scrapper:'guard',cimp:'bat',crawler:'centipede',stalker:'shroud'}},A2N={yeti:'troll',scorp:'shardback'},A2B={mother:'ashmaw',brood:'brood',abbot:'abbot',hroth:'hroth'},
/* how tall beside what the game calls its height, and how far one round of steps takes it */A2Z={trapper:1.06,soldier:1.04,witch:1.08,wolf:1.14,antler:1.14,troll:1.06,miner:1.02,guard:1.14,bat:1.12,centipede:1.06,shroud:1.14,shardback:1.32,ashmaw:1.06,brood:1.0,abbot:1.12,hroth:1.0},A2G={trapper:.62,soldier:.72,witch:.5,wolf:1.0,antler:.74,troll:.66,miner:.64,guard:.66,bat:.6,centipede:.55,shardback:.55,ashmaw:.86,brood:.62,hroth:.72},
A2D=[[0,0],[1,0],[2,0],[3,0],[4,0],[3,1],[2,1],[1,1]];
window.A2ART=(n,d)=>{BMPOF(d.p).then(i=>{const m={};for(const a in d.m)m[a]=d.m[a].map(f=>A2D.map(([k,fl])=>{const r=f[k].slice();if(fl)r.fl=1;return r}));A2F[n]={m,i,ok:1,h:m.walk[0][1][3]};FGI['a2_'+n]=i;if(A2F[n].then)A2F[n].then()}).catch(()=>{delete A2F[n]})};
const a2Get=n=>{if(A2F[n])return;A2F[n]={ok:0};const s=document.createElement('script');s.src='a2_'+n+'.js';s.onload=()=>s.remove();s.onerror=()=>{s.remove();setTimeout(()=>delete A2F[n],9000)};document.head.append(s)},
a2Set=w=>w>=49&&w<=60?'snow':w>=29&&w<=35?'crys':'',a2Boss=w=>({52:'ashmaw',32:'brood',56:'abbot',60:'hroth'})[w];
setInterval(()=>{if(!p||titleOn)return;const w=inTown&&!HOLD?(TNOW==1?49:0):window.ARNW||wave,need=new Set;for(const q of[w,NX(w),PV(w)]){const s=a2Set(q);if(q==w||!a2Set(w)||s==a2Set(w))for(const n of A2W[s]||[])need.add(n);if(a2Boss(q))need.add(a2Boss(q))}if(!inTown)for(const e of en){const n=a2Of(e);if(n)need.add(n)}for(const n of need)if(!A2F[n]){a2Get(n);break}for(const n in A2F)if(A2F[n].ok&&!need.has(n)){const im=A2F[n].i;if(FGI['a2b_'+n])FGI['a2b_'+n]={width:0};setTimeout(()=>im.close?.(),300);delete A2F[n];delete FGI['a2_'+n];delete FGD['a2_'+n]}},450);
/* who is who here: the snow's own five, the crystal's own five, the two beasts and the four bosses */
function a2Of(e){if(e.b||B3[e.type]&&A2B[e.type])return A2B[e.type]||'';if(e.nu)return A2N[e.nu]||'';if(e.lair&&A2B[e.type])return A2B[e.type];const s=MSET=='crys'?'crys':!MSET&&MOBN==1?'snow':'';return s?A2T[s][e.type]||'':''}
const a2Fig=(n,r,X,Y,s,al,sh)=>{if(!r.fl)return figure(n,r,X,Y,s,al,sh);x.save();x.translate(2*X,0);x.scale(-1,1);figure(n,r,X,Y,s,al,sh);x.restore()};
const a2At=(L,v)=>L[Math.max(0,Math.min(L.length-1,Math.round(v)))];
/* ---- the small ones and the two beasts ---- */
{const m0=minion;minion=function(e,X,Y,ht,left,o){const N=!e.b&&a2Of(e),A=N&&A2F[N];if(!A?.ok||e.under>0||e.al)return m0(e,X,Y,ht,left,o);const t=performance.now(),F=A.m,still=e.frz>0,s=ht*A2Z[N]/A.h,n='a2_'+N,im=A.i,fl=N=='shroud',sd=e.seed||0;
if(e.lx==null){e.lx=e.x;e.ly=e.y;e.gone=sd*40;e.vx1=e.vy1=0;e.mt=0}if(t-(e.lt||0)>3){const dx=e.x-e.lx,dy=e.y-e.ly,d=Math.hypot(dx,dy);if(d<60){e.gone+=d;e.vx1+=(dx-e.vx1)*.16;e.vy1+=(dy-e.vy1)*.16;if(d>.12)e.mt=t}e.lx=e.x;e.ly=e.y;e.lt=t}
const vv=Math.hypot(e.vx1,e.vy1);if(e.cast)e.dir=e.cast.up?aim(e):e.cast.a;else if(e.dash)e.dir=Math.atan2(e.dash.vy,e.dash.vx);else if(!e.idle&&D(e,p)<(e.nu?170:150)||e.atk>0)e.dir=aim(e);else if(vv>.22)e.dir=Math.atan2(e.vy1,e.vx1);else if(e.dir==null)e.dir=sd*6.28;if(!still)easeTo(e,'hd',e.dir,e.cast?14:e.atk>0?16:8);
let R,dx=0,dy=0,sy=1,up=0;/* the two most blended pictures are passed over, so a blow snaps */const hd=e.hd??1.57,K=F.atk,at=K.map((f,i)=>K[i==4?5:i==9?8:i==10?11:i]),E=at.length-1;
if(still)R=F.walk[0];else if(e.dash)R=at[6];
else if(e.cast){const c=e.cast,G=c.A;if(!c.done){const u=c.w?Math.min(1,c.t/c.w):1;R=a2At(at,u<.9?3*Math.min(1,u/.45):3+2*(u-.9)/.1);dx=-Math.cos(c.a)*5*u+(u>.6?Math.sin(t/22)*1.2:0);dy=-Math.sin(c.a)*3*u}else{const u=G.r?(c.t-c.w)/G.r:1,q=Math.max(0,1-u);R=a2At(at,u<.35?5+2*u/.35:7+(E-7)*(u-.35)/.65);dx=Math.cos(c.a)*ht*.1*q;dy=Math.sin(c.a)*ht*.07*q}}
else if(e.atk>0){const u=1-Math.min(1,e.atk/.4),q=Math.sin(Math.PI*Math.max(0,Math.min(1,(u-.15)/.85)));R=a2At(at,u<.22?1+2*u/.22:u<.34?3+2*(u-.22)/.12:u<.62?5+2*(u-.34)/.28:7+(E-7)*(u-.62)/.38);dx=Math.cos(hd)*q*ht*.16;dy=Math.sin(hd)*q*ht*.1}
else if(fl)R=F.walk[Math.floor(t/(t-e.mt<140?66:105)+sd*16)&15];
else if(t-e.mt<140)R=F.walk[Math.floor(e.gone/(ht*A2G[N])*16)&15];
else{R=F.atk[0];sy=1+.013*Math.sin(t/430+sd*9)}
if(e.hurt>0&&!still)dx+=Math.sin(t/18)*1.5;if(fl&&!still)up=8+4*Math.sin(t/420+sd*9);
const r=R[sideOf(hd,8)],px=X+dx,py=Y+dy;x.save();if(sy!=1){x.translate(0,py);x.scale(1,sy);x.translate(0,-py)}a2Fig(n,r,px,py-up,s,fl&&!still?.92:1,fl?.22:.38);
const over=(a,c)=>{x.save();if(r.fl){x.translate(2*px,0);x.scale(-1,1)}x.globalAlpha=a;if(c){x.globalCompositeOperation=c;x.drawImage(im,r[0],r[1],r[2],r[3],px-r[4]*s,py-up-r[5]*s,r[2]*s,r[3]*s)}else x.drawImage(whitePart(im,r),0,0,r[2],r[3],px-r[4]*s,py-up-r[5]*s,r[2]*s,r[3]*s);x.restore()};
if(still)over(.34,'lighter');if(e.cast&&!e.cast.done&&e.cast.w>.4&&!still)over(.18*Math.min(1,e.cast.t/e.cast.w),'lighter');if(e.hurt>.07&&!(e.flAt&&t-e.flAt>90&&t-e.flAt<420)){if(!e.flAt||t-e.flAt>420)e.flAt=t;over(.42)}x.restore()};
const d0=die;die=function(e){const N=!e.b&&a2Of(e),n=corpses.length;d0(e);if(N)for(let i=Math.max(0,Math.min(n,corpses.length)-1);i<corpses.length;i++){const c=corpses[i];if(c&&!c.a2&&c.type==e.type&&Math.hypot(c.x-e.x,c.y-e.y)<2){c.a2=N;if(c.hd==null)c.hd=e.hd??aim(e)}}};
const f0=fallen;fallen=function(c){const A=c.a2&&A2F[c.a2];if(!A?.ok)return f0(c);const u=12-c.t,a=c.hd??(c.left?0:3.1),sl=Math.min(1,u*3.4),back=(1-(1-sl)**2)*c.ht*.14,L=A.m.die,r=a2At(L,u/.52*(L.length-1))[sideOf(a,8)];a2Fig('a2_'+c.a2,r,c.x-Math.cos(a)*back,c.y+c.s*.8-Math.sin(a)*back*.7,c.ht*A2Z[c.a2]/A.h,Math.min(c.a2=='shroud'?.85:.96,c.t/3),u<.3?.25:.06)}}
/* ---- the bosses keep the game's own way of moving them; only the drawings are handed to it ---- */
{const b0=b3Draw;b3Draw=function(n,r,X,Y,s,o){if(!r.fl)return b0(n,r,X,Y,s,o);x.save();x.translate(2*X,0);x.scale(-1,1);try{b0(n,r,X,Y,s,o)}finally{x.restore()}};
const OLD={},wear2=k=>{const N=A2B[k],A=A2F[N],n='a2b_'+N;if(!A?.ok){if(B3[k]==n)B3[k]=OLD[k];return 0}if(B3[k]!=n){OLD[k]=B3[k];B3[k]=n}if(FGI[n]!=A.i){FGI[n]=A.i;const g=A.m.walk[0];FG[n]={[k+'_idle']:[g,g,g,g],[k+'_walk']:Array(8).fill(g),[k+'_atk']:[g,g,g],[k+'_call']:[g],[k+'_die']:[g,g]};A.g=g;try{const c=MS[k],r=g[1];if(c?.getContext){c.width=r[2];c.height=r[3];c.getContext('2d').drawImage(A.i,r[0],r[1],r[2],r[3],0,0,r[2],r[3])}}catch(e){}}return A},Z0={...B3Z};
/* the game sizes a boss by his first picture, so that picture never changes height while he moves */
const m0=monB;monB=function(e,X,Y,ht,left,o){const k=e.type,A=A2B[k]&&wear2(k);if(!A){if(A2B[k])B3Z[k]=Z0[k];return m0(e,X,Y,ht,left,o)}B3Z[k]=A2Z[A2B[k]];const t=performance.now(),F=FG[B3[k]],L=A.m,m=e.mv,E=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u)},fl=k=='abbot',sd=e.seed||0;
if(!(e.frz>0)){const W=fl?L.walk[Math.floor(t/70+sd*16)&15]:e.dash||m&&m.t>=m.w?L.walk[Math.floor(t/26)&15]:L.walk[Math.floor((e.gone||0)/(ht*A2G[A2B[k]])*16)&15];F[k+'_walk'].fill(W);const I=fl?L.walk[Math.floor(t/120+sd*16)&15]:L.atk[0];F[k+'_idle'].fill(I);if(!fl)o={...o,sy:(o?.sy||1)*(1+.012*Math.sin(t/480+sd*9))};
if(m){const q=Math.min(1,m.t/m.w),s=(m.t-m.w)/.42,go=1-.07/m.w,N=L.atk.length-1,C=L.call.length-1;const a=m.pose=='rush'?7*E(q/.7):s<0?q<go?7*E(q/(.72*go)):7+2*(q-go)/(1-go):s<.4?9+3*s/.4:12+(N-12)*E((s-.4)/.85),c=m.pose=='jump'?6:s<0?q<.55?5*E(q/.55):5+(t/60%8):s<.35?13:13+(C-13)*E((s-.35)/.6);
F[k+'_atk'].fill(a2At(L.atk,(a=>a==7?6:a==8?9:a)(Math.round(a))));F[k+'_call'][0]=a2At(L.call,c)}else F[k+'_atk'].fill(L.atk[0])}
/* one height for all his pictures */const h=A.h,g=F[k+'_idle'];B3Z[k]=A2Z[A2B[k]]*g[0][1][3]/h;try{return m0(e,X,Y,ht,left,o)}finally{B3Z[k]=A2Z[A2B[k]]}};
const f0=fallen;fallen=function(c){const k=c.type,A=!c.a2&&A2B[k]&&(c.b||c.b==null)&&wear2(k);if(!A)return f0(c);const F=FG[B3[k]],g=F[k+'_idle'];F[k+'_die'][0]=F[k+'_die'][1]=a2At(A.m.die,(12-c.t)/.95*(A.m.die.length-1));B3Z[k]=A2Z[A2B[k]]*g[0][1][3]/A.h;try{return f0(c)}finally{B3Z[k]=A2Z[A2B[k]]}}}
Object.assign(MTH.crys.n,{walker:'a Crystal Miner',scrapper:'a Headless Guard',cimp:'a Cave Bat',crawler:'a Shellback Centipede',stalker:'a Mirror Shroud'});
{const m0=mobSkin;mobSkin=function(){const a=MOBN;m0();if(MOBN==1&&a!=1)Object.assign(FOE,{walker:'a Frozen Trapper',scrapper:'a Dead Soldier',cimp:'a Snow Witch',stalker:'an Antlered Stalker'})}}
