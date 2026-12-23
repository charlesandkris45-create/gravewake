
/* =====================================================================
   ZONES GROW INTO EACH OTHER: the further you go, the more of the next
   zone breaks through: its ground, its ruins, its walls and its light
   ===================================================================== */
const ZONES=[[1,5],[6,10],[11,14],[15,19],[20,24],[25,28],[29,35],[36,42],[43,48]];
const MIX=[
{ground:['f0','f3','f5'],tall:[['z_mc1',1],['z_mc2',1],['z_mc3',.9],['z_mw3',1]],short:[['z_mf1',1],['z_mc2',.9],['z_mg1',.95]],solo:[['z_mc1',1],['z_mw1',1.05,0,0,4],['z_mw2',1.05,0,0,4],['z_mw1',1.05,0,0,4],['z_mg1',1],['z_mp1',1,0,0,3],['z_ms1',1,130,46],['z_mf1',1,0,0,2],['z_mc3',.95]],dusk:'#7a82a8',glow:'#ffb04a'},
{ground:['z_gr0','z_gr1','z_gr3','z_di0'],walls:['z_mb1','z_mb2','z_mb3','z_mb3'],solo:[['z_hs1',.9],['z_hs3',.9],['z_hs5',.9],['z_hs6',.9],['z_bsh',1],['z_mt1',.9],['z_lmp',.95,130,78],['z_mp1',1,0,0,3]],dusk:'#7488c4',glow:'#ffb04a'},
{ground:['z_cf0','z_cf1','z_cf3'],tall:[['z_cpl',1],['z_cpl',1],['z_obe',1]],short:[['z_pl0',1],['z_pl1',1],['z_urn',1],['z_cof',.9]],solo:[['z_cpl',1],['z_sar',1,0,0,2],['z_pl0',1.1],['z_cdl',1.1,120,24],['z_coo',1],['z_alt',1,150,60,2]],dusk:'#8c7456',glow:'#ffb04a'},
{ground:['z_vg0','z_vg1','z_vg2','z_vg2'],walls:['z_ml1','z_ml2'],solo:[['z_vb1',1],['z_vb2',1],['z_vs2',.9],['z_vc2',.95],['z_ml3',.95],['z_vvn',.9,140,50],['z_vbr',1,130,70]],dusk:'#bc6a48',glow:'#ff8a3a'},
{ground:['z_ff0','z_ff1','z_ff0','z_ff3'],tall:[['z_fcl',1],['z_fgo',1]],short:[['z_fco',1],['z_fin',.9],['z_me1',1]],solo:[['z_fan',1.2],['z_fca',1.1,150,50],['z_fgo',1.05,120,60],['z_me1',1.1],['z_fcl',1],['z_fco',1.2]],dusk:'#a87a60',glow:'#ff8a3a'},
{ground:['z_cg0','z_cg2','z_cg3','z_cg2'],walls:['z_mk1','z_mk2'],solo:[['z_ck1',1.1,120,30],['z_ck2',1.1,110,30],['z_ck3',1.1,110,30],['z_cc3',.9,150,50],['z_csh',1,120,36],['z_cs2',.9]],dusk:'#5a86c4',glow:'#5ae0ff'},
{ground:['z_bf0','z_bf1','z_bf0','z_bf2'],tall:[['z_mv1',1],['z_btn',1],['z_bmo',1]],short:[['z_bcr',1],['z_bey',.9],['z_bpd',.9]],solo:[['z_mv1',1,150,60],['z_btn',1],['z_bey',1],['z_bmo',1,110,70],['z_bpd',1,110,40],['z_bcl',1]],dusk:'#6a4ea4',glow:'#b46aff'},
{ground:['z_eg0','z_eg2','z_eg1','z_eg2'],walls:['z_mh1','z_mh2'],solo:[['z_esp',1],['z_erb',1],['z_es2',.9],['z_mh3',.95],['z_ebr',1,140,70],['z_eba',1]],dusk:'#b84a3a',glow:'#ff6a2a'},
{ground:['z_eg2','z_eg1','z_eg2'],tall:[['z_es1',1]],short:[['z_ebn',.9]],solo:[['z_ebn',1],['z_edm',1,140,80],['z_ebr',1,140,70]],dusk:'#a43226',glow:'#ff5a1a'}];
const zoneIx=w=>ZONES.findIndex(z=>w>=z[0]&&w<=z[1]),mixNow=()=>MIX[zoneIx(wave)];
/* 0 when you enter a zone, 1 at the door out of it; runs on evenly over the line between two maps */
const turnOf=w=>{const z=ZONES[zoneIx(w)];if(!z)return 0;const last=bossKind(z[1])==2?z[1]-1:z[1];return Math.min(1,(w-z[0])/(last-z[0]+1))};
const turnTop=w=>{const z=ZONES[zoneIx(w)];if(!z)return 0;const last=bossKind(z[1])==2?z[1]-1:z[1];return Math.min(1,(w+1-z[0])/(last-z[0]+1))};
const blendAt=Y=>{const H=GR*TS;let w=wave,y=Y;if(y<0&&seamless(w)){w++;y+=H}else if(y>H&&seamless(w-1)){w--;y-=H}const u=Math.max(0,Math.min(1,1-y/H));return Math.pow(turnOf(w)+(turnTop(w)-turnOf(w))*u,2.1)};
/* patches of the next ground */
function blendGround(g,s,skip){const M=mixNow();if(!M||turnTop(wave)<=0)return;const Q=6,w=Math.ceil(RM.w/Q),h=Math.ceil(RM.h/Q),c=document.createElement('canvas');c.width=w;c.height=h;const q=c.getContext('2d'),I=q.createImageData(w,h),sd=wave*3.7+(RM.rooms[0].i||0);
for(let y=0;y<h;y++){const Y=(y+.5)*Q,th=.17+.27*blendAt(Y);for(let X=0;X<w;X++){const n=vn(X/10+sd,y/8+sd)*.8+vn(X/3.4+sd,y/3.1)*.2;if(n<th&&(!skip||!skip((X+.5)*Q,Y)))I.data[(y*w+X)*4+3]=255}}q.putImageData(I,0,0);
const T=SCR,TW=Math.round(RM.w*s),TH2=Math.round(RM.h*s);T.width=TW;T.height=TH2;const t=T.getContext('2d');t.imageSmoothingEnabled=false;
/* a tile sheet two by two, at the size the painter works in */
const [im0,r0]=sprOf(M.ground[0]),P=WZ*s,tw=Math.max(1,Math.round(r0[2]*P)),p2=document.createElement('canvas');p2.width=tw*4;p2.height=tw*4;const k=p2.getContext('2d');k.imageSmoothingEnabled=false;for(let j=0;j<4;j++)for(let i=0;i<4;i++){const[im,r]=sprOf(pickOf(M.ground));k.drawImage(im,r[0]+.01,r[1]+.01,r[2]-.02,r[3]-.02,i*tw,j*tw,tw,tw)}
t.fillStyle=t.createPattern(p2,'repeat');t.fillRect(0,0,TW,TH2);t.globalCompositeOperation='destination-in';t.drawImage(c,0,0,w*Q*s,h*Q*s);
g.save();g.setTransform(1,0,0,1,0,0);g.imageSmoothingEnabled=false;const S=g.canvas.width/RM.w;g.globalAlpha=.5;g.drawImage(c,0,Q*S*.8,w*Q*S,h*Q*S);g.globalAlpha=1;g.drawImage(T,0,0,TW,TH2,0,0,RM.w*S,RM.h*S);g.restore()}
/* something from the next zone instead of the usual tree or rock */
function mixProp(tall,X,Y){const M=mixNow(),b=blendAt(Y);if(!M||!M.tall||R()>b*.27)return null;const q=pickOf(tall?M.tall:M.short);return{k:q[0],x:X,y:Y,z:q[1]*(.95+R()*.1),f:R()<.5,big:240}}
/* whole pieces standing in the clearings */
function visitors(m,offTrail,F){const M=mixNow();if(!M?.solo)return F;const{g,soft,rooms,wet}=m;F=F||{low:new Uint8Array(GC*GR),out:[],decals:[],front:null};const exit=rooms.find(r=>r.exit);
rooms.forEach((r,ri)=>{const b=blendAt((r.j+.5)*TS);let want=Math.floor(b*3.1+R()*.35);for(let n=0;n<70&&want>0;n++){const[k,z,lit,lift,cw=1]=pickOf(M.solo),i=Math.round(r.i+(R()-.5)*r.a*1.7),j=Math.round(r.j+(R()-.5)*r.b*1.6),X=(i+cw/2)*TS,Y=(j+.5)*TS;if(offTrail(X,Y)<1.7+cw/2||wet(X,Y)<1.7||ri==0&&Math.hypot(X/TS-r.i,j-r.j)<3.2||r==exit&&j<r.j+1&&Math.abs(X/TS-r.i)<4)continue;let ok=true;for(let b2=-1;b2<=1&&ok;b2++)for(let a=-1;a<=cw;a++)if(!g[(j+b2)*GC+i+a]){ok=false;break}if(!ok)continue;
for(let a=0;a<cw;a++){const q=j*GC+i+a;g[q]=0;soft[q]=0;F.low[q]=1}F.out.push({k,x:X,y:Y+18,z,f:cw==1&&R()<.4,lit,lift,gl:M.glow,big:320});want--}});return F}
/* and in the halls */
function hallGuests(g,rooms,st,room4,solid,props){const M=mixNow();if(!M?.solo)return;for(const q of rooms){const b=blendAt((q.y0+q.h/2)*TS);let want=Math.floor(b*(q.nave?4:2.6)+R()*.3);for(let n=0;n<60&&want>0;n++){const[k,z,lit,lift,cw=1]=pickOf(M.solo),X=q.x0+1+(R()*(q.w-2-cw)|0),Y=q.y0+2+(R()*(q.h-4)|0);if(Math.abs(X+cw/2-q.i-.5)<2.2||q==st&&Math.hypot(X-q.i,Y-q.j)<4||!room4(X-1,Y-1,cw+2,3))continue;solid(X,Y,cw,1,1);props.push({k,x:(X+cw/2)*TS,y:(Y+1)*TS-8,z,lit:lit||0,lift:lift||30,gl:M.glow,big:300});want--}}}
const mixWall=(Y,k)=>{const M=mixNow();return M?.walls&&R()<blendAt(Y)*.5?pickOf(M.walls):k};
/* the light turns with it: one veil over the whole view, the same on both sides of a map line */
const hexOf=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16));
{const f0=drawFog;drawFog=function(){const M=mixNow();if(M&&(turnTop(wave)>0)){const k=Math.max(.65,Math.min(1,innerHeight/520)),h=innerHeight/k/2+20,w=innerWidth/k/2+20,c=hexOf(M.dusk),at=Y=>{const b=blendAt(Y)*.8;return`rgb(${c.map(v=>Math.round(255+(v-255)*b)).join()})`},g=x.createLinearGradient(0,p.y-h,0,p.y+h);for(let i=0;i<=4;i++)g.addColorStop(i/4,at(p.y-h+h*i/2));x.save();x.globalCompositeOperation='multiply';x.fillStyle=g;x.fillRect(p.x-w,p.y-h,w*2,h*2);x.restore()}f0()}}
{const r0=room;room=function(){r0();if(RM.wood&&!RM.area)for(const o of RM.props||[])if(o.lit&&inView(o,200))glowAt(o.x,o.y-(o.lift||30),o.lit,o.gl||'#ffb04a',.4+.06*Math.sin(performance.now()/190+o.x))}}

