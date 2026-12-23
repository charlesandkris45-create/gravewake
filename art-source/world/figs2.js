
/* =====================================================================
   ALL FOUR HEROES AS FIGURES, their powers too, and rooms with real walls
   ===================================================================== */
Object.assign(FG,{sor:/*SORJ*/,nec:/*NECJ*/,bar:/*BARJ*/,ang:/*ANGJ*/,fx:/*FXJ*/,wing:/*WINGJ*/});Object.assign(FGI,{sor:IM('/*SORI*/'),nec:IM('/*NECI*/'),bar:IM('/*BARI*/'),ang:IM('/*ANGI*/'),fx:IM('/*FXI*/'),wing:IM('/*WINGI*/')});
const HFIG={Paladin:'pal',Sorcerer:'sor',Necromancer:'nec',Barbarian:'bar'},ATKQ=q=>q<.2?0:q<.34?1:q<.55?2:q<.8?3:4;
const easeTo=(o,k,want,rate)=>{const t=performance.now(),a=k+'At';if(o[k]==null)o[k]=want;const dt=Math.min(.05,(t-(o[a]||t))/1000);o[a]=t;const d=((want-o[k]+Math.PI)%6.28319+6.28319)%6.28319-Math.PI;return o[k]+=Math.sign(d)*Math.min(Math.abs(d),dt*rate)};
figHero=function(a,H,al,leap,dy){const n=HFIG[cls],im=FGI[n],t=performance.now(),F=FG[n],E=(l,m)=>Math.max(0,Math.min(1,1-l/m));if(!im||!im.width)return false;
let want=p.face??1.2;if(a=='atk'||a=='cast'){const T=a=='atk'?p.atkT:p.castT;if(!(p.swT>=T)){const e=inTown?null:ATKE||near(p,a=='atk'?C.range+20:430);p.swA=e?Math.atan2(e.y-p.y,e.x-p.x):mouseLive()?aimAngle():want}p.swT=T;want=p.swA}else p.swT=-1;
easeTo(p,'hd',want,a=='atk'?26:15);let L=F.idle,i=Math.floor(t/800)%2;if(a=='walk'){L=F.walk;i=Math.floor((p.stride||0)/(H*(n=='sor'||n=='nec'?.1:.125)))%8}if(a=='atk'){L=F.atk;i=ATKQ(E(p.atkT,.4))}
if(a=='cast'){const q=E(p.castT,.55),swing=n=='pal'?p.sk===0:n=='bar'?p.sk!==2:p.sk===0||p.sk===2;if(n=='pal'&&p.sk===1){L=F.atk;i=q<.6?2:4}else if(swing){L=F.atk;i=ATKQ(q*.95)}else{L=F.cast;i=Math.floor(t/130)%2}}
if(a=='hurt'){L=F.hurt;i=0}if(a=='die'){L=F.die;i=p.dying>.95?0:1}if(a=='spin'){L=F.atk;i=2;p.hd=t/60%6.28319}
const s=H*1.1/FIGPX;figure(n,L[i][sideOf(p.hd,16)],0,-leap+3,s,al,a=='die'?.2:.42*(1-Math.min(.7,leap/H)));
if(HEAVEN&&!inTown&&Math.sin(p.hd)<-.3)wingFig(0,-H*.05-leap,H,.95);
if(a=='atk'&&C.range>100){const q=E(p.atkT,.4);if(q>.3&&q<.8)glowAt(Math.cos(p.swA)*H*.62,-H*.62+Math.sin(p.swA)*H*.4,H*.3,n=='nec'?'#54e08a':'#8a9cff',.8*Math.sin((q-.3)*6.28))}return true};
/* the dodge roll tumbles the same figure */
const ROLLC={};function figRoll(q){const n=HFIG[cls],im=FGI[n];if(!im?.width)return null;const k=n+(q<.93?'w':'i');if(ROLLC[k])return ROLLC[k];const r=q<.93?FG[n].walk[2][4]:FG[n].idle[0][4],z=SPR[cls].bh/FIGPX,c=document.createElement('canvas');c.width=Math.ceil(r[2]*z);c.height=Math.ceil(r[3]*z);c.getContext('2d').drawImage(im,r[0],r[1],r[2],r[3],0,0,c.width,c.height);c.ax=r[4]/r[2];return ROLLC[k]=c}

