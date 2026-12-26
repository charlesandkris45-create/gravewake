
/* =====================================================================
   BUILD 56: the Sorcerer's fire, storm, sparks and ice made real, and the
   Paladin hits with the shield he is holding (pictures: art-source/world/skillfx)
   ===================================================================== */
let SKX=0,SFL=null,SCL=null,SBL=null;
function skillArt(d){const f=IM(d.f),k=IM(d.k),b=IM(d.p),q=IM(d.x);q.decode().then(()=>SBL=q).catch(()=>0);FG.palb={bash:d.pm};FGI.palb=b;Promise.all([f.decode(),k.decode(),b.decode()]).then(()=>{SFL=f;SCL=k;SKX=1}).catch(()=>0)}
const bashOn=()=>SKX&&cls=='Paladin'&&p.sk===4,bashIx=q=>p.chg?1:q<.3?0:q<.76?1:2;

/* ---- fire. Three different fires of twenty frames, each running into itself ---- */
function flamePic(X,Y,h,s,al){const t=performance.now()/1000,v=Math.abs(Math.floor(s*7.3))%3,f=Math.floor(t*17+s*5.7)%20,z=h/92,w=80*z*(Math.floor(s*3.1)%2?-1:1);x.save();x.globalAlpha=al;x.translate(X,Y);x.globalCompositeOperation='screen';if(w<0)x.scale(-1,1);x.drawImage(SFL,f*80,v*126,80,126,-Math.abs(w)/2,-118*z,Math.abs(w),126*z);x.restore()}
{const f0=flameAt;flameAt=function(X,Y,h,s,al){return SKX?flamePic(X,Y,h*1.12,s,Math.min(1,al*1.1)):f0(X,Y,h,s,al)}}
{const a0=allyDraw;allyDraw=function(m){if(m.al!='fw'||!SKX)return a0(m);if(m.age<=0)return;const t=performance.now(),g=Math.min(1,m.age*4,m.t*1.8),k=m.ash?.55:1,e=1-Math.pow(1-g,3);
if(!GHOST)zcrackAt('#ff7420',m.x,m.y+4,38*k,.85*g,.52);glowAt(m.x,m.y-18*k,80*k,'#ff5a12',.30*g);glowAt(m.x,m.y+6,46*k,'#ffb040',.22*g);
flamePic(m.x-11*k,m.y+2,66*k*e,m.s+1.7,g*.92);flamePic(m.x+12*k,m.y+4,72*k*e,m.s+4.1,g*.95);flamePic(m.x+Math.sin(m.s*9)*4,m.y+9,(84+Math.sin(m.s*5)*14)*k*e,m.s,g);
for(let i=0;i<3;i++){const u=(t/(900+i*230)+m.s*.7+i*.37)%1;x.globalAlpha=(1-u)*g;x.fillStyle=u<.4?'#ffe0a0':'#ff8a30';const s=u<.5?3:2;x.fillRect(m.x+Math.sin(m.s*4+i*2.2+u*5)*17*k,m.y-22*k-u*98*k,s,s)}x.globalAlpha=1}}

