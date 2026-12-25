
/* =====================================================================
   BUILD 57: smaller hydras; falling stones, blasts, the frozen orb and the
   Barbarian's broken ground made of the same stuff as the rest; curses as
   alchemy circles; how many fight for you, beside your buffs
   ===================================================================== */
const SKR=()=>SKX&&SBL&&zGRM.w_crag0;
/* ---- fire that bursts ---- */
function blastPic(X,Y,w,q,seed=0,al=1){const f=Math.min(14,q*15|0),z=w/170;x.save();x.globalAlpha=al;x.translate(X,Y);if(seed&1)x.scale(-1,1);x.drawImage(SBL,f*216,0,216,216,-108*z,-130*z,216*z,216*z);x.restore()}
OVER.mblast=(a,q)=>{const sd=a.seed*99|0;glowAt(a.x,a.y,a.w*.75,'#ff7a22',(1-q)*.55);blastPic(a.x,a.y,a.w,q,sd);const n=a.w>210?6:a.w>120?4:0;if(q<.8)for(let i=0;i<n;i++){const b=i*6.283/n+sd,r=a.w*.27*Math.min(1,q*3.2);flamePic(a.x+Math.cos(b)*r,a.y+a.w*.13+Math.sin(b)*r*.5,a.w*.30*Math.sin(Math.min(1,q/.8)*3.1),sd+i*2.3,.9)}
if(a.w>110)for(let i=0;i<10;i++){const b=i*.628+sd,v=.35+.65*((i*37%11)/11),r=a.w*(.16+.62*v*Math.sqrt(q)),h=Math.sin(Math.min(1,q*1.1)*3.1)*a.w*.32*v;x.globalAlpha=1-q;x.fillStyle=i%3?'#ff9a3a':'#ffe2a0';x.fillRect(a.x+Math.cos(b)*r,a.y+Math.sin(b)*r*.55-h,3,3)}x.globalAlpha=1};
function zanim(k,a){return SKR()&&a.pal=='fire'&&a.w>40?anim('mblast',{...a,d:Math.max(a.d||0,a.w>200?.72:.5)}):anim(k,a)}
/* ---- a stone out of the sky, or a small one thrown: rock in front, fire behind it. a: the way it flies ---- */
function burnStone(X,Y,a,z,sd=0){const t=performance.now(),k=a-Math.PI/2,big=z>1.4&&zGRM.p_metb;glowAt(X,Y,96*z,'#ff6a1a',.55);x.save();x.translate(X,Y);x.rotate(k);
for(const[dx,h,s,al]of[[-17,150,1.7,.75],[18,140,4.4,.75],[0,215,2.9,.95]]){x.save();x.translate(dx*z,46*z);flamePic(0,0,h*z*(1+.05*Math.sin(t/60+s)),sd+s,al);x.restore()}x.restore();
if(big){x.save();x.translate(X,Y);x.rotate(t/900);grit('p_metb',0,0,z*.36);x.restore()}else grit('p_met'+(Math.floor(t/75+sd)&7),X,Y,z*.92);x.save();x.translate(X,Y);x.rotate(k);flamePic(0,50*z,74*z,sd+7.7,.55);x.restore()}
{const o=OVER.meteor;OVER.meteor=(a,q)=>{if(!SKR())return o(a,q);const u=q*q,X=a.x+(1-u)*190,Y=a.y-20-(1-u)*430;x.globalAlpha=.4*u;x.fillStyle='#000';x.beginPath();x.ellipse(a.x+(1-u)*60,a.y+4,20+26*u,8+10*u,0,0,7);x.fill();x.globalAlpha=1;burnStone(X,Y,Math.atan2(430,-190),.95,a.seed*8|0);if((a.pn=(a.pn||0)+1)%3==0)zpuff(1,X+18,Y-40,.55,{al:.5,d:.7})}}
{const o=UNDER.mark;UNDER.mark=(a,q)=>{if(!SKR())return o(a,q);zcrackAt('#ff5a1a',a.x,a.y,a.r*(.35+.65*q),.25+.6*q,.66);glowAt(a.x,a.y,a.r*.9,'#ff4a12',.12+.26*q)}}
/* ---- fireballs, ice and the frozen orb ---- */
function iceDart(X,Y,a,z){glowAt(X,Y,34*z,'#58b4ff',.55);x.save();x.translate(X,Y);x.rotate(a);x.globalCompositeOperation='lighter';for(let i=0;i<3;i++){x.globalAlpha=.20-.05*i;x.fillStyle='#9ad8ff';x.beginPath();x.moveTo(-(44+i*16)*z,0);x.lineTo(0,-(5-i)*z);x.lineTo(0,(5-i)*z);x.fill()}x.globalCompositeOperation='source-over';x.globalAlpha=1;grit('p_ice',0,0,z);x.restore()}
{const s0=shot;shot=function(s){if(!SKR())return s0(s);const X=s.x,Y=s.y-24,a=Math.atan2(s.vy,s.vx);if(s.kind=='fire'&&!s.art){burnStone(X,Y,a,.36,Math.abs(s.d*7|0)%97);return true}if(s.kind=='icebolt'||s.kind=='shard'){iceDart(X,Y,a,s.kind=='shard'?.44:.72);return true}return s0(s)}}
{const o=OVER.ifall;OVER.ifall=(a,q)=>{if(!SKR()||q>=.78)return o(a,q);const u=q/.78,H=230*(1-u*u);x.globalAlpha=Math.min(1,q*6);iceDart(a.x+H*.28,a.y-H-14,1.86,.66)}}
{const a0=allyDraw;allyDraw=function(m){if(m.al!='orb'||!SKR())return a0(m);const t=performance.now(),Y=m.y-28,g=Math.min(1,m.age*6+.2),z=.74*g;x.fillStyle='#0006';x.beginPath();x.ellipse(m.x,m.y+8,24,9,0,0,7);x.fill();if(!GHOST)zcrackAt('#5ab8ff',m.x,m.y+6,34,.35,.5);glowAt(m.x,Y,96,'#3a9aff',.55);glowAt(m.x,Y,40,'#dff4ff',.4);
for(let i=0;i<9;i++){const v=(t/520+i/9)%1,a=i*2.4+t/300,r=16+v*52;x.globalAlpha=(1-v)*.55;x.fillStyle=i%2?'#dff4ff':'#8accff';x.beginPath();x.ellipse(m.x-Math.cos(m.a)*v*46+Math.cos(a)*r*.6,Y-Math.sin(m.a)*v*40+Math.sin(a)*r*.45,3+v*9,2+v*5,0,0,7);x.fill()}x.globalAlpha=1;
x.save();x.translate(m.x,Y);x.rotate(t/420);grit('p_orb'+(Math.floor(t/60)&7),0,0,z);x.restore();glowAt(m.x,Y,26,'#ffffff',.35+.15*Math.sin(t/70));
for(let i=0;i<5;i++){const a=t/210+i*1.257;x.save();x.translate(m.x+Math.cos(a)*44*g,Y+Math.sin(a)*30*g);x.rotate(a+1.9);grit('p_ice',0,0,.36);x.restore()}}}