/* ----- solid props for the skills ----- */
const FXA={hammer:54.6,spear:52.4,skull:59.2,sword:68,meteor:71,axe:59.2,bone:57.6};
function fxPic(k,i,X,Y,s,al=1){const im=FGI.fx,L=FG.fx[k];if(!im.width||!L)return false;const n=L.length,r=L[((Math.round(i)%n)+n)%n][0];x.save();x.globalAlpha=al;x.imageSmoothingEnabled=true;x.drawImage(im,r[0],r[1],r[2],r[3],X-r[4]*s,Y-(r[5]-FXA[k])*s,r[2]*s,r[3]*s);x.restore();return true}
{const s0=spr2;spr2=function(i,X,Y,w,rot=0,al=1,flip){const t=performance.now(),q=rot/6.28319;
if(i===ART2.hammer&&fxPic('hammer',-q*16,X,Y,w/44,al))return;if(i===ART2.spear&&fxPic('spear',(rot+3.14159)/6.28319*16,X,Y,w/92,al))return;if(i===ART2.skull&&fxPic('skull',Math.sin(t/500)*1.4,X,Y,w/40,al))return;if(i===ART2.sword&&fxPic('sword',t/110,X,Y+w*.2,w*i.height/i.width/112,al))return;if(i===ART2.bone&&fxPic('bone',q*8,X,Y,w/34,al))return;return s0(i,X,Y,w,rot,al,flip)}}
{const a0=ancAxe,b0=axeAt;ancAxe=function(X,Y,z,r,k){if(!FGI.fx.width)return a0(X,Y,z,r,k);glowAt(X,Y,20*z,ANCK[k][0],.4*x.globalAlpha);fxPic('axe',r/6.28319*16,X,Y,z*.8,x.globalAlpha)};axeAt=function(X,Y,r){if(!fxPic('axe',r/6.28319*16,X,Y,.86))b0(X,Y,r)}}
/* fireballs and falling stars have a burning rock at the heart */
{const s0=shot;shot=function(s){const r=s0(s);if(r&&s.kind=='fire')fxPic('meteor',performance.now()/70,s.x,s.y-24,.3);return r};const m0=OVER.meteor;OVER.meteor=(a,q)=>{m0(a,q);const u=q*q;fxPic('meteor',performance.now()/60,a.x+(1-u)*190,a.y-20-(1-u)*430,.86)}}
/* convergence: three burning stones circle the caster while the beam holds */
{const b0=beamDraw;beamDraw=function(H){b0(H);const t=performance.now();for(let i=0;i<3;i++){const a=t/260+i*2.094,X=p.x+Math.cos(a)*42,Y=p.y-26+Math.sin(a)*19;glowAt(X,Y,24,ELEM[i],.8);fxPic('meteor',t/90+i*3,X,Y,.24)}}}

/* ----- raised skeletons ----- */
skeletons=function(){for(const m of[...mins].sort((a,b)=>a.y-b.y)){m.age=m.age||0;const T=performance.now(),dx=m.x-(m.lx??m.x),dy=m.y-(m.ly??m.y),mv=Math.hypot(dx,dy)>.2;m.lx=m.x;m.ly=m.y;if(mv){m.dir=Math.atan2(dy,dx);m.gone=(m.gone||0)+Math.hypot(dx,dy);m.mvT=T}
const up=Math.max(0,Math.min(1,(m.age-(m.wait||0)-.12)/.5)),e=up*up*(3-2*up),sw=m.cd>.45&&m.hitOnce?1-(m.cd-.45)/.35:-1;if(!up||!FGI.fx.width)continue;if(sw>=0&&sw<1){const f=near(m,130);if(f)m.dir=Math.atan2(f.y-m.y,f.x-m.x)}
const h=m.giant?98:50,s=h/84,F=FG.fx,walk=T-(m.mvT||-9e9)<120,L=sw>=0&&sw<1?F.sk_atk[sw<.3?0:sw<.6?1:2]:walk?F.sk_walk[Math.floor((m.gone||0)/(h*.12))%8]:F.sk_idle[Math.floor(T/600+m.x)%2],a=easeTo(m,'hd',m.dir??1.57,14);
x.fillStyle='#0006';x.beginPath();x.ellipse(m.x,m.y+10,h*.28,h*.09,0,0,7);x.fill();x.save();if(up<1){x.beginPath();x.rect(m.x-80,m.y-150,160,162);x.clip()}figure('fx',L[sideOf(a,8)],m.x+(up<1?Math.sin(T/25)*1.5:0),m.y+11+(1-e)*h,s,1,up<1?0:.34);x.restore();if(m.army)glowAt(m.x,m.y-h*.4,h*.5,'#8a5cff',.16)}};