/* ---- lightning: one jagged line, broken again and again, with forks ---- */
function jag(x1,y1,x2,y2,am,sd){let P=[[x1,y1],[x2,y2]],s=sd*9301+7;const r=()=>(s=(s*16807+11)%2147483647)/2147483647-.5;r();r();for(let a=am;a>1.6;a*=.54){const Q=[P[0]];for(let i=1;i<P.length;i++){const[A,B]=P[i-1],[C2,D2]=P[i],l=Math.hypot(C2-A,D2-B)||1,k=r()*2*a;Q.push([(A+C2)/2-(D2-B)/l*k,(B+D2)/2+(C2-A)/l*k],[C2,D2])}P=Q}return P}
const BOLTC=[['#140f3c',4.2,.5],['#4a55e8',2.6,.75],['#a8c0ff',1.5,.95],['#ffffff',.7,1]];
function boltLine(P,w,al){x.lineCap='round';x.lineJoin='round';for(const[c,k,a]of BOLTC){x.globalAlpha=al*a;x.strokeStyle=c;x.lineWidth=Math.max(1,w*k);x.beginPath();P.forEach(([X,Y],i)=>x[i?'lineTo':'moveTo'](X,Y));x.stroke()}x.globalAlpha=1}
OVER.sbolt=(a,q)=>{const sd=a.seed+Math.floor(q*5),al=q<.45?1:Math.max(0,1-(q-.45)/.55),P=jag(a.x,a.y,a.x2,a.y2,Math.min(46,Math.hypot(a.x2-a.x,a.y2-a.y)*.17),sd);glowAt(a.x2,a.y2,96,'#7a8cff',.7*al);glowAt(a.x,a.y,70,'#8a7aff',.5*al);
for(let i=0;i<3;i++){const k=P[Math.floor(P.length*(.25+i*.2))],d=(i%2?1:-1)*(.5+.3*i),b=Math.atan2(a.y2-a.y,a.x2-a.x)+d,l=34+((sd*37+i*19)%38);boltLine(jag(k[0],k[1],k[0]+Math.cos(b)*l,k[1]+Math.sin(b)*l,11,sd+i*5),.8,al*.8)}boltLine(P,2.1,al);
if(!a.g1){a.g1=1;zpuff(1,a.x2,a.y2+12,.6);vShake(.07)}for(let i=0;i<7;i++){const b=i*.9+sd,l=10+q*44;x.globalAlpha=al;x.fillStyle=i%2?'#dfe8ff':'#7a90ff';x.fillRect(a.x2+Math.cos(b)*l,a.y2+8+Math.sin(b)*l*.5-Math.sin(q*3.1)*16,3,3)}x.globalAlpha=1};
/* a charged bolt runs along the ground and leaves its own path burning behind it */
{const s0=shot;shot=function(s){if(s.kind!='spark'||GHOST&&!s.tr)return s0(s);const X=s.x,Y=s.y+4,t=performance.now(),T=s.tr||(s.tr=[]),n=Math.floor(t/48),L=T[T.length-1];if(!L||Math.hypot(L[0]-X,L[1]-Y)>11){T.push([X,Y,t]);if(T.length>12)T.shift()}while(T.length&&t-T[0][2]>420)T.shift();
const sd=Math.abs(Math.floor(s.w0*97))+n;glowAt(X,Y,46,'#3a58ff',.38);glowAt(X,Y,16,'#cfdcff',.55);
for(let i=1;i<=T.length;i++){const A=T[i-1],B=T[i]||[X,Y],al=Math.pow(i/(T.length+1),1.3);boltLine(jag(A[0],A[1],B[0],B[1],6,sd+i*13),.7+al*.9,al);if((sd+i*7)%5==0){const b=(sd*i)%6.28;boltLine(jag(A[0],A[1],A[0]+Math.cos(b)*24,A[1]+Math.sin(b)*14,6,sd+i),.6,al*.8)}}
for(let i=0;i<5;i++){const b=i*1.257+(sd%7)*.31,l=11+((sd*31+i*17)%15);boltLine(jag(X,Y,X+Math.cos(b)*l,Y+Math.sin(b)*l*.62-(i==2?9:0),5,sd+i*3),.75,1)}
x.fillStyle='#fff';x.beginPath();x.arc(X,Y,3.6,0,7);x.fill();return true}}

