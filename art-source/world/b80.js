
/* =====================================================================
   THE PALADIN'S LIGHT: the Guardian Angel of the Sunforged set, and the
   wings he wears himself in Ascension (Dawnbringer). Both are painted
   see-through and glowing already: nothing is laid over them
   ===================================================================== */
const HX={},HXF={ang:'hero_ang.js',wing:'hero_wing.js'};
/* one huge sheet had to be unpacked again every time she came, which is what stumbled. Each picture is cut out ahead of time instead, a few at a time, and the sheet is let go */
window.HEROX=(n,d)=>{const im=new Image();im.onload=async()=>{d.im=im;HX[n]=d;if(setBtn)setBtn.cl='';try{const S=await createImageBitmap(im);d.im=S;const B=[];for(let i=0;i<d.rec.length;i++){const r=d.rec[i];B[i]=await createImageBitmap(S,r[0],r[1],r[2],r[3]);if(i%3==2)await new Promise(q=>setTimeout(q,12))}d.bm=B;d.im=null;S.close()}catch(e){d.im=d.im?.width?d.im:im}};im.src=d.img;d.img=0};
const hxNeed=n=>{const f=HXF[n];if(!f)return;HXF[n]=0;const s=document.createElement('script');s.src=f;s.onerror=()=>{HXF[n]=f};document.head.append(s)};
/* s: how big one point of the plain sheet is */
function hxDraw(g,n,b,X,Y,s){const d=HX[n];if(!d||b[0]<0)return;const R=d.rec[b[0]],k=s/d.z;g.save();g.imageSmoothingEnabled=true;g.imageSmoothingQuality='medium';g.translate(X+b[2]*k,Y+b[3]*k);if(b[1]){g.translate(R[2]*k,0);g.scale(-1,1)}if(d.bm)g.drawImage(d.bm[b[0]],0,0,R[2]*k,R[3]*k);else g.drawImage(d.im,R[0],R[1],R[2],R[3],0,0,R[2]*k,R[3]*k);g.restore()}
{const h0=hud;hud=function(){h0();if(cls=='Paladin'&&p){const k=setOn();if(k=='Sunforged'||ANGEL)hxNeed('ang');if(k=='Dawnbringer'||HEAVEN)hxNeed('wing')}}}
/* the angel: idle while she waits, slam or sweep when she strikes. She only grows in when called and thins out when she leaves */
{const d0=drawAngel;drawAngel=function(H,front){const d=HX.ang,b=ANGEL;if(!d||!b)return d0(H,front);const w=b.sw;
if(front){if(w&&!w.slam)d0A();return}
const t=performance.now(),g=1-(1-Math.min(1,b.age/.75))**3,out=Math.min(1,Math.max(0,b.t+.25)*2.6),hd=easeTo(b,'hd',w?w.a:p.hd??1.2,w?14:9),F=d.fr;let L=F.idle,i=Math.floor(t/110)%6;
if(w){if(w.slam){if(w.u<.84){L=F.slam;i=w.u<.38?0:w.u<.46?1:w.u<.54?2:3}}else if(w.u>.1&&w.u<.88){L=F.sweep;const q=Math.max(0,Math.min(1,(w.u-.34)/.38)),n=Math.round(q*q*(3-2*q)*4);i=w.dir>0?n:4-n}}
x.save();x.globalCompositeOperation='source-over';x.globalAlpha=Math.min(1,b.age*3)*out;hxDraw(x,'ang',L[i][sideOf(hd,16)],p.x-Math.cos(hd)*H*.3,p.y-H*.12-Math.abs(Math.sin(hd))*H*.16+Math.sin(t/480)*4,H*2.6/118*(.55+.45*g));x.restore();x.globalAlpha=1};
/* the light her blade leaves in the air */
function d0A(){const w=ANGEL.sw;if(!(w.u>.34&&w.u<.86))return;const q=Math.min(1,(w.u-.34)/.38),e=q*q*(3-2*q),A=w.a-1.5*w.dir,E=A+3*w.dir*e,fade=w.u>.72?1-(w.u-.72)/.14:1;const N=30;x.save();x.globalCompositeOperation='lighter';x.translate(p.x,p.y-16);x.scale(1,145/205);for(const[wd,c,o,l]of[[44,'#c07a14',.30,1],[24,'#ffc34a',.42,.85],[7,'#fffbe0',.8,.6]]){x.globalAlpha=o*fade;x.fillStyle=c;x.beginPath();for(let i=0;i<=N;i++){const a=E-(E-A)*l*i/N;x.lineTo(Math.cos(a)*196,Math.sin(a)*196)}for(let i=N;i>=0;i--){const u=i/N,a=E-(E-A)*l*u,k=196-Math.pow(1-u,.8)*Math.min(1,u*9+.05)*wd;x.lineTo(Math.cos(a)*k,Math.sin(a)*k)}x.fill()}x.restore()}
const a0=angelPic;angelPic=function(g,rays){if(!HX.ang)return a0(g,rays);rays('#c8963a',12);g.globalAlpha=1;hxDraw(g,'ang',HX.ang.fr.idle[0][0],64,130,.92)}}
/* his own wings: the far ones, then him, then the near ones, on the row that goes with the way he faces */
{const w0=wingFig;wingFig=function(X,Y,H,al){return HX.wing?true:w0(X,Y,H,al)};
const f0=figure;figure=function(n,r,X,Y,s,al,shade){if(!HX.wing||!HEAVEN||inTown||r?.h2!='pal')return f0(n,r,X,Y,s,al,shade);const F=HX.wing.fr,i=Math.floor(performance.now()/95)%6,k=Math.round(r.row/2)%8,Z=Y-85*s;x.save();x.globalCompositeOperation='source-over';x.globalAlpha=al??1;hxDraw(x,'wing',F.behind[i][k],X,Z,s);x.restore();const v=f0(n,r,X,Y,s,al,shade);x.save();x.globalCompositeOperation='source-over';x.globalAlpha=al??1;hxDraw(x,'wing',F.front[i][k],X,Z,s);x.restore();return v};
const s0=setPic;setPic=function(on){s0(on);if(cls!='Paladin'||on!='Dawnbringer'||!HX.wing)return;const g=setBtn.firstChild.getContext('2d'),G=g.createRadialGradient(64,64,6,64,64,64);G.addColorStop(0,'#b07a1a');G.addColorStop(1,'#0a0714');g.globalAlpha=1;g.globalCompositeOperation='source-over';g.fillStyle=G;g.fillRect(0,0,128,128);hxDraw(g,'wing',HX.wing.fr.behind[0][0],64,84,.6)}}