/* ----- Become Death ----- */
function reapFig(X,Y,H,k,bob,al){const F=FG.fx,b=DEATH;if(!FGI.fx.width)return false;const t=performance.now(),q=b.arc>0?1-b.arc/.36:-1,L=q>=0?F.rp_atk[q<.14?0:q<.42?1:q<.75?2:3]:F.rp_idle[Math.floor(t/170)%4];if(al>.5)easeTo(b,'hd',b.spin>0?t/50%6.28319:q>=0?b.a:p.face??1.2,q>=0?24:12);figure('fx',L[sideOf(b.hd??1.2,16)],X,Y+16+bob,H*2/118*(.8+.2*k),al,al>.5?.4:0);return true}

/* ----- the Ancients: his own forefathers, in light ----- */
const ANCF={};function ancFrame(k,L,r){const key=k+L+r[0]+'_'+r[1];if(ANCF[key])return ANCF[key];const c=document.createElement('canvas');c.width=r[2]+4;c.height=r[3]+4;const g=c.getContext('2d'),d=darkOf(FGI.bar),im=FGI.bar,a=(i,X,Y)=>g.drawImage(i,r[0],r[1],r[2],r[3],X,Y,r[2],r[3]);for(const[u,v]of[[1,2],[3,2],[2,1],[2,3]])a(d,u,v);g.globalCompositeOperation='source-in';g.fillStyle=ANCK[k][1];g.fillRect(0,0,c.width,c.height);g.globalCompositeOperation='source-over';a(im,2,2);g.globalCompositeOperation='source-atop';g.globalAlpha=.42;g.fillStyle=ANCK[k][0];g.fillRect(0,0,c.width,c.height);return ANCF[key]=c}
{const d0=drawAnc;drawAnc=function(a,H){if(!FGI.bar.width)return d0(a,H);const F=FG.bar,t=performance.now(),b=ANC,al=Math.min(1,b.age*3)*.94,run2=a.sp>30;let L=run2?F.walk[Math.floor(a.stride/9)%8]:F.idle[Math.floor(t/620)%2];if(a.st=='leap'||a.st=='last')L=F.atk[a.t>.3?0:a.t>.14?1:3];if(a.st=='throw')L=F.atk[a.t>.16?0:3];if(a.st=='fall')L=F.atk[1];if(a.st=='spin')L=F.atk[2];
const vx=a.x-(a.ox??a.x),vy=a.y-(a.oy??a.y);a.ox=a.x;a.oy=a.y;if(Math.hypot(vx,vy)>.4&&Math.hypot(vx,vy)<60)a.dir=Math.atan2(vy,vx);if(a.st=='throw')a.dir=a.aim;if(a.st=='spin')a.hd=t/55%6.28319;else easeTo(a,'hd',a.dir??(a.left?3.1:0),16);
const r=L[sideOf(a.hd,16)],c=ancFrame(a.k,'',r),z=H*1.38/FIGPX,Y=a.y+14-a.z;x.fillStyle='#0007';x.globalAlpha=.8*Math.max(.25,1-a.z/300);x.beginPath();x.ellipse(a.x,a.y+14,30,9,0,0,7);x.fill();x.globalAlpha=1;glowAt(a.x,Y-H*.6,H*1.15,ANCK[a.k][0],.34);const put=(o,q)=>{x.save();x.globalAlpha=q*al;x.imageSmoothingEnabled=true;x.drawImage(c,a.x-(r[4]+2)*z,Y+o-(r[5]+2)*z,c.width*z,c.height*z);x.restore()};if(a.z>20){put(-46,.16);put(-24,.3)}put(run2?0:Math.sin(t/300+a.k)*1.5,1);
if(a.st=='spin'){x.save();x.globalCompositeOperation='lighter';x.translate(a.x,a.y-16);x.scale(1,.5);const s=t/62;for(const o of[0,3.1416])for(let i=0;i<13;i++){const u=i/13;x.globalAlpha=(1-u)*.8;x.strokeStyle=i<2?'#fff4d8':ANCK[1][0];x.lineWidth=(1-u)*17+2;x.beginPath();x.arc(0,0,78-u*8,s+o-u*2-.1,s+o-u*2+.05);x.stroke()}x.restore()}}}