/* ---- the storm over his head ---- */
let STF=0,STN=0;
{const h0=hero;hero=function(H){h0(H);if(!SKX||inTown||!p?.st||p.dying>0||!(p.tst>0))return;const t=performance.now(),g=Math.min(1,p.tst*1.5,Math.max(0,Math.max(14+(p.tstR||1),p.tstM||0)-p.tst)*2+.05),f=Math.floor(t/210)%8,u=t/210%1,X=p.x+Math.sin(t/1700)*7,Y=p.y-H*2.02+Math.sin(t/1100)*4,W=236*1.14,h=96*1.14;
x.save();x.globalAlpha=.26*g;x.fillStyle='#05060e';x.beginPath();x.ellipse(p.x,p.y+12,92,34,0,0,7);x.fill();
x.strokeStyle='#a8b8e0';x.lineWidth=1.4;for(let i=0;i<18;i++){const v=(t/520+i*.618)%1,X1=X-86+(i*53%172)-v*14,Y1=Y+20+v*(p.y+16-Y-20);x.globalAlpha=.34*g*(1-v*.5);x.beginPath();x.moveTo(X1,Y1);x.lineTo(X1-3,Y1+13);x.stroke()}
if(t>STN){STN=t+380+Math.random()*900;STF=t}const fl=Math.max(p.tstK>.6?1-(.75-p.tstK)/.15:0,(1-(t-STF)/150)*.75);
for(const[ff,a]of[[f,1],[(f+1)%8,u]]){x.globalAlpha=g*a*.97;x.drawImage(SCL,ff*236,0,236,96,X-W/2,Y-h/2,W,h)}
if(fl>0){x.globalAlpha=Math.min(1,fl)*g;x.drawImage(SCL,f*236,96,236,96,X-W/2,Y-h/2,W,h);glowAt(X-16,Y+8,120,'#6a7cff',.4*fl*g);const s=Math.floor(STF)%997,a=X-60+(s%50);boltLine(jag(a,Y+6,a+44+(s%30),Y+10+(s%12),9,s),.6,Math.min(1,fl)*g)}x.restore()}}