/* ---- broken ground: slabs of earth that heave up, and what flies off them ---- */
{const g0=ground;ground=function(){if(!SKR())return g0();const S=SPK;SPK=[];try{g0()}finally{SPK=S}for(const k of S.slice().sort((a,b)=>a.y-b.y)){if(k.t<0)continue;const q=k.t/.95,u=k.t<.09?1-Math.pow(1-k.t/.09,3):k.t<.66?1:Math.max(0,1-(k.t-.66)/.29),i=Math.floor(k.seed)&3,z=k.h/112,f=Math.floor(k.seed*3)&1?-1:1,Q=zGRM['w_crag'+i];zcrackAt('#3a2416',k.x,k.y+2,k.h*.78,Math.min(1,(.95-k.t)*3.2),.55);
if(!k.g1){k.g1=1;if(k.h>24&&(k.seed*7|0)%3)zpuff(1,k.x,k.y+6,.20+k.h/200,{d:.45,al:.6})}x.save();x.beginPath();x.rect(k.x-130*z-20,k.y-240*z,260*z+40,240*z+7);x.clip();x.translate(k.x,k.y+(1-u)*Q[5]*z);x.rotate(Math.sin(k.seed*5)*.10);x.globalAlpha=Math.min(1,(.95-k.t)*6);grit('w_crag'+i,0,4*z,z,f);x.restore()}}}
{const f0=foes;foes=function(){if(!SKR()||!ROCK.length)return f0();const L=ROCK;ROCK=[];try{f0()}finally{ROCK=L}for(const r of L){const z=r.s/11;x.globalAlpha=Math.min(1,r.t*3)*.5;x.fillStyle='#000';x.beginPath();x.ellipse(r.x,r.y+2,r.s*1.1,r.s*.4,0,0,7);x.fill();x.globalAlpha=Math.min(1,r.t*3);x.save();x.translate(r.x,r.y-r.z);x.rotate(r.a);grit('p_rk'+(Math.floor(r.s*7.3)&3),0,0,z);x.restore();x.globalAlpha=1}}}