/* ----- wings, and the Guardian Angel behind him ----- */
function wingFig(X,Y,H,al){const im=FGI.wing,L=FG.wing.wing,t=performance.now();if(!im.width)return false;const r=L[Math.floor(t/95)%6][sideOf(p.hd??1.2,8)],s=H*1.12/118;x.save();x.imageSmoothingEnabled=true;for(const[m,a]of[['source-over',al],['lighter',al*.3]]){x.globalCompositeOperation=m;x.globalAlpha=a;x.drawImage(im,r[0],r[1],r[2],r[3],X-r[4]*s,Y-r[5]*s,r[2]*s,r[3]*s)}x.restore();return true}
let angelAt=null;
{const w0=wingsAt;wingsAt=function(X,Y,H){if(!wingFig(X,Y+H*.62,H,.96))w0(X,Y,H)};
const d0=drawAngel;
/* where the angel stands, and where its sword shoulder is, whichever way it faces */
angelAt=(b,H)=>{const t=performance.now(),g=1-(1-Math.min(1,b.age/.75))**3,hd=b.hd??p.hd??1.2,X=p.x-Math.cos(hd)*H*.3,Y=p.y-H*.12-Math.abs(Math.sin(hd))*H*.16+Math.sin(t/480)*4,s=H*2.45/118*(.55+.45*g);return{g,hd,X,Y,s,sx:X-Math.sin(hd)*17*s,sy:Y-91*s+Math.cos(hd)*6*s}};
const t0=angelTip;angelTip=function(b,H){if(!FGI.ang.width)return t0(b,H);const o=angelAt(b,H),bob=Math.sin(performance.now()/420)*4,rest={x:o.sx+Math.cos(o.hd)*H*1.15-Math.sin(o.hd)*H*.5,y:o.sy-H*1.35+Math.sin(o.hd)*H*.3+bob},s=b.sw;if(!s)return rest;const E=v=>v*v*(3-2*v),mix=(a,c,v)=>({x:a.x+(c.x-a.x)*v,y:a.y+(c.y-a.y)*v}),at=q=>({x:p.x+Math.cos(q)*205,y:p.y-16+Math.sin(q)*145});if(s.slam){const up={x:o.sx-Math.cos(o.hd)*H*.5,y:o.sy-H*1.9},dn={x:s.x,y:s.y};return s.u<.36?mix(rest,up,E(s.u/.36)):s.u<.6?mix(up,dn,((s.u-.36)/.24)**2):s.u<.78?dn:mix(dn,rest,E((s.u-.78)/.22))}const A=s.a-1.5*s.dir,B=s.a+1.5*s.dir;return s.u<.34?mix(rest,at(A),E(s.u/.34)):s.u<.72?at(A+(B-A)*E((s.u-.34)/.38)):mix(at(B),rest,E((s.u-.72)/.28))};
drawAngel=function(H,front){const b=ANGEL;if(!FGI.ang.width)return d0(H,front);if(!front)easeTo(b,'hd',b.sw?b.sw.a:p.hd??1.2,b.sw?11:9);/* the arm on the far side goes behind the body */const far=!b.sw&&Math.cos(b.hd)<-.25;if(front){if(!far)d0(H,1);return}if(far)d0(H,1);const t=performance.now(),out=Math.min(1,Math.max(0,b.t+.25)*2.6),{g,hd,X,Y,s}=angelAt(b,H),r=FG.ang.idle[Math.floor(t/110)%6][sideOf(hd,8)],im=FGI.ang;
glowAt(X,Y-H*1.35*g,H*2.5*g,'#ffb43a',.3*out);x.save();x.imageSmoothingEnabled=true;for(const[m,a]of[['source-over',.8],['lighter',.42]]){x.globalCompositeOperation=m;x.globalAlpha=a*g*out;x.drawImage(im,r[0],r[1],r[2],r[3],X-r[4]*s,Y-r[5]*s,r[2]*s,r[3]*s)}
x.translate(X,Y-H*2.36*g);x.scale(1,.34);x.globalCompositeOperation='lighter';for(const[l,c,a]of[[9,'#ffb52e',.45],[4,'#fff0b0',.95]]){x.globalAlpha=a*g*out;x.strokeStyle=c;x.lineWidth=l;x.beginPath();x.arc(0,0,H*.32*g,0,7);x.stroke()}x.restore();x.globalAlpha=1}}