/* ---- ice over the whole of him ---- */
const ICEC=new WeakMap();let ICEP=null,ICEON=0;const ICEB=document.createElement('canvas');
function icePat(){if(ICEP)return ICEP;const N=96,c=document.createElement('canvas');c.width=c.height=N;const g=c.getContext('2d'),I=g.createImageData(N,N),D=I.data,P=[];let s=5;const r=()=>(s=s*16807%2147483647)/2147483647;for(let i=0;i<34;i++)P.push([r()*N,r()*N,r()]);
for(let y=0;y<N;y++)for(let X=0;X<N;X++){let a=1e9,b=1e9,k=0;for(const[u,v,w]of P){let dx=Math.abs(u-X),dy=Math.abs(v-y);dx=Math.min(dx,N-dx);dy=Math.min(dy,N-dy)*.72;const d=dx*dx+dy*dy;if(d<a){b=a;a=d;k=w}else if(d<b)b=d}const e=Math.sqrt(b)-Math.sqrt(a),o=(y*N+X)*4,h=e<1.1?1:.18+.5*k+.2*vn(X/7,y/7);D[o]=90+165*h;D[o+1]=165+90*h;D[o+2]=232+23*h;D[o+3]=e<1.1?235:70+110*k}g.putImageData(I,0,0);return ICEP=c}
/* one frame of him, cast in ice: a hard bright rim, and facets you can still see him through */
function iceCoat(im,r){let c=ICEC.get(r);if(c)return c;const m=4,w=r[2]+m*2,h=r[3]+m*2,mk=()=>{const q=document.createElement('canvas');q.width=w;q.height=h;return q};c=mk();const g=c.getContext('2d'),D=(G,X,Y)=>G.drawImage(im,r[0],r[1],r[2],r[3],X,Y,r[2],r[3]);
for(let i=0;i<12;i++)D(g,m+Math.cos(i*.5236)*2.6,m+Math.sin(i*.5236)*2.6);g.globalCompositeOperation='source-in';const G=g.createLinearGradient(0,0,w*.5,h);G.addColorStop(0,'#f2fcff');G.addColorStop(.4,'#8fd4ff');G.addColorStop(1,'#2f78d8');g.fillStyle=G;g.fillRect(0,0,w,h);
g.globalCompositeOperation='destination-out';D(g,m,m);const q=mk(),k=q.getContext('2d');D(k,m,m);k.globalCompositeOperation='source-in';k.fillStyle=k.createPattern(icePat(),'repeat');k.fillRect(0,0,w,h);g.globalCompositeOperation='source-over';g.globalAlpha=.80;g.drawImage(q,0,0);g.globalAlpha=1;ICEC.set(r,c);return c}
{const f0=figure;figure=function(n,r,X,Y,s,al=1,shade=.4){f0(n,r,X,Y,s,al,shade);if(!ICEON||!r||!FGI[n]?.width||n!=HFIG[cls])return;const c=iceCoat(FGI[n],r),m=4,t=performance.now(),dx=X-(r[4]+m)*s,dy=Y-(r[5]+m)*s,w=c.width*s,h=c.height*s;x.save();x.globalAlpha=al*ICEON*(.80+.10*Math.sin(t/300));x.drawImage(c,dx,dy,w,h);
/* the glint that runs over it */
const u=(t/1500)%1.5;if(u<1){if(ICEB.width<c.width||ICEB.height<c.height){ICEB.width=Math.max(ICEB.width,c.width);ICEB.height=Math.max(ICEB.height,c.height)}const g=ICEB.getContext('2d');g.globalCompositeOperation='source-over';g.clearRect(0,0,ICEB.width,ICEB.height);g.drawImage(c,0,0);g.globalCompositeOperation='source-in';const at=(c.width+c.height)*u,G=g.createLinearGradient(at-34,-20,at,14);G.addColorStop(0,'#ffffff00');G.addColorStop(.5,'#ffffff');G.addColorStop(1,'#ffffff00');g.fillStyle=G;g.fillRect(0,0,ICEB.width,ICEB.height);x.globalCompositeOperation='lighter';x.globalAlpha=al*ICEON*.95;x.drawImage(ICEB,0,0,c.width,c.height,dx,dy,w,h)}x.restore()}}
{const h0=hero;hero=function(H){const on=SKX&&!inTown&&p?.st&&!(p.dying>0)&&p.farm>0,t=performance.now(),g=on?(p.farm<2.5?.55+.45*Math.sin(t/80):1):0;if(!on)return h0(H);
glowAt(p.x,p.y+10,66,'#5ab8ff',.30*g);x.save();x.globalAlpha=.5*g;x.strokeStyle='#dff4ff';x.lineWidth=1.5;for(let i=0;i<9;i++){const a=i*.698+.3,l=20+(i*13%17);boltFrost(p.x,p.y+12,a,l)}x.restore();
const shard=f=>{for(let i=0;i<4;i++){const a=t/1100+i*1.571,b=Math.sin(a);if((b>0)!=f)continue;x.globalAlpha=g*(f?1:.75);x.save();x.translate(p.x+Math.cos(a)*34,p.y-H*.40+b*13+Math.sin(t/400+i)*4);x.rotate(-1.57+Math.sin(t/700+i*2)*.22);grit('p_ice',0,0,.40+b*.07);x.restore()}x.globalAlpha=1};shard(false);const f=p.farm;ICEON=g;p.farm=0;try{h0(H)}finally{p.farm=f;ICEON=0}shard(true);
glowAt(p.x,p.y-H*.42,H*.62,'#6ac4ff',(.20+.07*Math.sin(t/260))*g);for(let i=0;i<7;i++){const v=(t/(1500+i*170)+i*.41)%1,k=Math.sin(v*3.14);x.globalAlpha=k*g;x.fillStyle='#fff';const X=p.x+Math.sin(i*2.6)*25,Y=p.y-H*(.1+.8*((i*.37)%1)),s=1+3*k;x.fillRect(X-s,Y-.6,s*2,1.2);x.fillRect(X-.6,Y-s,1.2,s*2)}for(let i=0;i<6;i++){const v=(t/2100+i/6)%1;x.globalAlpha=(1-v)*.32*g;x.fillStyle='#d8f0ff';x.beginPath();x.ellipse(p.x+Math.sin(i*1.9+t/900)*(18+v*22),p.y+12-v*15,10+v*13,4+v*5,0,0,7);x.fill()}x.globalAlpha=1}}
function boltFrost(X,Y,a,l){const X2=X+Math.cos(a)*l,Y2=Y+Math.sin(a)*l*.45;x.beginPath();x.moveTo(X+Math.cos(a)*9,Y+Math.sin(a)*4);x.lineTo(X2,Y2);for(const s of[-.6,.6]){const M=X+Math.cos(a)*l*.65,N=Y+Math.sin(a)*l*.3;x.moveTo(M,N);x.lineTo(M+Math.cos(a+s)*l*.3,N+Math.sin(a+s)*l*.14)}x.stroke()}

