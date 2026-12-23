
/* =====================================================================
   THE WORLD: areas after the cathedral. Each area is one entry in AREAS.
   kind 'out' = open ground with trails (uses the forest map maker)
   kind 'in'  = halls and passages (uses the cathedral map maker)
   Art names start with z_ and live in one sheet per theme (SHEETS).
   ===================================================================== */
const AK={},SHEETS={};
function addSheet(name,url,map){const im=IM(url);SHEETS[name]=im;for(const k in map)AK[k]=[im,map[k]]}
/*SHEETDATA*/
SHEETS.hellart=HELL;for(const k in HM)AK["h_"+k]=[HELL,HM[k]];
const pickOf=a=>a[R()*a.length|0];
const AREAS=[/*AREADATA*/];
function areaOf(w){return AREAS.find(a=>w>=a.from&&w<=a.to)||null}
{const s0=sprOf;sprOf=k=>AK[k]||s0(k)}
const spr=(g,k,X,Y,z=1,al=1)=>{const q=AK[k]||sprOf(k);if(!q||!q[0].width)return;const[a,b,w,h]=q[1];g.globalAlpha=al;g.drawImage(q[0],a,b,w,h,X,Y,w*z,h*z);g.globalAlpha=1};
/* a pattern made from one tile, at sheet scale */
function patOf(g,k){const[im,[a,b,w,h]]=AK[k],c=document.createElement('canvas');c.width=w;c.height=h;c.getContext('2d').drawImage(im,a,b,w,h,0,0,w,h);return g.createPattern(c,'repeat')}
/* furnish an open area: things in rows or scattered, one cell each, low ones can be shot over */
function furnish(A,m,offTrail){const{g,soft,rooms,wet}=m,low=new Uint8Array(GC*GR),out=[],decals=[];
const clear=(i,j,w,h)=>{for(let b=-1;b<=h;b++)for(let a=-1;a<=w;a++)if(!g[(j+b)*GC+i+a])return false;return true};
const block=(i,j,w,h,lo)=>{for(let b=0;b<h;b++)for(let a=0;a<w;a++){const n=(j+b)*GC+i+a;g[n]=0;soft[n]=0;if(lo)low[n]=1}};
const exit=rooms.find(r=>r.exit);
rooms.forEach((r,ri)=>{const st=ri==0;
if(A.rows&&!st)for(let j=r.j-5;j<=r.j+5;j+=3)for(let i=r.i-9+(j&1);i<=r.i+9;i+=3){const X=(i+.5)*TS,Y=(j+.5)*TS;if(offTrail(X,Y)<1.95||R()<A.rowGap||wet(X,Y)<1.6||r==exit&&Math.abs(i-r.i)<4)continue;if(!clear(i,j,1,1))continue;const[k,z]=pickOf(A.rows);block(i,j,1,1,1);out.push({k,x:X,y:Y+18,z,f:R()<.3});if(A.rowDecal&&R()<.45)decals.push([pickOf(A.rowDecal),X,Y+62])}
let want=A.big?2+(R()*2|0):0;for(let n=0;n<60&&want>0&&!st;n++){const[k,z,w,h,lo,lit,lift]=pickOf(A.big),i=Math.round(r.i+(R()-.5)*r.a*1.5),j=Math.round(r.j+(R()-.5)*r.b*1.4),X=(i+w/2)*TS,Y=(j+h)*TS;if(offTrail(X,Y-h*TS/2)<2+w/2||wet(X,Y)<1.7||Math.hypot(i-r.i,j-r.j)<2||r==exit&&j<r.j+1&&Math.abs(i-r.i)<4||!clear(i,j,w,h))continue;block(i,j,w,h,lo);out.push({k,x:X,y:Y-8,z,lit,lift,big:300});want--}
for(let n=0;n<(A.nDecal||0);n++){const X=(r.i+(R()-.5)*r.a*1.7)*TS,Y=(r.j+(R()-.5)*r.b*1.6)*TS;if(offTrail(X,Y)>1.2&&wet(X,Y)>1.5)decals.push([pickOf(A.decal),X,Y])}
/* lights beside the trail */
if(A.lamp&&!(st&&A.front&&wave==A.from))for(let n=0,c=0;n<40&&c<2;n++){const i=Math.round(r.i+(R()-.5)*r.a*1.6),j=Math.round(r.j+(R()-.5)*r.b*1.5),X=(i+.5)*TS,Y=(j+.5)*TS,o=offTrail(X,Y);if(o<1.7||o>3||r==exit&&j<r.j&&Math.abs(i-r.i)<4||wet(X,Y)<1.6||!clear(i,j,1,1))continue;block(i,j,1,1,1);out.push({k:A.lamp[0],x:X,y:Y+14,z:A.lamp[1],lit:A.lamp[2],lift:A.lamp[3],lx:A.lamp[4]||0,f:false});c++}});
/* the building you came out of, on the first wave of the area */
let front=null;if(A.front&&wave==A.from){const r=rooms[0],[k,cw]=A.front,jb=r.j-2,h=cw>>1;for(let j=Math.max(0,jb-7);j<jb;j++)for(let i=r.i-h-1;i<=r.i+h+1;i++){g[j*GC+i]=0;soft[j*GC+i]=0}for(let i=r.i-h+1;i<r.i+h;i++)for(let j=jb;j<jb+2;j++){g[j*GC+i]=1;soft[j*GC+i]=1}front={k,x:(r.i+.5)*TS,y:jb*TS+22,w:cw*TS}}
return{low,out,decals,front}}
/* paint open ground */
const SCR=document.createElement('canvas');
function paintOut(){const A=RM.area,W=RM.wood,P=WZ,c=document.createElement('canvas'),{floor,edge}=shapes();RM.floorPath=floor;RM.edgePath=edge;c.width=RM.w/P;c.height=RM.h/P;RM.bg=c;
const wait=[...new Set([WIM,NIM,...Object.values(SHEETS)])].find(i=>!i.width);if(wait){wait.addEventListener('load',()=>{if(RM.bg===c)paintOut()},{once:true});return}
const g=c.getContext('2d'),w=c.width,h=c.height,door=RM.door;g.imageSmoothingEnabled=false;
const out=RM.seamN?[[RM.exitRoom.x,RM.exitRoom.y],[door.x,RM.top],[door.x,-200]]:[[RM.exitRoom.x,RM.exitRoom.y],[door.x,door.y],[door.x+6,RM.top-60],[door.x-10,RM.top-150],[door.x+20,RM.top-290]],trails=A.exitWave==wave?W.trails:[...W.trails,out];
for(let Y=0;Y<h;Y+=48)for(let X=0;X<w;X+=48)spr(g,pickOf(A.ground),X,Y);
/* trail strength, wetness and shade, worked out at a third of the size */
const Q=3,lw=Math.ceil(RM.w/Q),lh=Math.ceil(RM.h/Q),M=document.createElement('canvas');M.width=lw>>1;M.height=lh>>1;const m=M.getContext('2d',{willReadFrequently:true});m.scale(.5/Q,.5/Q);m.lineCap=m.lineJoin='round';for(let k=0;k<9;k++){m.strokeStyle=`rgb(${(k+1)*28},0,0)`;m.lineWidth=168-k*17;for(const q of trails){m.beginPath();q.forEach(([X,Y],i)=>i?m.lineTo(X,Y):m.moveTo(X,Y));m.stroke()}}
const tr=m.getImageData(0,0,M.width,M.height).data,MW=M.width,MH=M.height;
const dep=new Float32Array(GC*GR).fill(99);{const q=[];for(let n=0;n<GC*GR;n++)if(RM.grid[n]||W.low?.[n]||W.wet((n%GC+.5)*TS,((n/GC|0)+.5)*TS)<1.2){dep[n]=0;q.push(n)}for(let e=0;e<q.length;e++){const i=q[e]%GC,j=q[e]/GC|0;for(let b=-1;b<2;b++)for(let a=-1;a<2;a++){const I=i+a,J=j+b,n=J*GC+I;if(I<0||J<0||I>=GC||J>=GR)continue;const d=dep[q[e]]+(a&&b?1.4:1);if(d<dep[n]-.01){dep[n]=d;q.push(n)}}}}
/* small blocked cells inside a clearing should not darken the ground */
const lit=Float32Array.from(RM.soft);for(let n=0;n<lit.length;n++)if(W.low?.[n])lit[n]=1;for(const o of W.lone){const i=Math.round(o.x/TS)-1,j=Math.round((o.y-20)/TS)-1;for(let b=-1;b<3;b++)for(let a=-1;a<3;a++){const n=(j+b)*GC+i+a;lit[n]=Math.max(lit[n],a>=0&&a<2&&b>=0&&b<2?.8:.7);dep[n]=0}}
const layer=()=>{const L=document.createElement('canvas');L.width=lw;L.height=lh;const q=L.getContext('2d');return{L,q,I:q.createImageData(lw,lh)}},LS=layer(),LA=layer(),LB=layer(),LW=A.wet?layer():null,sd=R()*100;
for(let y=0;y<lh;y++){const Y=(y+.5)*Q;for(let X=0;X<lw;X++){const px=(X+.5)*Q,n=(y*lw+X)*4+3,n1=vn(X/19+sd,y/15),n3=vn(X/5.3,y/4.7+sd),fl=field(lit,px,Y),de=field(dep,px,Y);
const dv=tr[(Math.min(MH-1,y>>1)*MW+Math.min(MW-1,X>>1))*4]/255+(n1-.5)*.5+(n3-.5)*.22,wt=A.wet?W.wet(px,Y)+(n3-.5)*.09:9;let l=1;
if(wt<1){LW.I.data[n]=255;l=wt>.93?(A.hot?1:.5):1}else if(wt<1.13)l=A.hot?.55:.5+(wt-1)*2;
else if(dv>.5){LA.I.data[n]=255;if(dv>.62)LB.I.data[n]=255;l=dv<.535?.5:dv<.57?.8:1}else if(dv>.46)l=.7;
if(fl<.5&&wt>1.1)l*=Math.max(.1,.68-de*.17);else if(fl<.62&&wt>1.1)l*=.86;LS.I.data[n]=255*(1-l)}}
const T=SCR;T.width=w;T.height=h;const t=T.getContext('2d');t.imageSmoothingEnabled=false;
const lay=(L,k)=>{L.q.putImageData(L.I,0,0);t.globalCompositeOperation='source-over';t.clearRect(0,0,w,h);t.fillStyle=patOf(t,k);t.fillRect(0,0,w,h);t.globalCompositeOperation='destination-in';t.drawImage(L.L,0,0,w,h);g.drawImage(T,0,0)};
lay(LA,A.trail);if(A.stones)lay(LB,A.stones);if(LW)lay(LW,A.liquid);blendGround(g,1/P,A.wet?(X,Y)=>W.wet(X,Y)<1.16:null);LS.q.putImageData(LS.I,0,0);
g.save();g.scale(1/P,1/P);for(const[k,X,Y]of W.decals||[]){const q=sprOf(k)[1];spr(g,k,Math.round(X-q[2]*P/2),Math.round(Y-q[3]*P/2),P,.95)}
g.restore();if(A.tint){g.globalCompositeOperation='multiply';g.fillStyle=A.tint;g.fillRect(0,0,w,h);g.globalCompositeOperation='source-over'}g.drawImage(LS.L,0,0,w,h);
const BC=A.bridge||['#4a3524','#5a412b','#664b32','#7d5e40','#140d09'];
for(const o of W.bridges){const X=Math.round((o.x-o.w)/P),Y=Math.round((o.y-o.h)/P),bw=Math.round(o.w*2/P),bh=Math.round(o.h*2/P);g.fillStyle='#0009';g.fillRect(X+2,Y+bh,bw-4,9);g.fillStyle=BC[4];g.fillRect(X-2,Y-2,bw+4,bh+4);for(let i=0;i<bw;i+=10){g.fillStyle=BC[R()*3|0];g.fillRect(X+i,Y+(R()*3|0),9,bh-(R()*3|0));g.fillStyle=BC[3];g.fillRect(X+i,Y+2,1,bh-5);g.fillStyle='#0005';for(let z=0;z<4;z++)g.fillRect(X+i+2+(R()*6|0),Y+5+(R()*(bh-12)|0),1,3+(R()*8|0))}for(const e of[0,bh-7]){g.fillStyle=BC[4];g.fillRect(X-4,Y+e-1,bw+8,9);g.fillStyle=BC[1];g.fillRect(X-3,Y+e,bw+6,6);g.fillStyle=BC[3];g.fillRect(X-3,Y+e,bw+6,2)}}
/* what stands around the edges */
W.trees=[];const F=W.front,free2=(X,Y,r)=>!W.trees.some(o=>Math.hypot(o.x-X,(o.y-Y)*1.35)<r),add=(q,X,Y)=>{const mx=mixProp(A.tall.includes(q),X,Y);if(mx){W.trees.push(mx);return}const k=Array.isArray(q)?q[0]:q,z=(Array.isArray(q)?q[1]:1)*(.93+R()*.16);W.trees.push({k,x:X,y:Y,z,f:R()<.5,lit:Array.isArray(q)?q[2]:0,lift:Array.isArray(q)?q[3]:0,big:240})},ow=A.exitWave==wave?150:96,onOut=(X,Y)=>RM.seamN&&Y<RM.top+30&&Math.abs(X-door.x)<118||RM.seamS&&(Y>=RM.h||Y>RM.h-420&&Math.abs(X-RM.back.x)<112)||Y<RM.top+50&&Y>RM.top-(A.exitWave==wave?60:420)&&Math.abs(X-door.x)<ow+(RM.top-Y)*.06;
for(const o of W.lone)add(pickOf(A.lone||A.tall),o.x,o.y);
for(let Y=40;Y<RM.h+130;Y+=40)for(let X=10+(Y/40%2)*30;X<RM.w;X+=58){const a=X+(R()-.5)*34,b=Y+(R()-.5)*22,i=Math.max(0,Math.min(GC-1,Math.floor(a/TS))),j=Math.max(0,Math.min(GR-1,Math.floor(b/TS))),d=b>=RM.h?3:dep[j*GC+i];if(d<.9||A.wet&&W.wet(a,b)<1.35||onOut(a,b)||F&&Math.abs(a-F.x)<F.w/2+50&&b<F.y+70&&b>F.y-330||W.bridges.some(o=>Math.abs(a-o.x)<o.w+75&&b>o.y-o.h-20&&b<o.y+o.h+175))continue;
let up=9;for(let e=0;e<5;e++)if(j-e>=0&&RM.grid[(j-e)*GC+i]){up=e;break}
if(field(RM.soft,a,b)>.3||field(RM.soft,a-26,b)>.46||field(RM.soft,a+26,b)>.46)continue;
if(up<=1){if(R()<.62&&free2(a,b,46))add(pickOf(A.short),a,b)}else if(d<1.5&&R()<.4){if(free2(a,b,44))add(pickOf(A.short),a,b)}else if(free2(a,b,up<=2?70:A.gap||58))add(up<=2&&R()<.5?pickOf(A.short):pickOf(A.tall),a,b)}
W.trees.push(...(W.extra||[]));if(F)W.trees.push({k:F.k,x:F.x,y:F.y,z:1,wall:1,big:420});RM.props=W.trees;
W.small=[];if(A.blade)for(let k=0;k<230;k++){const X=R()*RM.w,Y=R()*RM.h;if(stands(X,Y,18)&&!(A.wet&&W.wet(X,Y)<1.3))W.small.push({x:X,y:Y,s:R()*7})}
W.flies=Array.from({length:A.motes?90:0},()=>({x:R()*RM.w,y:R()*RM.h,s:R()*9}));W.lamps=[];W.pads=[]}
/* paint halls */
function paintIn(){const A=RM.area,N=RM.nave,P=WZ,c=document.createElement('canvas'),{floor,edge}=shapes(),B=N.base;c.width=RM.w/P;c.height=RM.h/P;RM.bg=c;RM.floorPath=floor;RM.edgePath=edge;
const wait=[NIM,...Object.values(SHEETS)].find(i=>!i.width);if(wait){wait.addEventListener('load',()=>{if(RM.bg===c)paintIn()},{once:true});return}
const g=c.getContext('2d');g.imageSmoothingEnabled=false;g.scale(1/P,1/P);const put=(k,X,Y,z=1)=>spr(g,k,X,Y,P*z),is=(i,j)=>i>=0&&j>=0&&i<GC&&j<GR&&B[j*GC+i],cells=f=>{for(let j=0;j<GR;j++)for(let i=0;i<GC;i++)if(is(i,j))f(i,j)};
g.fillStyle=A.void||'#08070a';g.fillRect(0,0,RM.w,RM.h);const rim=A.rim;
cells((i,j)=>{g.fillStyle=rim[0];g.fillRect(i*TS-21,j*TS-6,TS+42,TS+30)});cells((i,j)=>{g.fillStyle=rim[1];g.fillRect(i*TS-9,j*TS,TS+18,TS+12)});cells((i,j)=>{g.fillStyle=rim[2];g.fillRect(i*TS-3,j*TS,TS+6,TS+4)});
hallMass(g,is,rim);g.save();const F=new Path2D();cells((i,j)=>F.rect(i*TS,j*TS,TS,TS));g.clip(F);for(let Y=0;Y<RM.h;Y+=72)for(let X=0;X<RM.w;X+=72)put(R()<.045?pickOf(A.floorRare):pickOf(A.floor),X,Y);
blendGround(g,1/P);if(A.carpet)for(const[X,a,b]of N.carpets){const q=AK[A.carpet][1];for(let Y=a;Y<b;Y+=q[3]*P){const hh=Math.min(q[3]*P,b-Y);g.drawImage(AK[A.carpet][0],q[0],q[1],q[2],hh/P,Math.round(X-q[2]*P/2),Y,q[2]*P,hh)}}
for(const[k,X,Y]of N.decals){const q=sprOf(k)[1];put(k,Math.round(X-q[2]*P/2),Math.round(Y-q[3]*P/2))}g.restore();
const WH=150;for(let j=4;j<GR;j++)for(let i=0;i<GC;i++){if(!is(i,j)||is(i,j-1)||(is(i-1,j)&&!is(i-1,j-1)))continue;let e=i;while(is(e,j)&&!is(e,j-1))e++;let n=0;while(n<4){let q=true;for(let a=i;a<e;a++)if(is(a,j-1-n))q=false;if(!q)break;n++}
const X0=i*TS,X1=e*TS,YB=j*TS,H=Math.min(WH,n*TS-4),L=X1-X0;g.save();g.beginPath();g.rect(X0,YB-H,L,H);g.clip();let last='';for(let X=X0;X<X1;X+=72){let k;do k=X+72>X1||R()<.3?pickOf(A.wall):pickOf(A.wallRich);while(k==last&&A.wallRich.length>1&&k!=A.wall[0]);last=k;put(mixWall(YB,k),X,YB-WH)}
const sh=g.createLinearGradient(0,YB-H,0,YB);sh.addColorStop(0,'#0006');sh.addColorStop(.35,'#0000');sh.addColorStop(1,'#0005');g.fillStyle=sh;g.fillRect(X0,YB-H,L,H);g.restore();
if(H>120){const cnt=Math.max(1,Math.round(L/300));for(let q=0;q<cnt;q++){const X=X0+L*(q+.5)/cnt+(cnt>1?0:L*.2);if(!N.used.some(u=>u[2]==j&&X+20>u[0]*TS&&X-20<u[1]*TS)&&Math.abs(X-RM.door.x)>110||Math.abs(YB-RM.top)>TS)RM.torches.push({x:X,y:YB-84})}}
g.fillStyle=rim[3];g.fillRect(X0-9,YB-H-9,L+18,9);g.fillStyle=rim[1];g.fillRect(X0-9,YB-H-3,L+18,6);g.fillStyle='#0b0a0c';g.fillRect(X0-9,YB-H-12,L+18,3);
const q=g.createLinearGradient(0,YB,0,YB+54);q.addColorStop(0,'#000a');q.addColorStop(1,'#0000');g.fillStyle=q;g.fillRect(X0,YB,L,54)}
g.save();g.clip(F);if(A.tint){g.globalCompositeOperation='multiply';g.fillStyle=A.tint;g.fillRect(0,0,RM.w,RM.h)}g.globalCompositeOperation='lighter';g.fillStyle=A.lift||'#070605';g.fillRect(0,0,RM.w,RM.h);for(const o of RM.torches){const q=g.createRadialGradient(o.x,o.y+90,0,o.x,o.y+90,230);q.addColorStop(0,A.pool||'#ff9a3a26');q.addColorStop(1,'#0000');g.fillStyle=q;g.fillRect(o.x-230,o.y-140,460,460)}
g.globalCompositeOperation='source-over';poolLight(g,N);g.lineJoin='round';for(const[lw,a]of[[60,'#0002'],[30,'#0003'],[12,'#0004']]){g.strokeStyle=a;g.lineWidth=lw;g.stroke(edge)}g.restore()}
/* moving parts under your feet */
function areaFloor(){const A=RM.area,W=RM.wood,t=performance.now(),v=A.void||'#07090a';x.fillStyle=v;for(const[a,b,c,d]of[[-900,-600,900,RM.h+1200],[RM.w,-600,900,RM.h+1200],[0,-600,RM.w,600],[0,RM.h,RM.w,600]])x.fillRect(a,b,c,d);
if(W&&A.wet){const gl=(X,Y,s,l)=>{const u=(t/2600+s)%1;x.globalAlpha=Math.sin(u*Math.PI)*.7;x.fillStyle=A.glint;x.fillRect(Math.round(X/3)*3,Math.round((Y+u*26)/3)*3,l,3)};
if(W.river&&Math.abs(W.rx(p.y)-p.x)<1100){const y0=Math.floor((p.y-420)/26),y1=(p.y+420)/26;for(let i=y0;i<y1;i++){const Y=i*26;if(Y<0||Y>RM.h||W.bridges.some(o=>Y>o.y-o.h-40&&Y<o.y+o.h+8))continue;const q=Math.sin(i*12.9)*.5;gl(W.rx(Y)+q*W.rw(Y)*1.2,Y,i*.37,12+(i&3)*6);if(A.hot&&i%5==0)glowAt(W.rx(Y),Y,190,A.hot,.2+.05*Math.sin(t/500+i))}}
for(const o of W.ponds)if(inView(o,200)){for(let i=0;i<5;i++)gl(o.x+Math.sin(i*2.4+o.s)*o.a*.5,o.y+Math.cos(i*1.9+o.s)*o.b*.4-13,i*.23+o.s,9+(i&1)*6);if(A.hot)glowAt(o.x,o.y,o.a*1.8,A.hot,.3+.06*Math.sin(t/600+o.s))}x.globalAlpha=1}
if(W&&A.blade)for(const o of W.small)if(inView(o,30)){const X=Math.round(o.x),Y=Math.round(o.y),s=Math.round(Math.sin(t/800+o.x*.02+o.s)*2);x.fillStyle=A.blade[0];for(const[a,l]of[[-9,12],[-3,18],[3,15],[9,11]])x.fillRect(X+a+(l>13?s:0),Y-l,3,l);x.fillStyle=A.blade[1];for(const[a,l]of[[-6,12],[0,15],[6,9]])x.fillRect(X+a+(l>13?s:0),Y-l,3,l)}
if(RM.nave)for(const l of RM.nave.lights)if(inView(l,260))glowAt(l.x,l.y,l.r,A.glow,.34+.05*Math.sin(t/240+l.x));
for(const o of RM.props)if(o.lit&&inView(o,200))glowAt(o.x+(o.lx||0),o.y-(o.lift||30),o.lit,o.gl||A.glow,.42+.06*Math.sin(t/190+o.x));x.globalAlpha=1}
/* the way on */
function areaDoor(){const A=RM.area,X=RM.door.x,Y=RM.top,t=performance.now(),D0=A.exitWave==wave?A.exit:A.door,[shut,opened,z,dy=0]=D0;
if(RM.wood&&D0===A.door){/* two posts, with a barrier between them until the way is open */const q=sprOf(shut)[1],w=q[2]*WZ*z;for(const s of[-1,1])wsp(shut,X+s*(46+w/2),Y+16,z,s>0);if(!open&&A.bar)wsp(A.bar[0],X,Y+14,A.bar[1]);if(open){glowAt(X,Y-30,170,A.glow,.42+.08*Math.sin(t/500));for(let i=0;i<9;i++){const u=(t/2200+i/9)%1;x.globalAlpha=Math.sin(u*Math.PI);x.fillStyle='#ffe9a8';x.fillRect(X+Math.sin(i*2.3)*40,Y+10-u*110,3,3)}x.globalAlpha=1}return}
const k=open?opened:shut,q=sprOf(k)[1],w=q[2]*WZ*z,h=q[3]*WZ*z;spr(x,k,Math.round(X-w/2),Math.round(Y-h+dy),WZ*z);if(open){glowAt(X,Y-46,130,A.glow,.6+.1*Math.sin(t/400));glowAt(X,Y+24,120,A.glow,.35)}}
/* a title card when you walk into a new part of the world */
const areaCard=document.createElement('div');areaCard.id='areaCard';areaCard.innerHTML='<b></b><span></span>';document.body.append(areaCard);
const STORY={1:['The Gloomwood','Something in the woods has been taking people from the town.'],6:['The Fallen Cathedral','The trail leads to the old cathedral. Its candles are lit again.'],/*STORY*/};
let cardAt=0;function showCard(){const s=STORY[wave];if(!s||practice||FL)return;areaCard.firstChild.textContent=s[0];areaCard.lastChild.textContent=s[1];areaCard.className='on';msg='';msgT=0;clearTimeout(cardAt);cardAt=setTimeout(()=>areaCard.className='',4600)}
{const s0=spawn;spawn=function(){s0();if(!PREP)showCard()}}

