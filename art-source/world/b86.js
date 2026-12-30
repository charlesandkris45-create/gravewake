/* =====================================================================
   BUILD 124: the Gravewaker, drawn. Every move of all three bodies has
   pictures of its own (art-source/gravewaker/three_phases), one body turns
   into the next in front of you, and each has one great move of its own
   ===================================================================== */
const WK4={};let WKE=null;const WKBL=[];
{const g0=window.GREATSET;window.GREATSET=(k,a,d)=>{if(k.startsWith('waker')&&d.v==4){(WK4[k]||(WK4[k]={}))[a]=d.u||1;if(BIGB[k].act[a])BIGB[k].act[a][0]=d.m.length}g0(k,a,d)}}
Object.assign(BIGB.waker1,{z:1.05,step:.62,act:{idle:[12,3.4],walk:[12,0],slash:[13,.60,.60],over:[16,.61,.85],plunge:[13,.61,.85],cast:[13,.52,.65],crown:[31,.5,.5],hurt:[13,.5,.7],fall:[24,1,1],fx:[1,1,1]}});
Object.assign(BIGB.waker2,{z:1.10,step:.9,act:{idle:[12,2.4],walk:[12,0],claw:[13,.60,.6],dive:[13,.60,.6],cast:[13,.54,.6],wing:[13,.58,.7],storm:[13,.55,.7],bone:[40,.5,.5],hurt:[13,.5,.7],fall:[16,1,1],rise:[12,1,1],fx:[1,1,1]}});
Object.assign(BIGB.waker3,{z:1.22,step:.8,act:{idle:[12,2.8],walk:[12,0],slam:[13,.61,.85],claw:[13,.60,.65],roar:[13,.52,.7],blast:[13,.52,.7],wake:[34,.5,.5],hurt:[13,.5,.7],rise:[12,1,1],die:[28,5.4],souls:[9,1,1],fx:[1,1,1]}});
/* the name of what is coming, large, under his own */
let WKT=null;const wkSay=t=>WKT={t:t[0].toUpperCase()+t.slice(1),at:performance.now()};{const b0=bossUi;bossUi=function(w,h){b0(w,h);if(!WKT)return;const u=(performance.now()-WKT.at)/2600;if(u>=1||inTown){WKT=null;return}const s=Math.min(46,Math.max(26,h*.085)),Y=Math.max(136,h*.34);x.save();x.globalAlpha=Math.min(1,u*9)*Math.min(1,(1-u)*4);x.font=s*(1.12-.12*Math.min(1,u*8))+"px 'Grenze Gotisch',serif";x.textAlign='center';x.lineJoin='round';x.lineWidth=7;x.strokeStyle='#0a0204';x.strokeText(WKT.t,w/2,Y);x.fillStyle='#ff6a54';x.fillText(WKT.t,w/2,Y);x.restore()}}
const wkOn=e=>!!WK4['waker'+(e.wph||1)]&&bigOk('waker'+(e.wph||1));
/* one clear picture at a time, by the clock written on the sheet; only standing still melts from one into the next */
{const b0=bigDraw;bigDraw=function(k,a,f,hd,X,Y,ht,o={}){const W=WK4[k];if(!W)return b0(k,a,f,hd,X,Y,ht,o);const n='B_'+k+'_'+a,F=FG[n],I0=FG['B_'+k+'_idle'];if(!F||!I0)return;const N=F.length,U=W[a],round=!Array.isArray(U);let i=0,v=0;
if(round){const g=((f%N)+N)%N;i=Math.floor(g);v=g-i}else{const q=WKE?.ps,u=q&&q.lin&&q.a==a?q.t/(q.w+q.hold+BIGB[k].act[a][2]):o.u??f/(N-1);while(i<N-1&&U[i+1]<=u+1e-6)i++}
const d8=sideOf(hd,8),d=F[0].length<8&&d8>4?8-d8:d8,s=ht*BIGB[k].z/I0[0][0][3],fl=k=='waker2'?ht*(a=='fall'?.10*Math.max(0,1-i/N*1.6):a=='rise'?.10*i/N:.10+.025*Math.sin(performance.now()/420)):0,H=ht*(k=='waker3'?1.2:1),gone=a=='die'?Math.max(0,1-i/N*1.15):1,A=o.al??1;
if(gone>0){x.save();x.globalAlpha=(fl?.42:.55)*A*gone;x.translate(X,Y);x.scale(1,.32);const q=x.createRadialGradient(0,0,0,0,0,H*.36);q.addColorStop(0,'#000');q.addColorStop(.55,'#000b');q.addColorStop(1,'#0000');x.fillStyle=q;x.beginPath();x.arc(0,0,H*.36,0,7);x.fill();x.restore()}
const O={...o,shade:0,sx:(o.sx||1)*(d!=d8?-1:1)};b3Draw(n,F[i][d],X,Y-fl,s,O);if(round&&a=='idle'&&v>.25)b3Draw(n,F[(i+1)%N][d],X,Y-fl,s,{...O,blink:0,al:A*(v-.25)/.75})}}
/* one body into the next: the king goes down on one knee, gets up with wings, and what was inside him comes out */
{const n0=wkNext;wkNext=function(e){if(e.sum||!wkOn(e))return n0(e);const k0='waker'+(e.wph||1),ph=(e.wph||1)+1,A=ph==2?2.5:1.6,T=A+(ph==2?1.3:1.6);e.wph=ph;e.wchg=performance.now();e.tr={k0,k1:'waker'+ph,A,T,t:0};e.inv=T+.1;e.next=T+.6;e.mv=null;e.dash=null;e.q=[];e.dark=0;e.ps=null;e.move=0;e.stg=0;e.stg0=ph==2?3:6;eb=[];hz=hz.filter(h=>h.pool);WKBL.length=0;vShake(.4);sfx('portal');anim('shock',{x:e.x,y:e.y+14,r:200,c:'#e8405a',dust:1,d:.6});
for(let i=1;i<4;i++)vLater(A*i/4,null,()=>{if(!(e.hp>0))return;vShake(.12+.08*i);anim('shock',{x:e.x,y:e.y+14,r:110+i*50,c:i%2?'#ffb0a0':'#e8405a',d:.55});throwRocks(e.x,e.y,4,null,150+i*40)});
vLater(A,null,()=>{if(!(e.hp>0))return;anim('mblast',{red:1,x:e.x,y:e.y-50,w:300,d:.45});anim('igrise',{red:1,x:e.x,y:e.y+10,r:130,d:1.1});anim('scorch',{x:e.x,y:e.y+10,r:170,hot:'#ff3a1e',d:2.6});for(let i=0;i<3;i++)anim('shock',{x:e.x,y:e.y+14,r:220+i*110,c:'#ff5a4a',wait:i*.12,d:.75});throwRocks(e.x,e.y,14,null,330);vShake(1);sfx('boom');wkSay(WKN[ph-1])})}}
{const m0=monB;monB=function(e,X,Y,ht,left,o){if(e.type!='waker'||e.sum&&!wkOn(e))return m0(e,X,Y,ht,left,o);const q=e.tr;if(q&&q.t<q.T&&bigOk(q.k0)|| q&&q.t>=q.A&&q.t<q.T&&bigOk(q.k1)){const t=performance.now();e.hd=e.dir=1.5708;const nx=q.t>=q.A&&bigOk(q.k1),u=nx?(q.t-q.A)/(q.T-q.A):Math.min(1,q.t/q.A),near2=Math.max(0,1-Math.abs(q.t-q.A)/.45),k=nx?q.k1:q.k0;
glowAt(X,Y-ht*.55,ht*(.8+.5*near2),TH.waker.g,.12+.45*near2);const g=nx?Math.min(1,u*2.2):0;bigDraw(k,nx?'rise':'fall',0,1.5708,X+(nx?0:Math.sin(t/17)*5*u*u),Y,ht,{u,sy:nx?.82+.18*g:1,sx:nx?1.08-.08*g:1,blink:near2>.6?(near2-.6)*1.6:0});
x.save();x.globalCompositeOperation='lighter';for(let i=0;i<26;i++){const v=(t/(900+i%5*170)+i*.377)%1,b=i*2.4,R1=ht*(nx?.15+.5*v:.75*(1-v));x.globalAlpha=Math.sin(v*3.1416)*.9;x.fillStyle=i%3?'#ff3a2e':'#ffb090';const z=2+i%3;x.fillRect(X+Math.cos(b)*R1,Y-ht*.4+Math.sin(b)*R1*.8-(nx?v*50:0),z,z)}x.restore();return}
WKE=e;try{m0(e,X,Y,ht,left,o)}finally{WKE=null}}}
/* the clock of all that: turning, being knocked off balance, the blades, the storm */
const wkLin=(e,a,T)=>{const r=BIGB[bigK(e)].act[a][2];e.ps={a,w:T*.5-r*.5,hold:T*.5-r*.5,t:0,lin:1,turn:1.5708}},wkHurt=(e,m,cd=.55)=>{const n=performance.now();if(n<(p.wkT||0)||p.roll>ROLLSAFE)return 0;p.wkT=n+cd*1000;igBurn(e,m);return 1};
{const h0=hazards;hazards=function(dt){h0(dt);for(const e of en)if(e.type=='waker'){if(e.tr&&(e.tr.t+=dt)>=e.tr.T)e.tr=null;if(e.ps?.lin)e.wsp=1;else if(e.wsp&&!e.ps){e.wsp=0;e.next=Math.max(e.next,1)}
if(e.stg&&!e.ps&&!e.mv&&!e.tr&&!e.dash&&!(e.frz>0)&&e.hp>0&&wkOn(e)){e.stg=0;wkLin(e,'hurt',1.15);e.next=Math.max(e.next,1.3);sfx('hit');vShake(.15)}
const S=e.wst;if(S){S.t+=dt;if(!(e.hp>0)||e.tr||S.t>S.d)e.wst=null;else for(const[X,Y,z]of wkOrbs(e))if(z>.5&&Math.hypot(p.x-X,(p.y-Y)/.86)<25&&wkHurt(e,.7))break}}
for(let i=WKBL.length;i--;){const b=WKBL[i],e=b.e;b.t+=dt;if(!(e.hp>0)||b.t>b.go+.8){b.end=1;WKBL.splice(i,1);continue}if(b.t<b.go-.5)b.a=Math.atan2(p.y-b.y,p.x-b.x);else if(b.t>=b.go){if(!b.f){b.f=1;sfx('swing')}const ox=b.x,oy=b.y;b.x+=Math.cos(b.a)*930*dt;b.y+=Math.sin(b.a)*930*dt;const L=Math.hypot(b.x-ox,b.y-oy)||1,u=Math.max(0,Math.min(1,((p.x-ox)*(b.x-ox)+(p.y-oy)*(b.y-oy))/L/L));if(Math.hypot(p.x-ox-(b.x-ox)*u,p.y-oy-(b.y-oy)*u)<21&&wkHurt(e,.95,.35)){b.end=1;WKBL.splice(i,1)}}}}}
{const h0=hit;hit=function(e,d){h0(e,d);if(e.type=='waker'&&e.b&&!e.sum&&e.hp>0&&!e.tr){const s=Math.floor((1-e.hp/e.max)*9+.001);if(s>(e.stg0||0)){e.stg0=s;if(!(e.inv>0))e.stg=1}}}}
{const t0=think;think=function(e,dt){if(e.type!='waker'||!e.tr)return t0(e,dt);const X=e.x,Y=e.y,V=e.v;e.v=0;t0(e,dt);e.v=V;e.x=X;e.y=Y}}
const wkPic=(k,i,X,Y,a,z,al,add)=>{const n='B_'+k+'_fx',F=FG[n];if(!F||!FGI[n]?.width)return;const r=F[i%F.length][0];x.save();x.translate(X,Y);x.rotate(a);x.scale(z,z);x.imageSmoothingEnabled=true;x.globalAlpha=al;if(add)x.globalCompositeOperation='lighter';x.drawImage(FGI[n],r[0],r[1],r[2],r[3],-r[2]/2,-r[3]/2,r[2],r[3]);x.restore()};
/* CROWN OF THE CONDEMNED: blades hang in a ring round you. Each one shows its line, then it goes down it */
UNDER.wkbl=a=>{const b=a.b;if(b.end)return;const q=(b.t-b.go+.5)/.5;if(q<0||b.t>b.go+.1)return;x.save();x.globalAlpha=.25+.5*Math.min(1,q);x.strokeStyle='#ff3a2e';x.lineWidth=2+5*Math.min(1,q);x.lineCap='round';x.beginPath();x.moveTo(b.x,b.y);x.lineTo(b.x+Math.cos(b.a)*620,b.y+Math.sin(b.a)*620);x.stroke();x.restore()};
OVER.wkbl=a=>{const b=a.b;if(b.end){a.t=a.d;return}const u=Math.min(1,b.t/.35),fl=b.t>=b.go,pull=!fl&&b.t>b.go-.22?(b.t-b.go+.22)/.22*16:0,h=fl?14:34+Math.sin(b.t*5+b.i)*4,X=b.x-Math.cos(b.a)*pull,Y=b.y-Math.sin(b.a)*pull-h;x.save();x.globalAlpha=.35*u;x.fillStyle='#000';x.beginPath();x.ellipse(b.x,b.y,26,8,0,0,7);x.fill();x.restore();glowAt(X,Y,54,'#ff2a3a',.35*u);if(fl)for(let i=3;i>0;i--)wkPic('waker1',b.i,X-Math.cos(b.a)*i*24,Y-Math.sin(b.a)*i*24,b.a+WKTILT,1.15,.20*(4-i)*.8,1);wkPic('waker1',0,X,Y,b.a+WKTILT,1.15*(.5+.5*u),u)};
const WKTILT=.11;
function wkCrown(e){const T=4.4,n=10;wkLin(e,'crown',T);wkSay('Crown of the Condemned');sfx('portal');anim('shock',{x:e.x,y:e.y+14,r:220,c:'#ff5a4a',dust:1,d:.6});let C;for(let i=0;i<n;i++)later(e,.75+i*.07,()=>{C=C||{x:p.x,y:p.y};const g=i*6.2832/n-1.57,X=C.x+Math.cos(g)*265,Y=C.y+Math.sin(g)*215,b={e,i,x:X,y:Y,a:g+3.1416,t:0,go:1.75+((i*3)%n)*.17-i*.07};WKBL.push(b);anim('wkbl',{b,x:X,y:Y,d:9});if(i%3==0)sfx('cast')});later(e,1.6,()=>{vShake(.35);sfx('boom');anim('shock',{x:e.x,y:e.y+14,r:300,c:'#ff5a4a',d:.7})})}
/* OSSUARY STORM: three arms of skulls go round him. Stand between them or out of reach, then get away before it bursts */
const wkOrbs=e=>{const S=e.wst,O=[];if(!S)return O;const u=S.t/S.d,k=Math.min(1,S.t/.8),z=Math.min(1,u*7)*Math.min(1,(1-u)*7);for(let a=0;a<3;a++)for(let j=0;j<4;j++){const r=(95+j*66)*k,b=S.a+S.s*(S.t*1.15)+a*2.0944-S.s*j*.24;O.push([e.x+Math.cos(b)*r,e.y+6+Math.sin(b)*r*.86,z,b,j+a])}return O};
UNDER.wkstorm=(a,q)=>{const e=a.e;if(!e.wst){if(a.t>.2)a.t=a.d;return}x.save();x.globalAlpha=.10+.08*Math.sin(a.t*6);x.fillStyle='#ff2a2a';x.beginPath();x.ellipse(e.x,e.y+6,318,274,0,0,7);x.fill();x.globalAlpha=.5;x.strokeStyle='#d83a26';x.lineWidth=2;x.stroke();for(const[X,Y,z]of wkOrbs(e)){x.globalAlpha=.4*z;x.fillStyle='#000';x.beginPath();x.ellipse(X,Y,17,7,0,0,7);x.fill()}x.restore()};
OVER.wkstorm=a=>{const e=a.e,L=wkOrbs(e).sort((p1,p2)=>p1[1]-p2[1]);for(const[X,Y,z,b,i]of L){const h=30+Math.sin(a.t*4+i)*6;glowAt(X,Y-h,46,'#ff2a2a',.38*z);for(let k=2;k>0;k--)wkPic('waker2',i,X-Math.cos(b+1.57)*e.wst.s*k*13,Y-h-Math.sin(b+1.57)*e.wst.s*k*11,0,.92,.22*z,1);wkPic('waker2',i,X,Y-h,Math.sin(a.t*3+i)*.15,.92,z)}};
function wkBone(e){const T=5.4;wkLin(e,'bone',T);wkSay('Ossuary Storm');sfx('portal');later(e,.85,()=>{e.wst={t:0,d:2.7,a:aim(e)+1.05,s:R()<.5?1:-1};anim('wkstorm',{e,x:e.x,y:e.y,d:2.8});vShake(.3);sfx('boom')});later(e,3.45,()=>{circle(e,e.x,e.y+6,205,1.1,1.7);sfx('cast')});later(e,4.58,()=>{vShake(.8);anim('mblast',{red:1,x:e.x,y:e.y-20,w:400,d:.6});anim('igrise',{red:1,x:e.x,y:e.y+10,r:190,d:.9});igRing(e,{x:e.x,y:e.y+8},R()*6,470,1.45)})}
/* WAKE OF THE DAMNED: the graves open, and then so does he. The three pale lanes are where it does not reach */
OVER.wksoul=(a,q)=>{const n='B_waker3_souls',F=FG[n];if(!F||!FGI[n]?.width)return;const U=WK4.waker3?.souls;let i=0;if(Array.isArray(U))while(i<F.length-1&&U[i+1]<=q)i++;glowAt(a.x,a.y-50,130,'#ff6a6a',.4*(1-q));b3Draw(n,F[i][0],a.x,a.y+10,.62*(a.z||1),{shade:0,al:Math.min(1,q*8)*Math.min(1,(1-q)*3)})};
UNDER.wkdoom=(a,q)=>{const e=a.e;if(!(e.hp>0)||e.tr){a.t=a.d;return}const R1=a.r,G=a.g;x.save();x.translate(a.x,a.y);x.scale(1,.86);x.globalAlpha=.16+.26*q+.05*Math.sin(a.t*18);x.fillStyle='#c81a14';for(let i=0;i<3;i++){const b=G+i*2.0944+.34,c=G+(i+1)*2.0944-.34;x.beginPath();x.moveTo(0,0);x.arc(0,0,R1,b,c);x.closePath();x.fill();x.save();x.globalAlpha*=1.3;x.beginPath();x.moveTo(0,0);x.arc(0,0,R1*q,b,c);x.closePath();x.fill();x.restore()}x.globalAlpha=.55+.3*Math.sin(a.t*9);x.strokeStyle='#ffd0b0';x.lineWidth=2.5;for(let i=0;i<3;i++)for(const s of[-.34,.34]){const b=G+i*2.0944+s;x.beginPath();x.moveTo(Math.cos(b)*50,Math.sin(b)*50);x.lineTo(Math.cos(b)*R1,Math.sin(b)*R1);x.stroke()}x.restore()};
function wkWake(e){const T=6.2;wkLin(e,'wake',T);wkSay('Wake of the Damned');later(e,.7,()=>{vShake(.7);sfx('boom');anim('shock',{x:e.x,y:e.y+14,r:380,c:'#ff5a4a',d:.8})});
for(let w=0;w<3;w++)later(e,.85+w*.85,()=>{const b=BM,s=R()*6;vShake(.2);for(let i=0;i<6;i++){const a=s+i*1.257,r=i?130+(i*61+w*47)%170:0,X=p.x+Math.cos(a)*r,Y=p.y+Math.sin(a)*r*.86;if(!okAt(X,Y))continue;circle(e,X,Y,56,.95,1.05);later(e,.95,()=>{anim('wksoul',{x:X,y:Y,z:.9+.2*(i%2),d:1.15});if(i%3==1){const o=BM;BM='waker2';bolt({x:X,y:Y-20,dmg:e.dmg},Math.atan2(p.y-Y,p.x-X),150,'#ff5a4a',{r:11,t:3,seek:.9});BM=o}})}});
let G=0,O;later(e,3.75,()=>{G=aim(e)+.6+R()*.9;O={x:e.x,y:e.y+10};anim('wkdoom',{e,x:O.x,y:O.y,r:500,g:G,d:1.25});sfx('portal')});later(e,4.98,()=>{vShake(1);sfx('boom');anim('mblast',{red:1,x:e.x,y:e.y-60,w:420,d:.7});igRing(e,O,G,520,1.15)})}
/* what each body does, in turn. The last thing in the turn is the great one */
{const old=MOVES.waker,claw=(e,w,f)=>{wkSlash(e,w,f);if(e.ps)e.ps.a='claw'},quake=(e,r)=>{vShake(r);sfx('boom')},
P={1:[['slash',.78,e=>wkSlash(e,.78,a=>wkWave(e,a))],
['over',1.05,e=>{bigPose(e,'over',1.05);const a=aim(e),o=bAt(e,a,66);circle(e,o.x,o.y,96,1.05,1.5);for(const s of[-.42,0,.42])igCrack(e,a+s,8,120,52,1.07,.95);later(e,.8,()=>{if(e.ps)e.ps.lock=1});later(e,1.05,()=>quake(e,.4))}],
['cast',.85,e=>{bigPose(e,'cast',.85,.5);later(e,.5,()=>wkHands(e,4));later(e,.85,()=>wkSouls(e,3))}],
['plunge',1,e=>{bigPose(e,'plunge',1);const a=aim(e),o=bAt(e,a,58);circle(e,o.x,o.y,92,1,1.4);for(let i=0;i<6;i++)igCrack(e,a+i*1.047,7,112,50,1.02,.9);later(e,1,()=>quake(e,.4))}],
['slash',.64,e=>wkSlash(e,.66,a=>{wkWave(e,a-.5,.30);wkWave(e,a+.5,.30)})],
['crown',1,wkCrown]],
2:[['dive',.95,wkDive],['claw',.62,e=>claw(e,.64,a=>wkWave(e,a,.34,360,.8,.9))],
['cast',.85,e=>{bigPose(e,'cast',.85,.4);later(e,.85,()=>{vShake(.25);sfx('cast');wkSouls(e,7)})}],
['wing',.95,e=>{bigPose(e,'wing',.95);e.ps.turn=1.5708;circle(e,e.x,e.y+6,165,.95,1.35);later(e,.95,()=>{quake(e,.35);const a=aim(e);for(const s of[-1.05,0,1.05])wkWave(e,a+s,.32,380,1)})}],
['storm',.95,e=>{bigPose(e,'storm',.95,1.1);e.ps.turn=1.5708;later(e,.5,()=>{quake(e,.4);anim('shock',{x:e.x,y:e.y+14,r:280,c:'#ff5a4a',dust:1,d:.6})});later(e,.55,()=>igRain(e,13))}],
['bone',1,wkBone]],
3:[['slam',1,e=>{bigPose(e,'slam',1);const a=aim(e),o=bAt(e,a,88);circle(e,o.x,o.y,124,1,1.6);for(const s of[-.8,-.4,0,.4,.8])igCrack(e,a+s,8,150,54,1.02,1);later(e,1,()=>quake(e,.6));later(e,1.05,()=>igRing(e,{x:e.x,y:e.y+10},R()*6))}],
['blast',.95,e=>igBreath(e,.95,'blast')],
['claw',.66,e=>claw(e,.68,a=>{later(e,.05,()=>{for(const s of[-.3,0,.3])igCrack(e,a+s,6,130,52,.1,.8)})})],
['slam',.95,e=>{bigPose(e,'slam',.95,.3);later(e,.7,()=>wkHands(e,7,.26));later(e,.95,()=>quake(e,.4))}],
['roar',1,e=>{bigPose(e,'roar',1,1.2);later(e,.5,()=>{quake(e,.5);anim('shock',{x:e.x,y:e.y+14,r:320,c:'#ff5a4a',dust:1,d:.7})});later(e,.6,()=>igRain(e,15));later(e,1.1,()=>wkSouls(e,5))}],
['wake',1,wkWake]]},PS={slash:'slam',claw:'slam',over:'slam',plunge:'slam',cast:'call',crown:'call',dive:'rush',wing:'slam',storm:'call',bone:'call',slam:'slam',roar:'call',blast:'call',wake:'call'};
MOVE.waker=[0,1,2,3,4,5].map(i=>[PS[P[1][i][0]],P[1][i][1]]);
MOVES.waker=[0,1,2,3,4,5].map(i=>e=>{if(e.sum||!SKR()||!wkOn(e))return old[i%old.length](e);const m=P[e.wph||1][i],o=BM;BM='waker'+(5+i%4);e.mv={pose:PS[m[0]],w:m[1],t:0};try{m[2](e)}finally{BM=o}});window.WKP=P}
/* the end of him: he buckles, burns from the inside, and the wind takes what is left */
{const d0=die;die=function(e){const last=e.type=='waker'&&e.b&&!e.sum&&((e.wph||1)>2||practice),X=e.x,Y=e.y;WKBL.length=0;e.wst=null;d0(e);if(!last||e.wdd||!WK4.waker3)return;e.wdd=1;for(const[t,r,z]of[[.05,300,.6],[1.2,170,.3],[2,240,.6],[3.1,330,.9]])vLater(t,null,()=>{vShake(z);sfx(z>.5?'boom':'hit');anim('shock',{x:X,y:Y+14,r,c:'#ff5a4a',d:.8});throwRocks(X,Y,z>.5?9:4,null,220);if(z>.5)anim('igrise',{red:1,x:X,y:Y+8,r:150,d:1})})}}
{const f0=fallen;fallen=function(c){f0(c);if(c.type!='waker'||!WK4.waker3)return;const u=12-c.t,k=Math.min(1,u*2)*Math.max(0,1-u/7);if(k<=0)return;glowAt(c.x,c.y-c.ht*.35,c.ht*.9,'#ff3a2a',.4*k*(1+.2*Math.sin(u*14)));x.save();x.globalCompositeOperation='lighter';for(let i=0;i<34;i++){const v=(u/(1.3+i%5*.3)+i*.377)%1,b=i*2.4;x.globalAlpha=Math.sin(v*3.1416)*.9*k;x.fillStyle=i%3?'#ff4a2e':'#ffc090';const z=2+i%2;x.fillRect(c.x+Math.cos(b)*c.ht*.4+v*v*70,c.y-v*c.ht*1.3,z,z)}x.restore()}}
/* while he changes, and while he dies, the picture leans over to him */
window.CAMX=window.CAMY=0;{const u0=update;update=function(dt){u0(dt);if(!p)return;const e=!inTown&&en.find(e=>e.type=='waker'&&e.tr),c=!inTown&&!e&&WK4.waker3&&corpses.find(c=>c.type=='waker'&&12-c.t<4.6),o=e||c,l=v=>Math.max(-150,Math.min(150,v)),X=o?l((o.x-p.x)*.6):0,b=!o&&!inTown&&en.find(e=>e.type=='waker'&&e.b&&!e.sum&&e.hp>0),Y=o?l((o.y-(e?105:70)-p.y)*.6):b?Math.max(-78,Math.min(0,(b.y-60-p.y)*.42)):0,k=Math.min(1,dt*(o?3:b?1.6:4));CAMX+=(X-CAMX)*k;CAMY+=(Y-CAMY)*k;if(!o&&!b&&Math.abs(CAMX)+Math.abs(CAMY)<.5||inTown)CAMX=CAMY=0}}
/* the cut: a red crescent that is thickest at the blade and thins out behind it */
OVER.wkarc=(a,q)=>{const e=a.e||a,u=Math.min(1,q*2.4),al=Math.min(1,(1-q)*2),b0=a.a-1.75,b1=b0+3.5*u,L=Math.min(2.5,3.5*u),N=26,R1=a.r;x.save();x.translate(e.x,e.y-34);x.scale(1,.72);x.globalCompositeOperation='lighter';for(const[c,z,k]of[['#8a100c',38,.55],['#ff3a24',22,.6],['#ffb088',7,.75]]){x.fillStyle=c;x.globalAlpha=al*k;x.beginPath();for(let i=0;i<=N;i++){const b=b1-L*i/N;x[i?'lineTo':'moveTo'](Math.cos(b)*R1,Math.sin(b)*R1)}for(let i=N;i>=0;i--){const b=b1-L*i/N,v=1-i/N,w=z*Math.pow(v,1.4)*Math.min(1,(1-v)*9);x.lineTo(Math.cos(b)*(R1-w),Math.sin(b)*(R1-w))}x.closePath();x.fill()}x.restore();if(SKR()&&q<.6)redFire(1,()=>{for(let i=0;i<5;i++){const b=b1-i*.2;if(b>b0)flamePic(e.x+Math.cos(b)*R1,e.y-24+Math.sin(b)*R1*.72,44-i*5,i*2.3+a.seed,al)}})};