/* ---- the skill tester has the set powers too: both class sets with their own button, and the burst the common sets give ---- */
var LABSET=null;const labSetKeys=()=>[OWNSET[cls],BIGSET[cls]].filter(k=>BTNSET[k]),LSP={};
function labSetPic(k){const id=cls+k;if(LSP[id])return LSP[id];if(!SPR[cls]?.atk?.[0]?.width)return null;const was=setBtn.cl;setBtn.cl='';try{setPic(k)}catch(e){return null}if(setBtn.cl!=k)return null;const c=document.createElement('canvas');c.width=c.height=128;c.getContext('2d').drawImage(setBtn.firstChild,0,0);setBtn.cl='';return LSP[id]=c.toDataURL()}
const labSetKey=()=>labSetKeys().map(k=>labSetPic(k)?1:0).join('');
function labSets(d,E){E(d,'b').textContent='Set powers';for(const k of[...labSetKeys(),'']){const n=k?BTNSET[k]:SETPOW[cls][0],src=k?labSetPic(k):skPic({Sorcerer:'chain',Barbarian:'split',Necromancer:'gaze',Paladin:'holy'}[cls]),b=E(d,'button','',`<img src="${src||''}" alt="">`);b.setAttribute('aria-label',n);b.onpointerdown=e=>{e.preventDefault();e.stopPropagation();labSet(k)}}}
function labSet(k){if(!run||p.dying>0)return;if(inTown)return say('Set powers only work outside town');if(BEAM||TITAN>0&&k==OWNSET[cls]||DEATH||HEAVEN||ANGEL||STORM)return say('Wait until this one is over');labBox.querySelector('.nm').textContent=k?BTNSET[k]+', '+k+' set':SETPOW[cls][0]+', common sets';if(!k){if(!setPower())say('No monsters near enough');return}LABSET=k;beamCd=0;converge();beamCd=0}
/* as Death he has four moves of his own */
function labReap(g,E){const I=reaperIcons();RMOVE.slice(0,4).forEach((m,i)=>{const b=E(g,'button','',`<img src="${I?.[i]||''}" alt="">`);b.setAttribute('aria-label',m[0]);b.onpointerdown=e=>{e.preventDefault();e.stopPropagation();if(DEATH?.cds)DEATH.cds[i]=0;labBox.querySelector('.nm').textContent=m[0];cast(i)}})}
document.head.insertAdjacentHTML('beforeend',`<style>#labBox .st{display:grid;grid-template-columns:repeat(4,1fr);gap:7px;justify-items:center;align-items:center;margin-bottom:8px}#labBox .st b{font:600 16px/1 'Grenze Gotisch',serif;color:#ffe2a0;text-align:center;text-shadow:0 1px 3px #000,0 0 6px #000}#labBox .st button{width:53px;height:53px;margin:0;padding:0;border:2px solid #ffe2a0;border-radius:50%;background:#1b130c;overflow:hidden;box-shadow:0 0 10px #ffc84a99}#labBox .st img{width:100%;height:100%}#labBox .st button:active{transform:scale(.96)}@media(max-height:400px){#labBox .gr{gap:5px}#labBox .gr button{width:47px;height:47px}#labBox .st{gap:5px}#labBox .st button{width:47px;height:47px}#labBox .who button{height:27px}#labBox .who,#labBox .st{margin-bottom:4px}}</style>`);
