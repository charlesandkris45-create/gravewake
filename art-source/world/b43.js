/* =====================================================================
   BUILD 43: the Gravewaker in three phases, shouts with a voice, summons
   on a leash, lighter Ancients, and old heroes let go of
   ===================================================================== */

/* ---- the Gravewaker: the Crowned Sovereign, the Unbound Ossuary, the Avatar of the Wake ---- */
const WKN=['the Crowned Sovereign','the Unbound Ossuary','the Avatar of the Wake'],WKB=[null,null,null],WKZ=[.84,.93,1],wkOf=()=>en.find(e=>e.type=='waker'&&!e.sum)?.wph||1;
Object.defineProperty(NAMES,'waker',{get:()=>'The Gravewaker, '+WKN[wkOf()-1],enumerable:true,configurable:true});
/* the three pictures are opened as he comes into sight, one by one, and let go of when he is gone */
setInterval(()=>{const on=!inTown&&en.some(e=>e.type=='waker')||corpses.some(c=>c.type=='waker');if(!on){if(!HOLD)WKB.fill(null);return}const i=WKB.findIndex(b=>!b);if(i<0||!WKI[i].width||!window.createImageBitmap)return;WKB[i]=WKI[i];createImageBitmap(WKI[i]).then(b=>WKB[i]=b,()=>{})},120);
function wkNext(e){e.wph=(e.wph||1)+1;e.wchg=performance.now();e.inv=1.7;e.next=2.1;e.mv=null;e.dash=null;e.q=[];e.dark=0;eb=[];vShake(.5);sfx('portal');for(let i=0;i<3;i++)anim('shock',{x:e.x,y:e.y+14,r:150+i*80,c:i%2?'#ffb0a0':'#e8405a',dust:1,wait:i*.1,d:.6});
vLater(.85,null,()=>{if(!(e.hp>0))return;boom({x:e.x,y:e.y-90},'blood',520);boom({x:e.x,y:e.y-40},'hex',360,.08);anim('scorch',{x:e.x,y:e.y+10,r:150,hot:'#ff3a1e',d:2.4});anim('shock',{x:e.x,y:e.y+14,r:330,c:'#ff5a4a',dust:1,d:.7});throwRocks(e.x,e.y,10,null,300);vShake(.8);sfx('boom');say(NAMES.waker)})}
/* no blow, however heavy, carries him past the end of a phase */
{const h0=hit;hit=function(e,d){const ph=e.type=='waker'&&e.b?e.wph||1:3;if(ph>2||e.hp<=0||e.inv>0)return h0(e,d);const th=e.max*(ph==1?.66:.33),a=e.hp,B=1e8;e.hp=a+B;h0(e,d);const left=a-(a+B-e.hp);if(left>th)e.hp=left;else{e.hp=th;wkNext(e)}}}
MOVES.waker=MOVES.waker.map((f,i)=>e=>{f(e);const ph=e.wph||1;if(ph<2)return;if(i==0)later(e,.5,()=>fan(e,ph==3?7:5,.22,240,'#ff5a4a',{r:10}));if(i==1)for(let k=0;k<ph;k++){const a=k*6.283/ph+R()*2;circle(e,p.x+Math.cos(a)*120,p.y+Math.sin(a)*90,80,1.2+k*.15,1)}if(i==2&&ph==3)later(e,.55,()=>nova(e,16,150,'#ff5a4a'))});
function wkDraw(X,Y,ht,ph,f,o={}){const im=WKB[ph-1]?.width?WKB[ph-1]:WKI[ph-1];if(!im.width)return;const z=ht*WKZ[ph-1]/.93,c=440;x.save();x.translate(X,Y-(o.lift||0));x.scale((o.flip?-1:1)*(o.sx||1),o.sy||1);x.imageSmoothingEnabled=true;x.globalAlpha=o.al??1;const D=()=>x.drawImage(im,f%4*c,(f>>2)*c,c,c,-z/2,-z*.965,z,z);D();if(o.hot>0){x.globalCompositeOperation='lighter';x.globalAlpha=Math.min(1,o.hot);D()}x.restore()}
{const m0=monB;monB=function(e,X,Y,ht,left,o){if(e.type!='waker')return m0(e,X,Y,ht,left,o);const t=performance.now(),still=e.frz>0,m=e.mv,q=e.wchg?(t-e.wchg)/1700:2;let ph=e.wph||1,f=still?0:Math.floor(t/140)%6,sx=1,sy=o.sy||1,hot=0,push=0;
if(q<.5){ph--;hot=q*1.6;X+=Math.sin(t/16)*6*q*2;sy*=1+.06*q}else if(q<1){const k=(q-.5)*2;sy*=.72+.28*Math.min(1,k*2.2);sx=1.12-.12*Math.min(1,k*2.2);hot=.8*(1-k)}
else if(m&&m.t<m.w+.6&&!still){const w=Math.min(1,m.t/m.w),s=(m.t-m.w)/.42;if(s<0){if(w>.1)f=6;sy*=1+.04*w;hot=.3*w;if(m.pose=='call')X+=Math.sin(t/22)*2.4*w}else if(s<.9){f=7;push=ht*.07*Math.max(0,1-s);hot=.45*(1-s);sy*=1-.03*(1-s)}}
if(e.flip==null)e.flip=0;if(ph==1&&Math.abs(p.x-e.x)>40)e.flip=p.x>e.x?1:0;const fl=ph==1&&e.flip,lift=ph==3?0:5+Math.sin(t/480)*5,g=TH.waker.g;
x.fillStyle='#000a';x.beginPath();x.ellipse(X,Y+2,ht*(ph==1?.26:.36),ht*.075,0,0,7);x.fill();glowAt(X,Y-ht*.5,ht*(.6+.14*ph),g,.12+.05*ph+.05*Math.sin(t/200)+hot*.4);
if(e.hurt>.07&&!(e.flAt&&t-e.flAt>90&&t-e.flAt<420)){if(!e.flAt||t-e.flAt>420)e.flAt=t;hot=Math.max(hot,.3)}
wkDraw(X,Y+push,ht,ph,f,{sx,sy,lift,flip:fl,hot,al:o.al??1});
/* embers rise off him, more of them each phase */x.save();x.globalCompositeOperation='lighter';for(let i=0;i<4+ph*4;i++){const u=(t/(1500+i%4*300)+i*.377)%1,a=i*2.4;x.globalAlpha=Math.sin(u*3.1416)*.8;x.fillStyle=i%3?'#ff4a3a':'#ffc08a';const s=2+i%2;x.fillRect(X+Math.cos(a)*ht*(.18+.09*ph)+Math.sin(t/300+i)*6,Y-u*ht*1.05,s,s)}x.restore()};
const f0=fallen;fallen=function(c){if(c.type!='waker')return f0(c);const u=12-c.t,k=Math.min(1,u/3.2),h=c.ht,X=c.x+(u<2.4?Math.sin(u*60)*3*(1-k):0),Y=c.y+c.s*.8;x.save();if(u<.6)glowAt(X,Y-h*.5,h*1.3,'#ff4a3a',.8*(1-u/.6));x.globalAlpha=Math.min(.8,u*2)*Math.min(1,c.t/3);x.fillStyle='#14060c';x.beginPath();x.ellipse(X,Y,h*.5,h*.11,0,0,7);x.fill();x.beginPath();x.rect(X-h*2,Y-h*3,h*4,h*3);x.ellipse(X,Y,h*.5,h*.11,0,0,7);x.clip();if(k<1)wkDraw(X,Y+k*k*h*1.5,h,3,7,{hot:.7*(1-k),al:1-k*.4});x.restore()}}

