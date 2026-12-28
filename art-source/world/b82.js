/* =====================================================================
   BUILD 96: every skill has a sound of its own, the hero runs, minions
   have a mind of their own, fog for the Poison Nova, more fire in the
   Fire Nova, real ice in the Frozen Orb, and no more craters
   ===================================================================== */

/* ---- the marks things leave: what the skill was made of, and nothing where there is nothing to leave. The ground only breaks where a blow truly splits it ---- */
const MARKS={};
function markPic(k){if(MARKS[k])return MARKS[k];const N=192,c=document.createElement('canvas');c.width=c.height=N;const g=c.getContext('2d'),I=g.createImageData(N,N),D=I.data,C=N/2;
for(let j=0;j<N;j++)for(let i=0;i<N;i++){const u=(i-C)/C,v=(j-C)/C,d=Math.hypot(u,v);if(d>1)continue;const a=Math.atan2(v,u),n=vn(i/17,j/17)*.6+vn(i/6+30,j/6)*.4,e=1-d-.34*(vn(Math.cos(a)*3+7,Math.sin(a)*3+7)),o=(j*N+i)*4;let f=Math.max(0,Math.min(1,e*3.2))*(.45+.75*n);if(f<=0)continue;f=Math.min(1,f);
if(k=='char'){const h=Math.max(0,vn(i/3.1+9,j/3.1+4)-.70)*3.4*Math.min(1,e*2.6);D[o]=14+240*h;D[o+1]=10+105*h;D[o+2]=8+22*h;D[o+3]=205*f+50*h}
else if(k=='rot'){D[o]=34+46*n;D[o+1]=58+58*n;D[o+2]=14+12*n;D[o+3]=150*f}
else if(k=='dark'){D[o]=16;D[o+1]=10;D[o+2]=24;D[o+3]=165*f}
else{const r=.5+.5*Math.sin(a*14+Math.sin(a*5)*2),h=(1-d)*(1-d);D[o]=255;D[o+1]=196+40*h;D[o+2]=96+110*h;D[o+3]=Math.min(255,150*f*(.35+.65*r)*(1-d)+150*h*h)}}
g.putImageData(I,0,0);return MARKS[k]=c}
const NOMARK=(()=>{const c=document.createElement('canvas');c.width=c.height=2;return c})(),SPLITS=new Set(['#3a2416','#c83410']),MKOF={};
{const z0=zcrackPic;zcrackPic=c=>{if(SPLITS.has(c))return z0(c);let k=MKOF[c];if(!k){const m=/^#(..)(..)(..)/.exec(c)||[0,'80','70','60'],[r,g,b]=m.slice(1,4).map(v=>parseInt(v,16)),hi=Math.max(r,g,b),lo=Math.min(r,g,b),s=(hi-lo)/(hi||1);let h=hi==lo?0:hi==r?((g-b)/(hi-lo)+6)%6:hi==g?(b-r)/(hi-lo)+2:(r-g)/(hi-lo)+4;h*=60;k=MKOF[c]=s<.55||hi<150?'none':h<33||h>345?'char':h<62?'holy':h<165?'rot':h<235?'frost':'dark'}return k=='none'?NOMARK:k=='frost'?rimePic():markPic(k)}}

/* light does not throw up rock: the slabs round Judgment and Heaven's Fist are gone */
{const mute=id=>{const o=SKDO[id];if(!o)return;SKDO[id]=function(q){NOSLAB=performance.now()+1300;return o.call(SKDO,q)}};mute('judge');mute('fist');const o=OVER.fslab;OVER.fslab=(a,q)=>{if(a.no==null)a.no=performance.now()<NOSLAB;if(!a.no)o(a,q)}}
var NOSLAB=0;
/* ---- fog: soft, uneven and never a circle ---- */
const FOGS={};
function fogPic(k){if(FOGS[k])return FOGS[k];const P={rot:[[22,48,14],[86,136,34]],rot2:[[70,120,26],[178,214,70]],ice:[[120,165,205],[236,248,255]],smoke:[[18,15,14],[66,58,52]]}[k],N=96;return FOGS[k]=[0,1,2,3].map(q=>{const c=document.createElement('canvas');c.width=c.height=N;const g=c.getContext('2d'),I=g.createImageData(N,N),D=I.data;for(let j=0;j<N;j++)for(let i=0;i<N;i++){const u=(i-48)/48,v=(j-48)/48,d=Math.hypot(u,v),n=vn(i/19+q*5,j/19+q*3)*.55+vn(i/9+q*7,j/9)*.3+vn(i/4.5,j/4.5+q)*.15,f=Math.max(0,1-d*1.02)*Math.max(0,n*1.9-.42);if(f<=0)continue;const o=(j*N+i)*4,s=Math.min(1,Math.max(0,n*1.5-.35-v*.25));for(let m=0;m<3;m++)D[o+m]=P[0][m]+(P[1][m]-P[0][m])*s;D[o+3]=255*Math.min(1,f*1.25)}g.putImageData(I,0,0);return c})}
const fog=(k,i,X,Y,w,al,rot=0,sq=.72)=>{if(al<=.01)return;x.save();x.translate(X,Y);x.scale(1,sq);x.rotate(rot);x.globalAlpha=al;x.drawImage(fogPic(k)[i&3],-w/2,-w/2,w,w);x.restore()};

/* Poison Nova: a bank of poison fog that rolls out over the ground, thickest at its front, and hangs about after it has passed */
function pring2(a,q,near){const e=1-Math.pow(1-q,1.7),r=a.r*e,n=Math.max(12,Math.min(30,8+r*.13|0)),al=Math.min(1,q*9)*Math.min(1,(1-q)*2.6);if(r<26)return;for(let k=2;k>=0;k--)for(let i=0;i<n;i++){const s=i*7.31+k*3.7+a.seed,b=i*6.283/n+Math.sin(s)*.16+k*.11,rr=r-k*(20+r*.10)+Math.sin(s*2.3)*11,Y=Math.sin(b)*rr*.68;if(rr<10||(Y>0)!=near)continue;const w=(k?62:74)*(.62+.5*e)*(.85+.3*Math.sin(s*1.7)),X=a.x+Math.cos(b)*rr,Z=a.y+Y-10-14*Math.sin(Math.min(1,q*1.4)*3.14)*(k?.5:1);fog('rot',i+k,X,Z,w*1.25,al*(k?.42:.80),s+q*1.6);if(k<2)fog('rot2',i+1,X+Math.cos(b)*7,Z-7,w*.78,al*(k?.30:.66),-s-q*2.2)}}
{UNDER.pring=(a,q)=>{if(!a.mist){a.mist=1;AN.push({k:'pmist',t:0,d:2.1,seed:R()*99,x:a.x,y:a.y,r:a.r})}pring2(a,q,false)};OVER.pring=(a,q)=>pring2(a,q,true);
UNDER.pmist=(a,q)=>{const n=a.r>150?22:12,al=Math.min(1,q*3.2)*Math.min(1,(1-q)*1.7);for(let i=0;i<n;i++){const s=i*2.4+a.seed,k=Math.sqrt((i+.5)/n),r=a.r*.95*k;if(k>q*6+.1)continue;const X=a.x+Math.cos(s)*r+Math.sin(q*3+s*2)*16,Y=a.y+Math.sin(s)*r*.68-q*16;fog(i%3?'rot':'rot2',i,X,Y,88+30*Math.sin(s*3),al*(i%3?.34:.24),s+q*.9,.6)}}}

/* Fire Nova: nothing burns on the Sorcerer himself. A second ring chases the first, sparks fly and patches of ground go on burning */
{const c0=SKDO.fnova;SKDO.fnova=function(q){const o={x:p.x,y:p.y+8},r=170+4*q.r,v=c0.call(SKDO,q);if(v===false||!SFL)return v;anim('fwave',{...o,r:r*.78,wait:.15,d:.55});anim('fnspk',{...o,r,d:1.15});anim('fnpat',{...o,r,wait:.18,d:2.1});anim('fnsmk',{...o,r,wait:.30,d:1.5});vShake(.42);return v};
UNDER.fnlit=(a,q)=>{const e=1-Math.pow(1-q,2.4),al=1-q;x.save();x.translate(a.x,a.y);x.scale(1,.68);x.globalCompositeOperation='lighter';const r=a.r*(.35+.95*e),G=x.createRadialGradient(0,0,0,0,0,r);G.addColorStop(0,'#fff2c8');G.addColorStop(.28,'#ffb040');G.addColorStop(.62,'#ff5a1080');G.addColorStop(1,'#ff3a0000');x.globalAlpha=al*.85;x.fillStyle=G;x.beginPath();x.arc(0,0,r,0,7);x.fill();x.restore()};
OVER.fnbst=(a,q)=>{const L=[];for(let i=0;i<13;i++){const b=i*2.4+a.seed,k=i?18+26*Math.sqrt(i/13)*(.6+q):0,w=i*.012,u=(q-w)/.86;if(u<=0||u>=1)continue;L.push([a.x+Math.cos(b)*k*1.5,a.y+Math.sin(b)*k,(i?92:128)*(.75+.35*Math.sin(i*2.1))*Math.sin(Math.min(1,u*1.5)*1.9),i,Math.min(1,(1-u)*2.4)])}L.sort((A,B)=>A[1]-B[1]);for(const[X,Y,h,i,al]of L)if(h>6)flamePic(X,Y+4,h,a.seed+i*2.3,al)};
OVER.fnsmk=(a,q)=>{const al=Math.min(1,q*5)*(1-q);for(let i=0;i<20;i++){const b=i*2.4+a.seed,k=a.r*(.35+.65*((i*.618)%1));fog('smoke',i,a.x+Math.cos(b)*k*(1+q*.12),a.y+Math.sin(b)*k*.68-12-q*(34+i%5*9),50+58*q+i%4*8,al*.42,b+q,.85)}};
OVER.fnspk=(a,q)=>{const u=q*a.d;x.save();x.globalCompositeOperation='lighter';for(let i=0;i<54;i++){const b=i*2.4+a.seed,v=(.35+.75*((i*.618)%1))*a.r*1.35,w=1-Math.exp(-u*2.6),X=a.x+Math.cos(b)*v*w*.8,vz=150+190*((i*.37)%1),z=Math.max(0,vz*u-230*u*u),Y=a.y+Math.sin(b)*v*w*.54-z,l=z>0?6+vz*.03*(1-q):0;x.globalAlpha=Math.min(1,(1-q)*2)*(.55+.45*Math.sin(u*30+i));x.strokeStyle=i%4?'#ff8a24':'#ffe09a';x.lineWidth=1.4+i%3*.6;x.beginPath();x.moveTo(X,Y);x.lineTo(X-Math.cos(b)*l*.7,Y+(vz-460*u)*.028*(l?1:0)+1);x.stroke()}x.restore()};
OVER.fnpat=(a,q)=>{const al=Math.min(1,q*8)*Math.min(1,(1-q)*2.2),L=[];for(let i=0;i<15;i++){const b=i*2.4+a.seed*1.7,k=a.r*(.30+.62*((i*.618+.2)%1)),e=1-.45*((i*.37)%1);if(q>e)continue;L.push([a.x+Math.cos(b)*k,a.y+Math.sin(b)*k*.68,(15+13*Math.sin(i*1.9)**2)*Math.min(1,(e-q)*5),i])}L.sort((A,B)=>A[1]-B[1]);for(const[X,Y,h,i]of L)flamePic(X,Y+3,h+4,a.seed+i*3.1,al*.95)}}

/* ---- Frozen Orb: a lump of clear ice, cut rough on every side, with a cold light shut in it. Sixteen pictures of one turn, painted once ---- */
let ORBS=null;
function orbPics(){if(ORBS)return ORBS;const N=128,C=N/2,F=16;let sd=11;const rn=()=>(sd=(sd*16807)%2147483647)/2147483647,P=[];for(let i=0;i<30;i++){const z=1-2*(i+.5)/30,a=i*2.39996+rn()*.9,r=Math.sqrt(1-z*z);P.push([Math.cos(a)*r,z,Math.sin(a)*r,.70+.24*rn(),rn()])}const sheet=document.createElement('canvas');sheet.width=N*F;sheet.height=N;const g=sheet.getContext('2d');
for(let f=0;f<F;f++){const I=g.createImageData(N,N),D=I.data,t=f/F*6.28319,ct=Math.cos(t),st=Math.sin(t),Q=P.map(([X,Y,Z,h,s])=>[X*ct+Z*st,Y,Z*ct-X*st,h,s]);for(let j=0;j<N;j++)for(let i=0;i<N;i++){const u=(i-C+.5)/(C-3),v=(j-C+.5)/(C-3);let z1=9,z2=9,b0=-9,m=null,bk=null;for(const q of Q){const w=q[3]-q[0]*u-q[1]*v;if(q[2]>.02){const z=w/q[2];if(z<z1){z2=z1;z1=z;m=q}else if(z<z2)z2=z}else if(q[2]<-.02){const z=w/q[2];if(z>b0){b0=z;bk=q}}else if(w<0)b0=99}
if(!m||z1<=b0)continue;const o=(j*N+i)*4,th=Math.min(1,(z1-b0)*.7),ed=Math.max(0,1-(z2-z1)*m[2]/.075),L=Math.max(0,-.52*m[0]-.66*m[1]+.54*m[2]),sp=Math.pow(L,10),X=u*ct-z1*st,Z=u*st+z1*ct,n=vn(X*4+9,v*4+Z*3+9),vein=Math.max(0,vn(X*6+20,v*6+Z*5+5)-.72)*1.6,d2=u*u+v*v,co=Math.exp(-((u-.05)**2+(v+.02)**2)*7)*.55*th;
/* dark deep ice, lit faces, white where faces meet, the far faces showing faintly through */
let q=.10+.62*L*L+.16*(m[4]-.5)+.20*(n-.5)+(bk?.10*bk[4]:0),wh=Math.min(1,ed*(.28+.5*L)+sp*.75+vein*.42+co);q=Math.max(0,Math.min(1,q));D[o]=(16+92*q)*(1-wh)+232*wh;D[o+1]=(50+150*q)*(1-wh)+248*wh;D[o+2]=(96+150*q)*(1-wh)+255*wh;D[o+3]=255*Math.min(1,(z1-b0)*9)}g.putImageData(I,f*N,0)}
return ORBS={im:sheet,N,F}}
/* a splinter: three flat sides, one in light, one in shade */
function icicle(l){const w=l*.26;for(const[c,P]of[['#3f7fb4',[[-l*.7,0],[l*.1,w],[l,0],[l*.1,w*.15]]],['#8fcdf0',[[-l*.7,0],[l*.1,w*.15],[l,0],[l*.05,-w*.45]]],['#eefaff',[[-l*.7,0],[l*.05,-w*.45],[l,0],[0,-w]]]]){x.fillStyle=c;x.beginPath();P.forEach(([X,Y],i)=>x[i?'lineTo':'moveTo'](X,Y));x.fill()}}
{const a0=allyDraw;allyDraw=function(m){if(m.al!='orb'||!SKR())return a0(m);const O=orbPics(),t=performance.now(),G=Math.min(1,m.age*6+.2)*Math.min(1,Math.max(.3,m.t*5)),Y=m.y-30+Math.sin(t/160)*2,z=.58*G,sd=(m.a||0)*9;
/* the air behind it freezes, and rime is left on the ground */
if(!GHOST&&(m.rm||0)<t){m.rm=t+85;AN.push({k:'orbt',t:0,d:.95,seed:R()*99,x:m.x+R()*14-7,y:m.y+4,a:m.a})}
x.fillStyle='#0007';x.beginPath();x.ellipse(m.x,m.y+8,25,9,0,0,7);x.fill();glowAt(m.x,Y,104,'#2f86e0',.42);
for(let i=0;i<7;i++){const u=(t/620+i/7)%1,b=i*2.4+sd;fog('ice',i,m.x-Math.cos(m.a)*(12+u*62)+Math.cos(b)*(7+u*16),Y-Math.sin(m.a)*(10+u*46)+Math.sin(b)*(6+u*11),34+40*u,(1-u)*.38*Math.min(1,u*6),b+t/900)}
/* splinters circle it, some behind and some before */
const S=[];for(let i=0;i<9;i++){const b=t/(190+i%3*46)*(i%2?1:-1)*.9+i*2.4,k=(34+9*(i%3))*G;S.push([Math.cos(b)*k,Math.sin(b)*k*.42+(i%3-1)*9,Math.sin(b),i,b])}const sp=([X,W,d,i,b])=>{x.save();x.translate(m.x+X,Y+W);x.rotate(b*1.7+i);x.globalAlpha=d<0?.55:1;icicle((9+6*(i%3))*(1+.22*d));x.restore()};for(const s of S)if(s[2]<0)sp(s);
x.save();x.translate(m.x,Y);x.globalAlpha=1;x.imageSmoothingEnabled=true;const f=Math.floor(t/46)%O.F,w=O.N*z;x.drawImage(O.im,f*O.N,0,O.N,O.N,-w/2,-w/2,w,w);x.restore();
glowAt(m.x,Y,26,'#bfe6ff',.16+.08*Math.sin(t/60));for(const s of S)if(s[2]>=0)sp(s);
x.save();x.globalCompositeOperation='lighter';for(let i=0;i<6;i++){const u=(t/340+i*.37)%1,b=i*1.9+Math.floor(t/340+i*.37)*2.1,k=28+18*u,l=(1-u)*4.5;x.globalAlpha=Math.sin(u*3.14)*.9;x.strokeStyle='#f0faff';x.lineWidth=1.1;const X=m.x+Math.cos(b)*k,W=Y+Math.sin(b)*k*.8;x.beginPath();x.moveTo(X-l,W);x.lineTo(X+l,W);x.moveTo(X,W-l);x.lineTo(X,W+l);x.stroke()}x.restore();x.globalAlpha=1};
UNDER.orbt=(a,q)=>{const al=Math.min(1,q*6)*(1-q);x.globalAlpha=.62*al;const r=30;x.drawImage(rimePic(),a.x-r,a.y-r*.6,r*2,r*1.2);fog('ice',a.seed|0,a.x,a.y-6-q*8,46+22*q,.26*al,a.seed)}}

/* ---- minions: each stands where it likes, looks about, wanders off a little and comes back, and they do not all run at the same enemy ---- */
const IDLER={golem:[92,128],skel:[92,178],mage:[104,190],hound:[128,250],rev:[100,185]};
function idleAt(m,dt){const t=performance.now(),K=IDLER[m.al]||IDLER.skel,mv=p.moving,n=Math.max(1,mins.filter(FIGHTS).length);if(m.hm==null){m.hm=mins.indexOf(m)*2.39996+R()*.5;m.hr=K[0]+(K[1]-K[0])*R()}
if(mv){m.wk=0;m.lz=1;/* on the march: a loose crowd behind and beside him, golems in front */const f=p.face||0,b=m.al=='golem'?f+Math.sin(m.hm*3)*.8:f+Math.PI+Math.sin(m.hm*5.3)*1.75,r=m.hr*.72;return{x:p.x+Math.cos(b)*r,y:p.y+Math.sin(b)*r*.8,s:22}}
if(!m.wk||t>m.wk||D(m,p)>K[1]+70){m.wk=t+(m.al=='hound'?900+R()*2600:m.al=='golem'?4500+R()*5000:2200+R()*5200);m.lz=.34+R()*.26;let b=null,bs=-1;for(let i=0;i<9;i++){const a=m.hm+(R()-.5)*(m.al=='hound'?3.6:1.5),r=K[0]+(K[1]-K[0])*R(),q={x:p.x+Math.cos(a)*r,y:p.y+Math.sin(a)*r*.82};if(!okAt(q.x,q.y)||!see(p,q))continue;let s=200;for(const o of mins)if(o!=m&&FIGHTS(o))s=Math.min(s,Math.hypot((o.wx??o.x)-q.x,(o.wy??o.y)-q.y));if(s>bs){bs=s;b=q}if(s>62)break}if(b){m.wx=b.x;m.wy=b.y;m.hm+=(R()-.5)*.5}else if(m.wx==null){m.wx=m.x;m.wy=m.y}}
/* there already: it looks round now and then, and faces outward like somebody on watch */
if(Math.hypot(m.wx-m.x,m.wy-m.y)<16&&!(m.lk>t)){m.lk=t+1100+R()*2600;m.dir=Math.atan2(m.y-p.y,m.x-p.x)+(R()-.5)*2.2}return{x:m.wx,y:m.wy,s:12}}
const tgWant=(m,q)=>{let n=0;for(const o of mins)if(o!=m&&o.tg==q&&o.hp>0)n++;if(m.lean==null)m.lean=R()*99;const k=Math.sin(m.lean+(q.seed||q.x*.01))*.18;return(1+k)*(q.b?1:1+.42*Math.min(4,n))};
{const u0=update;update=function(dt){u0(dt);if(!p||inTown||!run||!mins.length)return;const L=mins.filter(m=>FIGHTS(m)&&m.age>(m.wait||0)+.6);if(!L.length)return;const push=(m,dx,dy)=>{const X=m.x+dx,Y=m.y+dy;if(okAt(X,Y)){m.x=X;m.y=Y}};
for(let i=0;i<L.length;i++){const a=L[i],ra=ALLYK[a.al].s;for(let j=i+1;j<L.length;j++){const b=L[j],dx=b.x-a.x,dy=(b.y-a.y)*1.25,d=Math.hypot(dx,dy)||1,w=(ra+ALLYK[b.al].s)*1.55;if(d<w){const k=Math.min(w-d,140*dt)*.5;push(a,-dx/d*k,-dy/d*k);push(b,dx/d*k,dy/d*k)}}
if(!a.tg&&!p.moving){const dx=a.x-p.x,dy=(a.y-p.y)*1.2,d=Math.hypot(dx,dy)||1,w=54+ra;if(d<w)push(a,dx/d*Math.min(w-d,110*dt),dy/d*Math.min(w-d,110*dt))}}}}

/* ---- the hero runs: he leaves the ground between one foot and the next, so his strides are long instead of quick, and he leans into it ---- */
const RUN={on:0,up:0,ln:0,v:0,s:0,t:0};
{const f0=figHero;figHero=function(a,H,...z){const n=HFIG[cls],d=H2[n];RUN.on=0;if(a!='walk'||!d||p.stride==null)return f0(a,H,...z);const t=performance.now(),e=(t-RUN.t)/1000;if(e>.012){const v=Math.max(0,p.stride-RUN.s)/e;RUN.v+=(Math.min(v,500)-RUN.v)*Math.min(1,e*9);RUN.s=p.stride;RUN.t=t}const k=RUN.v>120||e>.3?1:0;if(!k)return f0(a,H,...z);
const base=(n=='sor'||n=='nec'?.1:.125)*H,step=base/H2STEP[n],G=step*4,A=H*.27,s0=p.stride,L=G+A,h=Math.floor(s0/L),u=s0-h*L;let f;if(u<A){const q=u/A;RUN.up=Math.sin(q*3.1416)*H*.085;f=h*4%8+.02}else{RUN.up=-H*.012*Math.sin(Math.min(1,(u-A)/G*1.6)*3.1416);f=(h*4+(u-A)/step)%8}
RUN.on=1;RUN.ln=Math.cos(p.hd||0)*.20;p.stride=f*step+.001;try{return f0(a,H,...z)}finally{p.stride=s0;RUN.on=0}};
const g0=figure;figure=function(n,r,X,Y,s,al,shade){if(!RUN.on||r?.h2!=n)return g0(n,r,X,Y,s,al,shade);x.save();x.translate(X,Y-RUN.up);x.transform(1,0,-RUN.ln,1-.02*Math.abs(Math.sin(p.hd||0)),0,0);try{return g0(n,r,0,0,s,al,shade)}finally{x.restore()}}}

/* =====================================================================
   SOUND: real recordings (all public domain, art-source/world/sounds),
   mixed one by one for each skill. What a skill plays when it is used,
   and what is heard when it lands
   ===================================================================== */
const SNB={},SNL={};let SNQ=0,SNT=0;
window.sndIn=()=>{SNT=1};{const go=()=>{const s=document.createElement('script');s.src='snd.js';s.onerror=()=>setTimeout(go,8000);document.head.append(s)};setTimeout(go,900)}
/* unpacked a few at a time, those of his own hero first */
const SKOF={Paladin:'slam zeal charge cleave judge hammer bolt holy ward fist aura zap',Sorcerer:'fball fbhit fwall fhydra fnova meteor metehit ibolt icehit icetick farmor ihydra orb blizz cbolt tele lhydra zap chain tstorm strike',Necromancer:'bspear pnova bwall orain orhit cexp rskel smage golem gstomp hound revive amp weak gaze decrep pact soulhit',Barbarian:'bcleave leap dswing whirl split howl ishout roar bcall whorn zerk'},SNALL='hit1 hit2 hit3 swing1 swing2 hurt die1 die2 boom cast portal';
function sndLoad(n){if(SNB[n]!==undefined||!AC||!window.SNDB?.[n])return;SNB[n]=0;const s=atob(SNDB[n]),b=new Uint8Array(s.length);for(let i=0;i<b.length;i++)b[i]=s.charCodeAt(i);AC.decodeAudioData(b.buffer,q=>{SNB[n]=q},()=>{SNB[n]=null})}
setInterval(()=>{if(!AC||!SNT||!cls)return;const L=(SNALL+' '+SKOF[cls]).split(' ').filter(n=>SNB[n]===undefined&&SNDB[n]);L.slice(0,3).forEach(sndLoad)},120);
/* how loud they are to begin with: well under the music and the voices. Many at once are held down together, so a crowd is not a wall of noise */
const SNV=.15;let SNCMP=null;function sndOut(){if(!SNCMP){SNCMP=AC.createDynamicsCompressor();SNCMP.threshold.value=-30;SNCMP.knee.value=8;SNCMP.ratio.value=6;SNCMP.attack.value=.004;SNCMP.release.value=.18;const g=AC.createGain();g.gain.value=.8;SNCMP.connect(g);g.connect(outBus('sfx'))}return SNCMP}
/* whoever had to turn the sounds down because of build 96 starts from the middle again, once */
try{if(!localStorage.getItem('gw_snd97')){localStorage.setItem('gw_snd97','1');if(OPT.sfx<OPTDEF.sfx){OPT.sfx=OPTDEF.sfx;optSave()}}}catch(e){}
/* v: how loud, gap: how soon it may be heard again, o: where on the ground it happens */
function snd(n,{v=1,gap=60,o,r=.05,at=0}={}){if(!AC||muted)return false;const b=SNB[n];if(!b){if(b===undefined)sndLoad(n);return false}const t=performance.now();if(t+at*1000-(SNL[n]||-9e9)<gap)return true;SNL[n]=t+at*1000;let k=v*SNV,w=0;if(o&&p){const dx=o.x-p.x,d=Math.hypot(dx,o.y-p.y);k*=Math.max(.12,1-d/900);w=Math.max(-.7,Math.min(.7,dx/520))}
const s=AC.createBufferSource(),g=AC.createGain();s.buffer=b;s.playbackRate.value=1+(Math.random()*2-1)*r;g.gain.value=k;s.connect(g);let e=g;if(w&&AC.createStereoPanner){const q=AC.createStereoPanner();q.pan.value=w;g.connect(q);e=q}e.connect(sndOut());s.start(AC.currentTime+at);return true}
/* the plain sounds everything shares. The old ones are only heard until the new ones are there */
{const W=(n,f)=>{const o=SFX[n];SFX[n]=()=>{f()||o?.()}};let h=0;W('hit',()=>snd('hit'+(1+(h=(h+1+(Math.random()*2|0))%3)),{v:.55,gap:45,r:.10}));W('swing',()=>snd('swing'+(1+(Math.random()*2|0)),{v:.8,r:.10}));W('hurt',()=>snd('hurt',{v:.8,r:.08}));W('die',()=>snd('die'+(1+(Math.random()*2|0)),{v:.7,r:.12}));W('boom',()=>snd('boom',{v:.8,gap:90,r:.08}));W('cast',()=>snd('cast',{v:.7}));W('portal',()=>snd('portal',{v:.8}));W('zap',()=>snd('zap',{v:.45,gap:110,r:.12}));
const s0=sfx;sfx=function(n){if(performance.now()<SNQ&&(n=='cast'||n=='magic'||n=='boom'||n=='level'||n=='swing'||n=='portal'))return;s0(n)}}
/* what each skill plays: name, seconds from the press, how loud */
const SKS={meteor:[['meteor',0,.9],['metehit',.69,1.15]],orain:[['orain',0],['orhit',.96]],zeal:[],whirl:[],golem:[['golem',0,1.1]],rskel:[['rskel',0]],roar:[['roar',0,.7]],howl:[['howl',0,.7]],ishout:[['ishout',0,.8]],bcall:[['bcall',0,.8]],whorn:[['whorn',0,.8]],blizz:[['blizz',0]],fist:[['fist',0,1.1]]};
for(const id in SKDO){const o=SKDO[id];SKDO[id]=function(q){const t=performance.now(),k=SNQ;SNQ=t+110;const r=o.call(SKDO,q);if(r===false){SNQ=k;return r}for(const[n,at,v]of SKS[id]||[[id,0]]){snd(n,{v:v||1,at,gap:120});if(at)SNL.boom=t+at*1000+60}return r}}
/* skills that are cast the old way */
{const c0=cast;cast=function(i){const id=p?.st?.bar?.[i],a=cds[i],own=id&&!SKDO[id]&&(!DEATH||inTown),t=performance.now(),k=SNQ;if(own&&!(cds[i]>0)&&!inTown)SNQ=t+110;const r=c0(i);if(own&&cds[i]>0&&!(a>0))for(const[n,at,v]of SKS[id]||[[id,0]])snd(n,{v:v||1,at,gap:120});else if(own)SNQ=k;return r}}
{const c0=labCast;labCast=function(id){const old=!SKDO[id]&&!SKD[id].aura&&run&&!inTown;if(old)SNQ=performance.now()+110;c0(id);if(old)for(const[n,at,v]of SKS[id]||[[id,0]])snd(n,{v:v||1,at,gap:120})}}
/* and what is heard when something lands, wherever that is */
const ANS={fbhit:a=>snd('fbhit',{v:.85,gap:70,o:a}),sbolt:a=>snd('strike',{v:.9,gap:140,o:a}),zap:a=>snd('zap',{v:.4,gap:110,o:a}),dswirl:a=>cls=='Barbarian'&&p.spin>0&&snd('whirl',{v:.75,gap:165,o:a,r:.08}),barbx:a=>cls=='Paladin'&&snd('zeal',{v:.8,gap:70,r:.10}),ifall:a=>snd('icetick',{v:.32,gap:150,o:a,r:.14}),
boom:a=>a.pal=='ice'?mins.some(m=>m.al=='orb')?snd('icetick',{v:.42,gap:105,o:a,r:.14}):snd('icehit',{v:.7,gap:80,o:a}):a.pal=='soul'?snd('soulhit',{v:.5,gap:120,o:a}):a.pal=='fire'&&!(SNL.metehit>performance.now()-250)?snd('fbhit',{v:.7,gap:110,o:a}):0,
shock:a=>a.dust&&a.d<.33&&mins.some(m=>m.al=='golem')&&a.r==78?snd('gstomp',{v:.8,gap:140,o:a}):0};
{let au;const u0=update;update=function(dt){u0(dt);if(!p||!run)return;for(const a of AN)if(!a.sn&&a.t>=0){a.sn=1;const f=ANS[a.k];if(f)try{f(a)}catch(e){}}const u=p.st?.aura||null;if(au!==undefined&&u&&u!=au&&!inTown)snd('aura',{v:.8});au=u}}
/* the power of a whole set */
{const S={Sunforged:'fist',Soulreaper:'revive',Starfall:'tstorm',Bloodstorm:'zerk',Dawnbringer:'judge'},c0=converge;converge=function(){const b=beamCd,on=setOn();SNQ=performance.now()+110;const r=c0();if(beamCd>0&&!(b>0))snd(S[on]||SET_[cls],{v:1.1});else SNQ=0;return r};const SET_={Paladin:'judge',Sorcerer:'fnova',Necromancer:'rskel',Barbarian:'zerk'}}

/* what is made once is made on the title screen or in town, not in the middle of a fight */
{const J=[()=>markPic('char'),()=>markPic('holy'),()=>markPic('rot'),()=>rimePic(),()=>fogPic('rot'),()=>fogPic('rot2'),()=>fogPic('ice'),()=>cls=='Sorcerer'?orbPics():0];const w=setInterval(()=>{if(!SKR()||!(titleOn||inTown))return;const f=J.shift();if(!f)return clearInterval(w);try{f()}catch(e){}},700)}

/* ---- sparks and chips were plain squares. A spark is a short streak that thins out behind it; a chip is a splinter with a lit side and a dark side ---- */
function mote(f){const v=Math.hypot(f.vx,f.vy)||1,l=Math.min(9,2+v*.045),al=Math.min(1,f.t*5);x.save();x.globalAlpha=al;x.lineCap='round';x.lineWidth=2.1;x.beginPath();x.moveTo(f.x,f.y);x.lineTo(f.x-f.vx/v*l,f.y-f.vy/v*l);x.stroke();x.globalAlpha=al*.8;x.lineWidth=.9;x.strokeStyle='#fff';x.beginPath();x.moveTo(f.x,f.y);x.lineTo(f.x-f.vx/v*l*.4,f.y-f.vy/v*l*.4);x.stroke();x.restore()}
const ICYC={},icy=c=>ICYC[c]??(ICYC[c]=(m=>m&&parseInt(m[3],16)>170&&parseInt(m[3],16)>parseInt(m[1],16)+15?1:0)(/^#(..)(..)(..)/.exec(c||'')));
{const o=OVER.chip;if(o)OVER.chip=(a,q)=>{if(!icy(a.c))return o(a,q);const t=a.t,z=Math.max(0,a.vz*t-420*t*t);x.save();x.translate(a.x+a.vx*t,a.y+a.vy*t-z);x.rotate(a.r+t*(a.r>3.5?11:-11)*(z>0?1:0));x.globalAlpha=Math.min(1,(1-q)*2.4);icicle(a.s*1.35);x.restore()}}
/* hail that lands: it bursts into splinters low over the ground, a breath of frost goes up, and rime stays where it fell */
{const o=OVER.ifall;OVER.ifall=(a,q)=>{if(!SKR()||q<.78)return o(a,q);const v=(q-.78)/.22;if(!a.hb2){a.hb2=1;a.hb=1;AN.push({k:'hailb',t:0,d:.5,seed:a.seed||R()*9,x:a.x,y:a.y});AN.push({k:'rimeb',t:0,d:1.5,seed:R()*9,x:a.x,y:a.y+3})}}}
OVER.hailb=(a,q)=>{const t=q*a.d;for(let i=0;i<3;i++){const b=a.seed*7+i*2.1,k=16*Math.sqrt(q);fog('ice',i,a.x+Math.cos(b)*k,a.y-5-10*q+Math.sin(b)*k*.5,24+38*q,(1-q)*.55,b)}for(let i=0;i<9;i++){const b=a.seed*5+i*2.4,v=48+60*((i*.618)%1),vz=70+110*((i*.37+a.seed)%1),z=Math.max(0,vz*t-330*t*t),X=a.x+Math.cos(b)*v*t,Y=a.y+Math.sin(b)*v*t*.6-z;x.save();x.translate(X,Y);x.rotate(b+(z>0?t*9*(i%2?1:-1):0));x.globalAlpha=Math.min(1,(1-q)*2.6);icicle(3.4+5*((i*.45)%1));x.restore()}};
UNDER.rimeb=(a,q)=>{const r=17;x.globalAlpha=.5*Math.min(1,q*8)*(1-q);x.drawImage(rimePic(),a.x-r,a.y-r*.6,r*2,r*1.2);x.globalAlpha=1};
