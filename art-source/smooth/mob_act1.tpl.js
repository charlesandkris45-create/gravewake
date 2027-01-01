/* ACT 1's FIVE REGULAR MONSTERS: Skeleton, Bone Scrapper, Red Imp, Venom Spider, Shadow Stalker.
   8 pictures standing, 16 walking, 21 for a blow, 11 falling, each seen from eight sides (art-source/smooth). Load this after index.html's own
   script. Timing, reach, damage and size are unchanged, and the burning, crystal, hell, void and frost sets are left alone. */
(()=>{const A=@MAP@,PX={"walker": 124, "scrapper": 114, "cimp": 105, "crawler": 91, "stalker": 112},P=@IMG@;
/* a sheet of his own for each, made ready one after the other: a phone stumbles over one big picture */
(async()=>{const K=['walker','scrapper','cimp','crawler','stalker'],at=(a,v)=>a[Math.max(0,Math.min(a.length-1,v|0))],S={},N={},rest=ms=>new Promise(r=>setTimeout(r,ms));
const KEEP={};for(const k of K){const im=new Image();im.src=P[k];try{KEEP[k]=blobOf(P[k])}catch(e){}delete P[k];try{await im.decode()}catch(e){if(!im.width)return}const d=halfDark(im);await rest(60);let I=im,D=d;try{I=await createImageBitmap(im);D=await createImageBitmap(d);d.width=1;im.src=''}catch(e){I=im;D=d}S[k]={I,D};await rest(60)}
for(const k of K){N[k+'_idle']=Array(2).fill(A[k+'_idle'][0]);N[k+'_walk']=Array(8).fill(A[k+'_walk'][0]);N[k+'_atk']=Array(3).fill(A[k+'_atk'][0]);N[k+'_die']=[A[k+'_die'][3],A[k+'_die'].at(-1)]}
/* shown to the phone once before they are needed */
for(const k of K){try{x.save();x.globalAlpha=.004;x.drawImage(S[k].I,0,0,2,2,0,0,1,1);x.drawImage(S[k].D,0,0,2,2,0,0,1,1);x.restore()}catch(e){}await rest(50)}
const swap=()=>{if(FG.mob!==MOB1)return;FG.mob=N;FGI.mob=S.walker.I;for(const k in MOBPX)delete MOBPX[k];Object.assign(MOBPX,PX);MOBSTEP.crawler=.07;FGD.mob=S.walker.D},his=(k,f)=>{if(!S[k].I.width)A1REST(0);const a=FGI.mob,b=FGD.mob;FGI.mob=S[k].I;FGD.mob=S[k].D;try{return f()}finally{FGI.mob=a;FGD.mob=b}};
/* the raised dead are drawn elsewhere: a frame always goes back to the sheet it is in */
const OWN=new Map();for(const k of K){FGI['a1_'+k]=S[k].I;FGD['a1_'+k]=S[k].D;for(const m of['idle','walk','atk','die'])for(const f of A[k+'_'+m])for(const r of f)OWN.set(r,'a1_'+k)}
/* away from Act 1 all but the skeleton (he can be raised anywhere) are let go of; if one is asked for after all, he comes back */
let away=0,busy=0;window.A1REST=async v=>{if(busy||v==away||!window.createImageBitmap||Object.keys(KEEP).length<5)return;busy=1;try{if(v){if(FGI.mob&&FG.mob===N&&!inTown)return;away=1;for(const k of K)if(k!='walker'&&S[k].I.close){const o=S[k];S[k]={I:{width:0},D:{width:0}};FGI['a1_'+k]=S[k].I;FGD['a1_'+k]=S[k].D;o.I.close();o.D.close?.()}}else{for(const k of K)if(!S[k].I.width){const I=await createImageBitmap(KEEP[k]);await rest(60);const D=await createImageBitmap(I,{resizeWidth:Math.ceil(I.width/2),resizeHeight:Math.ceil(I.height/2)}),c=document.createElement('canvas');c.width=D.width;c.height=D.height;const g=c.getContext('2d');g.drawImage(D,0,0);D.close();g.globalCompositeOperation='source-in';g.fillStyle='#04050a';g.fillRect(0,0,c.width,c.height);const DD=await createImageBitmap(c);c.width=1;S[k]={I,D:DD};FGI['a1_'+k]=I;FGD['a1_'+k]=DD;warm2(I);warm2(DD);await rest(60)}away=0}}catch(e){}finally{busy=0}};
const g0=figure;figure=function(n,r,...a){return g0(n=='mob'&&OWN.get(r)||n,r,...a)};const c0=tintCut;tintCut=function(n,r,...a){return c0(n=='mob'&&OWN.get(r)||n,r,...a)};
const s0=mobSkin;mobSkin=function(...a){const r=s0(...a);swap();return r};
/* when each of the six drawings of a blow has its turn. These are the times they always had; the pictures in between fill the way */
const TU=[0,.15,.3,.44,.62,.82,1.02],blow=u=>{let i=0;while(i<5&&u>=TU[i+1])i++;return Math.min(20,Math.floor((i+(u-TU[i])/(TU[i+1]-TU[i]))*4))};
const m0=minion;minion=function(e,X,Y,ht,left,o){const k=e.type;if(FG.mob!==N||!N[k+'_idle'])return m0(e,X,Y,ht,left,o);const t=performance.now(),still=e.frz>0,I=A[k+'_idle'],W=A[k+'_walk'];N[k+'_idle'].fill(I[still?0:Math.floor(t/95+(e.seed||0)*16)%8]);
N[k+'_walk'].fill(W[Math.floor((e.gone||0)/(ht*MOBSTEP[k])*2)%16]);if(e.atk>0)N[k+'_atk'].fill(A[k+'_atk'][blow(1-Math.min(1,e.atk/.4))]);return his(k,()=>m0(e,X,Y,ht,left,o))};
const f0=fallen;fallen=function(c){const k=c.type;if(FG.mob!==N||!N[k+'_die'])return f0(c);N[k+'_die'].fill(at(A[k+'_die'],(12-c.t)/.049));return his(k,()=>f0(c))}})()})();
