/* =====================================================================
   BUILD 157: a darker, smoother look, nearer Diablo II: Resurrected.
   Light falls off around the hero, torches, fire and spells; each land
   has its own colour and weather; blows flash; loot beams; orbs of life
   and mana. Nothing here changes a fight, a speed or a number.
   Picture: Fast keeps the old cheap drawing. A slow phone drops the
   dearer passes by itself.
   ===================================================================== */
(function(){
const FAST=()=>OPT.pic=='fast';
let VISQ=2,VISN=0,VISAP=-1,VISM=null,VISFLASH=0,VISCRIT=0,VISSLOW=0,VISFT=16,BAGN=-1,UGWAS=0;
const LIGHTS=[];
const visQ=()=>FAST()?0:VISQ<2||DCAP<=1.4?1:2;
const LSPR=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d'),q=g.createRadialGradient(32,32,0,32,32,31);q.addColorStop(0,'#fff');q.addColorStop(.5,'#fff8');q.addColorStop(1,'#fff0');g.fillStyle=q;g.fillRect(0,0,64,64);return c})();
const BSPR=(()=>{const c=document.createElement('canvas');c.width=16;c.height=64;const g=c.getContext('2d'),q=g.createLinearGradient(0,64,0,0);q.addColorStop(0,'#fff');q.addColorStop(.4,'#fff6');q.addColorStop(1,'#fff0');g.fillStyle=q;g.fillRect(0,0,16,64);return c})();
const TINT=new Map();function tintSpr(c){let s=TINT.get(c);if(s)return s;const cv=document.createElement('canvas');cv.width=cv.height=64;const g=cv.getContext('2d');g.drawImage(LSPR,0,0);g.globalCompositeOperation='source-in';g.fillStyle=c;g.fillRect(0,0,64,64);TINT.set(c,cv);return cv}
const BEAM=new Map();function beamSpr(c){let s=BEAM.get(c);if(s)return s;const cv=document.createElement('canvas');cv.width=16;cv.height=64;const g=cv.getContext('2d');g.drawImage(BSPR,0,0);g.globalCompositeOperation='source-in';g.fillStyle=c;g.fillRect(0,0,16,64);BEAM.set(c,cv);return cv}
const land=()=>{
  if(inTown)return TNOW==2?'hell':TNOW==1?'ice':TNOW==3?'cathedral':'town';
  const w=window.ARNW||wave,a=RM?.act;
  if(w>=49&&w<=60||a==3)return w>=29&&w<=35||a==3?'crystal':'ice';
  if(w>=20&&w<=28||a==2)return'hell';
  if(w>=36||a==4)return'abyss';
  if(RM?.wood||a==5)return'wood';
  if(RM?.nave||a==6||a==7)return'cathedral';
  return'dungeon';
};
const LOOK={
  town:{dark:'#3a3024',amb:.28,grade:'#c4a070',ga:.08,fog:'#c8b090',fa:.06,vig:.38,p:'dust'},
  wood:{dark:'#162016',amb:.30,grade:'#6a8a58',ga:.08,fog:'#8aaa70',fa:.08,vig:.46,p:'dust'},
  dungeon:{dark:'#0c0a10',amb:.46,grade:'#8a7a68',ga:.09,fog:'#6a6058',fa:.07,vig:.52,p:'dust'},
  cathedral:{dark:'#12100e',amb:.42,grade:'#b8a070',ga:.09,fog:'#a09070',fa:.07,vig:.50,p:'dust'},
  ice:{dark:'#0c1622',amb:.40,grade:'#8ab0d0',ga:.12,fog:'#c8e0f0',fa:.11,vig:.46,p:'snow'},
  crystal:{dark:'#120a1a',amb:.42,grade:'#9070c8',ga:.11,fog:'#b090e0',fa:.09,vig:.48,p:'dust'},
  hell:{dark:'#1c0a08',amb:.40,grade:'#c05028',ga:.13,fog:'#a04020',fa:.10,vig:.50,p:'ember'},
  abyss:{dark:'#0e0816',amb:.48,grade:'#7040a0',ga:.12,fog:'#503070',fa:.09,vig:.54,p:'ash'}
};
const look=()=>LOOK[land()]||LOOK.dungeon;

/* ---- every flame is a light ---- */
{const f0=flame;flame=function(g,X,Y,s,blue){if(g===x&&LIGHTS.length<20)LIGHTS.push({x:X,y:Y-s*.3,r:70+s*7,c:blue?'#6ab8ff':'#ff9a3a',a:.55,f:1});return f0(g,X,Y,s,blue)}}

/* ---- world to the glass ---- */
function w2s(X,Y){const m=VISM||x.getTransform(),d=DPR();return[(m.a*X+m.c*Y+m.e)/d,(m.b*X+m.d*Y+m.f)/d]}
function wsc(){const m=VISM||x.getTransform();return Math.hypot(m.a,m.b)/DPR()}

/* ---- soft contact shade under whoever stands ---- */
function shadeAt(X,Y,rx,ry,al){x.save();x.globalAlpha=al;x.fillStyle='#050308';x.beginPath();x.ellipse(X,Y+3,rx,ry,0,0,7);x.fill();x.restore()}
{const g0=ground;ground=function(){g0();if(FAST()||inTown)return;const q=visQ();if(q<1)return;shadeAt(p.x,p.y,22,8,.28);if(!inTown)for(const e of en)if(e.hp>0&&inView(e,40))shadeAt(e.x,e.y,Math.max(12,e.s*.7),Math.max(5,e.s*.22),.22)}}
{const h0=hero;hero=function(H){if(inTown&&!FAST())shadeAt(p.x,p.y,20,7,.26);h0(H)}}

/* ---- lights gathered for this frame ---- */
function gather(){
  const t=performance.now(),L=look(),q=visQ();
  LIGHTS.push({x:p.x,y:p.y-18,r:inTown?210:250,c:'#ffd8a0',a:inTown?.42:.72,f:0});
  if(!inTown&&RM){
    if(RM.torches)for(const o of RM.torches)if(LIGHTS.length<18&&(!inView||inView(o,280)))LIGHTS.push({x:o.x,y:o.y+8,r:200,c:RM.act==3?'#6ad0ff':'#ff9a3a',a:.62,f:1});
    if(RM.props)for(const o of RM.props)if(o.lit&&LIGHTS.length<18&&inView(o,240))LIGHTS.push({x:o.x+(o.lx||0),y:o.y-(o.lift||30),r:o.lit>1?o.lit:160,c:o.gl||'#ffb048',a:.5,f:1});
    if(RM.nave?.lights)for(const l of RM.nave.lights)if(LIGHTS.length<18)LIGHTS.push({x:l.x,y:l.y,r:l.r||180,c:l.c||'#ffd080',a:.45,f:0});
    for(const s of sh)if(LIGHTS.length<20){const fire=s.kind=='fire'||s.boom||cls=='Sorcerer';LIGHTS.push({x:s.x,y:s.y-10,r:fire?90:60,c:s.kind=='icebolt'||s.kind=='shard'?'#8ad4ff':fire?'#ff7a28':C?.c||'#ffe0a0',a:.55,f:1})}
    for(const e of en)if(e.b&&e.hp>0&&LIGHTS.length<20)LIGHTS.push({x:e.x,y:e.y-e.ht*.4,r:140,c:'#ff6040',a:.28,f:1});
    for(const i of drops)if(LIGHTS.length<20){const pot=i.pot!=null,c=pot?(i.pot?'#4a8cff':'#ff4a58'):i.uniq?'#ffb040':i.set?'#4be37a':['#e8e8e8','#4f94ff','#ffd83d','#ff8a1a'][i.rar||0];LIGHTS.push({x:i.x,y:i.y-14,r:pot?54:68+(i.rar||0)*22,c,a:.38,f:1})}
  }else if(inTown){
    LIGHTS.push({x:908,y:658,r:160,c:'#3f97ff',a:.4,f:0});
  }
  for(const o of LIGHTS)if(o.f){o.a*=.86+.14*Math.sin(t/70+o.x*.07)+.06*Math.sin(t/37+o.y)}
  return L;
}

const LC=document.createElement('canvas'),BC=document.createElement('canvas'),VC=document.createElement('canvas');
let VK='';
function vignette(W,H,a){
  const k=W+'x'+H;if(VK!=k){VK=k;VC.width=Math.max(2,W>>1);VC.height=Math.max(2,H>>1);const g=VC.getContext('2d');const grd=g.createRadialGradient(VC.width/2,VC.height/2,Math.min(VC.width,VC.height)*.28,VC.width/2,VC.height/2,Math.max(VC.width,VC.height)*.72);grd.addColorStop(0,'#0000');grd.addColorStop(1,'#050308');g.fillStyle=grd;g.fillRect(0,0,VC.width,VC.height)}
  x.globalCompositeOperation='source-over';x.globalAlpha=a;x.drawImage(VC,0,0,W,H);x.globalAlpha=1;
}
function visPass(){
  if(!p||titleOn)return;
  const W=innerWidth,H=innerHeight,d=DPR(),q=visQ(),L=look(),t=performance.now();
  x.save();x.setTransform(d,0,0,d,0,0);x.globalAlpha=1;x.imageSmoothingEnabled=true;x.imageSmoothingQuality='low';

  if(q<1){
    vignette(W,H,L.vig*.4);
    if(p.hurtT>HURTWAS)VISFLASH=Math.min(.28,VISFLASH+.16);HURTWAS=p.hurtT||0;
    if(VISFLASH>0){x.globalAlpha=Math.min(.22,VISFLASH);x.fillStyle='#8a1010';x.fillRect(0,0,W,H);x.globalAlpha=1;VISFLASH*=.82;if(VISFLASH<.02)VISFLASH=0}
    if(VISCRIT>0){x.globalAlpha=Math.min(.12,VISCRIT);x.fillStyle='#ffe8a0';x.fillRect(0,0,W,H);x.globalAlpha=1;VISCRIT*=.76;if(VISCRIT<.02)VISCRIT=0}
    x.restore();return;
  }

  gather();
  /* colour of the land */
  if(q>=2){x.globalCompositeOperation='multiply';x.globalAlpha=L.ga;x.fillStyle=L.grade;x.fillRect(0,0,W,H);x.globalAlpha=1}

  /* darkness with holes of light, on a small map */
  const S=q>1?3:6,lw=Math.max(2,Math.round(W/S)),lh=Math.max(2,Math.round(H/S));
  if(LC.width!=lw||LC.height!=lh){LC.width=lw;LC.height=lh}
  const g=LC.getContext('2d');g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='source-over';
  g.fillStyle=L.dark;g.globalAlpha=1;g.fillRect(0,0,lw,lh);
  g.globalCompositeOperation='destination-out';
  const sc=wsc()/S,cap=q>1?18:12;
  for(let i=0;i<LIGHTS.length&&i<cap;i++){
    const o=LIGHTS[i],[sx,sy]=w2s(o.x,o.y),rr=Math.max(6,o.r*sc);
    g.globalAlpha=Math.min(1,o.a+.2);g.drawImage(LSPR,sx/S-rr,sy/S-rr,rr*2,rr*2);
  }
  g.globalAlpha=1;
  x.globalCompositeOperation='multiply';x.globalAlpha=L.amb+(inTown?.05:0);x.drawImage(LC,0,0,W,H);x.globalAlpha=1;
  /* a few coloured lights, the hero and the nearest fires */
  if(q>=2){
    x.globalCompositeOperation='lighter';
    for(let i=0;i<LIGHTS.length&&i<10;i++){
      const o=LIGHTS[i],[sx,sy]=w2s(o.x,o.y),rr=o.r*wsc()*.42;
      x.globalAlpha=Math.min(.18,o.a*.24);x.drawImage(tintSpr(o.c),sx-rr,sy-rr,rr*2,rr*2);
    }
    x.globalAlpha=1;
  }

  /* bloom only when the phone is asked for Sharp */
  if(q>=2&&OPT.pic=='sharp'){
    const bw=Math.max(2,W>>3),bh=Math.max(2,H>>3);
    if(BC.width!=bw||BC.height!=bh){BC.width=bw;BC.height=bh}
    const b=BC.getContext('2d');b.imageSmoothingEnabled=true;b.drawImage(cv,0,0,bw,bh);
    x.globalCompositeOperation='lighter';x.globalAlpha=.08;x.drawImage(BC,0,0,W,H);x.globalAlpha=1;
  }

  /* fog: two soft banks from the same light stamp */
  if(q>=2&&L.fa>0){
    x.globalCompositeOperation='source-over';
    for(let i=0;i<2;i++){
      const u=(t/(16000+i*2200)+i*.37)%1,X=(u*1.4-.2)*W,Y=H*(.28+i*.22),rw=W*.34;
      x.globalAlpha=L.fa*.7;x.drawImage(tintSpr(L.fog),X-rw,Y-rw*.35,rw*2,rw*.7);
    }
    x.globalAlpha=1;
  }

  if(OPT.motes)weather(W,H,t,L,q);
  vignette(W,H,L.vig);

  if(p.hurtT>HURTWAS)VISFLASH=Math.min(.32,VISFLASH+.18);HURTWAS=p.hurtT||0;
  if(VISFLASH>0){x.globalCompositeOperation='source-over';x.globalAlpha=Math.min(.28,VISFLASH);x.fillStyle='#8a1010';x.fillRect(0,0,W,H);x.globalAlpha=1;VISFLASH*=.82;if(VISFLASH<.02)VISFLASH=0}
  if(VISCRIT>0){x.globalCompositeOperation='source-over';x.globalAlpha=Math.min(.16,VISCRIT);x.fillStyle='#ffe8a0';x.fillRect(0,0,W,H);x.globalAlpha=1;VISCRIT*=.76;if(VISCRIT<.02)VISCRIT=0}
  if(q>=2&&OPT.motes)lightMotes(W,H,t);

  x.restore();x.globalCompositeOperation='source-over';x.globalAlpha=1;
}
function visOnce(){if(VISAP==VISN)return;VISAP=VISN;try{visPass()}catch(e){}}

/* ---- dust, snow, embers, ash: a handful, never a storm ---- */
const WX=[];
function weather(W,H,t,L,q){
  const n=q>1?16:8,kind=L.p;
  while(WX.length<n)WX.push({x:Math.random(),y:Math.random(),s:Math.random(),v:.2+Math.random()*.8});
  if(WX.length>n)WX.length=n;
  x.globalCompositeOperation=kind=='ember'||kind=='ash'?'lighter':'source-over';
  for(const p0 of WX){
    p0.y+=(kind=='snow'?.0018:kind=='ember'?-.0022:.0007)*p0.v*(OPT.fps==30?1.6:1);
    p0.x+=Math.sin(t/900+p0.s*9)*.0008+(kind=='snow'?.0006:0);
    if(p0.y>1.05)p0.y=-.05;if(p0.y<-.05)p0.y=1.05;if(p0.x>1.05)p0.x=-.05;if(p0.x<-.05)p0.x=1.05;
    const X=p0.x*W,Y=p0.y*H;
    if(kind=='snow'){x.globalAlpha=.35+.4*p0.s;x.fillStyle='#e8f4ff';x.beginPath();x.arc(X,Y,1.1+p0.s*1.4,0,7);x.fill()}
    else if(kind=='ember'){x.globalAlpha=.25+.5*Math.abs(Math.sin(t/200+p0.s*8));x.fillStyle=p0.s>.5?'#ffb050':'#ff5a20';x.fillRect(X,Y,1.6,1.6+p0.s)}
    else if(kind=='ash'){x.globalAlpha=.22+.3*p0.s;x.fillStyle='#c8b8c0';x.fillRect(X,Y,1.4,1.4)}
    else{x.globalAlpha=.12+.18*p0.s;x.fillStyle=land()=='wood'?'#d8e8a0':'#e8d8b0';x.fillRect(X,Y,1.3,1.3)}
  }
  x.globalAlpha=1;x.globalCompositeOperation='source-over';
}
function lightMotes(W,H,t){
  if(!p)return;const[sx,sy]=w2s(p.x,p.y-16),n=visQ()>1?7:4;
  x.globalCompositeOperation='lighter';
  for(let i=0;i<n;i++){
    const a=t/1400+i*1.7,r=28+((i*17)%22),X=sx+Math.cos(a)*r,Y=sy+Math.sin(a*1.3)*r*.55;
    x.globalAlpha=.12+.1*Math.sin(t/220+i);x.fillStyle=i%2?'#ffe8b0':'#fff6d8';x.fillRect(X,Y,1.6,1.6);
  }
  x.globalAlpha=1;x.globalCompositeOperation='source-over';
}

/* ---- richer blows, without changing what they do ---- */
{const h0=hit;hit=function(e,d){const hp=e.hp,hx=e.x,hy=e.y,ht=e.ht||40;h0(e,d);if(e.hp<hp&&!FAST()){
  const crit=!!window.LCRIT;glowAt(hx,hy-ht*.4,crit?54:32,crit?'#ffe08a':'#fff4d0',crit?.7:.4);
  if(visQ()>=1){burst({x:hx,y:hy-ht*.35},crit?'#ffe08a':C.c,crit?8:3,crit?160:90)}
  if(OPT.shake)p.shake=Math.max(p.shake||0,crit?.16:.06);
  if(crit)VISCRIT=Math.min(.2,VISCRIT+.14);
}}}
{const d0=die;die=function(e){const X=e.x,Y=e.y,ht=e.ht||40,b=e.b;d0(e);if(FAST())return;
  glowAt(X,Y-ht*.3,b?72:34,b?'#ff8040':'#d8c8a0',b?.5:.28);
  if(visQ()>=1)burst({x:X,y:Y-ht*.22},b?'#ffb060':'#d0c0a0',b?10:4,b?150:80);
  if(b&&OPT.shake)p.shake=Math.max(p.shake||0,.2);
}}
{const n0=drawNum;drawNum=function(f,X,Y){if(!FAST()&&f.big){x.save();x.globalAlpha=.32;x.globalCompositeOperation='lighter';n0(f,X,Y);x.restore()}return n0(f,X,Y)}}
/* hurt is a constant, so the red edge is read from his hurt timer */
let HURTWAS=0;

/* ---- loot: taller beams, a ring on the ground, sparks on the rare ---- */
{const l0=loot;loot=function(){
  if(!FAST()&&visQ()>=1){const t=performance.now();for(const i of drops){
    const pot=i.pot!=null,c=pot?(i.pot?'#4a8cff':'#ff4a58'):i.uniq?'#ffb040':i.set?'#4be37a':['#e8e8e8','#4f94ff','#ffd83d','#ff8a1a'][i.rar],r=pot?0:i.rar,ht=pot?70:[58,86,120,180][r];
    x.save();x.globalCompositeOperation='lighter';
    const W2=(r>=3?18:r==2?12:8)*(1+Math.sin(t/220+i.x)*.12);x.globalAlpha=.85;x.drawImage(beamSpr(c),i.x-W2/2,i.y-ht,W2,ht);
    x.globalAlpha=.35;x.fillStyle=c;x.beginPath();x.ellipse(i.x,i.y+3,16+r*4,6+r,0,0,7);x.fill();
    if(r>=2)for(let n=0;n<(r==3?8:4);n++){const q=(t/(700+n*40)+n/8)%1;x.globalAlpha=(1-q)*.8;x.fillStyle=n%2?'#fff':c;x.fillRect(i.x+Math.sin(n*2.1+t/280)*12,i.y-q*ht,2,2)}
    x.restore();
  }}
  l0();
}}

/* ---- spell shots: a glow that follows the bolt ---- */
{const d0=draw;draw=function(){
  VISN++;LIGHTS.length=0;
  const t0=performance.now();
  d0();
  const dt=performance.now()-t0;VISFT=VISFT*.9+dt*.1;
  if(OPT.pic=='auto'&&!FAST()){if(VISFT>20){if(++VISSLOW>18){VISQ=VISQ>1?1:0;VISSLOW=0}}else if(VISFT<14){VISSLOW=0;if(VISQ<2&&DCAP>=1.6)VISQ=2}}
  if(FAST())VISQ=0;
}}
{const t0=tilt;tilt=function(){t0();VISM=x.getTransform()}}
{const s0=townScene;townScene=function(){s0();VISM=x.getTransform()}}
{const r0=room;room=function(){r0();VISM=x.getTransform()}}
{const b0=bossUi;bossUi=function(w,h){if(!inTown)visOnce();b0(w,h)}}
{const n0=note;note=function(w,h){if(inTown)visOnce();n0(w,h)}}
{const f0=drawFog;drawFog=function(){f0();VISM=x.getTransform()}}

/* sharper drawing of the world, unless Picture is Fast */
{const d0=draw;draw=function(){d0();if(!FAST()){x.imageSmoothingEnabled=true}}}

/* ---- orbs of life and mana, glass and metal ---- */
document.head.insertAdjacentHTML('beforeend',`<style>
canvas{image-rendering:auto}
.doll .body,.stage img,.stage button.go canvas,.screen .stage button.go canvas{image-rendering:auto}
#hud.d2r{align-items:flex-end;gap:6px}
#hud.d2r .col{background:linear-gradient(180deg,#2a2218ee,#120e0cee);border:2px solid #8a6a38;border-radius:8px;box-shadow:inset 0 0 0 1px #d4b06a55,0 4px 14px #000a;padding:4px 10px 6px 14px}
#hud.d2r .bar{display:none}
#hud.d2r .orbs{display:flex;gap:8px;align-items:flex-end;margin-top:2px}
#hud.d2r .orb{position:relative;width:52px;height:52px;border-radius:50%;background:#0a0608;box-shadow:inset 0 0 0 3px #6a4a22,inset 0 0 0 5px #c4a060,0 2px 8px #000c;overflow:hidden}
#hud.d2r .orb canvas{position:absolute;inset:0;width:100%;height:100%}
#hud.d2r .orb b{position:absolute;left:0;right:0;bottom:3px;text-align:center;font:700 10px/1 system-ui;color:#fff6e0;text-shadow:0 1px 2px #000;pointer-events:none}
#hud.d2r .pic{border-color:#c4a060;box-shadow:0 0 0 2px #1a1208,0 0 0 4px #8a6a38,0 3px 10px #000a}
#skills button{border:2px solid #c4a060;box-shadow:inset 0 0 0 1px #3a2a14,0 0 10px #0008,0 0 12px #d4a04033;background:radial-gradient(circle at 40% 30%,#2a2218,#08060a)}
#pots button,#bagBtn,#roll,#setBtn{border-color:#c4a060;box-shadow:inset 0 0 0 1px #3a2a14,0 2px 8px #0008}
#opts,.screen.win{filter:none}
.screen.win,.screen.win .wbody,#opts{background:linear-gradient(180deg,#1a140eee,#0c0908f2);border-color:#8a6a38}
.screen.win .wbody{box-shadow:inset 0 0 40px #0008,inset 0 0 0 1px #d4b06a33}
.screen .grid .cell{border-color:#6a5430;background:linear-gradient(#16110c,#0a0808);box-shadow:inset 0 0 8px #000}
.screen .cell img{image-rendering:auto}
.screen .info.card{background:#120e0cf2;border-color:#c4a060;box-shadow:inset 0 0 0 1px #3a2a14,0 8px 24px #000c}
.doll{background:linear-gradient(#16110c,#0a0808);border-color:#8a6a38;box-shadow:inset 0 0 18px #000}
.screen.win h1,#opts h1{text-shadow:0 2px 0 #2a1808,0 0 12px #000}
.screen.win button,.screen .row button{border-color:#8a6a38;background:linear-gradient(#2a2218,#14100c)}
#areaCard b{text-shadow:0 3px 0 #2a1808,0 0 18px #000,0 0 8px #d4a04055}
#areaCard,#gd{text-shadow:0 2px 8px #000}
#gd{background:#120e0cf0;border-color:#c4a060;box-shadow:inset 0 0 0 1px #3a2a14,0 4px 18px #000c}
#talk{border-color:#c4a060!important;box-shadow:inset 0 0 0 1px #3a2a14,0 6px 20px #000c}
#hud.d2r .orb.low{box-shadow:inset 0 0 0 3px #6a4a22,inset 0 0 0 5px #c4a060,0 0 12px #c02020aa}
#pots button,#bagBtn,#roll,#setBtn,#plus{border-color:#c4a060;box-shadow:inset 0 0 0 1px #3a2a14,0 2px 8px #0008}
.purse .coin{color:#f0d59a;text-shadow:0 1px 2px #000}
</style>`);
function orbDraw(c,frac,kind){
  const g=c.getContext('2d'),N=c.width,t=performance.now(),f=Math.max(0,Math.min(1,frac));
  g.clearRect(0,0,N,N);
  g.save();g.beginPath();g.arc(N/2,N/2,N/2-1,0,7);g.clip();
  const top=N*(1-f);
  const liq=kind=='hp'?['#ff6a62','#b01820','#4a080c']:['#6ab0ff','#1a4aaa','#081428'];
  const grd=g.createLinearGradient(0,top,0,N);grd.addColorStop(0,liq[0]);grd.addColorStop(.45,liq[1]);grd.addColorStop(1,liq[2]);
  g.fillStyle='#070508';g.fillRect(0,0,N,N);g.fillStyle=grd;g.fillRect(0,top,N,N-top);
  g.globalAlpha=.35;g.fillStyle='#fff';
  g.beginPath();g.ellipse(N*.38,top+4+Math.sin(t/280)*1.5,N*.28,3.2,0,0,7);g.fill();
  g.globalAlpha=.18;g.beginPath();g.ellipse(N*.55,top+9+Math.sin(t/340+1)*1.2,N*.18,2.2,0,0,7);g.fill();
  g.restore();
  const glass=g.createRadialGradient(N*.34,N*.28,2,N*.5,N*.5,N*.52);
  glass.addColorStop(0,'#ffffff55');glass.addColorStop(.25,'#ffffff10');glass.addColorStop(.7,'#0000');glass.addColorStop(1,'#0008');
  g.fillStyle=glass;g.beginPath();g.arc(N/2,N/2,N/2-1,0,7);g.fill();
  g.strokeStyle='#e8d090';g.lineWidth=2;g.beginPath();g.arc(N/2,N/2,N/2-2,0,7);g.stroke();
}
function hudOrbs(){
  const hud=$('hud');if(!hud||hud.dataset.d2r)return;hud.dataset.d2r=1;hud.classList.add('d2r');
  const box=document.createElement('div');box.className='orbs';
  box.innerHTML='<div class="orb" id="orbHp"><canvas width="104" height="104"></canvas><b></b></div><div class="orb" id="orbMp"><canvas width="104" height="104"></canvas><b></b></div>';
  hud.querySelector('.col').append(box);
}
{const h0=hud;hud=function(){h0();if(!p)return;hudOrbs();
  const hp=Math.max(0,p.hp/maxHp()),mp=Math.max(0,(p.r||0)/100);
  const a=$('orbHp'),b=$('orbMp');if(!a)return;
  orbDraw(a.firstChild,hp,'hp');orbDraw(b.firstChild,mp,'mp');
  a.lastChild.textContent=Math.max(0,Math.round(p.hp));
  b.lastChild.textContent=Math.round(p.r||0);
  a.classList.toggle('low',hp>0&&hp<.3);
}}

/* ---- loot falls with a heavier sound, by rarity ---- */
{const d0=SFX.drop,m0=SFX.magic,r0=SFX.rare,l0=SFX.legend,p0=SFX.pick,c0=SFX.chest;
SFX.drop=()=>{d0();noise(.07,.1,480);tone(240,.09,'sine',.05,0,140)};
SFX.magic=()=>{m0();tone(990,.16,'sine',.05,.03);tone(1320,.2,'triangle',.035,.1)};
SFX.rare=()=>{r0();noise(.1,.07,2600);[1046,1318,1568].forEach((f,i)=>tone(f,.26,'sine',.045,.05+i*.06))};
SFX.legend=()=>{l0();noise(.16,.08,2000);tone(1760,.8,'sine',.05,.22);tone(2093,.6,'triangle',.035,.48)};
SFX.pick=()=>{p0();tone(1040,.09,'sine',.035,.02)};
SFX.chest=()=>{c0();noise(.18,.1,520);tone(196,.22,'triangle',.05)};
}

/* ---- a spark when something is taken, gold included ---- */
{const u0=update;update=function(dt){u0(dt);if(!p)return;
  if(!FAST()&&!inTown&&run){
    if(BAGN>=0&&p.bag.length>BAGN){glowAt(p.x,p.y-22,34,'#ffe8a0',.42);if(visQ()>=1)burst({x:p.x,y:p.y-14},'#ffe08a',5,70)}
    if((p.ug||0)>UGWAS)glowAt(p.x,p.y-6,26,'#ffd060',.38);
  }
  BAGN=p.bag.length;UGWAS=p.ug||0;
}}

/* ---- boss bar and map sit in a metal rim ---- */
{const b0=bossUi;bossUi=function(w,h){b0(w,h);if(FAST())return;const b=en.find(e=>e.b==2);if(!b)return;
  const bw=Math.max(150,Math.min(420,w*.46,w-2*($('hud').offsetLeft+$('hud').offsetWidth+14))),X=w/2-bw/2,Y=32;
  x.save();x.setTransform(DPR(),0,0,DPR(),0,0);x.strokeStyle='#c4a060';x.lineWidth=2;x.strokeRect(X-4,Y-4,bw+8,18);x.strokeStyle='#6a4a22';x.lineWidth=1;x.strokeRect(X-6,Y-6,bw+12,22);x.restore();
}}
{const m0=minimap;minimap=function(){m0();if(FAST())return;const W2=innerWidth,cx=W2-94,cy=70,bw=168,bh=116;
  x.save();x.setTransform(DPR(),0,0,DPR(),0,0);x.strokeStyle='#c4a060';x.lineWidth=2;x.strokeRect(cx-bw/2-3,cy-bh/2-3,bw+6,bh+6);x.strokeStyle='#6a4a22';x.lineWidth=1;x.strokeRect(cx-bw/2-5,cy-bh/2-5,bw+10,bh+10);x.restore();
}}

window.VIS={q:()=>visQ(),look:()=>land(),ft:()=>VISFT};
})();
