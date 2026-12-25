/* =====================================================================
   BUILD 55: four acts instead of one long one. The same lands in an order
   where each leads into the next, nine filler places left out, a rift into
   the last act, and the Gravewaker at the end of it
   ===================================================================== */
ZNAME[60]='The First Grave';ZNAME[35]='The Other Side';ZNAME[19]='The Black Line';GREATS[61]='waker';BOSSW.push(61);
WPW.splice(0,WPW.length,...ROAD.filter(w=>[5,6,10,11,14,15,19, 49,52,29,32,35,53,56,57,59, 20,24,25,28, 36,39,42,43,47].includes(w)));
Object.assign(STORY,{20:['The Volcanic Ruins','The snow stops at a black line. The footprints go on, and so does the smoke.'],25:['The Buried Forge','Something still works the great fires, making spades for a priest who is dead.'],29:['The Crystal Cavern','Under the Winterwood the ice turns to glass. The miners who came this far never left.'],36:['The Abyss','You are not in the world any more. The walls have started to watch.'],43:['Hell','This is where they all came from. He walked out of here, and he left the door open.'],48:['The Last Grave','Under the catacombs, behind two locks. He has been digging for thirty years. Only the lid is left.'],53:['The Frozen Abbey','The mine comes up inside the walls. Nobody is dead in here. They are still sitting at prayer.'],61:['The First Grave','He was buried before there were words for it. He has been awake ever since.']});
/* what each land lets in of the next one, now that the next one is another */
{const M=[...MIX],sn={ground:['n_sn0','n_sn1','n_sn2','n_sn3'],cold:1,dusk:'#8ea4d6',glow:'#8ad0ff'};
MIX[3]={...M[1],dusk:'#5f8a78'};MIX[5]=M[6];MIX[6]={...sn,solo:[['n_cs1',1],['n_cs2',1],['n_cs3',.9],['n_rock0',1],['n_ctd',.95,120,50]]};
MIX[9]=M[5];MIX[10]={...sn,solo:[['n_cs1',1],['n_rock2',1],['n_snag',1],['n_cs3',1]]};
/* the waste thaws as you go: black rock and open vents in the snow */MIX[11]=M[3]}
/* heroes from before: what they have beaten stays beaten, and the road picks up at the first master still standing */
function roadMove(){const T=tale();if((p.best||0)>=49)p.still=1;let b=0;for(const w of ROAD)if(bossKind(w)){if(!T.b[w]&&!(w==48&&T.p.last))break;if(w!=61)b=w}p.best=b;p.road=3}
function endHome(){fade(()=>{keepHere();bank(1);tpDrop();p.north=0;setTown(0);tpos={x:757,y:640};reset0();town('Hollowmere. It is quiet.');save()})}