/* ---- the war cries: five shouts, each its own ---- */
const SHB={};function shBuf(k){if(SHB[k]||!AC)return SHB[k];SHB[k]=1;const b=atob(SHOUT[k]),a=new Uint8Array(b.length);for(let i=0;i<b.length;i++)a[i]=b.charCodeAt(i);AC.decodeAudioData(a.buffer,q=>SHB[k]=q,()=>SHB[k]=0);return 0}
function shout(k){if(!AC||muted)return;const b=shBuf(k);if(!b||!b.duration)return sfx('roar');const s=AC.createBufferSource(),g=AC.createGain();s.buffer=b;s.playbackRate.value=.97+Math.random()*.06;g.gain.value=.3;s.connect(g);g.connect(outBus('voice'));s.start()}
setInterval(()=>{if(AC&&cls&&p?.st&&!titleOn&&(cls=='Barbarian'||['howl','ishout','roar','bcall','whorn'].some(k=>skRank(k)>0)))for(const k in SHOUT)if(!SHB[k])return shBuf(k)},400);

/* ---- a leash: whatever he summons stays within sight of him, and comes up beside him when he gets too far ahead ---- */
const LEASH=330;function comeUp(m,i){const a0=Math.atan2(m.y-p.y,m.x-p.x),r0=m.al=='hyd'?92:58;let at=null;for(const k of[1,.7,.45]){for(const t of[0,.5,-.5,1,-1,1.6,-1.6,2.3,-2.3,3.1]){const q={x:p.x+Math.cos(a0+t)*r0*k,y:p.y+Math.sin(a0+t)*r0*k};if(okAt(q.x,q.y)&&see(p,q)&&!mins.some(o=>o!=m&&o.al=='hyd'&&D(o,q)<50)){at=q;break}}if(at)break}
at=at||{x:p.x+(i%3-1)*10,y:p.y+8};m.x=at.x;m.y=at.y;m.gx=null;m.map=null;m.tg=null;m.tk=0;anim('grave',{x:m.x,y:m.y+8,d:.7});if(m.al=='hyd'){m.age=0;m.cd=Math.max(m.cd,.55)}}
{const u0=update;update=function(dt){u0(dt);if(!p||inTown||!run||p.dying>0)return;for(let i=0;i<mins.length;i++){const m=mins[i];if(m.t>0&&(m.al=='hyd'?m.age>.6:!m.al||ALLYK[m.al]&&m.age>(m.wait||0)+.6)&&D(m,p)>LEASH+(m.al=='hyd'?0:60))comeUp(m,i)}}}