/* ---- the Starfall storm ---- */
{const h0=hero;hero=function(H){const b=inTown?null:STORM;if(!b||!SKR())return h0(H);const t=performance.now(),g=Math.min(1,b.age*1.8,(b.t+.25)*3),L=b.last,P=b.pits;
x.save();x.globalAlpha=.46*g;x.fillStyle='#120806';x.fillRect(p.x-1100,p.y-800,2200,1600);x.restore();glowAt(p.x+240,p.y-420,620,'#c8340a',.30*g);
for(const q of P){const al=Math.min(1,q.t*1.5);zcrackAt('#ff6a1a',q.x,q.y,52,.9*al,.6);glowAt(q.x,q.y-10,70,'#ff5a12',.30*al)}
const r=L?165:125;zcrackAt(L?'#ffb040':'#ff6a22',b.x,b.y+8,r*(L?.5+.5*(1-Math.max(0,b.t)/1.15):1),(L?.95:.42)*g,.62);glowAt(b.x,b.y+8,r,'#ff5a12',(L?.45:.16+.05*Math.sin(t/160))*g);
STORM=null;try{h0(H)}finally{STORM=b}
for(const q of P){const al=Math.min(1,q.t*1.5);flamePic(q.x-15,q.y+2,50*al,q.s+1,al);flamePic(q.x+14,q.y+4,56*al,q.s+3.4,al);flamePic(q.x,q.y+9,68*al,q.s,al)}
for(let i=0;i<26;i++){const v=(t/(1500+i%6*260)+i*.618)%1;x.globalAlpha=Math.sin(v*3.14)*.9*g;x.fillStyle=i%3?'#ff8a30':'#ffd890';x.fillRect(p.x+((i*211.7)%1000)-500+260*(1-v),p.y-330+v*620,3,3)}x.globalAlpha=1;
for(let i=0;i<3;i++){const a=t/420+i*2.094;elemOrb(i,p.x+Math.cos(a)*H*.6,p.y-H*.8+Math.sin(a)*10,.8)}
if(L){const u=1-Math.max(0,b.t)/1.15,e=u*u,X=L.x+(1-e)*330,Y=L.y-40-(1-e)*720;glowAt(X,Y,330,'#ff7a22',.55);burnStone(X,Y,Math.atan2(720,-330),1.7+u*1.1,3)}
if(SFLASH>0&&!inTown){x.globalAlpha=SFLASH;x.fillStyle='#ffdfae';x.fillRect(p.x-1100,p.y-800,2200,1600);x.globalAlpha=1}}}
/* one of the three elements, held in the hand: 0 fire, 1 ice, 2 lightning */
function elemOrb(i,X,Y,z){const t=performance.now();if(i==0){burnStone(X,Y,-1.57+Math.PI,.27*z,5);return}if(i==1){glowAt(X,Y,34*z,'#58b4ff',.7);x.save();x.translate(X,Y);x.rotate(t/500);grit('p_orb'+(Math.floor(t/70)&7),0,0,.34*z);x.restore();return}const s=Math.floor(t/50);glowAt(X,Y,36*z,'#6a7aff',.8);for(let k=0;k<5;k++){const a=k*1.257+(s%9)*.4,l=(12+(s*7+k*5)%9)*z;boltLine(jag(X,Y,X+Math.cos(a)*l,Y+Math.sin(a)*l,5,s+k*3),.7,1)}glowAt(X,Y,12*z,'#ffffff',.9)}