/* ---- the rift. The ring is a picture; what is in it is worked out once, a few turns of it, and played round ---- */
const RIFTF=[],RFN=112;function riftFrame(i){if(RIFTF[i])return RIFTF[i];const N=RFN,c=document.createElement('canvas');c.width=c.height=N;const g=c.getContext('2d'),I=g.createImageData(N,N),D=I.data,ph=i/24;
const P=[[4,2,10],[22,8,48],[74,18,120],[158,60,214],[236,190,255]],col=v=>{v=Math.max(0,Math.min(3.999,v*4));const k=v|0,f=Math.round((v-k)*3)/3;return P[k].map((q,j)=>q+(P[k+1][j]-q)*f)};
for(let y=0;y<N;y++)for(let X=0;X<N;X++){const u=(X+.5)/N*2-1,v=(y+.5)/N*2-1,d=Math.hypot(u,v),a=Math.atan2(v,u),edge=.90+.07*(vn(Math.cos(a)*3+9,Math.sin(a)*3+9)-.5)*2;if(d>edge)continue;
/* arms that wind in: noise along the arm, running inward. Two copies cross-faded so the loop has no seam */
const arm=t=>{const s=a+3.2*Math.log(d+.06),r=Math.log(d+.05)*2.6+t*2.2;return vn(Math.cos(s)*2.1+20+r,Math.sin(s)*2.1+20)*.62+vn(Math.cos(s*2)*3.2+40,Math.sin(s*2)*3.2+r*2.1+60)*.38},n=arm(ph)*(1-ph)+arm(ph-1)*ph;
let q=(n-.30)*1.5*Math.min(1,d*1.9)+Math.max(0,d-edge+.13)*3.6;if(d<.24)q*=d/.24;const st=((X*73+y*151+(X*y%17)*31)%211==0)&&d>.2?.8:0,[R1,G1,B1]=col(Math.max(q,st*(.5+.5*Math.sin(ph*6.283+X)))),o=(y*N+X)*4;D[o]=R1;D[o+1]=G1;D[o+2]=B1;D[o+3]=255}g.putImageData(I,0,0);return RIFTF[i]=c}
let riftAt=0;function riftFill(X,Y,r,al=1){const t=performance.now(),i=Math.floor(t/75)%24;let f=RIFTF[i];if(!f)f=t-riftAt>40?(riftAt=t,riftFrame(i)):RIFTF.find(q=>q)||riftFrame(i);const s=x.imageSmoothingEnabled;x.imageSmoothingEnabled=false;x.globalAlpha=al;x.drawImage(f,X-r,Y-r,r*2,r*2);x.globalAlpha=1;x.imageSmoothingEnabled=s}
/* X, Y is the foot of the ring */
function riftPool(X,Y,z,u){const t=performance.now(),cy=Y-169*z,r=(26+92*u)*z*(1+.018*Math.sin(t/340));riftFill(X,cy,r,.35+.65*u);glowAt(X,cy,190*z,'#7a2aff',.16+.3*u+.05*Math.sin(t/260));if(u<.2)return;glowAt(X,Y+20,170,'#8a3aff',.3*u);
for(let i=0;i<16;i++){const v=(t/2100+i*.618)%1,a=i*2.4+v*2.6,q=(1-v)*210*z+20;x.globalAlpha=v*.85;x.fillStyle=i%3?'#b478ff':'#f0dcff';const s=i%4?3:5;x.fillRect(X+Math.cos(a)*q,cy+Math.sin(a)*q*.8,s,s)}x.globalAlpha=1}
/* it stands behind you on the other side too */
{const r0=room;room=function(){r0();if(GRT&&WORLD&&!inTown&&!practice&&wave==36&&RM.back&&Math.hypot(RM.back.x-p.x,RM.back.y-p.y)<900){const X=RM.back.x,Y=RM.back.y-6;riftFill(X,Y,54);glowAt(X,Y,150,'#8a3aff',.4+.06*Math.sin(performance.now()/260))}}}
/* going through: the whole view is pulled into it, once */
const RVEIL=document.createElement('canvas');RVEIL.style.cssText='position:fixed;left:50%;top:50%;width:150vmax;height:150vmax;margin:-75vmax 0 0 -75vmax;pointer-events:none;display:none;image-rendering:pixelated;border-radius:50%;z-index:2';RVEIL.width=RVEIL.height=RFN;document.body.append(RVEIL);
function riftPull(){const g=RVEIL.getContext('2d'),t0=performance.now(),still=matchMedia('(prefers-reduced-motion:reduce)').matches;sfx('portal');RVEIL.style.display='block';const f=()=>{const u=(performance.now()-t0)/1250;if(u>=1){RVEIL.style.display='none';return}g.drawImage(riftFrame(Math.floor(u*20)%24),0,0);RVEIL.style.opacity=u<.35?1:1-(u-.35)/.65;RVEIL.style.transform=still?'none':`rotate(${-u*150}deg) scale(${1+u*u*1.6})`;requestAnimationFrame(f)};f()}
{const g0=goZone;goZone=function(w,how){if(!practice&&!inTown&&(wave==28&&w==36&&(how||'fwd')=='fwd'||wave==36&&w==28&&how=='back'))riftPull();return g0(w,how)}}
/* the turns of it are worked out a few at a time while you are still fighting for the way in */
setInterval(()=>{if(!p||inTown||wave!=28&&wave!=36&&wave!=27)return;for(let i=0;i<24;i++)if(!RIFTF[i]){riftFrame(i);return}},260);