/* what counts as in view follows the camera when he walks in or out of the test room */
{let k0=0;const h0=hud;hud=function(){h0();const k=camK(innerHeight);if(k!=k0){k0=k;vsize()}}}

/* the hero in the middle of the bag is the hero himself, as he stands in the game, holding what he has on. What is taken off is gone */
function bagHero(c){const n=HFIG[cls],d=H2[n];if(!d){h2Need(n);return false}const W=Math.round(760*PW/PH),H=760;if(c.width!=W||c.height!=H){c.width=W;c.height=H}const g=c.getContext('2d'),t=performance.now(),q=h2Cut(d.fr.idle[Math.floor(t/800)%2][((Math.round(BGA)%16)+16)%16]),r=q.r,z=H*.90/250*(1+.004*Math.sin(t/900)),X=W/2+(n=='pal'?-6:n=='bar'?4:0),Y=H*.91;
g.clearRect(0,0,W,H);g.save();g.translate(X,Y);g.scale(1,.24);let G=g.createRadialGradient(0,0,0,0,0,W*.42);G.addColorStop(0,'#000c');G.addColorStop(1,'#0000');g.fillStyle=G;g.beginPath();g.arc(0,0,W*.42,0,7);g.fill();g.restore();
g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.drawImage(q.im,X-r[4]*z,Y-r[5]*z,r[2]*z,r[3]*z);
if(q.tip[0]||q.tip[1]){const st=q.st;if(st!='none'&&!st.startsWith('sw')&&!st.startsWith('ax')){const x1=X+q.tip[0]*z,y1=Y+q.tip[1]*z;G=g.createRadialGradient(x1,y1,0,x1,y1,H*.12);const k={sorceress:'#5fa8ff',crystal:'#5fe0a0',skull:'#5fe0a0',crescent:'#c0a8ff',scythe:'#5fe0a0'}[st]||'#9ad0ff';G.addColorStop(0,k);G.addColorStop(1,k+'00');g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.24+.1*Math.sin(t/280);g.fillStyle=G;g.fillRect(x1-H*.12,y1-H*.12,H*.24,H*.24);g.restore()}}return true}