/* ---- Convergence: fire, ice and lightning wound round one beam ---- */
{const b0=beamDraw;beamDraw=function(H){if(!SKR())return b0(H);const b=BEAM,t=performance.now(),c=Math.cos(b.a),s=Math.sin(b.a),X=p.x+(p.left?-1:1)*H*.42,Y=p.y+14-H*.55,X2=p.x+c*b.len,Y2=p.y-12+s*b.len,L=Math.hypot(X2-X,Y2-Y)||1,ux=(X2-X)/L,uy=(Y2-Y)/L,an=Math.atan2(uy,ux),g=Math.min(1,b.t*4,(2-b.t)*6),at=(d,o)=>[X+ux*d-uy*o,Y+uy*d+ux*o],W=(d,k)=>Math.sin(d*.036-t/85+k*2.094)*15*Math.min(1,d/50);
for(let d=0;d<=L;d+=70)glowAt(...at(d,0),62,'#7a4aff',.24*g);
/* fire */for(let d=16,i=0;d<L;d+=26,i++){const[a,e]=at(d,W(d,0));x.save();x.translate(a,e);x.rotate(an-1.571+Math.PI);flamePic(0,20,50+8*Math.sin(i*2+t/70),i*1.7,.9*g);x.restore()}
/* ice */for(let d=(t/2.6)%34,i=0;d<L;d+=34,i++){const[a,e]=at(d,W(d,1));x.save();x.translate(a,e);x.rotate(an+Math.sin(i*3)*.35);x.globalAlpha=g;grit('p_ice',0,0,.50);x.restore()}
/* and the lightning that ties them */const S=Math.floor(t/48),P=[];for(let d=0;d<=L;d+=12)P.push(at(d,W(d,2)+Math.sin(d*1.7+S*3)*5));boltLine(P,1.7,g);boltLine(jag(X,Y,X2,Y2,16,S),1.1,.8*g);
x.save();x.globalCompositeOperation='lighter';x.lineCap='round';x.strokeStyle='#fff';x.globalAlpha=.5*g;x.lineWidth=5+2*Math.sin(t/40);x.beginPath();x.moveTo(X,Y);x.lineTo(X2,Y2);x.stroke();x.restore();
blastPic(X2,Y2,96+12*Math.sin(t/50),.28+.16*((t/190)%1),t/190|0,.85*g);glowAt(X2,Y2,74,'#a06aff',.7*g);for(let k=0;k<3;k++){const q=S*1.3+k*2.1,l=34+(S*11+k*17)%22;boltLine(jag(X2,Y2,X2+Math.cos(q)*l,Y2+Math.sin(q)*l*.7,8,S+k),.8,g)}
for(let i=0;i<3;i++){const a=t/260+i*2.094;elemOrb(i,p.x+Math.cos(a)*44,p.y-28+Math.sin(a)*20,.95)}}}

