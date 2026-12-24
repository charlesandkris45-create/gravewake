
/* =====================================================================
   THE REGULAR MONSTERS AS FIGURES: eight sides, real walks, swings and falls
   ===================================================================== */
FG.mob=/*MOBJ*/;FGI.mob=IM('/*MOBI*/');
const MOBS=['walker','scrapper','cimp','crawler','stalker'],MOBPX={},MOBSTEP={walker:.105,scrapper:.13,cimp:.1,crawler:.1,stalker:.13},mobScale=(k,ht)=>{const px=MOBPX[k]||(MOBPX[k]=FG.mob[k+'_idle'][0][1][3]);return ht*(k=='crawler'?1.12:k=='cimp'?1.08:1)/px};
{const m0=minion;minion=function(e,X,Y,ht,left,o){if(!FGI.mob.width||!FG.mob[e.type+'_idle'])return m0(e,X,Y,ht,left,o);const t=performance.now(),still=e.frz>0,k=e.type,F=FG.mob;
/* how far it has really walked, and which way, smoothed so a nudge does not spin it */
if(e.lx==null){e.lx=e.x;e.ly=e.y;e.gone=e.seed*40;e.vx1=e.vy1=0;e.mt=0}if(t-(e.lt||0)>12){const dx=e.x-e.lx,dy=e.y-e.ly,d=Math.hypot(dx,dy);if(d<60){e.gone+=d;e.vx1+=(dx-e.vx1)*.16;e.vy1+=(dy-e.vy1)*.16;if(d>.12)e.mt=t}e.lx=e.x;e.ly=e.y;e.lt=t}
const close=D(e,p)<150||e.atk>0,vv=Math.hypot(e.vx1,e.vy1);if(close&&!e.idle)e.dir=aim(e);else if(vv>.22)e.dir=Math.atan2(e.vy1,e.vx1);else if(e.dir==null)e.dir=e.seed*6.28;if(!still)easeTo(e,'hd',e.dir,e.atk>0?16:8);
let L=F[k+'_idle'],i=Math.floor(t/620+e.seed*3)%2,dx=0,dy=0,al=1;if(still)i=0;else if(e.atk>0){const u=1-Math.min(1,e.atk/.4),q=Math.sin(Math.PI*Math.max(0,Math.min(1,(u-.2)/.8)));L=F[k+'_atk'];i=u<.3?0:u<.62?1:2;dx=Math.cos(e.hd)*q*ht*.2;dy=Math.sin(e.hd)*q*ht*.12}else if(t-e.mt<140||k=='stalker'){L=F[k+'_walk'];i=k=='stalker'&&t-e.mt>=140?Math.floor(t/150+e.seed*5)%8:Math.floor(e.gone/(ht*MOBSTEP[k]))%8;if(k=='stalker'&&t-e.mt>=140)L=F.stalker_idle,i=Math.floor(t/480+e.seed*3)%2}
if(e.hurt>0&&!still)dx+=Math.sin(t/18)*1.6;let up=0;if(k=='cimp'&&!still)up=3+Math.abs(Math.sin(t/150+e.seed))*5;if(k=='stalker'&&!still)al=.82+.14*Math.sin(t/110+e.seed);
const r=L[i][sideOf(e.hd??1.57,8)],s=mobScale(k,ht),px=X+dx,py=Y+dy;x.save();if(up)x.translate(0,0);figure('mob',r,px,py-up,s,al,k=='stalker'?.2:.38);
if(still){x.globalAlpha=.34;x.globalCompositeOperation='lighter';x.drawImage(FGI.mob,r[0],r[1],r[2],r[3],px-r[4]*s,py-up-r[5]*s,r[2]*s,r[3]*s);x.globalCompositeOperation='source-over'}
if(e.hurt>.07&&!(e.flAt&&t-e.flAt>90&&t-e.flAt<420)){if(!e.flAt||t-e.flAt>420)e.flAt=t;x.globalAlpha=.42;x.drawImage(whiteOf(FGI.mob),r[0],r[1],r[2],r[3],px-r[4]*s,py-up-r[5]*s,r[2]*s,r[3]*s)}x.restore()};
const d0=die;die=function(e){const n=corpses.length;d0(e);for(let i=Math.min(n,corpses.length-1);i>=0&&i<corpses.length;i++){const c=corpses[i];if(c.hd==null&&Math.hypot(c.x-e.x,c.y-e.y)<2)c.hd=e.hd??aim(e)}};
const f0=fallen;fallen=function(c){if(!FGI.mob.width||!FG.mob[c.type+'_die'])return f0(c);const u=12-c.t,k=c.type,a=c.hd??(c.left?0:3.1),sl=Math.min(1,u*4),back=(1-(1-sl)**2)*c.ht*.2,L=FG.mob[k+'_die'],r=L[u<.17?0:1][sideOf(a,8)],s=mobScale(k,c.ht),hop=Math.sin(Math.min(1,u*4.2)*Math.PI)*7;figure('mob',r,c.x-Math.cos(a)*back,c.y+c.s*.8-Math.sin(a)*back*.7-hop,s,Math.min(k=='stalker'?.45*Math.max(.3,1-u*.5):.9,c.t/3),u<.17?.25:0)}}

/* ===== packs breathe, and close in from all sides ===== */
ELBOW=.64;ELBK=18;
{const u0=update;update=function(dt){u0(dt);if(!p||!run||inTown||FL||p.dying>0)return;for(const e of en){if(e.b||e.idle||e.foeA||e.pactT>0||e.stun>0||e.dash||e.frz>0||!(e.hp>0)||e.atk>0)continue;const d=D(e,p);if(d<54||d>360)continue;
/* each one has its own place in the ring and drifts round toward it as it comes */
if(e.slot==null)e.slot=e.seed*6.28319*7%6.28319;const a=Math.atan2(e.y-p.y,e.x-p.x),q=Math.atan2(Math.sin(e.slot-a),Math.cos(e.slot-a));if(Math.abs(q)<.25)continue;const v=(e.v||0)*Math.min(.75,Math.abs(q))*dt*Math.sign(q),X=e.x-Math.sin(a)*v,Y=e.y+Math.cos(a)*v;if(okAt(X,Y)){e.x=X;e.y=Y}else e.slot=a+(Math.random()-.5)}}}
