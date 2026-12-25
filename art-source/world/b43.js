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

/* ---- under his picture: bag, skills, portal and, for a Paladin, aura, always in that order. The skill button breathes light while there are points to spend ---- */
document.head.insertAdjacentHTML('beforeend',`<style>
#plus{overflow:visible}#plus.none{filter:grayscale(.7) brightness(.62)}#plus.none span{display:none}
#plus:not(.none)::before{content:'';position:absolute;inset:-9px;border-radius:50%;background:radial-gradient(#c87a1a70 0 42%,#ffd36a 56%,#ffb83a90 62%,#ffb83a00 71%);z-index:-1;pointer-events:none;animation:soul 1.9s ease-in-out infinite}
@keyframes soul{0%,100%{opacity:.08;transform:scale(.88)}50%{opacity:1;transform:scale(1.12)}}
#fxRow{position:fixed;display:flex;gap:6px;pointer-events:none}body.front #fxRow{display:none}
.fxi{position:relative;width:34px;height:34px;border-radius:6px;border:2px solid #6fd08a;background:#0d0a14;overflow:hidden;box-shadow:0 1px 4px #000a}.fxi.bad{border-color:#e8404a}
.fxi img,.fxi svg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.fxi i{position:absolute;inset:0;background:conic-gradient(#000b calc(var(--k)*1turn),#0000 0)}
.fxi b{position:absolute;inset:0;display:grid;place-items:center;font:bold 15px/1 system-ui;color:#fff;text-shadow:0 0 3px #000,0 0 3px #000,0 1px 2px #000}
@media (prefers-reduced-motion:reduce){#plus:not(.none)::before{animation:none;opacity:.7}}</style>`);
const fxRow=document.createElement('div');fxRow.id='fxRow';$('hud').after(fxRow);
function colLayout(){const pic=document.querySelector('#hud .pic').getBoundingClientRect();if(!pic.width)return;const u=Math.min(1,innerHeight/372)*(innerHeight>520?1.1:1),w=45*u,g=9*u,cx=pic.left+pic.width/2,y0=pic.bottom+13*u+w/2;
[$('bagBtn'),plus,tpBtn,auraBtn].forEach((b,i)=>{const s=b.style,put=(k,v)=>s.setProperty(k,v,'important'),L=OPT.left,z=b==plus?w*.94:w;put('position','fixed');put('margin','0');put('transform','none');put('right','auto');put('bottom','auto');put('left',(cx+(L?i*(w+g):0)-z/2).toFixed(1)+'px');put('top',(y0+(L?0:i*(w+g))-z/2).toFixed(1)+'px');put('width',z.toFixed(1)+'px');put('height',z.toFixed(1)+'px');s.filter=OPT.see<100&&b!=plus?`opacity(${OPT.see/100})`:''});
const h=$('hud').getBoundingClientRect();fxRow.style.left=h.right+8+'px';fxRow.style.top=h.top+4+'px';}
{const l0=optLayout;optLayout=function(){l0();colLayout()}}
/* ---- what is on him: a square for each effect, right of his life. It darkens like a clock face as the time runs out, then goes ---- */
const FXG=(d,c)=>`<svg viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" fill="${c}"/><g fill="none" stroke="#fff3d6" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">${d}</g></svg>`;
const FXS=[['might','Might',()=>p.buff,FXG('<path d="M24 7L13 18M24 7l-1 5-9 9-3-3 9-9zM9 17l6 6M12 20l-5 5"/>','#8a2a1c')],['farmor','Frozen Armor',()=>p.farm],['tstorm','Thunderstorm',()=>p.tst],['ishout','Iron Shout',()=>p.ish],['whorn','War Horn',()=>p.horn],['ward','Holy shield',()=>p.soak>0?p.soakT:0],
['web','Webbed',()=>p.webbed?p.root:0,FXG('<path d="M16 4v24M4 16h24M7.500 7.500l17 17M24.500 7.500l-17 17M16 9l5 2 2 5-2 5-5 2-5-2-2-5 2-5z"/>','#4a4a5c'),1],['stun','Stunned',()=>p.webbed?0:p.root,FXG('<path d="M16 6l2.500 6.500 6.500.5-5 4.500 1.700 6.500-5.700-3.500L10.300 24l1.700-6.500-5-4.500 6.500-.5z"/>','#7a5a14'),1],['slow','Slowed',()=>BEAM?0:p.slow,FXG('<path d="M8 8l8 6 8-6M8 15l8 6 8-6M8 22l8 6 8-6"/>','#1e4a7a'),2]];
const FXN={};let fxAt=0;function fxShow(){const t=performance.now();if(t-fxAt<90)return;fxAt=t;for(const[k,name,f,svg,bad]of FXS){const v=!p||inTown||p.dying>0?0:f()||0;let q=FXN[k];if(!(v>0)){/* a pool slows only while he stands in it: hold the square a moment so it does not flicker */if(q&&(bad!=2||t-q.seen>350)){q.el.remove();delete FXN[k]}continue}
if(!q){const el=document.createElement('div');el.className='fxi'+(bad?' bad':'');el.setAttribute('aria-label',name);el.innerHTML=(svg||`<img src="${skPic(k)}" alt="">`)+'<i></i><b></b>';fxRow.append(el);q=FXN[k]={el,max:v,i:el.children[1],b:el.children[2]}}
q.seen=t;if(v>q.last+.15||v>q.max)q.max=v;q.last=v;if(bad==2)continue;const n=Math.ceil(v)+'';if(q.b.textContent!=n)q.b.textContent=n;q.i.style.setProperty('--k',(1-v/q.max).toFixed(3))}}
{const h0=hud;let was='';hud=function(){h0();plus.style.display=run?'flex':'none';plus.classList.toggle('none',!(points()>0));if(!(points()>0))plus.setAttribute('aria-label','Skills');fxShow();const r=$('hud').getBoundingClientRect(),k=[r.right,r.bottom,inTown,innerHeight].join();if(k!=was){was=k;colLayout()}}}
/* ---- pictures of their own for dodge and town portal ---- */
document.head.insertAdjacentHTML('beforeend',`<style>#roll,#tpBtn{border:2px solid var(--gold)!important;background:#0a0810!important;box-shadow:0 2px 6px #000a}#roll{overflow:hidden}#roll img,#tpBtn img{position:absolute;inset:0;width:100%!important;height:100%!important;border-radius:50%;object-fit:cover;image-rendering:auto;pointer-events:none}#roll i{position:absolute;inset:0;border-radius:50%;background:conic-gradient(#0000 calc(var(--k)*1turn),#000b 0)}#tpBtn span{z-index:1}#tpBtn.hot{box-shadow:0 0 14px 3px #ffb83a}</style>`);
rollBtn.innerHTML=`<img src="${BTNPIC.dodge}" alt=""><i style="--k:1"></i><span></span>`;rollPic=()=>{rollBtn.cl=cls};tpBtn.innerHTML=`<img src="${BTNPIC.portal}" alt=""><span></span>`;
{const h0=hud;let mx=1;hud=function(){h0();const c=Math.max(0,p?.rollCd||0);if(!c)mx=0;else if(c>mx)mx=c;rollBtn.style.opacity=1;rollBtn.children[1].style.setProperty('--k',c?(1-c/mx).toFixed(2):1)}}
/* ---- three longer curses, and only a few that can lay them. Spiders poison now and then; elites and the great ones do the rest.
   [effect, chance for a blow that lands]. After one wears off he is safe from it for a while ---- */