/* =====================================================================
   HALLS CUT OPEN: walls have height and thickness. Their tops shift as you
   walk, their outsides drop into the dark, and light pools on the floor
   ===================================================================== */
function hallMass(g,is,rim){const[a,b]=rim||['#24221f','#6b6452'];for(let j=0;j<GR;j++)for(let i=0;i<GC;i++)if(is(i,j)&&!is(i,j+1)){const X=i*TS-(is(i-1,j)?0:50),W=TS+(is(i-1,j)?0:50)+(is(i+1,j)?0:50),Y=(j+1)*TS;const q=g.createLinearGradient(0,Y,0,Y+210);q.addColorStop(0,b);q.addColorStop(.3,a);q.addColorStop(1,a+'00');g.globalAlpha=.62;g.fillStyle=q;g.fillRect(X,Y,W,210);g.globalAlpha=1;g.fillStyle='#0006';for(let k=0;k<9;k++){g.fillRect(X,Y+50+k*18,W,3);for(let u=Math.ceil((X+(k&1)*18)/36)*36-(k&1)*18;u<X+W;u+=36)g.fillRect(u,Y+50+k*18,3,18)}}}
function poolLight(g,N){const c=document.createElement('canvas'),Q=16;c.width=Math.ceil(RM.w/Q);c.height=Math.ceil(RM.h/Q);const q=c.getContext('2d');q.fillStyle='#8c8a9c';q.fillRect(0,0,c.width,c.height);q.globalCompositeOperation='lighter';const L=[...(N.lights||[]).map(l=>[l.x,l.y+20,250]),...(RM.torches||[]).map(l=>[l.x,l.y+150,230]),...(N.wins||[]).map(l=>[l.x+40,l.y+120,190])];for(const[X,Y,r]of L){const h=q.createRadialGradient(X/Q,Y/Q,0,X/Q,Y/Q,r/Q);h.addColorStop(0,'#8a8270');h.addColorStop(1,'#00000000');q.fillStyle=h;q.fillRect((X-r)/Q,(Y-r)/Q,r*2/Q,r*2/Q)}
g.save();g.globalCompositeOperation='multiply';g.imageSmoothingEnabled=true;g.drawImage(c,0,0,c.width*Q,c.height*Q);g.restore()}
/* the tops of the walls, made once a hall */
function capsOf(M){if(M.cap)return M.cap;const B=M.nave.base,Z=3,is=(i,j)=>i>=0&&j>=0&&i<GC&&j<GR&&B[j*GC+i],R2=[];for(let j=0;j<GR;j++)for(let i=0;i<GC;i++)if(is(i,j)){R2.push([i*TS,j*TS,TS,TS]);if(!is(i,j-1)){let n=0;while(n<4&&!is(i,j-1-n))n++;const h=Math.min(195,n*TS);R2.push([i*TS,j*TS-h,TS,h])}}
const mk=()=>{const c=document.createElement('canvas');c.width=Math.ceil(M.w/Z);c.height=Math.ceil(M.h/Z);return c},c=mk(),g=c.getContext('2d'),grow=(k,d)=>{k.beginPath();for(const[a,b,w,h]of R2)k.rect(a/Z-d,b/Z-d,w/Z+d*2,h/Z+d*2);k.fill()},rim=M.area?.rim||['#24221f','#6b6452','#15130f'],T=16;
g.fillStyle='#000';grow(g,T+1);const t=mk(),k=t.getContext('2d');k.fillStyle=rim[1];k.fillRect(0,0,t.width,t.height);let s=7;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;for(let y=0;y<t.height;y+=8)for(let X=(y/8&1)*-6;X<t.width;X+=12){const v=rnd();k.fillStyle=v<.5?`rgba(0,0,0,${.05+v*.36})`:`rgba(255,244,214,${(v-.5)*.22})`;k.fillRect(X,y,12,8);k.fillStyle='#0007';k.fillRect(X,y,12,1);k.fillRect(X,y,1,8);k.fillStyle='#fff2';k.fillRect(X+1,y+1,10,1)}
g.globalCompositeOperation='source-atop';g.drawImage(t,0,0);/* worn bright edge toward the room, dark edge outside */const e=mk(),q=e.getContext('2d');q.fillStyle=rim[0];grow(q,T+1);q.globalCompositeOperation='destination-out';grow(q,T-2);g.globalAlpha=.8;g.drawImage(e,0,0);g.globalAlpha=1;g.fillStyle='#efe2ba55';grow(g,2);g.fillStyle='#0009';grow(g,0);g.globalCompositeOperation='destination-out';g.fillStyle='#000';grow(g,0);
const d=mk(),u=d.getContext('2d');u.drawImage(c,0,0);u.globalCompositeOperation='source-atop';u.globalAlpha=.66;u.fillStyle='#0a090c';u.fillRect(0,0,d.width,d.height);return M.cap=[c,d]}
function drawCaps(){const[c,d]=capsOf(RM),k0=Math.max(.65,Math.min(1,innerHeight/520)),cx=p.x,cy=p.y+70,hw=innerWidth/k0/2+60,hh=innerHeight/k0/2+70,sx=Math.max(0,Math.floor((p.x-hw)/3)),sy=Math.max(0,Math.floor((p.y-hh)/3)),sw=Math.min(c.width,Math.ceil((p.x+hw)/3))-sx,sh=Math.min(c.height,Math.ceil((p.y+hh)/3))-sy;if(sw<=0||sh<=0)return;x.save();x.imageSmoothingEnabled=false;x.globalAlpha=1;for(const f of[.2,.4,.6,.8,1]){const k=1+.055*f,cut=f<1&&sy<10&&RM.nb?.n?10-sy:0;if(cut>=sh)continue;x.save();x.translate(cx,cy);x.scale(k,k);x.translate(-cx,-cy-24*f);x.drawImage(f==1?c:d,sx,sy+cut,sw,sh-cut,sx*3,(sy+cut)*3,sw*3,(sh-cut)*3);x.restore()}x.restore()}
{const i0=inDepth;inDepth=function(){i0();if(RM.nave?.base&&RM.grid&&!FL)drawCaps()}}