/* ---- the Ancients: his own sheet with a coloured light over it. Nothing is painted during the fight ---- */
const ANCT=[null,null,null];function ancSheet(k){if(ANCT[k])return ANCT[k];const im=FGI.bar;if(!im.width)return null;const c=document.createElement('canvas');c.width=im.width>>1;c.height=im.height>>1;const g=c.getContext('2d');g.imageSmoothingQuality='high';g.drawImage(im,0,0,c.width,c.height);g.globalCompositeOperation='source-in';g.fillStyle=ANCK[k][0];g.fillRect(0,0,c.width,c.height);ANCT[k]=c;if(window.createImageBitmap)createImageBitmap(c).then(b=>{if(ANCT[k]==c)ANCT[k]=b},()=>{});return c}
setInterval(()=>{if(!p||titleOn||ANC)return;if(cls!='Barbarian'||setOn()!='Bloodstorm'){ANCT.fill(null);return}const k=ANCT.findIndex(c=>!c);if(k>=0)return ancSheet(k);for(let n=0;n<6;n++)if(!SPKP[n])return spikePic(n)},350);
{const d0=drawAnc;drawAnc=function(a,H){const T=ancSheet(a.k);if(!T)return d0(a,H);const F=FG.bar,t=performance.now(),b=ANC,al=Math.min(1,b.age*3)*.94,run2=a.sp>30;let L=run2?F.walk[Math.floor(a.stride/9)%8]:F.idle[Math.floor(t/620)%2];if(a.st=='leap'||a.st=='last')L=F.atk[a.t>.3?0:a.t>.14?1:3];if(a.st=='throw')L=F.atk[a.t>.16?0:3];if(a.st=='fall')L=F.atk[1];if(a.st=='spin')L=F.atk[2];
const vx=a.x-(a.ox??a.x),vy=a.y-(a.oy??a.y);a.ox=a.x;a.oy=a.y;if(Math.hypot(vx,vy)>.4&&Math.hypot(vx,vy)<60)a.dir=Math.atan2(vy,vx);if(a.st=='throw')a.dir=a.aim;if(a.st=='spin')a.hd=t/55%6.28319;else easeTo(a,'hd',a.dir??(a.left?3.1:0),16);
const r=L[sideOf(a.hd,16)],z=H*1.38/FIGPX,Y=a.y+14-a.z,bob=run2?0:Math.sin(t/300+a.k)*1.5,w=r[2]*z,h=r[3]*z,X0=a.x-r[4]*z,Y0=Y+bob-r[5]*z;
x.save();x.globalAlpha=.55*Math.max(.25,1-a.z/300);x.fillStyle='#000';x.beginPath();x.ellipse(a.x,a.y+14,30,9,0,0,7);x.fill();glowAt(a.x,Y-H*.6,H*1.15,ANCK[a.k][0],.34);x.imageSmoothingEnabled=true;
const tint=(o,g,q)=>{x.globalAlpha=q*al;x.drawImage(T,r[0]/2,r[1]/2,r[2]/2,r[3]/2,X0-g,Y0+o-g,w+g*2,h+g*2)};if(a.z>20){tint(-46,0,.18);tint(-24,0,.32)}tint(0,3.2,.85);x.globalAlpha=al;x.drawImage(FGI.bar,r[0],r[1],r[2],r[3],X0,Y0,w,h);tint(0,0,.4);x.restore();
if(a.st=='spin'){x.save();x.globalCompositeOperation='lighter';x.translate(a.x,a.y-16);x.scale(1,.5);const s=t/62;x.strokeStyle=ANCK[1][0];for(const o of[0,3.1416])for(let i=0;i<5;i++){x.globalAlpha=(1-i/5)*.75;x.lineWidth=(1-i/5)*17+2;x.beginPath();x.arc(0,0,78-i*2.6,s+o-i*.38-.42,s+o-i*.38+.02);x.stroke()}x.restore()}}}