const DEB={poison:{d:7,c:'#8cff4a',n:'Poisoned'},broken:{d:8,c:'#ffb060',n:'Armor broken'},weak:{d:8,c:'#c89aff',n:'Weakened'}},DEBSAFE=12,DEBBY=e=>e.type=='crawler'&&!e.sum?['poison',e.elite?.4:.1]:e.elite?['walker','scrapper'].includes(e.type)?['broken',.4]:['weak',.4]:({brood:['poison',.6],bile:['poison',.6],captain:['broken',.6],varkhul:['broken',.6],herald:['weak',.6],morveth:['weak',.6],waker:e.wph==2?['weak',.6]:e.wph==3?['broken',.6]:null})[e.type]||null;
function debuff(k){const T=p.deb||(p.deb={}),q=T[k]||(T[k]={t:0,safe:0});if(q.t>0||q.safe>0)return false;q.t=DEB[k].d;q.safe=DEBSAFE;fx.push({x:p.x,y:p.y-78,txt:DEB[k].n,c:DEB[k].c,t:1.1});anim('shock',{x:p.x,y:p.y+8,r:60,c:DEB[k].c,d:.4});return true}
const debOn=k=>!inTown&&p?.deb?.[k]?.t>0,HISARMOR=()=>(eq(1)?.v||0)+Math.round((eq(7)?.v||0)*.4)+mod('armor')+(p.buff>0?40:0);
{const s0=SOAK;SOAK=function(v){const w=WHO,e=w?.e||w?.by,D0=e&&wave>2&&!(p.soak>0)&&!ANGEL?DEBBY(e):null;if(debOn('broken')){const A=HISARMOR();v*=Math.max(1.12,(60+A)/(60+A*.5))}v=s0(v);
/* standing in a pool is not a blow: only poison gets in that way */if(D0&&(w.pool?D0[0]=='poison':Math.random()<D0[1]))debuff(D0[0]);return v}}
{const d0=dmgMul;dmgMul=function(E){return d0(E)*(debOn('weak')?.75:1)}}
{const u0=update;update=function(dt){u0(dt);if(!p)return;if(inTown||p.dying>0||p.hp<=0){p.deb=null;return}if(!run||!p.deb)return;for(const k in p.deb){const q=p.deb[k];if(q.t>0)q.t-=dt;else if(q.safe>0)q.safe-=dt}
/* poison: about an eighth of his life in all, less with magic resist, and it never lands the last blow */const q=p.deb.poison;if(q?.t>0&&!HEAVEN){q.k=(q.k||0)-dt;if(q.k<=0){q.k=.5;const d=Math.min(maxHp()*.009*RESF(),p.hp-1);if(d>0){p.hp-=d;fx.push({x:p.x+Math.random()*16-8,y:p.y-60,txt:Math.max(1,Math.round(d)),c:'#8cff4a',t:.5})}burst({x:p.x,y:p.y-26},'#8cff4a',2,60)}}}}
{const s0=start;start=function(n){s0(n);if(p)p.deb=null}}
FXS.splice(FXS.length-1,0,['poison','Poisoned',()=>p.deb?.poison?.t,FXG('<path d="M16 5c5 7 8 10 8 14a8 8 0 01-16 0c0-4 3-7 8-14z"/><path d="M13 18h.1M19 18h.1M13.500 23h5"/>','#2c5a16'),1],['broken','Armor broken',()=>p.deb?.broken?.t,FXG('<path d="M7 7l9-2 9 2v8c0 6-4 10-9 12-5-2-9-6-9-12zM17 5l-4 8 6 4-4 10"/>','#7a4018'),1],['weak','Weakened',()=>p.deb?.weak?.t,FXG('<path d="M10 5v12M10 17l-3 0M10 17h3M10 17v5M22 8v16M17.500 19.500L22 24l4.500-4.500"/>','#4a2a74'),1]);