/* ---- curses: an alchemist's circle, thin and see-through, each with a figure of its own ---- */
const ALC={};function alcPic(k,c){const id=k+c;if(ALC[id])return ALC[id];const N=512,q=document.createElement('canvas');q.width=q.height=N;const g=q.getContext('2d');g.translate(N/2,N/2);g.strokeStyle=c;g.fillStyle=c;g.lineCap='round';g.lineJoin='round';const R1=240,C2=(r,w,X=0,Y=0)=>{g.lineWidth=w;g.beginPath();g.arc(X,Y,r,0,7);g.stroke()},poly2=(n,r,o,w,s=1)=>{g.lineWidth=w;g.beginPath();for(let i=0;i<=n;i++){const a=o+i*s*6.28319/n;g[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r)}g.stroke()};
const go=()=>{C2(R1,4);C2(R1-9,1.5);C2(R1-44,3);
/* writing between the rings: strokes that look like a script and are not one */let s=k.charCodeAt(0)*31+7;const rn=()=>(s=s*16807%2147483647)/2147483647;for(let i=0;i<36;i++){g.save();g.rotate(i*.17453);g.translate(0,-(R1-26));g.lineWidth=2.4;g.beginPath();const n=2+(rn()*3|0);let X=-5+rn()*10,Y=-9;g.moveTo(X,Y);for(let j=0;j<n;j++){X=-6+rn()*12;Y=-9+18*(j+1)/n;g.lineTo(X,Y)}g.stroke();if(rn()<.4){g.beginPath();g.arc(-6+rn()*12,-3+rn()*8,2.6,0,7);g.stroke()}g.restore()}
const r=R1-46;if(k=='amp'){poly2(3,r,-1.571,3.2);poly2(3,r*.5,1.571,2.4);C2(r*.5,2);C2(26,3);g.lineWidth=3;for(let i=0;i<3;i++){const a=-1.571+i*2.094;C2(17,2.4,Math.cos(a)*r*.80,Math.sin(a)*r*.80);g.beginPath();g.moveTo(0,0);g.lineTo(Math.cos(a)*r*.7,Math.sin(a)*r*.7);g.stroke()}}
else if(k=='weak'){poly2(4,r,0,3);poly2(4,r,.785,2);C2(r*.70,2.2);poly2(4,r*.45,0,2.4);g.lineWidth=3.4;g.beginPath();g.moveTo(-r*.28,-r*.12);g.lineTo(0,r*.2);g.lineTo(r*.28,-r*.12);g.moveTo(0,-r*.3);g.lineTo(0,r*.2);g.stroke()}
else if(k=='gaze'){poly2(6,r,0,2.4,1);C2(r*.86,1.6);g.lineWidth=3.6;g.beginPath();g.moveTo(-r*.66,0);g.quadraticCurveTo(0,-r*.62,r*.66,0);g.quadraticCurveTo(0,r*.62,-r*.66,0);g.stroke();C2(r*.25,3.4);g.beginPath();g.ellipse(0,0,r*.07,r*.21,0,0,7);g.fill();for(let i=0;i<12;i++){g.save();g.rotate(i*.5236);g.lineWidth=2;g.beginPath();g.moveTo(0,-r*.66);g.lineTo(0,-r*.82);g.stroke();g.restore()}}
else if(k=='decrep'){poly2(5,r,-1.571,2.8,2);C2(r*.38,2.6);for(let i=0;i<5;i++){const a=-1.571+i*1.2566;C2(20,2.2,Math.cos(a)*r*.62,Math.sin(a)*r*.62)}g.lineWidth=3.2;g.beginPath();g.moveTo(-r*.17,-r*.24);g.lineTo(r*.17,-r*.24);g.lineTo(-r*.17,r*.24);g.lineTo(r*.17,r*.24);g.closePath();g.stroke()}
else{poly2(3,r,-1.571,3);poly2(3,r,1.571,3);C2(r*.5,2.4);for(let i=0;i<6;i++){const a=i*1.0472+.5236;C2(15,2.2,Math.cos(a)*r*.58,Math.sin(a)*r*.58)}g.lineWidth=3.4;for(const z of[-1,1]){g.beginPath();g.arc(z*r*.13,0,r*.20,0,7);g.stroke()}}};
g.save();g.shadowColor=c;g.shadowBlur=16;go();g.restore();go();return ALC[id]=q}
UNDER.alch=(a,q)=>{const e=1-Math.pow(1-Math.min(1,q*4),3),al=Math.min(1,q*9)*Math.min(1,(1-q)*2.2),t=performance.now(),P=alcPic(a.kd,a.c),r=a.r*(.55+.45*e);glowAt(a.x,a.y,r*.95,a.c,.13*al);x.save();x.translate(a.x,a.y);x.scale(1,.62);x.globalCompositeOperation='lighter';x.rotate(a.seed+q*.9);x.globalAlpha=.40*al;x.drawImage(P,-r,-r,r*2,r*2);x.rotate(-q*2.2);x.globalAlpha=.16*al;x.drawImage(P,-r*.56,-r*.56,r*1.12,r*1.12);x.restore();
for(let i=0;i<14;i++){const v=(t/1400+i/14)%1,b=i*2.4+a.seed;x.globalAlpha=Math.sin(v*3.14)*.6*al;x.fillStyle=a.c;x.fillRect(a.x+Math.cos(b)*r*.86,a.y+Math.sin(b)*r*.53-v*46,2,5)}x.globalAlpha=1};
function curseArt(o,q,c){anim('alch',{x:o.x,y:o.y+8,r:q,c,kd:{'#ff5a3a':'amp','#8aa8e0':'weak','#ffc040':'gaze','#b060f0':'decrep'}[c]||'pact',d:1.9})}

