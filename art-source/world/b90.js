/* =====================================================================
   BUILD 153: LESS LAG IN THE TOWNS, and less held in memory
   ===================================================================== */
/* what stands in front of somebody in a town used to be cut out anew for everybody, every frame. Now a cut is kept until he has gone some way */
const HCUT=new Map();let HCUTT=0;
hubCover=function(X,Y,hw=62,up=132){const H=HUBM[TNOW],P=TWP[TNOW],M=HUBI[TNOW];if(!H||!P||!M)return;if(HCUTT!=TNOW){HCUT.clear();HCUTT=TNOW}const l=X-hw,t=Y-up,w=hw*2,h=up+16,G=32,gl=Math.floor(l/G)*G,gt=Math.floor(t/G)*G,W2=Math.ceil(w/G+1)*G,H2=Math.ceil(h/G+1)*G,k=1.25,ids=[];let near=0;
for(let i=0;i<H.i.length;i++){const[,a,b,c,d,y]=H.i[i];if(y<=Y+3||a>gl+W2||a+c<gl||b>gt+H2||b+d<gt)continue;ids.push(i);if(a<=l+w&&a+c>=l&&b<=t+h&&b+d>=t)near=1}
if(!near)return;const key=gl+','+gt+','+W2+','+H2+','+ids;let c=HCUT.get(key);if(!c){if(HCUT.size>=36){const o=HCUT.keys().next().value;HCUT.delete(o)}c=document.createElement('canvas');c.width=W2*k;c.height=H2*k;const g=c.getContext('2d');g.setTransform(k,0,0,k,-gl*k,-gt*k);for(const i of ids){const[m,a,b,cw,d,,f]=H.i[i],q=H.m[m];if(f){g.save();g.translate(a+cw,0);g.scale(-1,1);g.drawImage(M,q[0],q[1],q[2],q[3],0,b,cw,d);g.restore()}else g.drawImage(M,q[0],q[1],q[2],q[3],a,b,cw,d)}const z=P.width/H.w;g.globalCompositeOperation='source-in';g.drawImage(P,gl*z,gt*z,W2*z,H2*z,gl,gt,W2,H2)}else HCUT.delete(key);HCUT.set(key,c);
const s=x.imageSmoothingEnabled,al=x.globalAlpha;x.imageSmoothingEnabled=true;x.globalAlpha=.94;x.drawImage(c,(l-gl)*k,(t-gt)*k,w*k,h*k,l,t,w,h);x.globalAlpha=al;x.imageSmoothingEnabled=s};
/* the first act's monsters are let go of while he is in another, and fetched again in good time */
setInterval(()=>{if(!p||titleOn||!window.A1REST)return;const one=w=>!cold60(w)&&!mthOf(w);A1REST(inTown&&!HOLD?TNOW!=0:!one(wave)&&!one(NX(wave))&&!one(PV(wave)))},2500);