/* ---- build 125: close up everywhere but in the Cathedral. In there the view draws back, further on the way to whoever is waiting: before the stairs, not on them ---- */
window.PULL=1;{let lw=0;const goal=()=>{if(inTown||practice||!WORLD||!RM)return 1;const o=RM.door;if(wave==6||wave==7){const d=o?Math.hypot(p.x-o.x,p.y-o.y):9e9;return d>1300?.85:.74+.11*Math.max(0,(d-600)/700)}if(wave==19||wave==10)return .74;if(wave==48){const v=(p.y/48-56)/14;return .68+.17*Math.max(0,Math.min(1,v))}return 1};
const u0=update;update=function(dt){u0(dt);if(!p)return;const g=goal();if(Math.abs(PULL-g)<.0015)PULL=g;else PULL+=(g-PULL)*Math.min(1,dt*1.5)}}

/* =====================================================================
   BUILD 126: Chris's music. A song for every place and every kind of boss, in songs/, each fetched only when it is needed.
   It all runs through the Music tap, so Music, Overall and Sound on or off work on it. The old tunes are gone
   ===================================================================== */
window.SONGS=(()=>{
/* file: [length of the loop, loudness]. No length: the whole file. B: as loud as the town was before */
const B=.128,L={title:[113,1],camp:[58,1.5],town:[0,.861],north_town:[51,1],lastlight:[120,1],lastlight_storm:[40,.8],gloomwood:[140.5,1],dungeon:[0,.861],graveyard:[155,1],volcanic:[100,1],crystal:[45.499501,1],abyss:[147,1],hell:[99.5,1],frozen:[144,1],testroom:[87.309751,1.5],miniboss:[66.5,1],greatboss:[157,1],walkin:[48,1.5],death:[-1,1],victory:[189.000159,1.1],gravewaker:[0,.9]};
const GREAT=new Set(['varkhul','silith','ignar','morveth','maw','sexton','hroth','waker']),MINI=new Set(['captain','brood','herald','warden','bile','mother','abbot']);
const BUF=new Map(),BUSY={},BAD={},FADE=1.4;let cur=null,storm=null,want=null,next=null,told=0,beat1=null,walk=0;
/* ---- which song belongs here and now ---- */
const dead=()=>!inTown&&p&&(p.dying>0||document.getElementById('deathBox')?.classList.contains('on'));
const place=w=>w<=5?'gloomwood':w<=10||w==19?'dungeon':w<=18?'graveyard':w<=28?'volcanic':w<=35?'crystal':w<=42?'abyss':w<=48?'hell':w<=60?'frozen':'hell';
function route(){next=null;if(titleOn)return'title';if(!p||document.body.classList.contains('front'))return p||document.body.classList.contains('front')?'camp':'title';if(dead())return'death';told=0;
 if(inTown){beat1=null;walk=0;return TNOW==1?'north_town':TNOW==3?'lastlight':'town'}
 /* the last of them has his own: the way in, the fight, and what comes after */
 const k=en.find(e=>e.type=='waker'&&e.b&&!e.sum&&e.hp>0);if(k){beat1=RM;next='gravewaker';if(k.sgn||Math.hypot(k.x-p.x,k.y-p.y)<520||k.hp<k.max)k.sgn=1;return k.sgn?'gravewaker':'walkin'}
 if(beat1){if(beat1===RM)return'victory';beat1=null}
 let b=null,d=1e9;for(const e of en)if(e.b&&e.hp>0&&!e.sum){const q=Math.hypot(e.x-p.x,e.y-p.y);if(q<d){d=q;b=e}}const near=BOSSNEAR();
 if(b){const s=GREAT.has(b.type)||!MINI.has(b.type)&&b.b==2?'greatboss':'miniboss';if(near)return s;if(d<1700)next=s}
 if(LAB||practice&&wave>=62)return'testroom';
 if(wave==47&&RM?.door){const q=Math.hypot(RM.door.x-p.x,RM.door.y-p.y);if(q<700)walk=1;else if(q>1000)walk=0;if(walk)return'walkin'}else walk=0;
 return place(wave)}
/* ---- fetching: the file as a script, for a page inside the app may not read its own files; opened a slice at a time, so that nothing stutters ---- */
const file=k=>new Promise((ok,no)=>{const s=document.createElement('script');s.src='songs/'+k+'.js';s.onload=()=>{s.remove();const d=window.SONGD?.[k];if(!d)return no();delete SONGD[k];ok(d)};s.onerror=()=>{s.remove();no()};document.head.append(s)});
async function bytes(t){const n=t.length,out=new Uint8Array(n/4*3-(t.endsWith('==')?2:t.endsWith('=')?1:0)),Q=262144;let o=0;for(let i=0;i<n;i+=Q){const b=atob(t.slice(i,i+Q));for(let j=0;j<b.length;j++)out[o++]=b.charCodeAt(j);if(i+Q<n)await new Promise(r=>setTimeout(r,0))}return out.buffer}
/* 32000 steps a second hold all there is in them, for a third less memory */
const open1=b=>new Promise((ok,no)=>{let c=AC;try{const O=window.OfflineAudioContext||window.webkitOfflineAudioContext;c=new O(2,1,32000)}catch(e){}const r=c.decodeAudioData(b,ok,no);r?.catch?.(no)});
/* the songs run on a little past the turn. That end is laid over the first hundredth of a second, so that the turn cannot tick */
const join=(k,b)=>{const l=L[k][0];if(l>0&&b.duration>l+.02)for(let c=0;c<b.numberOfChannels;c++){const x=b.getChannelData(c),e=Math.round(l*b.sampleRate),n=Math.round(.012*b.sampleRate);for(let i=0;i<n;i++)x[i]=x[e+i]*(1-i/n)+x[i]*i/n}return b};
function get(k){const q=BUF.get(k);if(q){BUF.delete(k);BUF.set(k,q);return q}if(BUSY[k]||performance.now()-(BAD[k]??-1e9)<8000)return null;if(Object.keys(BUSY).some(z=>BUSY[z]))return null;BUSY[k]=1;file(k).then(bytes).then(open1).then(b=>{BUSY[k]=0;BUF.set(k,join(k,b));trim()},()=>{BUSY[k]=0;BAD[k]=performance.now()});return null}
/* two songs are kept open besides what is needed now, no more */
function trim(){const keep=k=>k==want||k==cur?.k||k==next||k=='lastlight_storm'&&storm;let n=0;for(const k of[...BUF.keys()].reverse())if(!keep(k)&&++n>1)BUF.delete(k)}
/* ---- playing ---- */
function start(k,b,f){const s=AC.createBufferSource(),g=AC.createGain(),t=AC.currentTime,[l,v]=L[k];s.buffer=b;if(l>=0){s.loop=true;s.loopStart=0;s.loopEnd=l?Math.min(l,b.duration):b.duration}g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v*B,t+f);s.connect(g);g.connect(outBus('music'));s.start(t);const V={k,s,g};s.onended=()=>{V.over=1;try{s.disconnect();g.disconnect()}catch(e){}};return V}
function end(V,f){if(!V||V.over)return;if(V.tape){TAPE.to=0;return}const t=AC.currentTime,g=V.g.gain;V.over=1;const v=g.value;g.cancelScheduledValues(t);g.setValueAtTime(v,t);g.linearRampToValueAtTime(0,t+f);try{V.s.stop(t+f+.05)}catch(e){}}
/* the Gravewaker's song is six and a half minutes: it is played off the file. Near its end a second one starts under it, so there is no gap */
const TAPE={a:null,o:null,v:0,to:0,at:0,mk(){const a=new Audio('songs/gravewaker.mp3');a.preload='auto';a.volume=0;return a},ready(){if(!this.a)this.a=this.mk()},
 vol(){return muted?0:Math.min(1,.9*OPT.all/100*OPT.music/OPTDEF.music*L.gravewaker[1]*B)},
 play(a){if(a.paused&&!document.hidden){const r=a.play();r?.catch?.(()=>{})}},
 go(){this.ready();this.to=1;this.play(this.a)},
 tick(){if(!this.a)return;const n=performance.now(),dt=Math.min(.3,(n-this.at)/1000);this.at=n;this.v=this.v<this.to?Math.min(this.to,this.v+dt/FADE):Math.max(this.to,this.v-dt/FADE);const a=this.a,V=this.vol()*this.v;if(!this.to&&!this.v){if(next!='gravewaker'){this.drop(this.a);this.drop(this.o);this.a=this.o=null}else if(!a.paused){a.pause();a.currentTime=0;this.drop(this.o);this.o=null}return}
  if(this.to)this.play(a);const l=a.duration-a.currentTime;if(l<3.2&&!this.o){this.o=a;this.a=this.mk();this.play(this.a)}if(this.o){const q=this.o.duration-this.o.currentTime,u=this.o.ended?0:Math.max(0,Math.min(1,q/3));this.o.volume=V*Math.sqrt(u);this.a.volume=V*Math.sqrt(1-u);if(!u){this.drop(this.o);this.o=null}}else a.volume=V},
 drop(a){if(!a)return;a.pause();a.removeAttribute('src');a.load()},
 hush(h){for(const a of[this.a,this.o])if(a){if(h)a.pause();else if(this.to)this.play(a)}}};
function tick(){if(!AC||document.hidden)return;TAPE.tick();if(AC.state!='running')return;want=muted?null:route();if(next=='gravewaker')TAPE.ready();
 if(!want){if(cur){end(cur,.3);cur=null}if(storm){end(storm,.3);storm=null}return}
 if(want=='gravewaker'){if(!cur?.tape){end(cur,FADE);cur={k:want,tape:1};TAPE.go()}}
 else if(cur?.k!=want){if(want=='death'){if(cur){end(cur,.6);cur=null}if(!told){const b=get('death');if(b){told=1;cur=start('death',b,.05);trim()}}}
  else{const b=get(want);if(b){end(cur,FADE);cur=start(want,b,cur?FADE:.6);trim()}}}
 else if(want=='death'&&cur.over)cur={k:'death',over:1};
 if(want=='lastlight'&&cur?.k=='lastlight'){if(!storm){const b=get('lastlight_storm');if(b)storm=start('lastlight_storm',b,2)}}else if(storm){end(storm,FADE);storm=null}
 if(next&&next!='gravewaker'&&cur?.k==want)get(next);trim()}
document.addEventListener('visibilitychange',()=>TAPE.hush(document.hidden));
/* inside the app the title may sing before the first touch */
if(location.protocol=='file:')setTimeout(()=>{try{audio()}catch(e){}},600);
return{tick,route,L,join,state:()=>({want,cur:cur&&!cur.over?cur.k:null,storm:storm?1:0,next,open:[...BUF.keys()],mb:Math.round([...BUF.values()].reduce((a,b)=>a+b.length*b.numberOfChannels*4,0)/1048576),busy:Object.keys(BUSY).filter(k=>BUSY[k]),bad:Object.keys(BAD),tape:TAPE.a&&{t:TAPE.a.currentTime,v:TAPE.a.volume,paused:TAPE.a.paused,two:!!TAPE.o}}),TAPE}})();
music=()=>SONGS.tick();

