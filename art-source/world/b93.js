/* =====================================================================
   BUILD 158: the Lantern Road is drawn smooth, and the Barbarian is a
   trial of the same smooth, higher picture. The old Barbarian sheets
   stay in the game and can be switched back with BARHI=0.
   Town, and the other heroes, are left as they were.
   ===================================================================== */
(function(){
const FAST=()=>OPT.pic=='fast';
const ROAD=()=>RM?.wood&&wave<=WOODS;
window.BARHI=1;
function soften(src,scale){
  const c=document.createElement('canvas');
  c.width=Math.max(1,Math.round((src.width||0)*scale));
  c.height=Math.max(1,Math.round((src.height||0)*scale));
  const g=c.getContext('2d');
  g.imageSmoothingEnabled=true;g.imageSmoothingQuality='medium';
  g.drawImage(src,0,0,c.width,c.height);
  c._soft=1;return c;
}
function liftBg(){
  if(FAST()||!ROAD()||RM.job||!RM.bg||!RM.bg.width||RM.bg._soft)return;
  RM.bg=soften(RM.bg,2);
}
{const r0=room;room=function(){liftBg();r0()}}
/* trees, rocks and the small wood drawings, each cut once and kept */
const CUT=new Map(),IDS=new WeakMap();let nid=1;
function sid(im){let n=IDS.get(im);if(!n)IDS.set(im,n=nid++);return n}
function cutHi(im,a,b,w,h){
  const k=sid(im)+':'+a+','+b+','+w+','+h;let c=CUT.get(k);if(c)return c;
  c=document.createElement('canvas');c.width=Math.max(1,Math.round(w*2));c.height=Math.max(1,Math.round(h*2));
  const g=c.getContext('2d');g.imageSmoothingEnabled=true;g.imageSmoothingQuality='medium';
  g.drawImage(im,a,b,w,h,0,0,c.width,c.height);CUT.set(k,c);return c;
}
{const p0=prop;prop=function(o){
  if(FAST()||!ROAD())return p0(o);
  const[im,[a,b,w,h]]=sprOf(o.k);if(!im.width)return;
  const hi=cutHi(im,a,b,w,h),W=w*WZ*o.z*(im.zk||1),H=h*WZ*o.z*(im.zk||1),T=o.y-H;let to=1;
  if(H>85&&!o.wall){const pad=o.al<.95?16:4,hides=(q,ht)=>Math.abs(q.x-o.x)<W/2+pad&&q.y+12<o.y&&q.y>T+ht*.25-pad;if(hides(p,68))to=.38;else for(const e of en)if(D(e,p)<520&&hides(e,e.ht)){to=.55;break}}
  const now=RM.tick||0;if(o.al==null||now-o.seen>400)o.al=to;else o.al+=(to-o.al)*Math.min(1,(now-o.seen)/130);  o.seen=now;x.globalAlpha=o.al;
  const X=Math.round(o.x-W/2),Y=Math.round(T+9),lean=o.wall||!p?0:Math.max(-.15,Math.min(.15,(o.x-p.x)*.00026));
  x.save();if(o.dy)x.translate(0,o.dy);if(Math.abs(lean)>=.004){x.translate(o.x,o.y);x.transform(1,0,-lean,1,0,0);x.translate(-o.x,-o.y)}
  if(o.f){x.save();x.translate(Math.round(o.x),0);x.scale(-1,1);x.drawImage(hi,0,0,hi.width,hi.height,-Math.round(W/2),Y,W,H);x.restore()}
  else x.drawImage(hi,0,0,hi.width,hi.height,X,Y,W,H);
  x.restore();x.globalAlpha=1;
}}
{const w0=wsp;wsp=function(k,X,Y,z,f,al){
  if(FAST()||!ROAD())return w0(k,X,Y,z,f,al);
  const[im,[a,b,w,h]]=sprOf(k);if(!im.width)return;
  const hi=cutHi(im,a,b,w,h),W=w*WZ*z*(im.zk||1),H=h*WZ*z*(im.zk||1);
  x.globalAlpha=al==null?1:al;
  if(f){x.save();x.translate(X,0);x.scale(-1,1);x.drawImage(hi,0,0,hi.width,hi.height,-W/2,Y-H+9,W,H);x.restore()}
  else x.drawImage(hi,0,0,hi.width,hi.height,Math.round(X-W/2),Math.round(Y-H+9),W,H);
  x.globalAlpha=1;
}}
/* the Barbarian: each cut of him, every way he faces, walk, run and attack, is drawn up smooth */
{const h0=h2Cut;h2Cut=function(r){
  const c=h0(r);if(!c||r?.h2!='bar')return c;
  if(FAST()||!BARHI){if(c._hi&&c.im0){c.im=c.im0;c.dark=c.dark0;c.r=c.r0;c.tip=c.tip0;c._hi=0}return c}
  if(c._hi)return c;
  c.im0=c.im;c.dark0=c.dark;c.r0=c.r;c.tip0=c.tip;
  c.im=soften(c.im,2);if(c.dark&&c.dark.width)c.dark=soften(c.dark,2);
  c.r=[c.r[0],c.r[1],c.r[2]*2,c.r[3]*2,c.r[4]*2,c.r[5]*2];
  if(c.tip)c.tip=[c.tip[0]*2,c.tip[1]*2];
  c._hi=1;return c;
}}
{const f0=figure;figure=function(n,r,X,Y,s,al,shade){if(!FAST()&&BARHI&&n=='bar'&&r?.h2=='bar')return f0(n,r,X,Y,s/2,al,shade);return f0(n,r,X,Y,s,al,shade)}}
/* the bag, the roll and the attack button still see him at the old size */
{const f0=figRoll;figRoll=function(q){
  if(FAST()||!BARHI||cls!='Barbarian'||!H2.bar)return f0(q);
  const n='bar',d=H2[n],k=n+(q<.93?'w':'i')+gearOf(n)+'h';if(ROLLC[k])return ROLLC[k];
  const r=h2Cut(q<.93?d.fr.walk[2][4]:d.fr.idle[0][4]),z=SPR[cls].bh/FIGPX,c=document.createElement('canvas');
  c.width=Math.max(1,Math.ceil(r.r[2]*z/4));c.height=Math.max(1,Math.ceil(r.r[3]*z/4));
  const g=c.getContext('2d');g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.drawImage(r.im,0,0,c.width,c.height);c.ax=r.r[4]/r.r[2];return ROLLC[k]=c;
}}
{const b0=bagHero;bagHero=function(cv){
  if(FAST()||!BARHI||cls!='Barbarian'||!H2.bar)return b0(cv);
  const n='bar',d=H2[n],W=Math.round(760*PW/PH),H=760;if(cv.width!=W||cv.height!=H){cv.width=W;cv.height=H}
  const g=cv.getContext('2d'),t=performance.now(),q=h2Cut(d.fr.idle[Math.floor(t/800)%2][((Math.round(BGA)%16)+16)%16]),r=q.r,z=H*.90/250*(1+.004*Math.sin(t/900))*(q._hi?.5:1),X=W/2+4,Y=H*.91;
  g.clearRect(0,0,W,H);g.save();g.translate(X,Y);g.scale(1,.24);let G=g.createRadialGradient(0,0,0,0,0,W*.42);G.addColorStop(0,'#000c');G.addColorStop(1,'#0000');g.fillStyle=G;g.beginPath();g.arc(0,0,W*.42,0,7);g.fill();g.restore();
  g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.drawImage(q.im,X-r[4]*z,Y-r[5]*z,r[2]*z,r[3]*z);return true;
}}
{const a0=atkPic;atkPic=function(){
  if(FAST()||!BARHI||cls!='Barbarian'||!H2.bar)return a0();
  const c=h2Cut(H2.bar.fr.atk[2][3]),k='bar'+gearOf('bar')+(c._hi?'h':'');
  if(atkBtn.h2==k&&atkBtn.cl==cls+'true')return;
  const g=atkBtn.firstChild.getContext('2d'),K=['#7a2c14','#ffb070'];
  g.clearRect(0,0,176,176);const grd=g.createRadialGradient(88,76,8,88,92,100);grd.addColorStop(0,K[0]);grd.addColorStop(1,'#08060a');g.fillStyle=grd;g.fillRect(0,0,176,176);
  g.lineCap='round';if(!(C.range>100))for(let i=0;i<20;i++){g.strokeStyle=K[1];g.globalAlpha=.75*(1-i/20);g.lineWidth=20*(1-i/22);g.beginPath();g.arc(82,96,70,.62-i*.105,.72-i*.105);g.stroke()}g.globalAlpha=1;
  const z=c._hi?.405:.81;g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';
  g.drawImage(c.im,c.r[0],c.r[1],c.r[2],c.r[3],78-c.r[4]*z,166-c.r[5]*z,c.r[2]*z,c.r[3]*z);
  atkBtn.cl=cls+'true';atkBtn.h2=k;
}}
})();
