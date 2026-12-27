
/* =====================================================================
   THE PALADIN'S LIGHT: the Guardian Angel of the Sunforged set, and the
   wings he wears himself in Ascension (Dawnbringer). Both are painted
   see-through and glowing already: nothing is laid over them
   ===================================================================== */
const HX={},HXF={ang:'hero_ang.js',wing:'hero_wing.js'};
window.HEROX=(n,d)=>{const im=new Image();im.onload=()=>{d.im=im;HX[n]=d;if(setBtn)setBtn.cl=''};im.src=d.img;d.img=0};
const hxNeed=n=>{const f=HXF[n];if(!f)return;HXF[n]=0;const s=document.createElement('script');s.src=f;s.onerror=()=>{HXF[n]=f};document.head.append(s)};
/* s: how big one point of the plain sheet is */
function hxDraw(g,n,b,X,Y,s){const d=HX[n];if(!d||b[0]<0)return;const R=d.rec[b[0]],k=s/d.z;g.save();g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.translate(X+b[2]*k,Y+b[3]*k);if(b[1]){g.translate(R[2]*k,0);g.scale(-1,1)}g.drawImage(d.im,R[0],R[1],R[2],R[3],0,0,R[2]*k,R[3]*k);g.restore()}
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

/* the hero in the middle of the bag is his picture from the select screen, breathing a little, with the light of his weapon */
function bagHero(c){const N=CAMPNEW[cls],i=N?.i;if(!i?.width)return false;const W=Math.round(760*PW/PH),H=760;if(c.width!=W||c.height!=H){c.width=W;c.height=H}const g=c.getContext('2d'),t=performance.now(),z=Math.min(H*.80/i.height,W*.86/i.width)*(1+.004*Math.sin(t/900)),w=i.width*z,h=i.height*z,x0=W/2-w/2,y0=H*.86-h;g.clearRect(0,0,W,H);g.imageSmoothingQuality='high';g.drawImage(i,x0,y0,w,h);if(N.gl){const X=x0+w*N.gl[0],Y=y0+h*N.gl[1],r=h*.17,G=g.createRadialGradient(X,Y,0,X,Y,r);G.addColorStop(0,N.c);G.addColorStop(1,N.c+'00');g.save();g.globalCompositeOperation='lighter';g.globalAlpha=(cls=='Paladin'?.12:.26)+.10*Math.sin(t/280);g.fillStyle=G;g.fillRect(X-r,Y-r,r*2,r*2);g.restore()}return true}