/* =====================================================================
   BUILD 127: Stillbone, Quenchwell and Lastlight built from ChatGPT's own
   pieces, and the Weaver's Web, the Skull Throne and the two hero screens
   from his Act 1 set. art-source/hubs puts them together: the picture is
   baked once, and what one can walk on, stand behind and use lies in
   hubmeta.js (HUBM the towns, RMM the boss rooms)
   ===================================================================== */
const bitsOf=t=>{const s=atob(t),o=new Uint8Array(s.length*8);for(let i=0;i<o.length;i++)o[i]=s.charCodeAt(i>>3)>>(7-i%8)&1;return o};
const cellAt=(H,X,Y)=>{const gw=H.gw||H.w/H.cs|0,i=Math.floor(X/H.cs),j=Math.floor(Y/H.cs);H.c9=H.c9||bitsOf(H.g);return i>=0&&j>=0&&i<gw&&H.c9[j*gw+i]==1};
/* a file of pictures is asked for once; whoever waits for it is told when it is there, and nobody waits longer than a few seconds */
const PXS={},pxNeed=(f,go)=>{const o=PXS[f]=PXS[f]||{on:0,w:[],ask:0};if(o.on)return go&&go();if(go){let done=0;const g=()=>{if(!done){done=1;go()}};o.w.push(g);setTimeout(g,6000)}if(o.ask)return;o.ask=1;const s=document.createElement('script');s.src=f+'.js';s.onload=()=>s.remove();s.onerror=()=>{s.remove();setTimeout(()=>o.ask=0,4000)};document.head.append(s)},
pxHere=(f,L,then)=>Promise.all(L.map(i=>i.decode())).then(()=>{then();const o=PXS[f]=PXS[f]||{w:[]};o.on=1;for(const g of o.w.splice(0))g()}).catch(()=>{if(PXS[f])PXS[f].ask=0});