/* ---- who fights for you, and how many: squares beside the buffs ---- */
const TALLY=[['skel','rskel','Skeletons'],['mage','smage','Skeleton mages'],['golem','golem','Golem'],['hound','hound','Grave hounds'],['rev','revive','Revived monsters'],['f','fhydra','Fire hydras'],['i','ihydra','Ice hydras'],['l','lhydra','Lightning hydras']],TLE={};let tlAt=0;
document.head.insertAdjacentHTML('beforeend',`<style>.fxi.al{border-color:#7ad8a8}.fxi.al b{place-items:end;padding:0 2px 0 0;font:800 16px/1 system-ui;text-shadow:0 0 3px #000,0 0 4px #000,0 1px 2px #000,0 0 6px #000}</style>`);
{const h0=hud;hud=function(){h0();const t=performance.now();if(t-tlAt<140)return;tlAt=t;for(const[k,ic,nm]of TALLY){const n=!p||inTown||p.dying>0?0:mins.filter(m=>m.al=='hyd'?m.el==k:m.al==k&&m.hp>0).length;let e=TLE[k];if(!n){if(e){e.remove();delete TLE[k]}continue}if(!e){const s=skPic(ic);if(!s)continue;e=document.createElement('div');e.className='fxi al';e.innerHTML=`<img src="${s}" alt=""><b></b>`;fxRow.append(e);TLE[k]=e}if(e.lastChild.textContent!=n){e.lastChild.textContent=n;e.setAttribute('aria-label',nm+': '+n)}}}}

/* ---- an army has a size. Past it the newest takes the place of the weakest of whatever he has most of. The set power's dead come and go and are not counted ---- */
const ARMYMAX=14;{const a0=ally;ally=function(k,r,m,o){const q=a0(k,r,m,o),A=()=>mins.filter(v=>v.k&&v.hp>0&&ALLYK[v.al]);let L=A();for(let n=0;L.length>ARMYMAX&&n<9;n++){const C={};for(const v of L)C[v.al]=(C[v.al]||0)+1;const K=L.filter(v=>v!=q&&v.al!='golem'),top=Math.max(...K.map(v=>C[v.al]*2-(v.al==k?1:0))),w=K.filter(v=>C[v.al]*2-(v.al==k?1:0)==top).sort((a,b)=>a.hp/a.max-b.hp/b.max||b.age-a.age)[0];if(!w)break;mins.splice(mins.indexOf(w),1);anim('grave',{x:w.x,y:w.y+10,d:.7});L=A()}return q}}

/* the ring that runs out over the floor, when it is fire, is fire */
{const o=OVER.shock;OVER.shock=(a,q)=>{const row=a.c&&a.c[0]=='#'?zrowOf(a.c.slice(0,7)):1;if(!SKR()||row!=0||a.r<70)return o(a,q);const e=1-Math.pow(1-q,2.4),r=a.r*e,n=Math.min(12,a.r/15|0),al=Math.max(0,Math.min(1,e*2.4-.5))*Math.min(1,(1-q)*2.4);zcrackAt(a.c.slice(0,7),a.x,a.y,r,.30*(1-q),.62);for(let i=0;i<n;i++){const b=i*6.283/n+a.seed;flamePic(a.x+Math.cos(b)*r,a.y+Math.sin(b)*r*.62+8,(26+a.r*.13)*(1-q*.5),a.seed+i*1.9,al)}}}

