/* =====================================================================
   FEEL: walking and boss motion. No art, damage, hit boxes or attack
   timing is touched. Loads after the game's own scripts; the small text
   changes it needs in index.html are in apply.py
   ===================================================================== */
/* 1. frame pacing: a browser reports frames a little early or late even when the screen is steady. Moving by those numbers makes the walk shiver, so they are set back on the screen's own beat. What is rounded off is paid back, so the clock never drifts */
{let P=16.67,debt=0;window.FDT=1/60;window.FEELDT=s=>{const ms=s*1000;let o=ms;if(ms>4&&ms<50){const k=Math.max(1,Math.round(ms/P)),b=ms/k;if(Math.abs(b-P)<P*.35)P+=(b-P)*.04;if(k<4&&Math.abs(ms-k*P)<P*.35){o=k*P;debt+=ms-o;const c=Math.max(-.4,Math.min(.4,debt*.1));o+=c;debt-=c}else debt=0}else debt=0;return window.FDT=o/1000}}
const FEELK=k=>1-Math.pow(1-k,Math.min(4,FDT*60));/* "a fifth nearer every frame", at any frame rate */
/* 2. the thumb: full speed after a short push, not after forty pixels. Then a touch of weight: he gathers speed and settles instead of switching on and off */
const FL2={x:0,y:0,on:0,m:0,off:0,dir:0};
function FEELIN(dx,dy,dt){let m=Math.hypot(dx,dy);const j=joy&&!joy.mouse;if(j&&m>0){const q=(m*40-4)/18,v=q<=0?0:Math.min(1,.4+.6*q);dx=dx/m*v;dy=dy/m*v;m=v}else if(m>1){dx/=m;dy/=m;m=1}
 const hold=p.halt>0&&!inTown||p.root>0||p.roll>0;FL2.m=m;FL2.rx=dx;FL2.ry=dy;if(hold){FL2.x=dx;FL2.y=dy;return[dx,dy]}
 const k=1-Math.exp(-dt/(m>0?.034:.042));FL2.x+=(dx-FL2.x)*k;FL2.y+=(dy-FL2.y)*k;if(Math.hypot(FL2.x-dx,FL2.y-dy)<.03){FL2.x=dx;FL2.y=dy}return[FL2.x,FL2.y]}
/* he looks where the thumb points at once, also in the middle of a turn */
function FEELFACE(){const on=FL2.m>0&&p.moving;if(on){p.face=Math.atan2(FL2.ry,FL2.rx);if(FL2.rx)p.left=FL2.rx<0;FL2.dir=Math.cos(p.face);if(!FL2.on&&RUN.L)p.stride=Math.ceil((p.stride||0)/RUN.L)*RUN.L+RUN.A+.01/* the first picture is a foot on the ground */}else{if(FL2.on)FL2.off=performance.now();if(Math.hypot(FL2.x,FL2.y)<.3)p.moving=false}FL2.on=on}
const FEELRUN=()=>FL2.m>.6&&!(p.slow>0)?1:0,FEELLEAN=()=>.35+.65*Math.min(1,Math.hypot(FL2.x,FL2.y)),
 FEELTURN=want=>{if(!isFinite(p.hd)){p.hd=want;return 15}const d=Math.abs(((want-p.hd+Math.PI)%6.28319+6.28319)%6.28319-Math.PI);return 11+10*d};
/* 3. one pose runs into the next: when a walk, a stop or a blow ends, the last picture is gone in under a tenth of a second and not in one frame */
{let cap=null,last=null,was='',old=null,at=0,M0=null;const f0=figure;figure=function(n,r,X,Y,s,al,shade){if(cap&&!cap.r&&(n==HFIG[cls]||r?.h2==HFIG[cls]))Object.assign(cap,{n,r,X,Y,s,al:al??1,m:M0.inverse().multiply(x.getTransform())});return f0(n,r,X,Y,s,al,shade)};
const h0=figHero;figHero=function(a,H,...z){if(GHOST||z[0]<.95||!H2[HFIG[cls]])return h0(a,H,...z);const t=performance.now();if(a!=was){old=(a=='idle'||a=='walk')&&/^(idle|walk|atk|cast)$/.test(was)&&t-(last?.t||0)<60?last:null;at=t;was=a}
 M0=x.getTransform();cap={t,r:null};let v;x.save();if(a=='idle'&&t-FL2.off<190&&!inTown|0){const u=(t-FL2.off)/190;x.transform(1,0,FL2.dir*.055*Math.sin(u*3.1416)*(1-u*.5),1,0,0)}/* the weight comes forward and settles */
 try{v=h0(a,H,...z)}finally{x.restore()}const c=cap;cap=null;const u=(t-at)/85;if(old&&old.r&&u<1){x.save();const m=old.m;x.transform(m.a,m.b,m.c,m.d,m.e,m.f);const e=1-u;f0(old.n,old.r,old.X,old.Y,old.s,old.al*e*e,0);x.restore()}else old=null;if(c.r)last=c;return v}}