/* =====================================================================
   BODIES, NOT CARDS: every figure gets thickness worked out from its own
   picture. It can then be turned a little either way, keeps its light on
   the same side whichever way it faces, and throws its own shadow
   ===================================================================== */
const VOL=new Map(),VID=new WeakMap();let vidN=0,volLeft=4;
{const d0=draw;draw=function(){volLeft=4;d0()}}
function relief(im){const W=im.width,H=im.height,c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(im,0,0);const S=g.getImageData(0,0,W,H).data,N=W*H;let d=new Float32Array(N);for(let n=0;n<N;n++)d[n]=S[n*4+3]>60?999:0;
for(let y=0;y<H;y++)for(let x=0;x<W;x++){const n=y*W+x;if(!d[n])continue;let v=d[n];if(x==0||y==0)v=1;else v=Math.min(v,d[n-1]+1,d[n-W]+1,d[n-W-1]+1.4,x<W-1?d[n-W+1]+1.4:999);d[n]=v}
for(let y=H-1;y>=0;y--)for(let x=W-1;x>=0;x--){const n=y*W+x;if(!d[n])continue;let v=d[n];if(x==W-1)v=1;else v=Math.min(v,d[n+1]+1);if(y<H-1)v=Math.min(v,d[n+W]+1,x<W-1?d[n+W+1]+1.4:999,x>0?d[n+W-1]+1.4:999);d[n]=v}
const Rr=H*.105;let h=new Float32Array(N),b=new Float32Array(N);for(let n=0;n<N;n++)if(d[n]){const u=1-Math.min(1,d[n]/Rr),l=(S[n*4]*.3+S[n*4+1]*.59+S[n*4+2]*.11)/255;h[n]=Rr*Math.sqrt(1-u*u)+l*H*.02}
for(let r=0;r<2;r++){for(let y=0;y<H;y++)for(let x=0;x<W;x++){const n=y*W+x;if(!d[n]){b[n]=0;continue}let s=h[n]*2,k=2;if(x>0&&d[n-1]){s+=h[n-1];k++}if(x<W-1&&d[n+1]){s+=h[n+1];k++}if(y>0&&d[n-W]){s+=h[n-W];k++}if(y<H-1&&d[n+W]){s+=h[n+W];k++}b[n]=s/k}[h,b]=[b,h]}return{W,H,S,h,d}}
/* im: the picture, ax: where the spine is (0 to 1), yaw in degrees, flip: will it be drawn mirrored */
function solid3(im,ax,yaw,flip){if(!im||!im.width)return im;let id=VID.get(im);if(!id){id=++vidN;VID.set(im,id)}const key=id+'|'+yaw+'|'+(flip?1:0);let v=VOL.get(key);if(v)return v;if(volLeft<=0){return VOL.get(id+'|0|'+(flip?1:0))||VOL.get(id+'|0|0')||im}volLeft--;
let q=VOL.get('r'+id);if(!q){q=relief(im);VOL.set('r'+id,q)}const{W,H,S,h,d}=q,P=Math.ceil(H*.13),c=document.createElement('canvas');c.width=W+P*2;c.height=H;const g=c.getContext('2d'),O=g.createImageData(c.width,H),D=O.data,a=yaw*Math.PI/180,co=Math.cos(a),si=Math.sin(a),cx=(ax??.5)*W,CW=c.width;
const lx=flip?.56:-.56,ly=-.58,lz=.6,L=Math.hypot(lx,ly,lz);
const span=(y,x0,x1,n,k)=>{let A=Math.round(Math.min(x0,x1)),B=Math.round(Math.max(x0,x1));if(B-A>9)B=A;for(let X=Math.max(0,A);X<=B&&X<CW;X++){const o=(y*CW+X)*4;D[o]=Math.min(255,S[n*4]*k);D[o+1]=Math.min(255,S[n*4+1]*k);D[o+2]=Math.min(255,S[n*4+2]*k);D[o+3]=Math.max(D[o+3],S[n*4+3])}};
for(let y=0;y<H;y++){const row=y*W;
/* the far side first, in its own shade, so a turned body keeps its width */
if(yaw)for(let x=0;x<W;x++){const n=row+x;if(!d[n])continue;const X=P+cx+(x-cx)*co+h[n]*si*.85,m=x<W-1&&d[n+1]?P+cx+(x+1-cx)*co+h[n+1]*si*.85:X;span(y,X,m,n,.46)}
const go=x=>{const n=row+x;if(!d[n])return;const X=P+cx+(x-cx)*co-h[n]*si,m=x<W-1&&d[n+1]?P+cx+(x+1-cx)*co-h[n+1]*si:X;const hx=((x<W-1?h[n+1]:0)-(x>0?h[n-1]:0))*.5,hy=((y<H-1?h[n+W]:0)-(y>0?h[n-W]:0))*.5,il=1/Math.hypot(hx,hy,1),nx0=-hx*il,ny=-hy*il,nz0=il,nx=nx0*co-nz0*si,nz=nx0*si+nz0*co,t=(nx*lx+ny*ly+nz*lz)/L;span(y,X,m,n,.6+.76*Math.max(0,t))};
if(si>=0)for(let x=0;x<W;x++)go(x);else for(let x=W-1;x>=0;x--)go(x)}
g.putImageData(O,0,0);c.ax=(cx+P)/CW;c.foot=im.foot;c.ph=im.ph||H;c.pad=(im.pad||0)+P;VOL.set(key,c);if(VOL.size>1500){let k=0;for(const u of VOL.keys()){if(k++>300)break;VOL.delete(u)}}return c}
const DARK=new WeakMap();function darkOf(im){let c=DARK.get(im);if(c||!im.width)return c||im;c=document.createElement('canvas');c.width=im.width;c.height=im.height;const g=c.getContext('2d');g.drawImage(im,0,0);g.globalCompositeOperation='source-in';g.fillStyle='#04050a';g.fillRect(0,0,c.width,c.height);DARK.set(im,c);return c}
/* the figure's own outline, laid on the ground away from the light. Call with the feet at 0,0 */
function castShadow(im,left,top,w,h,flip,al=.4){x.save();x.transform(1,0,-.62,.3,0,0);if(flip)x.scale(-1,1);x.globalAlpha=al;x.drawImage(darkOf(im),left,top,w,h);x.restore()}
/* which way a body points: it turns through the front instead of flipping */
function turnTo(o,face,vy=0){const t=performance.now(),dt=Math.min(.05,(t-(o.tnAt||t))/1000);o.tnAt=t;if(o.tn==null)o.tn=face;o.tn=face;o.tv=(o.tv||0)+(vy-(o.tv||0))*Math.min(1,dt*9);const y=o.tv*16;return{flip:o.tn<0,yaw:Math.round(y/13)*13}}
let BYAW=0;{const m0=monB;monB=function(e,X,Y,ht,left,o){const V=turnTo(e,left?-1:1,Math.abs(p.y-e.y)>Math.abs(p.x-e.x)?Math.sign(p.y-e.y):0);BYAW=-V.yaw;try{const i=solid3(bossArt(e.type),.5,BYAW,V.flip),w=ht*i.width/i.height;if(i.width&&!(e.mv&&e.mv.pose=='jump')){x.save();x.translate(X,Y);castShadow(i,-w/2,-ht,w,ht,V.flip,.42);x.restore()}m0(e,X,Y,ht,V.flip,o)}finally{BYAW=0}}}