/* ---- Divine Shield: no bubble. Shields of light go round him, and a seal under his feet ---- */
const SEAL={};function sealPic(k){if(SEAL[k])return SEAL[k];const N=640,q=document.createElement('canvas');q.width=q.height=N;const g=q.getContext('2d');g.translate(N/2,N/2);g.lineCap='round';g.lineJoin='round';const C2=(r,w,c)=>{g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.arc(0,0,r,0,7);g.stroke()};
const go=(A,B)=>{C2(300,5,A);C2(288,1.5,B);C2(236,3,A);if(k){C2(228,1.2,B)}
/* letters of light between the rings */let s=77;const rn=()=>(s=s*16807%2147483647)/2147483647;g.strokeStyle=B;for(let i=0;i<48;i++){if(i%12==0)continue;g.save();g.rotate(i*.1309);g.translate(0,-262);g.lineWidth=2.4;g.beginPath();g.moveTo(-5,-11);g.lineTo(-5,11);if(rn()<.6){g.moveTo(-5,-11+rn()*12);g.lineTo(6,-8+rn()*14)}if(rn()<.6){g.moveTo(-5,rn()*10);g.lineTo(6,2+rn()*9)}if(rn()<.35){g.moveTo(6,-11);g.lineTo(6,11)}g.stroke();g.restore()}
/* four small crosses on the ring */for(let i=0;i<4;i++){g.save();g.rotate(i*1.5708);g.translate(0,-262);g.fillStyle=A;g.fillRect(-3.5,-19,7,38);g.fillRect(-13,-8,26,7);g.restore()}
if(!k)return;
/* the great cross: tapered arms with split ends, like one cut in stone */const arm=(w0,w1,l,c)=>{g.fillStyle=c;for(let i=0;i<4;i++){g.save();g.rotate(i*1.5708);g.beginPath();g.moveTo(-w0,0);g.lineTo(-w0*.8,-l*.52);g.quadraticCurveTo(-w0*.9,-l*.80,-w1,-l);g.lineTo(0,-l*.90);g.lineTo(w1,-l);g.quadraticCurveTo(w0*.9,-l*.80,w0*.8,-l*.52);g.lineTo(w0,0);g.closePath();g.fill();g.restore()}};arm(25,48,214,A);arm(17,36,200,'#fff6d6');g.globalCompositeOperation='destination-out';arm(9,20,180,'#000a');g.globalCompositeOperation='source-over';C2(46,5,A);C2(34,2,B);
/* rays in the corners */for(let i=0;i<4;i++)for(let j=-3;j<=3;j++){g.save();g.rotate(i*1.5708+.7854+j*.105);const l=j%2?196:222-Math.abs(j)*8;const G=g.createLinearGradient(0,-70,0,-l);G.addColorStop(0,'#ffd86a00');G.addColorStop(1,j%2?B:A);g.strokeStyle=G;g.lineWidth=j%2?1.6:3.2;g.beginPath();g.moveTo(0,-70);g.lineTo(0,-l);g.stroke();g.restore()}};
g.save();g.shadowColor='#ffb030';g.shadowBlur=22;go('#ffc850','#ffe9a8');g.restore();go('#ffd873','#fff0c0');return SEAL[k]=q}
{const h0=hero;hero=function(H){if(inTown||!(p?.soak>0)||!SKR()||!zGRM.p_kt00)return h0(H);const t=performance.now(),g=Math.min(1,(t-p.soakAt)/260),k=p.soak/p.soakMax,hit2=Math.max(0,1-(t-(p.soakHit||0))/220),al=(p.soakT<1.2?.55+.45*Math.sin(t/60):1)*g,n=6,R0=H*(.78+.5*(1-g))+hit2*5,cy=p.y-H*.30;
glowAt(p.x,p.y+10,H*1.15,'#ffb030',.34*al);x.save();x.translate(p.x,p.y+12);x.scale(1,.42);x.rotate(t/2600);x.globalCompositeOperation='lighter';x.globalAlpha=.62*al;x.drawImage(sealPic(0),-H*.92,-H*.92,H*1.84,H*1.84);x.restore();
const ring=f=>{for(let i=0;i<n;i++){const a=t/900+i*6.283/n,s=Math.sin(a);if((s>=0)!=f)continue;const X=p.x+Math.cos(a)*R0,Y=cy+s*R0*.40+Math.sin(t/330+i*2)*2,d=(Math.round((a-Math.PI/2)/6.28319*16)%16+16)%16,m='p_kt'+String((16-d)%16).padStart(2,'0'),z=.33*(1+.12*s);glowAt(X,Y,30,'#ffc040',(.30+.5*hit2)*al);x.globalAlpha=al*(f?.50:.42)*(.55+.45*k);grit(m,X,Y,z);x.save();x.globalCompositeOperation='lighter';x.globalAlpha=al*(.30+.5*hit2);grit(m,X,Y,z);x.restore()}x.globalAlpha=1};
ring(false);const S=p.soak;p.soak=0;try{h0(H)}finally{p.soak=S}ring(true);for(let i=0;i<9;i++){const v=(t/1700+i/9)%1,a=i*2.4;x.globalAlpha=Math.sin(v*3.14)*.8*al;x.fillStyle=i%2?'#fff3c8':'#ffc850';x.fillRect(p.x+Math.cos(a)*R0*.8,p.y+10+Math.sin(a)*R0*.3-v*H*.95,2,5)}x.globalAlpha=1;glowAt(p.x,p.y-H*.4,H*.7,'#ffe08a',(.10+.4*hit2)*al)}}