/* 4. the picture of the world is moved by whole dots so the ground stays sharp. He is not part of the ground: the bit rounded off is given back, or he trembles against the screen */
{const h0=hero;hero=function(H){const c=window.CERR;if(!c||inTown&&0||GHOST||p.shake>0)return h0(H);x.save();x.translate(c[0],c[1]);try{h0(H)}finally{x.restore()}}}
/* 5. bosses and great beasts: speed and direction have weight. Same top speed, and a leap, a dash or being thrown is left alone */
{const t0=think;think=function(e,dt){if(!(e.b||e.nu)||e.dum||dt<=0)return t0(e,dt);const X=e.x,Y=e.y,d0=e.dash;t0(e,dt);if(d0||e.dash||e.kb||e.tr||e.stun>0||!(e.hp>0)){e.fvx=e.fvy=0;return}let vx=(e.x-X)/dt,vy=(e.y-Y)/dt;const L=Math.hypot(vx,vy);if(L>Math.max(260,e.v*3)){e.fvx=e.fvy=0;return}
 const k=1-Math.exp(-dt/(e.ps||e.cast?.04:L>1?.13:.08));e.fvx=(e.fvx||0)+(vx-(e.fvx||0))*k;e.fvy=(e.fvy||0)+(vy-(e.fvy||0))*k;if(Math.hypot(e.fvx,e.fvy)<2&&L<1)e.fvx=e.fvy=0;e.x=X+e.fvx*dt;e.y=Y+e.fvy*dt}}
/* 6. and their pictures: a view is kept until the turn is clearly past it, and a change of view or of move melts over a tenth of a second */
{const m0=monB;monB=function(e,...z){const o=BE;BE=e;e.fm=0;try{return m0(e,...z)}finally{BE=o}};
const b0=b3Draw;b3Draw=function(n,r,X,Y,s,o={}){const e=BE;if(!e||e.fm||(o.al??1)<.8)return b0(n,r,X,Y,s,o);e.fm=1;const t=performance.now(),k=(e.ps?.a||e.cast&&'c'||(e.wk>.35?'w':'i'))+(e.dq8??'')+(e.dq16!=null?e.dq16>>1:'')+(e.wph||''),L=e.flast;if(e.fkey!==k){e.fold=L&&t-L.t<80&&!e.tr?L:null;e.fat=t;e.fkey=k}const v=b0(n,r,X,Y,s,o),u=(t-e.fat)/(e.ps||e.cast?70:115),q=e.fold;if(q&&u<1&&FG[q.n]&&FGI[q.n]?.width){const w=1-u;b0(q.n,q.r,X,Y,q.s,{...q.o,shade:0,blink:0,al:(q.o.al??1)*w*w})}else e.fold=null;e.flast={n,r,s,o,t};return v}}
/* 7. a boss's pictures lie on several pages, one or two for each move: only the pages of what he is doing have to be at hand, and no page is larger than an old phone can hold. A picture knows its page */
const PGOF=new WeakMap();window.PAGED=(n,A)=>{for(const k in A)for(const f of A[k])for(const r of f)PGOF.set(r,n+'#'+r.splice(6,1)[0]);return A};
window.PAGES=(n,L,go)=>Promise.all(L.map((u,i)=>{const m=new Image();m.src=u;return m.decode().then(()=>{FGI[n+'#'+i]=m},()=>new Promise(r=>{m.onload=()=>{FGI[n+'#'+i]=m;r()}}))})).then(()=>go(L[0]));
{const b0=b3Draw;b3Draw=function(n,r,...a){return b0(r&&PGOF.get(r)||n,r,...a)}}