/* =====================================================================
   PACKS WITH ELBOW ROOM: every monster keeps its own space
   ===================================================================== */
const okAt=(X,Y)=>RM.grid?stands(X,Y,16):X>46&&Y>96&&X<RM.w-46&&Y<RM.h-46;
function elbow(L,k){for(let i=0;i<L.length;i++){const a=L[i];for(let j=i+1;j<L.length;j++){const b=L[j];let dx=b.x-a.x,dy=(b.y-a.y)*1.22;const W=(a.ht+b.ht)*(a.b||b.b?.36:.5);if(Math.abs(dx)>W||Math.abs(dy)>W)continue;let d=Math.hypot(dx,dy);if(d>=W)continue;if(d<.5){dx=Math.cos(i*2.4+j);dy=Math.sin(i*2.4+j);d=1}const m=(W-d)/d*.5*k,mx=dx*m,my=dy*m/1.22,A=a.b?0:b.b?2:1,Bq=b.b?0:a.b?2:1;if(A&&okAt(a.x-mx*A,a.y-my*A)){a.x-=mx*A;a.y-=my*A}if(Bq&&okAt(b.x+mx*Bq,b.y+my*Bq)){b.x+=mx*Bq;b.y+=my*Bq}}}}
{const s0=spawn;spawn=function(){s0();if(RM.grid&&!practice){const L=en.filter(e=>!e.b&&!e.lair);for(let i=0;i<46;i++)elbow(L,.7);for(const e of L)e.gx=null}};
const u0=update;update=function(dt){u0(dt);if(p&&run&&!inTown&&!FL&&en.length>1)elbow(en.filter(e=>e.hp>0&&!e.dash&&!(e.wait2>0)&&Math.abs(e.x-p.x)<900&&Math.abs(e.y-p.y)<700),Math.min(.5,dt*7))}}
/* a quick white blink when something is hit */
const WHITE=new WeakMap();function whiteOf(im){let c=WHITE.get(im);if(c||!im.width)return c||im;c=document.createElement('canvas');c.width=im.width;c.height=im.height;const g=c.getContext('2d');g.drawImage(im,0,0);g.globalCompositeOperation='source-in';g.fillStyle='#fff4e0';g.fillRect(0,0,c.width,c.height);WHITE.set(im,c);return c}