/* ---- where one weather ends and the other begins ---- */
{const m0=motes;motes=function(){m0();if(!OPT.motes||inTown||!RM?.grid||!WORLD)return;if(wave==20||wave==29){const u=Math.min(1,Math.max(0,1.15-Math.hypot(p.x-RM.back.x,p.y-RM.back.y)/1300));if(u>.05)snowFall(Math.round(80*u),2,u)}
if(wave==59||wave==58){const u=wave==59?.35+.65*Math.max(0,1-p.y/RM.h):.35*Math.max(0,1-p.y/RM.h),t=performance.now();if(u<.05)return;x.save();for(let i=0;i<26*u;i++){const v=(t/(3400+i%5*600)+i*.618)%1;x.globalAlpha=Math.sin(v*3.14)*.8;x.fillStyle=i%3?'#ff8a3a':'#ffd08a';x.fillRect(p.x+((i*197.3+t*.012)%900)-450,p.y+300-v*620,2,3)}x.restore()}}}
/* and the door you came in by belongs to the snow you came from */
for(const[f,k]of[[20,'n_gfr'],[29,'n_gfr']]){const A=areaOf(f),o=A.front;Object.defineProperty(A,'front',{get:()=>A2.ok?[k,11]:o})}

/* ---- the barbarian's blade: it leaves his hands and ends well past where it used to, and what stands beside his target is cut too ---- */
function barbSwing(a,t){const s=p.bsw=p.bsw==1?-1:1;anim('barbx',{a,s,r:128,d:.28});if(!t)return;hit(t,power()*1.2);spark({x:t.x,y:t.y-t.ht*.4},'burst',36);
let n=0;for(const e of inReach(p,122)){if(e==t||n>1)continue;const w=Math.atan2(e.y-p.y,e.x-p.x)-a;if(Math.abs(Math.atan2(Math.sin(w),Math.cos(w)))>.95)continue;n++;hit(e,power()*.7);spark({x:e.x,y:e.y-e.ht*.4},'burst',26)}}
/* one stroke of the X. It starts at his side, crosses in front of him and tapers off at the end of his reach */
OVER.barbx=(a,q)=>{const r=a.r,u=Math.min(1,q*2.7),al=Math.min(1,(1-q)*1.9),cx=p.x+Math.cos(a.a)*r*.56,cy=p.y-24+Math.sin(a.a)*r*.50;x.save();x.translate(cx,cy);x.rotate(a.a+a.s*.62);x.scale(1,a.s);const L=r*.60,X0=-L,X1=-L+2*L*u;x.globalCompositeOperation='lighter';
for(const[w,c,k]of a.gold?[[30,'#7a4a08',.45],[19,'#ffb428',.55],[10,'#ffe490',.9],[4,'#ffffff',1]]:[[32,'#b8300c',.45],[20,'#ff8a24',.55],[10,'#ffd070',.85],[4,'#fff6e0',1]]){x.globalAlpha=al*k;x.fillStyle=c;x.beginPath();x.moveTo(X0,8);x.quadraticCurveTo((X0+X1)/2+L*.25*u,-w-13,X1,2);x.quadraticCurveTo((X0+X1)/2+L*.18*u,w*.25-11,X0,8);x.fill()}
if(u>=.6)for(let i=0;i<7;i++){const v=q*1.2,X=X1-i*9-v*8,Y=-6-i*1.5+(i%2?-1:1)*v*(12+i*3);x.globalAlpha=al*(1-i/9);x.fillStyle=i%2?'#ffb050':'#fff0c0';x.fillRect(X,Y,3,2)}x.restore()};
/* once you have walked out, home is the waypoint, however you came to town */
{const a0=arrive;arrive=function(w,how){if(inTown&&!practice)tpos={x:757,y:602};return a0(w,how)}}
