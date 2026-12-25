/* =====================================================================
   BUILD 53: fewer monsters worth more each, a way out that belongs to every
   boss room, waypoints by act, and home means home when you die
   ===================================================================== */
/* ---- a quarter fewer of them, each worth a third more, so nobody levels slower ---- */
/* (CROWD and worth are changed where they stand) */

/* ---- when you come home without having walked there, you stand by the waypoint, never in the doorway you left through ---- */
{const t0=town;town=function(n){if(p&&!(HOLD&&inTown&&!n)&&(p.north&&A2.ok?tpos.y<250:tpos.y<310&&tpos.x>1700))tpos={x:757,y:602};t0(n)}}
T0.B.push([1096,520,1244,598]);if(!TNOW)BLOCK.push([1096,520,1244,598]);

/* ---- the way out of each great boss room, shut while its master lives. [shut, open, size, light] ---- */
const OUTS={silith:['z_cgt','z_cgo',1.55,'#ffb04a'],ignar:['z_fgc','z_fgx',1.55,'#ff7a2a'],morveth:['z_cgc','z_cgx',1.55,'#9a7aff'],maw:['z_bgc','z_bgx',1.55,'#b46aff'],waker:['z_egc','z_ego',.95,'#ff5a2a'],sexton:['z_mac','z_mau',.98,'#ffb04a']};
let outT=0,outWas=false;
function wayOut(c){if(FL)return;const t=performance.now(),k=RM.arena;if(open&&!outWas)outT=t;outWas=open;const u=open?Math.min(1,(t-outT)/1100):0;
if(k=='hroth'){const Q=AK.n_gat,s=.86;if(!Q)return;/* two tusks and the skulls between them; ice stands in the gap until he falls */const[a,b,w,h]=Q[1];x.fillStyle='#0006';x.beginPath();x.ellipse(c,92,96,15,0,0,7);x.fill();
if(u<1){x.save();x.beginPath();x.rect(c-70,-80,140,178);x.clip();for(const[i,X,z]of[[0,-36,.72],[1,34,.74],[2,0,.9]]){const q=AK[i==1?'n_cs3':i?'n_cs1':'n_cs2'],[qa,qb,qw,qh]=q[1];x.drawImage(q[0],qa,qb,qw,qh,c+X-qw*z/2,96-qh*z*(1-u*u),qw*z,qh*z)}x.restore()}
x.drawImage(Q[0],a,b,w,h,c-w*s/2,102-h*s,w*s,h*s);if(open)glowAt(c,62,90,'#cfe4ff',.4*u);return}
const O=OUTS[k],q=O&&AK[open?O[1]:O[0]];if(!q){const d=TI.door;if(d.width)x.drawImage(d,c-58,0,116,100);if(open){x.fillStyle='#000';x.fillRect(c-27,34,54,62);glowAt(c,70,80,'#ffd060',.55)}return}
const[a,b,w,h]=q[1],z=O[2];x.fillStyle='#0007';x.beginPath();x.ellipse(c,100,w*z*.5,12,0,0,7);x.fill();x.drawImage(q[0],a,b,w,h,c-w*z/2,106-h*z,w*z,h*z);if(open)glowAt(c,66,96,O[3],.32*u+.08*Math.sin(t/400))}

const NUM=['','One','Two','Three','Four'],ACTN=['','The Digging','The Frozen Road','The Burning City','The Wake'];
/* an act has a page once you have set foot in it */
const wpActs=()=>[1,2,3,4].filter(a=>a==1||a==2&&northOpen()||wd().wps.some(w=>actW(w)==a)||!inTown&&WORLD&&actW(wave)==a);
/* ---- waypoints by act: you see the act you are in, the other is one tap away ---- */
let wpAct=0,wpMenuAgain=wpMenu;{const m0=wpMenu;wpMenu=function(){const A=wpActs();wpAct=inTown&&!HOLD?TNOW?Math.max(2,...A):1:actW(wave);if(!A.includes(wpAct))wpAct=A[A.length-1];m0()}}
document.head.insertAdjacentHTML('beforeend',`<style>#menu.wpm .ac{display:flex;gap:7px;margin:10px 0 2px}#menu.wpm .ac button{flex:1;margin:0;width:auto;min-height:46px;border-image:none;border:1px solid #5a4a36;border-radius:7px;background:#17131d;color:#b8a888;font:600 18px/1.1 'Grenze Gotisch',serif;text-align:center;padding:4px 2px}#menu.wpm .ac button.on{background:#4a1418;border-color:#b98a3a;color:#ffe2a0}</style>`);