/* ---- a new hero starts clean: the last one's pictures and world are let go of ---- */
{const s0=start;start=function(n){const other=cls&&cls!=n;if(other)for(const c in HFIG)if(c!=n){const k=HFIG[c];FGD[k]=null;DARK.delete(FGI[k])}if(p&&saveKey!==start.key){for(const[w,Z]of LIVE)if(Z.hero!=saveKey)LIVE.delete(w);TCUT.clear();ANC=null;mins=[];corpses=[];tpDrop();if(inTown||titleOn||document.body.classList.contains('front')){RM=undefined;VMAP=null;flow=null;FOGR=null}}start.key=saveKey;s0(n);$('menu').textContent=''}}

/* ---- the elements about a hydra: embers, frost, sparks ---- */
{const a0=allyDraw;allyDraw=function(m){a0(m);if(m.al!='hyd'||m.age<.45||m.t<.4)return;const t=performance.now(),e=m.el;x.save();x.globalCompositeOperation='lighter';if(e=='l'){if((t/70+m.x|0)%5==0){const a=t/90%6.28,X=m.x+Math.cos(a)*20,Y=m.y-44+Math.sin(a*2)*22;jag([[X,Y],[X+9,Y-10],[X+4,Y-19],[X+16,Y-32]],t/70|0,5,2,'#d8d0ff',.9)}}
else for(let i=0;i<7;i++){const u=(t/(e=='f'?900:1700)+i*.29)%1,a=i*2.4;x.globalAlpha=Math.sin(u*3.1416)*.85;x.fillStyle=e=='f'?i%2?'#ff7a1e':'#ffd060':i%2?'#9fdcff':'#fff';const s=i%3?2:3;x.fillRect(m.x+Math.cos(a)*30+Math.sin(t/260+i)*5,e=='f'?m.y-20-u*80:m.y-74+u*76,s,s)}x.restore()}}
