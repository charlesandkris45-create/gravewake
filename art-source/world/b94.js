/* =====================================================================
   BUILD 159: the Barbarian wears the new painted body, in every place he
   is drawn. The old sheets stay, and BARNEW=0 puts them back.
   ===================================================================== */
(function(){
window.BARNEW=1;
let ART=null,IMG=null,WAIT=0;
function want(){
  if(ART||WAIT)return;
  WAIT=1;
  const s=document.createElement('script');
  s.src='hero_bar_new.js';
  s.onload=()=>{
    ART=window.BARNEWART;if(!ART)return;
    const im=new Image();
    im.onload=()=>{IMG=im};
    im.src=ART.img;
  };
  s.onerror=()=>{WAIT=0};
  document.head.append(s);
}
want();
const ready=()=>BARNEW&&IMG&&IMG.width&&ART;
/* 0 east, then south, west, north: the game's own facing */
function face8(a){
  const u=((a%(Math.PI*2))+Math.PI*2)%(Math.PI*2);
  return Math.round(u/(Math.PI/4))%8;
}
const DIR=['E','SE','S','SW','W','NW','N','NE'];
/* Idle sheets are S SE E NE N. Walk sheets are S SE E NW.
   The other ways are those pictures turned round. */
function pick(a,dir,stride,H){
  const name=DIR[dir];
  let key,flip=0,bob=0,sway=0;
  if(a=='walk'){
    const i=Math.floor((stride||0)/(H*.125))%8,k=((i>>1)&3);
    bob=Math.sin(i/8*Math.PI*2)*1.7;
    if(name=='N'){key='idle_N';sway=Math.sin(i/8*Math.PI*2)*0.035}
    else if(name=='NW')key='walk_NW_'+k;
    else if(name=='NE'){key='walk_NW_'+k;flip=1}
    else if(name=='W'){key='walk_E_'+k;flip=1}
    else if(name=='SW'){key='walk_SE_'+k;flip=1}
    else key='walk_'+name+'_'+k;
  }else{
    if(name=='W'){key='idle_E';flip=1}
    else if(name=='SW'){key='idle_SE';flip=1}
    else if(name=='NW'){key='idle_NE';flip=1}
    else key='idle_'+name;
    if(a=='idle')bob=Math.sin(performance.now()/420)*0.6;
  }
  const r=ART.fr[key]||ART.fr.idle_S;
  return r?{r,flip,bob,sway}:null;
}
function drawBar(a,H,al,leap,stride,hd){
  const q=pick(a,face8(hd??1.2),stride,H);if(!q)return false;
  const[sx,sy,sw,sh,ax,ay]=q.r,z=(H/68)*(74/ART.body);
  const t=performance.now();
  let rot=0,dx=0,dy=-(leap||0)+3-(q.bob||0);
  if(a=='atk'||a=='cast'||a=='spin'){const u=a=='atk'?Math.max(0,Math.min(1,1-(p.atkT||0)/.4)):a=='cast'?Math.max(0,Math.min(1,1-(p.castT||0)/.55)):((t/80)%1);dx=Math.sin(u*Math.PI)*H*.08;rot=(u<.5?-.18:.12)*Math.sin(u*Math.PI)}
  if(a=='hurt'){dx=-H*.08;rot=-.08}
  if(a=='die'){const u=Math.max(0,Math.min(1,(1.15-(p.dying||0))/.5));rot=-u*1.35;dy+=u*H*.08}
  x.save();
  x.translate(dx,dy);
  x.rotate(rot+(q.sway||0));
  if(q.flip)x.scale(-1,1);
  x.globalAlpha=al==null?1:al;
  x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';
  x.drawImage(IMG,sx,sy,sw,sh,-ax*z,-ay*z,sw*z,sh*z);
  x.restore();
  return true;
}
{const f0=figHero;figHero=function(a,H,al,leap,dy){
  if(cls=='Barbarian')want();
  if(cls=='Barbarian'&&ready()){
    let face=p.face??1.2;
    if(a=='atk'||a=='cast')face=p.swA??face;
    if(a=='spin')p.hd=performance.now()/60%6.28319;
    else if(typeof easeTo=='function')easeTo(p,'hd',a=='atk'||a=='cast'?(p.swA??face):face,a=='atk'?26:15);
    if(drawBar(a=='cast'&&p.sk!==2?'atk':a,H,al,leap,p.stride,p.hd??face))return true;
  }
  return f0(a,H,al,leap,dy);
}}
{const r0=figRoll;figRoll=function(q){
  if(cls!='Barbarian'||!ready())return r0(q);
  const k='barnew'+(q<.93?'w':'i');if(ROLLC[k])return ROLLC[k];
  const fr=ART.fr[q<.93?'walk_E_1':'idle_S'],z=SPR.Barbarian.bh/FIGPX*(74/ART.body)*(68/SPR.Barbarian.bh)*1.15;
  const c=document.createElement('canvas');c.width=Math.max(1,Math.ceil(fr[2]*z));c.height=Math.max(1,Math.ceil(fr[3]*z));
  const g=c.getContext('2d');g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';
  g.drawImage(IMG,fr[0],fr[1],fr[2],fr[3],0,0,c.width,c.height);c.ax=fr[4]/fr[2];return ROLLC[k]=c;
}}
{const b0=bagHero;bagHero=function(cv){
  if(cls!='Barbarian'||!ready())return b0(cv);
  const W=Math.round(760*PW/PH),Hh=760;if(cv.width!=W||cv.height!=Hh){cv.width=W;cv.height=Hh}
  const g=cv.getContext('2d'),fr=ART.fr.idle_S,z=Hh*.72/fr[3];
  g.clearRect(0,0,W,Hh);g.save();g.translate(W/2,Hh*.91);g.scale(1,.24);let G=g.createRadialGradient(0,0,0,0,0,W*.42);G.addColorStop(0,'#000c');G.addColorStop(1,'#0000');g.fillStyle=G;g.beginPath();g.arc(0,0,W*.42,0,7);g.fill();g.restore();
  g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';
  g.drawImage(IMG,fr[0],fr[1],fr[2],fr[3],W/2-fr[4]*z,Hh*.91-fr[5]*z,fr[2]*z,fr[3]*z);return true;
}}
{const a0=atkPic;atkPic=function(){
  if(cls!='Barbarian'||!ready())return a0();
  if(atkBtn.h2=='barnew'&&atkBtn.cl==cls+'true')return;
  const g=atkBtn.firstChild.getContext('2d'),fr=ART.fr.idle_E;
  g.clearRect(0,0,176,176);const grd=g.createRadialGradient(88,76,8,88,92,100);grd.addColorStop(0,'#7a2c14');grd.addColorStop(1,'#08060a');g.fillStyle=grd;g.fillRect(0,0,176,176);
  g.lineCap='round';for(let i=0;i<20;i++){g.strokeStyle='#ffb070';g.globalAlpha=.75*(1-i/20);g.lineWidth=20*(1-i/22);g.beginPath();g.arc(82,96,70,.62-i*.105,.72-i*.105);g.stroke()}g.globalAlpha=1;
  const z=156/fr[3];g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';
  g.filter='brightness(1.28) contrast(1.06)';
  g.drawImage(IMG,fr[0],fr[1],fr[2],fr[3],86-fr[4]*z,172-fr[5]*z,fr[2]*z,fr[3]*z);
  g.filter='none';
  atkBtn.cl=cls+'true';atkBtn.h2='barnew';
}}
{const d0=drawAnc;drawAnc=function(a,H){
  if(!ready())return d0(a,H);
  const t=performance.now(),run2=a.sp>30,al=Math.min(1,(ANC?.age||1)*3)*.94;
  const vx=a.x-(a.ox??a.x),vy=a.y-(a.oy??a.y);a.ox=a.x;a.oy=a.y;if(Math.hypot(vx,vy)>.4&&Math.hypot(vx,vy)<60)a.dir=Math.atan2(vy,vx);
  if(a.st=='throw')a.dir=a.aim;if(a.st=='spin')a.hd=t/55%6.28319;else if(typeof easeTo=='function')easeTo(a,'hd',a.dir??(a.left?3.1:0),16);
  const act=a.st=='leap'||a.st=='last'||a.st=='throw'||a.st=='fall'||a.st=='spin'?'atk':run2?'walk':'idle';
  const q=pick(act,face8(a.hd??0),a.stride,H);if(!q)return d0(a,H);
  const[sx,sy,sw,sh,ax,ay]=q.r,z=(H/68)*(74/ART.body)*1.15,Y=a.y+14-a.z,bob=run2?0:Math.sin(t/300+a.k)*1.5;
  x.save();x.globalAlpha=.55*Math.max(.25,1-a.z/300);x.fillStyle='#000';x.beginPath();x.ellipse(a.x,a.y+14,30,9,0,0,7);x.fill();
  x.translate(a.x,Y+bob);if(q.flip)x.scale(-1,1);
  x.imageSmoothingEnabled=true;x.globalAlpha=al;
  x.drawImage(IMG,sx,sy,sw,sh,-ax*z,-ay*z,sw*z,sh*z);
  x.restore();
  glowAt(a.x,Y-H*.6,H*1.15,(window.ANCK&&ANCK[a.k]&&ANCK[a.k][0])||'#ffb040',.34);
}}
})();