/* townsfolk give the portal, the test chest and the gate a wide berth */
{const r0=roomy2;roomy2=(X,Y)=>r0(X,Y)&&((X-757)/215)**2+((Y-540)/165)**2>1&&Math.hypot(X-TPT[0],Y-TPT[1])>74&&Math.hypot(X-TC[0],Y-TC[1])>70&&Math.hypot(X-ARCH[0],Y-ARCH[1])>110;
for(const f of TF)if(!f.post&&!roomy2(f.x,f.y))for(let k=0;k<400;k++){const X=300+k*37%900,Y=640+k*53%290;if(roomy2(X,Y)){f.x=f.hx=X;f.y=f.hy=Y;break}}}

/* ===== the portal: a clean doorway of white and gold light ===== */
drawTP=function(X,Y,age=9){const t=performance.now(),u=Math.min(1,age*1.8),s=u<1?1-Math.pow(1-u,3):1;x.save();glowAt(X,Y-50,130,'#ffdf9a',(.42+.04*Math.sin(t/700))*s);x.save();x.translate(X,Y+4);x.scale(1,.32);x.globalCompositeOperation='lighter';x.globalAlpha=.55*s;const g=x.createRadialGradient(0,0,6,0,0,62);g.addColorStop(0,'#fff3cc');g.addColorStop(.5,'#ffc85a88');g.addColorStop(1,'#ffc85a00');x.fillStyle=g;x.beginPath();x.arc(0,0,62,0,7);x.fill();x.restore();
if(TPS.width){const n=Math.floor(t/140)%12,h=132*s,w=96*(.12+.88*s);x.imageSmoothingEnabled=true;x.drawImage(TPS,n*96,0,96,132,X-w/2,Y+12-h,w,h)}for(let i=0;i<8;i++){const q=(t/2600+i/8)%1;x.globalAlpha=Math.sin(q*Math.PI)*.8*s;x.fillStyle=i%2?'#fff6d8':'#ffd978';x.fillRect(Math.round(X+Math.sin(i*2.4+q*1.5)*30),Math.round(Y-4-q*104),2,2)}x.restore()};
tpBtn.innerHTML='<svg viewBox="0 0 48 48" aria-hidden="true"><ellipse cx="24" cy="23" rx="9.5" ry="15" fill="#fff1c4" fill-opacity=".9" stroke="#e8b95a" stroke-width="2.5"/><ellipse cx="24" cy="23" rx="4.5" ry="9" fill="#fff"/><path d="M12 40h24" stroke="#e8b95a" stroke-width="2.5" stroke-linecap="round"/></svg><span></span>';

/* if the game is ever paused with nothing open, wake it */
let stillFor=0,stillAt=0;{const h0=hud;hud=function(){h0();const n=performance.now(),dt=Math.min(100,n-stillAt);stillAt=n;const open=$('menu').style.display=='block'||titleOn||moving||deathBox.classList.contains('on')||[...document.querySelectorAll('.screen,dialog')].some(e=>e.offsetParent!==null);if(!run&&p&&!open){stillFor+=dt;if(stillFor>900){stillFor=0;run=1;console.warn('woke a stuck pause')}}else stillFor=0}}

/* leaving town: the mossy arch is the way into the woods. The small gate beside it holds the test areas */
SPOTS[4][2]='Enter the Gloomwood';SPOTS[4][3]=()=>goZone(1);SPOTS[4][0]=1343;SPOTS[4][1]=664;NPC[4]=[1343,610];SPOTS.push([1462,832,'Open the test gate',()=>gate()]);NPC.push([1467,765]);