/* ---- the three towns ---- */
const HUBI={};window.HUBSET=(n,d)=>{const a=IM(d.pic),b=IM(d.mask);pxHere('hub'+n,[a,b],()=>{TWP[n]=a;HUBI[n]=b;delete TSTR[n]})};
for(const n of[1,2,3]){const H=HUBM[n],L=TWLIST[n],U=H.s,A=L.S,N=L.N,set=(i,X,Y,nx,ny)=>{A[i][0]=X;A[i][1]=Y;N[i]=[nx,ny]};TEX[n]=[H.ex,110,TEX[n][2]];
set(0,U.stash[0],U.stash[1]+34,U.stash[0],U.stash[1]-50);set(1,U.fire[0],U.fire[1]+36,U.fire[0],U.fire[1]-60);set(2,U.way[0],U.way[1]+44,U.way[0],U.way[1]-70);
for(const f of L.T){const q=H.f[f.k=='dog'?(L.T.find(o=>o.k=='dog')==f?'dog':'dog2'):f.k];if(!q)continue;f.x=f.hx=q[0];f.y=f.hy=q[1]+22;if(n>1){const i=A.findIndex(s=>s[2]=='Talk to '+WHO1[f.who][1]);if(i>=0)set(i,f.x,f.y+24,f.x,f.y-45)}}
if(U.menu){const i=A.findIndex(s=>s[2]=='Open the test menu');if(i>=0)set(i,U.menu[0],U.menu[1]+26,U.menu[0],U.menu[1]-30)}
A.push([U.board[0],U.board[1]+36,'Read the quest board',()=>questBoard()]);N.push([U.board[0],U.board[1]-60]);if(TWN2[n])TWN2[n].exit=[H.ex-60,H.ex+60,TEX[n][2]]}
RIBS.length=0;
{const f0=free;free=function(X,Y){const H=TNOW&&HUBM[TNOW];return H?cellAt(H,X,Y):f0(X,Y)}}
/* he comes in beside the waypoint, unless he walked in or is sent to a spot that can be stood on. The old towns' places are turned into the new one */
const HOLDS=[[908,722],[908,720],[908,768],[985,726],[760,890]];
function hubHome(){const H=HUBM[TNOW];if(!H||WALKIN)return;if(HOLDS.some(([a,b])=>Math.abs(tpos.x-a)<4&&Math.abs(tpos.y-b)<4)||!cellAt(H,tpos.x,tpos.y))tpos={x:H.start[0],y:H.start[1]}}
const hubTp=()=>{const q=HUBM[TNOW]?.s.tp||[720,760];TPT[0]=q[0];TPT[1]=q[1];TPSPOT[0]=q[0];TPSPOT[1]=q[1]+10};
{const s0=setTown;setTown=function(n){s0(n);hubTp();if(TNOW)pxNeed('hub'+TNOW)};const w0=twLoad;twLoad=function(n){w0(n);if(n)pxNeed('hub'+n)};const r0=ride;ride=function(n){n?pxNeed('hub'+n,()=>r0(n)):r0(n)}}
setInterval(()=>{if(!p||titleOn)return;const n=inTown&&!HOLD?TNOW:nTown(wave);if(n)pxNeed('hub'+n);for(const w of[wave,NX(wave),PV(wave)])if(RMK[w]&&!inTown)pxNeed('room_'+RMK[w])},1800);
{const u0=update;update=function(dt){const n=TNOW;u0(dt);if(n!=1||n!=TNOW||!p||!inTown||!run||moving)return;if(p.y<110&&Math.abs(p.x-TEX[1][0])<80)toWild()}}
/* what stands nearer than he does is laid over him again: the shapes of those pieces, filled with the finished picture */
const HCV=document.createElement('canvas');let HTN=0;
function hubCover(X,Y,hw=62,up=132){const H=HUBM[TNOW],P=TWP[TNOW],M=HUBI[TNOW];if(!H||!P||!M)return;const l=X-hw,t=Y-up,w=hw*2,h=up+16;let g=0;const k=1.25;
for(const[m,a,b,c,d,y,f]of H.i){if(y<=Y+3||a>l+w||a+c<l||b>t+h||b+d<t)continue;if(!g){HCV.width=w*k;HCV.height=h*k;g=HCV.getContext('2d');g.setTransform(k,0,0,k,-l*k,-t*k)}const q=H.m[m];if(f){g.save();g.translate(a+c,0);g.scale(-1,1);g.drawImage(M,q[0],q[1],q[2],q[3],0,b,c,d);g.restore()}else g.drawImage(M,q[0],q[1],q[2],q[3],a,b,c,d)}
if(!g)return;const z=P.width/H.w;g.globalCompositeOperation='source-in';g.drawImage(P,l*z,t*z,w*z,h*z,l,t,w,h);const s=x.imageSmoothingEnabled;x.imageSmoothingEnabled=true;x.globalAlpha=.94;x.drawImage(HCV,l,t,w,h);x.globalAlpha=1;x.imageSmoothingEnabled=s}
{const s0=townScene;townScene=function(){HTN=TNOW?1:0;const s=x.imageSmoothingEnabled;if(HTN){x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high'}try{s0()}finally{HTN=0;x.imageSmoothingEnabled=s}};
const h0=hero;hero=function(H){h0(H);if(HTN&&inTown)hubCover(p.x,p.y)};const f0=folkFig;folkFig=folkDraw=function(f){f0(f);if(HTN&&inTown&&f.x!=null&&townSees(f.x,f.y-40,90))hubCover(f.x,f.y,44,104)}}
/* past the right edge only the last steps of the picture go on, so no second gate shows up there */
{const m0=townMore;townMore=function(P,W,k,f){if(!TNOW||P!==TWP[TNOW])if(!Object.values(TWP).includes(P))return m0(P,W,k,f);const w=P===TWP[3]?6:150,n=P===TWP[3]?110:5;for(let i=0;i<n;i++){x.save();if(i%2)x.translate(w*(i+1)-(i+1),0);else{x.translate(W*2+w*i-1-i,0);x.scale(-1,1)}f(i,W-w,w);x.restore()}}}
/* fires breathe, embers rise, and each town has its own air */
{const f0=townFx;townFx=function(){const H=HUBM[TNOW];if(!H)return f0();const t=performance.now(),U=H.s,n=TNOW;if(!TWP[n]){if(HOLD)drawTP(TPT[0],TPT[1]);return}
H.l.forEach(([X,Y,r,c],i)=>{if(townSees(X,Y,r))glowAt(X,Y,r*.8,c,.07+.035*Math.sin(t/190+i*2)+.025*Math.sin(t/71+i*3))});
const[fx1,fy]=U.fire;if(townSees(fx1,fy-60,190))for(let i=0;i<12;i++){const u=(t/3100+i/12)%1;x.globalAlpha=(1-u)*.85;x.fillStyle=i%3?'#ff9a4a':'#ffe0a0';x.fillRect(fx1+Math.sin(i*4+t/600)*(8+u*30),fy-34-u*140,2.4,2.4)}
const[wx,wy]=U.way,on=.22+.10*Math.sin(t/520);if(townSees(wx,wy-40,190)){glowAt(wx,wy-40,120,H.wc,on);for(let i=0;i<10;i++){const u=(t/2600+i/10)%1,a=i*2.4;x.globalAlpha=Math.sin(u*3.14)*.8;x.fillStyle=H.wc;x.fillRect(wx+Math.cos(a)*52,wy-14+Math.sin(a)*16-u*92,2.4,4)}}
if(n==1){if(U.menu){const[X,Y]=U.menu;if(townSees(X,Y,100)){x.globalAlpha=1;x.fillStyle='#0006';x.beginPath();x.ellipse(X+3,Y+8,30,9,0,0,7);x.fill();spr(x,'n_sgn',X-31,Y-60,1.05);if(Math.hypot(p.x-X,p.y-Y)<120)sayAt('Test menu',X,Y-70)}}const j=TF.find(f=>f.who=='joss');if(j&&townSees(j.x,j.y,60))sayAt('Joss drives you south to Hollowmere',j.x,j.y+34)}
if(n==2&&townSees(1130,775,260)){x.save();x.globalCompositeOperation='lighter';for(let i=0;i<12;i++){const u=(t/(2600+i%4*500)+i*.377)%1,X=1148+Math.cos(i*2.4)*118*((i*.31)%1),Y=712+Math.sin(i*2.4)*34*((i*.31)%1);x.globalAlpha=Math.sin(u*3.14)*.26;x.strokeStyle='#8ad0e8';x.lineWidth=1.3;x.beginPath();x.ellipse(X,Y,4+u*18,1.8+u*7,0,0,7);x.stroke()}x.restore();for(let i=0;i<6;i++){const u=(t/6200+i*.29)%1;zwisp(1148+Math.cos(i*2.1)*90+u*30,704-u*90,30+u*40,'#c8dce4',.06*Math.sin(u*3.14))}}
if(n>1)for(let i=0;i<40;i++){const u=(t/(7000+i%5*1300)+i*.618)%1,X=(i*397)%2400+Math.sin(t/1500+i)*24,Y=1480-u*1440;if(!townSees(X,Y,20))continue;x.globalAlpha=Math.sin(u*3.14)*.6;x.fillStyle=n==3?(i%3?'#a07aff':'#ffe0a0'):i%3?'#ff7a3a':'#ffc070';x.fillRect(X,Y,2.2,2.2)}x.globalAlpha=1;
const[bx,by]=U.board;if(townSees(bx,by,140)&&(p.quests?.some(q=>q.n>=QUESTS[q.id].g)||Math.hypot(p.x-bx,p.y-by)<130))sayAt(p.quests?.some(q=>q.n>=QUESTS[q.id].g)?'Quest board: a reward waits':'Quest board',bx,by-120);
if(HOLD)drawTP(TPT[0],TPT[1])}}

/* ---- the Weaver's Web and the Skull Throne ---- */
const RMK={10:'varkhul',19:'silith'},RMI={};window.ROOMSET=(k,d)=>{const a=IM(d.pic),b=IM(d.mask),c=IM(d.gate);pxHere('room_'+k,[a,b,c],()=>{RMI[k]={a,g:c,c:RMM[k].i.map(([X,Y,w,h,l,t])=>{const o=document.createElement('canvas');o.width=w;o.height=h;const g=o.getContext('2d');g.drawImage(b,X,Y,w,h,0,0,w,h);g.globalCompositeOperation='source-in';g.drawImage(a,-l,-t);return o})}})};
{const e0=enterRoom;enterRoom=function(){e0();const k=!FL&&RM?.arena,S=RMM[k];if(!S||RMK[wave]!=k&&!practice||bossKind(wave)!=2&&!practice)return;pxNeed('room_'+k);
RM.scn=S;RM.w=S.w;RM.h=S.h;RM.necks=[];RM.door={x:S.door[0],y:S.door[1]};RM.top=S.door[1]-20;RM.gate={...RM.door};RM.back={x:1200,y:1292,dn:1};if(RM.wp){RM.wp.x=S.wp[0];RM.wp.y=S.wp[1]}
RM.props=S.i.map(([,,w,h,l,t],i)=>({k:'t_s_'+i,rm:k,x:l+w/2,y:t+h-9,z:1/WZ,big:Math.max(w,h)+90,wall:1}));p.x=1200;p.y=1236;p.gx=null;for(const m of mins){m.x=p.x;m.y=p.y}};
const s0=spawn;spawn=function(){s0();const S=RM?.scn;if(S)for(const e of en)if(e.b){e.x=S.boss[0];e.y=S.boss[1];e.gx=null;fix(e,e.s)}};
const p0=paintArena;paintArena=function(){if(FL||!RMM[RM.arena]||RMK[wave]!=RM.arena&&!practice)return p0();const c=document.createElement('canvas');c.width=c.height=8;return c};
const a0=arrive;arrive=function(w,how){a0(w,how);if(RM?.scn&&how=='back'){p.x=RM.door.x;p.y=RM.door.y+(w==19?120:130);p.gx=null;fix(p,14);for(const m of mins){m.x=p.x;m.y=p.y+20;m.gx=null}}};
const g0=goZone;goZone=function(w,how){return RMK[w]&&!PXS['room_'+RMK[w]]?.on?pxNeed('room_'+RMK[w],()=>g0(w,how)):g0(w,how)}}
{const s0=sprOf,N=document.createElement('canvas');N.width=N.height=1;sprOf=k=>{if(typeof k!='string'||!k.startsWith('t_s_'))return s0(k);const c=RMI[RM?.arena]?.c[+k.slice(4)];return c?[c,[0,0,c.width,c.height]]:[N,[0,0,1,1]]};
const p0=prop;prop=function(o){if(!o.rm)return p0(o);const s=x.imageSmoothingEnabled;x.imageSmoothingEnabled=true;p0(o);x.imageSmoothingEnabled=s}}
{const m0=motes;motes=function(){if(!RM?.scn)m0()};const n0=draw;draw=function(){const S=RM?.scn;if(S&&RM.wp&&RM.wp.x!=S.wp[0]&&!inTown){RM.wp.x=S.wp[0];RM.wp.y=S.wp[1]}n0()}}
let rmT=0,rmO=null;
{const r0=arenaRoom;arenaRoom=function(){const S=RM.scn;if(!S)return r0();const t=performance.now(),k=RM.arena,I=RMI[k],see=(X,Y,r)=>Math.abs(X-p.x)<VWK+r&&Math.abs(Y-p.y)<VHK+r+60;x.save();x.fillStyle='#07060b';x.fillRect(p.x-1800,p.y-1300,3600,2600);if(!I){x.restore();return}
x.imageSmoothingEnabled=true;x.drawImage(I.a,0,0);
/* the way on: silk or iron in the arch until the boss is dead */
const[a,b,w,h]=S.arch,key=RM;if(rmO!==key){rmO=key;rmT=open?1:0}if(open&&!rmT)rmT=t;const u=open?rmT==1?1:Math.min(1,(t-rmT)/1000):0;if(u<1){x.save();x.beginPath();x.rect(a,b,w,h);x.clip();if(k=='varkhul')x.drawImage(I.g,a,b-h*u*u,w,h);else{x.globalAlpha=1-u;x.drawImage(I.g,a,b+h*.25*u,w,h)}x.restore()}
if(u){glowAt(a+w/2,b+h-20,130,'#ffb04a',.34*u+.06*Math.sin(t/300));for(let i=0;i<8;i++){const v=(t/2600+i/8)%1;x.globalAlpha=Math.sin(v*3.14)*.6*u;x.fillStyle='#ffc070';x.fillRect(a+w/2+Math.sin(i*2.3+v*2)*w*.4,b+h-v*120,2,2)}x.globalAlpha=1}
S.l.forEach(([X,Y,c],i)=>{if(see(X,Y,100))glowAt(X,Y,96,c,.16+.05*Math.sin(t/170+i*2)+.03*Math.sin(t/61+i))});
for(let i=0;i<26;i++){const v=(t/(5200+i%5*900)+i*.618)%1,X=420+(i*397)%1560+Math.sin(t/1300+i)*20,Y=1060-v*620;if(!see(X,Y,10))continue;x.globalAlpha=Math.sin(v*3.14)*.5;x.fillStyle=k=='varkhul'?(i%3?'#ff8a3a':'#ffd090'):i%3?'#b48aff':'#e8e0f6';x.fillRect(X,Y,2,2)}x.globalAlpha=1;x.restore()}}

/* ---- the two hero screens ---- */
let SELP=null,MANP=null;window.MENUART=d=>{const a=IM(d.sel),b=IM(d.man);pxHere('menuart',[a,b],()=>{SELP=a;MANP=b;document.head.insertAdjacentHTML('beforeend','<style>.screen.heroes{background:#05060c url('+d.man+') center/cover no-repeat!important}.heroes .plate h2,.heroes .plate p{text-shadow:0 0 6px #000,0 0 10px #000,0 2px 4px #000}.heroes .prev{border-color:transparent!important;border-image:none!important}.heroes .lst{background:#0b0911b8!important;background-clip:padding-box!important}.heroes .skl{background:#0b0911c4!important;background-clip:padding-box!important}</style>')})};pxNeed('menuart');
/* the picture is wider than the old one and lies with the same feet under the same heroes; past its ends it is turned over and goes dark */
function campBack(g,X0,Y0,k,W,H){if(!SELP)return false;const w=CH2*SELP.width/SELP.height*k,l=W/2-w/2,h=CH2*k;g.fillStyle='#04070e';g.fillRect(0,0,W,H);if(l>1)for(const s of[-1,1]){g.save();g.translate(s<0?l+.6:l+w-.6,0);g.scale(-1,1);g.drawImage(SELP,s<0?0:-w,Y0,w,h);g.restore()}g.drawImage(SELP,l,Y0,w,h);
if(l>1)for(const[a,b]of[[0,l*1.6],[W,W-l*1.6]]){const q=g.createLinearGradient(a,0,b,0);q.addColorStop(0,'#04070e');q.addColorStop(1,'#04070e00');g.fillStyle=q;g.fillRect(Math.min(a,b),0,Math.abs(b-a),H)}
if(Y0>1)for(const[a,b]of[[Y0,Y0+h*.12],[Y0+h,Y0+h*.88]]){const q=g.createLinearGradient(0,a,0,b);q.addColorStop(0,'#04070e');q.addColorStop(1,'#04070e00');g.fillStyle=q;g.fillRect(0,Math.min(a,b),W,Math.abs(b-a))}return true}
{const l0=campLight;campLight=function(g,fl){if(!SELP)return l0(g,fl)};const f0=campFire;campFire=function(g,t,fl,glow){if(!SELP)return f0(g,t,fl,glow);glow(644,540,230,'#ff7a22',.10+.14*fl);const S=CF2.s;if(S.width){g.save();g.globalCompositeOperation='lighter';for(const[X,Y,z,o,v,m,al]of[[630,556,.24,9,21,-1,.7],[659,556,.22,20,23,1,.7],[644,560,.36,0,20,1,.9]]){const u=(t/1000*v+o)%32,i=Math.floor(u),q=u-i;for(const[j,w]of[[i,1-q],[(i+1)%32,q]]){g.globalAlpha=al*w;g.save();g.translate(X,Y);g.scale(m,1);g.drawImage(S,j%8*224+1,(j>>3)*336+1,222,334,-112*z,-318*z,224*z,336*z);g.restore()}}g.restore()}glow(644,560,90,'#ff5a14',.14+.14*fl,.35)}}
{const s0=scene,LC={Sorcerer:'#6fa8ff',Barbarian:'#ffa050',Necromancer:'#5fe0a0',Paladin:'#ffd98a'};scene=function(c,n){const N=CAMPNEW[n];if(!MANP||!N)return s0(c,n);const g=c.getContext('2d');let last=0;(function f(){if(!c.isConnected)return;requestAnimationFrame(f);const t=performance.now();if(t-last<30||!N.i.width)return;last=t;
const r=c.getBoundingClientRect(),D2=Math.min(2,devicePixelRatio||1),W=Math.round(r.width*D2),H=Math.round(r.height*D2);if(!W)return;if(c.width!=W||c.height!=H){c.width=W;c.height=H}const sk=c.parentNode.querySelector('.skl'),free=sk?Math.min(W,(sk.getBoundingClientRect().left-r.left)*D2):W;
g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-over';g.globalAlpha=1;g.clearRect(0,0,W,H);g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';
/* the picture lies behind the whole screen; he stands on the stones it leaves for him */
const k=Math.max(innerWidth/MANP.width,innerHeight/MANP.height),h=H*.80,z=h/N.i.height*(1+.004*Math.sin(t/900)),w=N.i.width*z,hh=N.i.height*z,cx=(innerWidth/2+(1098-MANP.width/2)*k-r.left)*D2,fy=Math.min(H*.955,(innerHeight/2+(794-MANP.height/2)*k-r.top)*D2),X=Math.max(free*.02,Math.min(cx-w*(N.ax??.5),free*.99-w)),Y=fy-hh,fx2=X+w*(N.ax??.5);let q;
g.globalCompositeOperation='lighter';q=g.createRadialGradient(fx2,H*.5,0,fx2,H*.5,H*.62);q.addColorStop(0,LC[n]);q.addColorStop(1,LC[n]+'00');g.globalAlpha=.13+.03*Math.sin(t/700);g.fillStyle=q;g.fillRect(0,0,W,H);
g.globalCompositeOperation='source-over';g.save();g.translate(fx2,fy-H*.005);g.scale(1,.2);q=g.createRadialGradient(0,0,0,0,0,w*.62);q.addColorStop(0,'#000');q.addColorStop(1,'#0000');g.globalAlpha=.85;g.fillStyle=q;g.beginPath();g.arc(0,0,w*.62,0,7);g.fill();g.restore();g.globalAlpha=1;g.drawImage(N.i,X,Y,w,hh);
if(N.gl){const x1=X+w*N.gl[0],y1=Y+hh*N.gl[1],R1=hh*.2;q=g.createRadialGradient(x1,y1,0,x1,y1,R1);q.addColorStop(0,N.c);q.addColorStop(1,N.c+'00');g.globalCompositeOperation='lighter';g.globalAlpha=(n=='Paladin'?.12:.3)+.1*Math.sin(t/280);g.fillStyle=q;g.fillRect(x1-R1,y1-R1,R1*2,R1*2);g.globalCompositeOperation='source-over'}
dust(g,W,H,t,34,['#c8d4f0','#ffcf90','#e8d8b0'],.8);g.globalAlpha=1})()}}

/* BUILD 129: the waypoint screen always names all the towns he can reach, in the same places; the one he stands in is marked instead of missing */
{const mark=()=>{const m=$('menu');if(!inTown||!p?.still||!m.classList.contains('wpm'))return;const t=[...m.querySelectorAll('.t')].find(e=>[...e.querySelectorAll('button')].some(b=>TNAMES.includes(b.textContent.trim())));if(!t||t.querySelector('.here'))return;const h=document.createElement('button');h.className='here';h.disabled=true;h.innerHTML='<b>'+TNAMES[TNOW]+'</b><br><small>You are here</small>';
t.insertBefore(h,[...t.querySelectorAll('button')].find(b=>TNAMES.indexOf(b.textContent.trim())>TNOW)||null);for(const b of t.querySelectorAll('button'))b.style.cssText='flex:1 1 0;min-width:0;padding-left:6px;padding-right:6px;text-align:center';h.style.opacity=1;h.style.borderColor='#d9a441';h.style.color='#ffe6b0';t.style.flexWrap='nowrap'},w0=wpMenu,a0=wpMenuAgain;wpMenu=function(){w0();mark()};wpMenuAgain=function(){a0();mark()}}

/* BUILD 130: numbers rise from above the head, not from the middle of the body, and never off the top of the screen; several at once stand beside each other */
{const h0=hit;hit=function(e,d){const F=fx,n=F.length;h0(e,d);if(fx!==F)return;let k=0;for(let i=n;i<F.length;i++){const f=F[i];if(f.txt==null||Math.hypot(f.x-e.x,f.y-e.y)>e.ht+90)continue;const near=F.slice(0,i).filter(q=>q.txt!=null&&q.up===e&&q.t>.18).length;f.up=e;f.x=e.x+[0,-52,52,-104,104][near%5];f.y=Math.max(e.y+e.s*.8-e.ht-24,p.y-VHK+(e.b?104:84))+(k++%2)*4}}}
/* the goal beside the place's name: gone while the boss's own bar says it, and on a line of its own where it does not fit */
{const h0=hud;hud=function(){h0();if(window.BBAR>performance.now()-400&&!inTown)$('left').textContent=''};document.head.insertAdjacentHTML('beforeend','<style>#hud .top{flex-wrap:wrap}#left{line-height:1.15}</style>')}
/* Nails at the bell forge is a slight figure in grey on grey: a quarter larger, so he is seen */
{const f0=folkFig;folkFig=folkDraw=function(f){if(f.who!='nails'||!inTown)return f0(f);x.save();x.translate(f.x,f.y);x.scale(1.25,1.25);x.translate(-f.x,-f.y);try{f0(f)}finally{x.restore()}}}