/* =====================================================================
   YOU SWING THE WEAPON: a big attack button, the F key, or a click on a
   monster. Nothing attacks by itself any more
   ===================================================================== */
var ATKE=null,tilt=()=>{},unTilt=(X,Y)=>[X,Y],atkWants=()=>false;let atkBtnOn=false,atkKey=false,ATKM=null;
const atkBtn=document.createElement('button');atkBtn.id='atkBtn';atkBtn.setAttribute('aria-label','Attack');atkBtn.innerHTML='<canvas width="176" height="176"></canvas>';rollBtn.after(atkBtn);
{const off=()=>{atkBtnOn=false;atkBtn.classList.remove('on')};atkBtn.onpointerdown=e=>{e.preventDefault();atkBtnOn=true;atkBtn.classList.add('on');try{atkBtn.setPointerCapture(e.pointerId)}catch(_){}};atkBtn.onpointerup=atkBtn.onpointercancel=atkBtn.onlostpointercapture=off;atkBtn.oncontextmenu=e=>e.preventDefault();
addEventListener('keydown',e=>{if(e.target.tagName!='INPUT'&&e.key.toLowerCase()=='f')atkKey=true});addEventListener('keyup',e=>{if(e.key.toLowerCase()=='f')atkKey=false});addEventListener('blur',()=>{atkKey=false;ATKM=null;off()});
/* a tap between two frames still counts */
let tap=0;atkBtn.addEventListener('pointerdown',()=>tap=performance.now());
atkWants=()=>atkBtnOn||atkKey||performance.now()-tap<120;
const D0=cv.onpointerdown,U0=cv.onpointerup;const under=()=>{const c=cursorAt();let b=null,bd=1e9;for(const e of en){if(!(e.hp>0))continue;const d=Math.hypot(e.x-c.x,(e.y-(e.ht||60)*.38-c.y)*.8);if(d<Math.max(34,(e.ht||60)*.42)&&d<bd){bd=d;b=e}}return b};
cv.onpointerdown=e=>{ATKM=null;if(e.pointerType=='mouse'&&!e.button&&run&&p&&!inTown&&!(p.dying>0)){MOUSE.x=e.clientX;MOUSE.y=e.clientY;MOUSE.at=performance.now();const m=under();if(m&&!tpHit(e)){noWay();ATKM={e:m,held:true,done:false};try{cv.setPointerCapture(e.pointerId)}catch(_){}return}}return D0(e)};
cv.onpointerup=e=>{if(ATKM&&e.pointerType=='mouse'){ATKM.held=false;if(ATKM.done)ATKM=null;return}return U0(e)};
const u0=update;update=function(dt){ATKE=null;if(ATKM&&p&&run&&!inTown){let m=ATKM.e;if(!(m.hp>0)||!en.includes(m)){m=ATKM.held?under():null;if(m)ATKM.e=m;else ATKM=ATKM.held?{...ATKM,e:ATKM.e}:null}
if(ATKM&&m){if(D(p,m)-(C.range<100?m.s*.6:0)<C.range*.92&&see(p,m)){if(WAY)noWay();ATKE=m;if(p.atk<=0){ATKM.done=true;if(!ATKM.held)setTimeout(()=>{if(ATKM&&!ATKM.held)ATKM=null},0)}}else if(!WAY||performance.now()-WAY.at>220)goTo({x:m.x,y:m.y})}else if(ATKM&&ATKM.held&&WAY)noWay()}
u0(dt)};
const h0=hud;hud=function(){h0();atkBtn.style.display=inTown?'none':'flex'}}
function airSwing(){p.atk=.55;p.atkT=.4;const a=mouseLive()&&!atkBtnOn?aimAngle():(p.face||0);if(Math.abs(Math.cos(a))>.15)p.left=Math.cos(a)<0;if(C.range>100)shoot(a,power(),{basic:1});else spark({x:p.x+Math.cos(a)*44,y:p.y-22+Math.sin(a)*30},cls=='Barbarian'?'slash':'crescent',cls=='Barbarian'?80:62)}

