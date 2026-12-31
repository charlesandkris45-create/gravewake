/* =====================================================================
   BUILD 133, THE TOWN PORTAL: a gate of old stone and bone comes up out of
   the ground, grave mist turning in it. He stands before it or behind it
   ===================================================================== */
{const GT=/*GATE*/null;if(GT){const gate=IM(GT.gate),mist=IM(GT.mist),[W,H,hx,hy,hw,hh]=GT.d,K=.42;
Promise.all([gate,mist].map(i=>i.decode())).then(()=>{warm2(gate);warm2(mist);/* the button wears it too */const c=document.createElement('canvas');c.width=c.height=112;const g=c.getContext('2d'),r=g.createRadialGradient(56,60,8,56,60,62);r.addColorStop(0,'#1d4a46');r.addColorStop(1,'#07090d');g.fillStyle=r;g.fillRect(0,0,112,112);g.imageSmoothingQuality='high';const k=88/H,X=56-W*k/2,Y=13;g.drawImage(mist,0,0,hw,hh,X+hx*k,Y+hy*k,hw*k,hh*k);g.drawImage(gate,X,Y,W*k,H*k);const i=tpBtn.querySelector('img');if(i)i.src=c.toDataURL()}).catch(()=>0);
/* up: 0 under the ground, 1 out of it. fog: how far the mist has come */
const stand=(X,Y,up,fog,t,al=1)=>{const w=W*K,h=H*K,T=Y+9-h,L=X-w/2;x.save();x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';if(up<1){x.beginPath();x.rect(L-40,T-60,w+80,h+60);x.clip();x.translate(Math.sin(t/23)*1.6*(1-up)+0,(1-up)*(h+4))}
if(fog>0){const f=t/75,n=Math.floor(f)%24,m=(n+1)%24,d=(i,a)=>{x.globalAlpha=a;x.drawImage(mist,i%8*hw,(i>>3)*hh,hw,hh,L+hx*K,T+hy*K,hw*K,hh*K)};d(n,fog*(al<1?.6:1));d(m,fog*(f%1)*(al<1?.6:1))}
x.globalAlpha=al;x.drawImage(gate,L,T,w,h);x.restore()};
const times=age=>{const u=Math.min(1,age/.75);return[1-Math.pow(1-u,2.4),Math.max(0,Math.min(1,(age-.55)/.6))]};
let last=null;
drawTP=function(X,Y,age=9){if(!gate.width)return;const t=performance.now(),[up,fog]=times(age),b=.5+.5*Math.sin(t/640);
if(age<.8){const k=age*20|0;if(last!==k){last=k;if(k%2==0)zpuff(1,X+(k%4?-1:1)*(18+k*2.4),Y+8,.55+.02*k,{d:.7});if(k<3)vShake(.12)}}
x.save();x.globalAlpha=.55*up;x.fillStyle='#000';x.beginPath();x.ellipse(X,Y+7,W*K*.56,13,0,0,7);x.fill();
if(fog>0){x.translate(X,Y+22);x.scale(1,.34);x.globalCompositeOperation='lighter';x.globalAlpha=(.34+.08*b)*fog;const g=x.createRadialGradient(0,0,4,0,0,82);g.addColorStop(0,'#3fae9c');g.addColorStop(.55,'#1c5e5870');g.addColorStop(1,'#0c302c00');x.fillStyle=g;x.beginPath();x.arc(0,0,82,0,7);x.fill()}x.restore();
stand(X,Y,up,fog,t);
if(fog>0){glowAt(X,Y-58,96,'#3fc8b0',(.16+.05*b)*fog);x.save();for(let i=0;i<7;i++){const q=(t/(3600+i*260)+i*.37)%1,a=Math.sin(q*Math.PI);x.globalAlpha=a*.75*fog;x.fillStyle=i%3?'#7ff0d8':'#e4fff8';const px=X+Math.sin(i*2.1+q*5)*(12+q*16),py=Y+6-q*104;x.beginPath();x.ellipse(px,py,1.5,2.6+q*2,Math.sin(q*9)*.4,0,7);x.fill()}x.restore()}};
/* when he is further off than the gate, it is laid over him */
const over=()=>{const o=inTown?HOLD&&{x:TPT[0],y:TPT[1],age:9}:TPR&&TPR.map===RM&&{x:TPR.x,y:TPR.y,age:(performance.now()-TPR.t)/1000};if(!o||p.y>=o.y+2||p.y<o.y-170||Math.abs(p.x-o.x)>110)return;const[u,f]=times(o.age);stand(o.x,o.y,u,f,performance.now(),.86)};
{const h0=hero;hero=function(q){h0(q);if(p&&!(p.dying>0))over()}}
/* it goes the way it came */
OVER.gatedn=(a,q)=>{const u=1-q*q;stand(a.x,a.y,u,Math.max(0,1-q*3),performance.now());const k=q*14|0;if(a.k!==k){a.k=k;if(k%3==0&&k<12)zpuff(1,a.x+(k%2?-1:1)*(16+k*3),a.y+8,.6,{d:.7})}};
{const r0=tpReturn;tpReturn=function(){const o=HOLD&&TPR&&{x:TPR.x,y:TPR.y};r0();if(o&&!HOLD)anim('gatedn',{...o,d:.95})}}
/* the gate is wider than the old portal was: it stands further from him, and all of it can be tapped */
{const p0=pressTP;pressTP=function(){const o=TPR;p0();if(!TPR||TPR===o)return;last=null;let b=null;for(const r of[104,92,80])for(const a of[-1.57,-1.1,-2.05,-.6,-2.54,0,Math.PI,.7,2.44,1.57]){const X=p.x+Math.cos(a)*r*1.05,Y=p.y+Math.sin(a)*r*.8;if(!b&&[-54,-27,0,27,54].every(d=>walkable(X+d,Y)))b={x:X,y:Y}}if(b)Object.assign(TPR,b)};tpBtn.onpointerdown=e=>{e.preventDefault();pressTP()}}
tpHit=function(e){if(!TPR||inTown||!run||TPR.map!==RM)return false;const k=camK(innerHeight),[ux,uy]=unTilt(e.clientX,e.clientY),X=p.x+(ux-innerWidth/2)/k,Y=p.y+(uy-innerHeight/2)/k;return Math.abs(X-TPR.x)<72&&Y>TPR.y-150&&Y<TPR.y+28};
{const l0=tpLeave;tpLeave=function(){l0();p.x=TPT[0];p.y=TPT[1]+40;tpos={x:p.x,y:p.y}}}}}