/* ---- Consecrate: the same seal, great, with light standing in it ---- */
{const g0=holyGround;holyGround=function(z){if(!SKR())return g0(z);const t=performance.now(),b=z.zb||(z.zb=t),e=1-Math.pow(1-Math.min(1,(t-b)/420),3),al=Math.min(1,z.t*1.6)*Math.min(1,(t-b)/200),r=z.r*(.6+.4*e),pu=.5+.5*Math.sin(t/420);glowAt(z.x,z.y,r*1.12,'#ffae2a',.34*al);
x.save();x.translate(z.x,z.y);x.scale(1,.66);x.globalCompositeOperation='lighter';const G=x.createRadialGradient(0,0,r*.05,0,0,r);G.addColorStop(0,'#ffe49a');G.addColorStop(.55,'#ffb43a55');G.addColorStop(1,'#ff9a1a00');x.globalAlpha=(.20+.07*pu)*al;x.fillStyle=G;x.beginPath();x.arc(0,0,r,0,7);x.fill();
const k=r*320/300;x.globalAlpha=(.50+.13*pu)*al;x.drawImage(sealPic(1),-k,-k,k*2,k*2);x.save();x.rotate(t/5200);x.globalAlpha=.26*al;x.drawImage(sealPic(0),-k*.70,-k*.70,k*1.4,k*1.4);x.restore();const w=(t/1500)%1;x.globalAlpha=(1-w)*.4*al;x.strokeStyle='#ffe6a0';x.lineWidth=2.5;x.beginPath();x.arc(0,0,r*(.15+.83*w),0,7);x.stroke();x.restore();
if(e<1&&!z.zp){z.zp=1;anim('zray',{x:z.x,y:z.y,r:z.r,d:.75})}}}
/* light stands up out of it, in front of and behind whoever is inside */
OVER.zray=(a,q)=>{const s=Math.sin(Math.min(1,q*1.15)*3.14);x.save();x.globalCompositeOperation='lighter';const G=x.createLinearGradient(0,a.y-330,0,a.y);G.addColorStop(0,'#ffd86000');G.addColorStop(1,'#ffe9a8');x.fillStyle=G;for(const[w,k]of[[a.r*.9,.10],[a.r*.42,.22],[a.r*.13,.5]]){x.globalAlpha=k*s;x.fillRect(a.x-w,a.y-330,w*2,330);x.beginPath();x.ellipse(a.x,a.y,w,w*.3,0,0,3.15);x.fill()}x.restore();x.globalAlpha=1};
{const f0=foes;foes=function(){f0();if(!SKR()||!zones.length)return;const t=performance.now();for(const z of zones){if(z.noheal)continue;const al=Math.min(1,z.t*1.6);x.save();x.globalCompositeOperation='lighter';for(let i=0;i<13;i++){const c=(t/(2300+i%4*350)+i*.618)%1,a=i*2.4+Math.floor(t/(2300+i%4*350)+i*.618)*1.3,k=z.r*(.25+.68*((i*37%13)/13)),X=z.x+Math.cos(a)*k,Y=z.y+Math.sin(a)*k*.66,h=70+i%5*16,w=2.2,s=Math.sin(c*3.14);const G=x.createLinearGradient(0,Y-h,0,Y);G.addColorStop(0,'#ffdf8000');G.addColorStop(1,'#ffedb8');x.fillStyle=G;x.globalAlpha=.22*s*al;x.fillRect(X-w,Y-h,w*2,h);x.globalAlpha=.36*s*al;x.fillRect(X-.6,Y-h*.8,1.2,h*.8)}x.restore()}x.globalAlpha=1}}

/* ---- the tester steps aside for the bag, the map, the options: for anything that opens ---- */
document.head.insertAdjacentHTML('beforeend','<style>body.lab.zmenu #labBox{display:none!important}</style>');
{const see=()=>{const v=e=>e&&getComputedStyle(e).display!='none'&&getComputedStyle(e).visibility!='hidden';document.body.classList.toggle('zmenu',v($('menu'))||v(optBox))};const O=new MutationObserver(see);for(const e of[$('menu'),optBox])O.observe(e,{attributes:true,attributeFilter:['style','class'],childList:true});see()}

/* ---- walking on is walking on: every land is entered from the south, so a thumb that is still pushing up takes you further in, never back through the door ---- */
for(const A of AREAS)A.front=null;