/* =====================================================================
   TOWN PORTAL: press the button, a portal opens beside you, tap it to go
   to town. The fight freezes and waits. The way back is free.
   ===================================================================== */
const TPI={/*TPICONS*/},TPCOST=40,TPBOOK=600,TPMAX=20,TPLOOSE=10;GI[17]=IM(TPI.scr);GI[18]=IM(TPI.bok);
let TPR=null,HOLD=null,tpTap=null;const TPT=[600,625];
/* once you own the book, loose scrolls live inside it: never more than TPMAX in all */
const tpOf=()=>{const q=p.tp||(p.tp={s:3,b:0,c:0});if(q.b&&q.s){q.c=Math.min(TPMAX,q.c+q.s);q.s=0}return q},tpLeft=()=>{const q=tpOf();return q.s+(q.b?q.c:0)};
const tpBtn=document.createElement('button');tpBtn.id='tpBtn';tpBtn.setAttribute('aria-label','Town portal');tpBtn.innerHTML=`<img src="${TPI.pic}" alt=""><span></span>`;rollBtn.after(tpBtn);
function pressTP(){if(!p||!run||p.dying>0)return;if(inTown)return;/* the way back is the portal itself */
/* standing by an open portal: use it. Anywhere else: the old one closes and a new one opens here, for another charge */
const old=TPR;if(old&&Math.hypot(old.x-p.x,old.y-p.y)<170){say('Tap the portal to go to town');return}
const q=tpOf();if(!practice){if(q.b&&q.c>0)q.c--;else if(q.s>0)q.s--;else{say(old?'No scrolls left. Your old portal is still open':q.b?'Your book is empty. Refill it at the merchant':'You need a town portal scroll. The merchant sells them');return}}
let at=null;for(const r of[74,60,48])for(const a of[0,Math.PI,-.7,Math.PI+.7,.7,Math.PI-.7,-1.57,1.57]){const X=p.x+Math.cos(a)*r,Y=p.y+Math.sin(a)*r*.8;if(!at&&walkable(X,Y))at={x:X,y:Y}}if(!at)at={x:p.x,y:p.y};
TPR={...at,map:RM,t:performance.now(),free:practice};sfx('portal');say(old?'Old portal closed. Tap the new one':'Tap the portal to go to town');save()}
tpBtn.onpointerdown=e=>{e.preventDefault();pressTP()};
addEventListener('keydown',e=>{if(e.target.tagName!='INPUT'&&!e.repeat&&e.key.toLowerCase()=='t')pressTP()});
function tpLeave(){noWay();const was=practice;HOLD={open,FL,wave,practice,en,eb,hz,mins,sh,fx,corpses,drops,zones,SPK,ROCK,cds,RM,x:p.x,y:p.y,r:p.r};
en=[];eb=[];hz=[];mins=[];sh=[];fx=[];corpses=[];drops=[];zones=[];SPK=[];ROCK=[];FL=null;practice=false;p.spin=p.ham=p.root=p.slow=p.leap=0;if(!was)bank(1);
inTown=true;joy=null;keys={};WAY=null;MOUSE.down=false;p.x=TPT[0]+52;p.y=TPT[1]+14;tpos={x:p.x,y:p.y};p.hp=maxHp();p.atkT=p.castT=p.hurtT=0;run=1;spot=null;
SPOTS.push(TPSPOT);NPC.push([TPT[0],TPT[1]-40]);sfx('portal');say(was?'Your fight is waiting':'What you carried is banked. Your fight is waiting')}
const TPSPOT=[TPT[0],TPT[1]+10,'Go back to your fight',()=>tpReturn()];
function tpUnspot(){const i=SPOTS.indexOf(TPSPOT);if(i>=0){SPOTS.splice(i,1);NPC.splice(i,1)}spot=null}
function tpReturn(){const H=HOLD;if(!H)return;HOLD=null;TPR=null;tpUnspot();noWay();({open,FL,wave,practice,en,mins,sh,fx,corpses,drops,zones,SPK,ROCK,cds,RM}=H);eb=[];hz=[];sh=[];/* nothing already in the air can hit you as you arrive */
inTown=false;joy=null;keys={};MOUSE.down=false;$('menu').style.display='none';p.x=H.x;p.y=H.y;p.r=H.r;p.map=RM;p.gx=p.x;p.gy=p.y;p.dying=p.atkT=p.castT=p.hurtT=0;p.ward=Math.max(p.ward||0,1.5);run=1;sfx('portal');say('Right where you left it');save()}
function tpDrop(){HOLD=null;TPR=null;tpUnspot()}
/* closing a shop calls town(); that must not throw the waiting fight away */
{const t0=town;town=function(n){if(HOLD&&inTown&&!n){$('menu').style.display='none';joy=null;keys={};run=1;return}tpDrop();t0(n)};
const e0=enter;enter=function(w,test){tpDrop();e0(w,test)};const f0=enterFloor;enterFloor=function(...a){tpDrop();f0(...a)};const s0=start;start=function(n){tpDrop();s0(n)};
/* during a wave test the real hero comes back before anything else starts */
const g0=gate;gate=function(){if(HOLD&&TRIAL){tpDrop();town('Test over. Nothing earned or lost.')}g0()};const h0=heroes;heroes=function(...a){if(HOLD&&TRIAL){tpDrop();town('Test over.')}return h0(...a)}}
/* an unused portal gives its charge back when you move on */
const tpRefund=()=>{const q=tpOf();if(q.b&&q.c<TPMAX)q.c++;else q.s=Math.min(TPLOOSE,q.s+1)};
{const u0=update;update=function(dt){if(TPR&&!HOLD&&!WORLD&&TPR.map!==RM){if(!TPR.free)tpRefund();TPR=null}
if(!inTown&&p&&!(p.dying>0)){for(const d of drops)if(d.pot>=9&&!d.got&&D(d,p)<34){const q=tpOf();if(d.pot==10){q.b=1;q.c=TPMAX;say('Teleport book. 20 portals home');sfx('legend');d.got=1}else if(q.b&&q.c<TPMAX){q.c++;d.got=1;say('Teleport book '+q.c+' of '+TPMAX);sfx('pick')}else if(q.s<TPLOOSE){q.s++;d.got=1;say('Town portal scroll');sfx('pick')}if(d.got)save()}
if(tpTap&&tpTap.go&&TPR){if(Math.hypot(TPR.x-p.x,TPR.y-p.y)<70){tpTap=null;return tpLeave()}if(!WAY)tpTap=null}}u0(dt)}}
{const d0=die;die=function(e){d0(e);if(practice||e.sum)return;const q=tpOf();if(e.b&&!q.b&&R()<.12)drops.push({x:e.x+26,y:e.y,pot:10,s:0,rar:3,v:0});else if(R()<(e.b?.5:.018))drops.push({x:e.x-18,y:e.y+10,pot:9,s:0,rar:0,v:0})}}
function tpHit(e){if(!TPR||inTown||!run||TPR.map!==RM)return false;const k=Math.max(.65,Math.min(1,innerHeight/520)),[ux,uy]=unTilt(e.clientX,e.clientY),X=p.x+(ux-innerWidth/2)/k,Y=p.y+(uy-innerHeight/2)/k;return Math.abs(X-TPR.x)<46&&Y>TPR.y-112&&Y<TPR.y+26}
{const D0=cv.onpointerdown,U0=cv.onpointerup;cv.onpointerdown=e=>{tpTap=null;if(!e.button&&tpHit(e))tpTap={x:e.clientX,y:e.clientY};return D0(e)};
cv.onpointerup=e=>{const T=tpTap;U0(e);if(!T||T.go||Math.hypot(e.clientX-T.x,e.clientY-T.y)>14||!TPR||p.dying>0){if(T&&!T.go)tpTap=null;return}
if(Math.hypot(TPR.x-p.x,TPR.y-p.y)<170){tpTap=null;tpLeave()}else if(e.pointerType=='mouse'){goTo({x:TPR.x,y:TPR.y+8});tpTap={go:1}}else{tpTap=null;say('Walk closer to the portal')}}}
function drawTP(X,Y,age=9){const t=performance.now(),u=Math.min(1,age*2.4),s=u<1?1-Math.pow(1-u,3):1,r=28*s,h=46*s;x.save();x.fillStyle='#0008';x.beginPath();x.ellipse(X,Y+6,30*s,9*s,0,0,7);x.fill();glowAt(X,Y-42,110,'#4aa0ff',.5+.08*Math.sin(t/260));glowAt(X,Y+4,70,'#4aa0ff',.35);x.translate(X,Y-44);
x.fillStyle='#0a1838';x.beginPath();x.ellipse(0,0,r+5,h+5,0,0,7);x.fill();const g=x.createRadialGradient(0,0,2,0,0,h);g.addColorStop(0,'#f0fbff');g.addColorStop(.3,'#8ad0ff');g.addColorStop(.7,'#2a62d0');g.addColorStop(1,'#142c70');x.fillStyle=g;x.beginPath();x.ellipse(0,0,r,h,0,0,7);x.fill();
x.lineCap='round';for(let i=0;i<5;i++){const a=t/(420+i*80)+i*1.26;x.strokeStyle=['#e8f8ff','#8ad4ff','#4a9aff'][i%3];x.lineWidth=4-i*.5;x.beginPath();x.ellipse(0,0,r*(.92-i*.16),h*(.92-i*.16),0,a,a+2.1);x.stroke()}
for(let i=0;i<7;i++){const q=(t/1500+i/7)%1,a=i*2.4+t/900;x.globalAlpha=Math.sin(q*Math.PI);x.fillStyle='#d8f2ff';x.fillRect(Math.cos(a)*(r+10)*(1-q*.5)-1.5,40*s-q*96*s,3,3)}x.restore()}
{const l0=loot;loot=function(){if(TPR&&TPR.map===RM&&!inTown)drawTP(TPR.x,TPR.y,(performance.now()-TPR.t)/1000);l0()};const f0=townFx;townFx=function(){f0();if(HOLD)drawTP(TPT[0],TPT[1])}}
{const h0=hud;hud=function(){h0();const n=tpLeft(),on=!inTown;if(inTown&&spot===TPSPOT)$('talk').style.display='none';tpBtn.style.display=on?'flex':'none';tpBtn.lastChild.textContent=TPR?'Open':n;tpBtn.style.opacity=inTown||n||TPR||practice?1:.45;tpBtn.classList.toggle('hot',!!(TPR||HOLD))}}
const tpBag=()=>{const q=tpOf();return q.b?`<span class="pot"><img src="${TPI.bok}" alt="Teleport book">${q.c}/${TPMAX}</span>`:`<span class="pot"><img src="${TPI.scr}" alt="Town portal scrolls">${q.s}/${TPLOOSE}</span>`};
/* the merchant's shelf */
function tpShop(m,el,done){const q=tpOf(),r=el(m,'div','row'),buy=(t,f,off)=>el(r,'button','',t,f,off),im=k=>`<img class="ic" src="${TPI[k]}" alt="">`;
if(q.b){const miss=TPMAX-q.c,n=Math.min(miss,Math.floor(p.gold/TPCOST));buy(im('scr')+`Scroll into book, ${TPCOST} gold (${q.c}/${TPMAX})`,()=>{p.gold-=TPCOST;q.c++;done('Your book holds '+q.c+' of '+TPMAX+'.')},!n);buy(im('bok')+(miss?`Refill book +${n||miss}, ${(n||miss)*TPCOST} gold`:'Book is full'),()=>{p.gold-=n*TPCOST;q.c+=n;done('Your book holds '+q.c+' of '+TPMAX+'.')},!n)}
else{buy(im('scr')+`Portal scroll, ${TPCOST} gold (${q.s}/${TPLOOSE})`,()=>{p.gold-=TPCOST;q.s++;done('Scroll bought.')},p.gold<TPCOST||q.s>=TPLOOSE);buy(im('bok')+`Teleport book, ${TPBOOK} gold (${TPMAX} portals)`,()=>{p.gold-=TPBOOK;q.b=1;q.c=TPMAX;done('The book is yours. 20 portals home.')},p.gold<TPBOOK)}}

/* testing: the last wave of every area, in gold. Clear it and walk out to see the next area */
const CROSS=[[5,'Cathedral'],[10,'Graveyard'],[14,'Catacombs'],[19,'Volcanic Ruins'],[24,'Buried Forge'],[28,'Crystal Cavern'],[35,'Abyssal Depths'],[42,'Hell'],[47,'Final boss']];
function crossings(m){const h=t=>{const e=document.createElement('p');e.style.cssText='margin:12px 0 6px;color:#ffd98a;font-weight:600';e.textContent=t;m.append(e)};h('Last wave before a new area. Clear it, then walk out to cross over');
const g=document.createElement('div');g.style.cssText='display:grid;grid-template-columns:repeat(3,1fr);gap:8px';for(const[w,n]of CROSS){const b=document.createElement('button');b.innerHTML='<b style="font-size:16px">Wave '+w+'</b><br><small>to '+n+'</small>';b.style.cssText='margin:0;width:auto;text-align:center;padding:9px 4px;background:#6b4a10;border:2px solid #ffc94a;color:#fff3d0';b.onclick=()=>{save();TRIAL=JSON.stringify({p,wave});enter(w)};g.append(b)}m.append(g);h('Any other wave')}