/* =====================================================================
   DEPTH: the ground runs away from you. What is near is bigger, tall things
   lean outward as you pass, everything standing throws a shadow, and open
   country rises and falls in banks
   ===================================================================== */
const TILT=.2,tiltY=v=>.5+Math.log((1+TILT*v)/(1+TILT/2))/TILT;
/* from a point on the glass to the same point of the flat picture */
unTilt=(X,Y)=>{if(inTown||FL)return[X,Y];const v=Y/innerHeight;return[innerWidth/2+(X-innerWidth/2)/(1+TILT*v),tiltY(v)*innerHeight]};
const TB=document.createElement('canvas');
tilt=()=>{const W=cv.width,H=cv.height;if(TB.width!=W)TB.width=W;if(TB.height!=H)TB.height=H;const b=TB.getContext('2d',{alpha:false});b.drawImage(cv,0,0);x.save();x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;x.globalCompositeOperation='source-over';x.imageSmoothingEnabled=true;const N=Math.min(90,Math.round(innerHeight/7));
for(let i=0;i<N;i++){const y0=Math.round(H*i/N),y1=Math.round(H*(i+1)/N),s=1+TILT*(i+.5)/N,a=tiltY(y0/H)*H,c=tiltY(y1/H)*H,w=W/s;x.drawImage(TB,(W-w)/2,a,w,c-a,0,y0,W,y1-y0)}x.restore();x.imageSmoothingEnabled=false};
const PSH={};function propShade(k){let c=PSH[k];if(c)return c;const[im,[a,b,w,h]]=sprOf(k);if(!im.width)return null;c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d');g.drawImage(im,a,b,w,h,0,0,w,h);g.globalCompositeOperation='source-in';g.fillStyle='#04050a';g.fillRect(0,0,w,h);return PSH[k]=c}
{const d0=inDepth;inDepth=function(){for(const o of RM.props)if(!o.wall&&inView(o,(o.big||170)+60)){if(o.sh==null)o.sh=[[34,14],[64,-6],[20,30],[95,-20]].some(([a,b])=>stands(o.x+a,o.y+b,4))?1:0;if(!o.sh)continue;const c=propShade(o.k);if(!c)continue;const W=c.width*WZ*o.z,H=c.height*WZ*o.z;x.globalAlpha=.34;x.fillStyle='#04050a';x.beginPath();x.ellipse(o.x,o.y+3,W*.46,W*.15+3,0,0,7);x.fill();x.globalAlpha=1;if(H<34)continue;x.save();x.translate(o.x,o.y+4);x.transform(1,0,-.62,.3,0,0);if(o.f)x.scale(-1,1);x.globalAlpha=.34;x.drawImage(c,-W/2,-H,W,H);x.restore()}d0()}}
{const q0=prop;prop=function(o){const s=o.wall||!p?0:Math.max(-.15,Math.min(.15,(o.x-p.x)*.00026));if(Math.abs(s)<.004)return q0(o);x.save();x.translate(o.x,o.y);x.transform(1,0,-s,1,0,0);x.translate(-o.x,-o.y);q0(o);x.restore()}}
/* banks and hollows, painted into open ground */
function rollGround(g,skip){if(!RM.wood)return;const Q=6,w=Math.ceil(RM.w/Q),h=Math.ceil(RM.h/Q),c=document.createElement('canvas');c.width=w;c.height=h;const q=c.getContext('2d'),I=q.createImageData(w,h),D=I.data,sd=wave*5.3+9,T=new Float32Array(w*h);
for(let y=0;y<h;y++){const e=Math.min(1,y/16,(h-1-y)/16);for(let X=0;X<w;X++)T[y*w+X]=(vn(X/24+sd,y/15+sd)*.8+vn(X/7+sd,y/6)*.2)*e}
const L=5;for(let y=4;y<h-4;y++)for(let X=1;X<w-1;X++){if(skip&&skip((X+.5)*Q,(y+.5)*Q))continue;const n=y*w+X,v=T[n],f=Math.floor(v*L);let a=((T[n+1]-T[n-1])*1.1+(T[n+w]-T[n-w])*1.1)*-1.5*-1;
/* lit from the upper left; a step down toward you shows its dark face */
let k=Math.max(-.2,Math.min(.16,a));if(Math.floor(T[n+w]*L)<f)k=.2;else if(Math.floor(T[n-w]*L)>f)k=-.46;else if(Math.floor(T[n-2*w]*L)>f)k=-.36;else if(Math.floor(T[n-3*w]*L)>f)k=-.18;k=Math.round(k*25)/25;const o=n*4;if(k>0){D[o]=255;D[o+1]=244;D[o+2]=210;D[o+3]=k*150}else{D[o]=4;D[o+1]=6;D[o+2]=12;D[o+3]=-k*255}}
q.putImageData(I,0,0);g.save();g.setTransform(1,0,0,1,0,0);const S=g.canvas.width/RM.w;g.imageSmoothingEnabled=false;g.drawImage(c,0,0,w*Q*S,h*Q*S);g.restore()}
{const b0=blendGround;blendGround=function(g,s,skip){b0(g,s,skip);rollGround(g,skip)}}
