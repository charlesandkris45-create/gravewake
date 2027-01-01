/* =====================================================================
   BUILD 154: NEW ART FOR THE SKILLS of all four heroes, and new hydras.
   Only looks: damage, reach, cost and timing are as they were. The sheets
   are vfx_*.js (made by art-source/vfx/pack.py); only those of the hero
   being played are held. Until they are there the old looks are used.
   ===================================================================== */
{const V={},ASK={},PK={Barbarian:'bar',Paladin:'pal',Necromancer:'nec',Sorcerer:'sor'},tn=()=>performance.now();
const live=()=>!!(p?.st&&!titleOn&&!DEATH&&V[PK[cls]]),on=()=>live()&&!inTown;
window.VFXGOT=d=>{const a=IM(d.img);a.decode().then(()=>{if(ASK[d.n])V[d.n]={im:a,m:d.m}}).catch(()=>{delete ASK[d.n]})};
const want=()=>{const L=[];if(!p?.st||titleOn)return L;L.push(PK[cls]);if(cls=='Sorcerer')for(const k of'fil')if(p.st.bar.includes(k+'hydra')||mins.some(m=>m.al=='hyd'&&m.el==k))L.push('h'+k);return L};
setInterval(()=>{const L=want();if(!L.length)return;for(const k in ASK)if(!L.includes(k)){delete ASK[k];delete V[k]}for(const k of L)if(k&&!ASK[k]){ASK[k]=1;const s=document.createElement('script');s.src='vfx_'+k+'.js';s.onload=()=>s.remove();s.onerror=()=>{s.remove();setTimeout(()=>delete ASK[k],9000)};document.head.append(s)}},600);
/* one frame. W is how wide the widest frame should be in the world */
const meta=n=>V[PK[cls]]?.m[n],draw=(n,i,X,Y,W,rot=0,al=1,fl=1,sy=1)=>{const P=V[PK[cls]],m=P?.m[n],f=m?.f[i];if(!f||al<=0)return;const z=W/m.w;x.save();x.translate(X,Y);if(sy!=1)x.scale(1,sy);if(rot)x.rotate(rot);if(fl<0)x.scale(-1,1);x.globalAlpha=al;x.drawImage(P.im,f[0],f[1],f[2],f[3],f[4]*z,f[5]*z,f[2]*z,f[3]*z);x.restore()},
loop=(n,o=0)=>{const m=meta(n);return m?Math.floor(tn()/m.ms+o)%m.n:0};
const lay=(a,q)=>{const m=meta(a.v);if(!m)return;const F=a.fo,X=F?F.x+(a.dx||0):a.x,Y=F?F.y+(a.dy||0):a.y,u=a.drop?Math.max(0,1-a.t/a.drop):0;draw(a.v,Math.min(m.n-1,Math.floor(q*m.n)),X,Y-u*u*300-(a.head&&F?F.ht*.95:0),a.W,a.rot||0,a.al??1,a.fl||1,a.sy||1)};
OVER.vfx=lay;UNDER.vfxu=lay;
const fxo=(v,X,Y,W,o={})=>{const m=meta(v);if(m)anim(o.under?'vfxu':'vfx',{v,x:X,y:Y,W,d:m.n*m.ms/1000*(o.sp||1),...o})};
/* a rock that falls along its own tail */
OVER.vmet=(a,q)=>{const m=meta('meteor');if(!m)return;const u=1-q*q;draw('meteor',Math.floor(a.t/.06)%m.n,a.x+230*u,a.y-20-330*u,150)};

/* ---- what each skill shows, and which of the old pictures make way ---- */
const C=Math.cos,S=Math.sin,AT=(d,a,h=20)=>[p.x+C(a)*d,p.y-h+S(a)*d*.8],grave=(n,W)=>({h:['grave'],s:{grave:a=>fxo(n,a.x,a.y+4,W,{wait:a.wait||0})}}),curse=(n,W=74)=>({h:['skull'],s:{skull:a=>fxo(n,a.x,a.y,W,{fo:a.e,head:1,sp:1.1})}});
const LOOK={
/* Barbarian */
bcleave:{t:.5,h:['cleave'],go:q=>fxo('cleave',...AT(22,q.a),250,{rot:q.a+1.5708,sp:.5})},
leap:{t:.9,h:['shock','scorch'],go:()=>{const m=p;vLater(.36,null,()=>{fxo('leap',m.x,m.y+14,235,{under:1});fxo('heavy_slam_impact',m.x,m.y+16,170,{sp:.8})})}},
dswing:{t:.6,h:['barbx','slash3'],go:q=>fxo('double_swing',...AT(46,q.a,28),128,{sp:.55,wait:.04,fl:C(q.a)<0?-1:1})},
split:{t:.5,h:[],go:q=>{fxo('earthsplitter',p.x+C(q.a)*20,p.y+12+S(q.a)*16,300,{rot:q.a+.62,sp:.9,under:1});const[X,Y]=AT(200,q.a,-12);fxo('earth_fracture_impact',X,Y,120,{wait:.22})}},
howl:{t:.3,h:['cry','shock'],go:()=>fxo('howl',p.x,p.y+6,330,{sp:.9})},
ishout:{t:.5,h:['iron','ironb'],go:()=>fxo('iron_shout',p.x,p.y-10,190,{fo:p,dy:-10})},
roar:{t:.3,h:['cry','shock'],go:()=>fxo('battle_roar',p.x,p.y-10,330)},
bcall:{t:.4,h:['cry','shock'],go:()=>fxo('bloodcall',p.x,p.y+10,230,{fo:p,dy:10})},
whorn:{t:.4,h:['hornw','hornl'],go:q=>{const a=p.face||0;for(let i=0;i<2;i++)fxo('war_horn',...AT(58+i*52,a,34),96+i*44,{rot:a,wait:i*.14})}},
zerk:{t:.6,h:['mblast','shock'],go:q=>fxo('berserk',p.x,p.y-4,2.1*(155+3*q.r),{wait:.08,sp:.9})},
/* Paladin */
slam:{t:.7,h:['aegis','shock','boom'],go:q=>fxo('aegis_slam',p.x+C(q.a)*58,p.y+12+S(q.a)*46,215,{wait:.1,sp:.8})},
zeal:{t:.9,h:['barbx','slash3'],go:q=>{for(let i=0;i<3;i++)fxo('zeal',...AT(48,q.a,30),118,{rot:q.a+.35,sp:.36,wait:.03+i*.17,sy:i%2?-1:1})}},
charge:{t:1,h:['chl','shock'],go:q=>{}},
cleave:{t:.6,h:['cleave','shock'],go:q=>fxo('holy_cleave',...AT(34,q.a),270,{rot:q.a+.5,sp:.55})},
judge:{t:1.1,h:['boom','shock'],s:{shock:a=>{fxo('sacred_ground_impact',a.x,a.y+6,150)}}},
fist:{t:1.3,h:['hfist','boom','shock','mblast','hfland','scorch'],s:{hfist:a=>fxo('heavens_fist',a.x,a.y+14,175,{wait:.28,drop:.19,sp:1.1}),scorch:a=>fxo('sacred_ground_impact',a.x,a.y+10,230)}},
holy:{t:.3,h:['zray']},ward:{t:.3,h:['shock']},
/* Necromancer */
pnova:{t:.4,h:['pring','pmist'],s:{pring:a=>fxo('poison_nova',a.x,a.y,a.r*2.1,{sy:.8,sp:1.1,under:1})}},
orain:{t:2.4,h:['bfall'],s:{osspath:a=>{for(let i=0;i<3;i++)fxo('ossuary_rain',a.x2+(i-1)*a.r*.55,a.y2+(i%2)*26,a.r*1.15,{wait:.95+i*.12})}}},
cexp:{t:.5,h:['gore'],s:{gore:a=>{fxo('corpse_explosion',a.x,a.y+20,190,{sp:.8})}}},
rskel:{t:.5,...grave('raise_skeleton',104)},smage:{t:.5,...grave('skeleton_mage',100)},golem:{t:.5,...grave('golem',170)},hound:{t:.6,...grave('grave_hound',92)},revive:{t:.5,h:['grave','skull'],s:{grave:a=>fxo('revive',a.x,a.y+6,74)}},
amp:{t:.4,...curse('amplify_damage')},weak:{t:.4,...curse('weaken')},gaze:{t:.4,...curse('hollow_gaze',84)},decrep:{t:.4,...curse('decrepify')},pact:{t:.4,...curse('grave_pact',80)},
/* Sorceress */
fnova:{t:.4,h:['gone','fwave','fnspk','fnsmk','fring'],s:{fnspk:a=>fxo('fire_nova',a.x,a.y,a.r*2.1,{sy:.82,sp:.8})}},
meteor:{t:1.6,h:['meteor','mblast','shock'],s:{meteor:a=>anim('vmet',{x:a.x,y:a.y,wait:-a.t,d:a.d}),mblast:a=>fxo('meteor_impact',a.x,a.y+10,300,{sp:.8})}},
farmor:{t:.3,h:['frost'],go:()=>fxo('frozen_armour',p.x,p.y+16,76,{fo:p,dy:16,al:.72,sp:.9})},
tele:{t:.3,h:['tgo','tland'],s:{tgo:a=>fxo('teleport',a.x,a.y-34,92,{sp:.45}),tland:a=>fxo('teleport',a.x,a.y-34,116,{sp:.6})}},
tstorm:{t:.3,h:['shock']}};
for(const k of'fil')LOOK[k+'hydra']={t:.3,h:['grave']};
const NOW=[],LAST={};
const began=(id,q)=>{LAST[id]=tn();const L=LOOK[id];if(!L)return;NOW.push({L,t:tn()+L.t*1000,x:p.x,y:p.y,X:q.aim?.x??p.x,Y:q.aim?.y??p.y})},
sweep=()=>{const t=tn();while(NOW.length&&NOW[0].t<t-2000)NOW.shift();const n=AN.length;for(let i=0;i<n;i++){const a=AN[i];if(a.vs)continue;a.vs=1;if(a.k[0]=='v')continue;for(const w of NOW){if(w.t<t||!w.L.h.includes(a.k)&&!w.L.s?.[a.k])continue;if(Math.hypot(a.x-w.x,a.y-w.y)>480&&Math.hypot(a.x-w.X,a.y-w.Y)>300)continue;if(w.L.h.includes(a.k))a.vh=1;w.L.s?.[a.k]?.(a);break}}};
for(const id in SKDO){const o=SKDO[id];SKDO[id]=function(q){if(!on())return o.call(SKDO,q);for(const a of AN)a.vs=1;const r=o.call(SKDO,q);if(r!==false){began(id,q);LOOK[id]?.go?.(q);sweep()}return r}}

/* ---- blows ---- */
let HN=0,HT=0;const tap=(n,e,W,o)=>{const t=tn();if(t-HT>240){HT=t;HN=0}if(HN>=4||e.vht>t-260)return;HN++;e.vht=t;fxo(n,e.x,e.y-(e.ht||50)*.4,W,{sp:.6,...o})},since=(id,ms)=>tn()-(LAST[id]||-1e9)<ms;
{const h0=hit;hit=function(e,d){const a=e.hp;h0(e,d);if(!on()||!(e.hp<a))return;if(cls=='Barbarian'){if(p.atkT>0||p.spin>0)tap(window.LCRIT?'crimson_critical_hit':'weapon_hit',e,window.LCRIT?92:72)}else if(cls=='Paladin'){if(p.atkT>0)tap('holy_weapon_hit',e,78,{rot:R()*6})}
else if(cls=='Necromancer'){if(since('bspear',900))tap('bone_spear_hit',e,84);else if(since('pnova',700))tap('poison_impact',e,74)}}}
{let at=0;const s0=SOAK;SOAK=function(v){const k=p?.soak||0,r=s0(v);if(on()&&v>0&&tn()-at>350){if(cls=='Paladin'&&k>0){at=tn();fxo(p.soak>0?'shield_block_impact':'radiant_burst',p.x+(WHO?.e?Math.sign(WHO.e.x-p.x)*26:0),p.y-36,p.soak>0?52:170,{sp:.7})}else if(cls=='Barbarian'&&p.ish>0){at=tn();fxo('armour_block_impact',p.x+(WHO?.e?Math.sign(WHO.e.x-p.x)*18:0),p.y-36,48,{sp:.7})}}return r}}
let RAMP=0,LR=0;
{const d0=update;update=function(dt){d0(dt);if(!on()||!run)return;sweep();
if(cls=='Barbarian'){const r=skRank('ramp');if(r&&p.r>LR+4&&!en.every(e=>e.hp>0))RAMP=tn()+1500;LR=p.r}
if(cls=='Necromancer')for(const m of mins){if(m.al=='rev'&&m.hp<=0&&!m.vd){m.vd=1;fxo('revive_despawn',m.x,m.y+6,84)}if(m.sw>(m.vsw||0)+.1&&m.tg?.hp>0){const e=m.tg,n={skel:['skeleton_warrior_strike',62],golem:['golem_heavy_slam',124],hound:['grave_hound_bite',52]}[m.al];if(n)fxo(n[0],e.x,e.y-(m.al=='golem'?-8:(e.ht||50)*.35),n[1],{wait:.12,sp:.55,fl:e.x<m.x?-1:1})}m.vsw=m.sw||0}}}

/* ---- what flies ---- */
{const s0=shot;shot=function(s){if(!on()||s.art)return s0(s);const X=s.x,Y=s.y-24,a=Math.atan2(s.vy,s.vx),hy=s.big==10;let n,W;
if(cls=='Sorcerer'){if(s.kind=='fire'){n=hy?'fire_hydra_projectile':'fireball';W=hy?66:86}else if(s.kind=='icebolt'){n=hy?'ice_hydra_projectile':'ice_bolt';W=hy?62:80}else if(s.kind=='shard'){n='ice_bolt';W=46}}
else if(cls=='Necromancer'){if(s.kind=='spear'){n='bone_spear';W=118}else if(s.kind=='soulb'){n='skeleton_mage_bolt';W=58}}
else if(cls=='Paladin'&&s.kind=='holy'){n='holy_bolt';W=62}
if(s.kind=='spark'&&cls=='Sorcerer'){glowAt(X,Y+20,24,'#8a7aff',.6);draw('charged_bolt',loop('charged_bolt',s.d*7|0),X,Y+20,66,a);return true}
if(!n||!meta(n))return s0(s);const c={fire:'#ff7a20',icebolt:'#6cc8ff',spear:'#2fc870',soulb:'#40e080',holy:'#ffcf50'}[s.kind];if(c)glowAt(X,Y,W*.42,c,.45);draw(n,loop(n),X,Y,W,a);return true}}
{const f0=flyDraw;flyDraw=function(){if(!on()||cls!='Paladin')return f0();const A=FLY,H=A.filter(b=>b.kind=='hammer');FLY=A.filter(b=>b.kind!='hammer');try{f0()}finally{FLY=A}for(const b of H){const al=Math.min(1,(2.1-b.go)*3);x.fillStyle='#0006';x.beginPath();x.ellipse(b.x,b.y+8,18,6,0,0,7);x.fill();glowAt(b.x,b.y-22,34,'#ffc83c',al*.4);draw('blessed_hammer',loop('blessed_hammer',Math.round(b.a*3)),b.x,b.y-22,54,b.T*9,al)}}}

/* ---- pictures that stay: fire, bone, ice, hydras ---- */
{const a0=allyDraw;allyDraw=function(m){if(!on())return a0(m);const al=m.al,A=m.age,t=tn();
if(al=='fw'&&cls=='Sorcerer'){if(A<=0)return;const g=Math.min(1,A*4,m.t*1.8);glowAt(m.x,m.y-10,42,'#ff6a1a',.32*g);draw('fire_wall',loop('fire_wall',Math.round(m.s*5)),m.x,m.y+10,74*(.6+.4*g),0,g,m.s*10%2<1?-1:1);return}
if(al=='bw'&&cls=='Necromancer'){if(A<=0)return;const g=Math.min(1,m.t*3),i=m.t<.45?Math.max(0,Math.floor(m.t/.45*8)):Math.min(11,Math.floor(A/.045)),j=m.hurt>0?S(t/14)*2:0;x.fillStyle='#0007';x.beginPath();x.ellipse(m.x,m.y+6,24,8,0,0,7);x.fill();draw('bone_wall',i,m.x+j,m.y+10,62,0,g*(.6+.4*Math.max(0,m.hp/m.max)),m.s*10%2<1?-1:1);return}
if(al=='orb'&&cls=='Sorcerer'){const g=Math.min(1,A*6+.2),Y=m.y-28;x.fillStyle='#0006';x.beginPath();x.ellipse(m.x,m.y+8,24,9,0,0,7);x.fill();glowAt(m.x,Y,66,'#4aa8ff',.5*g);draw('frozen_orb',loop('frozen_orb'),m.x,Y,108*g,t/420);return}
if(al=='bz'&&cls=='Sorcerer'){const g=Math.min(1,A*3,m.t*1.6);a0(m);for(let i=0;i<3;i++)draw('blizzard',loop('blizzard',i*4),m.x+(i-1)*m.rad*.58,m.y+(i%2?-.28:.24)*m.rad,m.rad*.95,0,.45*g,i%2?-1:1);return}
if(al=='hyd'&&V['h'+m.el]){const P=V['h'+m.el],g=Math.min(1,A*2)*Math.min(1,m.t*2.6),a=easeTo(m,'hd',m.dir??1.57,5),r=((2-Math.round(a/.7854))%8+8)%8,i=m.sw>0?Math.min(11,Math.floor((1-m.sw/.46)*12)):Math.floor(t/120+m.x)%12,f=P.m[(m.sw>0?'a':'s')+r]?.f[i];if(!f)return a0(m);const z=1.02,Y=m.y+14;glowAt(m.x,m.y-24,62,{f:'#ff6a1a',i:'#4aa8ff',l:'#8a6aff'}[m.el],.3*g);x.fillStyle='#0006';x.beginPath();x.ellipse(m.x,m.y+8,36,13,0,0,7);x.fill();x.save();if(g<1){x.beginPath();x.rect(m.x-130,m.y-240,260,256);x.clip()}x.drawImage(P.im,f[0],f[1],f[2],f[3],m.x+f[4]*z,Y+f[5]*z+(1-g)*130,f[2]*z,f[3]*z);x.restore();return}
return a0(m)}}
{const g0=holyGround;holyGround=function(z){if(!on()||cls!='Paladin')return g0(z);const b=z.zb||(z.zb=tn()),e=Math.min(1,(tn()-b)/300),al=Math.min(1,z.t*1.6)*e;glowAt(z.x,z.y,z.r,'#ffc83c',.16*al);draw('consecrate',loop('consecrate'),z.x,z.y,z.r*2.05*(.5+.5*e),0,al,1,1.35)}}
/* the sword of Judgment, as long as it stands. It is drawn twice, the second time as light */
window.JUDGPIC=(X,Y)=>{if(!on()||cls!='Paladin'||!meta('judgment'))return false;draw('judgment',3+Math.round(2.5+2.5*S(tn()/420)),X,Y+4,98,0,x.globalAlpha);return true};
{const r0=auraRing,N={light:'holy_light_aura',fire:'holy_fire_aura',cold:'holy_cold_aura',might:'might_aura',retri:'retribution_aura'};auraRing=function(A){const n=N[A];if(!on()||!meta(n))return r0(A);draw(n,loop(n),p.x,p.y+12,152,0,.9,1,A=='might'?.55:1)}}
{const w0=window.TORN;window.TORN=function(X,Y,z,f,al=1,sp){if(!on()||cls!='Barbarian')return w0(X,Y,z,f,al,sp);if(al<1)return true;draw('whirlwind',Math.floor(tn()/38)%12,X,Y-26,205,0,.95);return true}}
{const h0=hero;hero=function(H){if(!on())return h0(H);if(cls=='Barbarian'&&!(p.dying>0)&&!(p.spin>0)){const f=p.r/100;/* one at a time, or he could not be seen */if(p.unst)draw('unstoppable',loop('unstoppable'),p.x,p.y+10,128,0,.5,1,.5);else if(RAMP>tn()&&(p.mv||joy))draw('rampage',loop('rampage'),p.x-C(p.face||0)*30,p.y-20-S(p.face||0)*22,104,p.face||0,.5);else if(skRank('frenz')&&f>=.5)draw('frenzy',loop('frenzy'),p.x,p.y+10,122,0,.3+.4*f,1,.5);else if(skRank('blust')&&f>=.6)draw('bloodlust',loop('bloodlust'),p.x,p.y+10,108,0,.2,1,.45)}
if(cls=='Paladin'&&p.chg){const a=p.chg.a;draw('charge',loop('charge'),p.x-C(a)*26,p.y-24-S(a)*22,175,a,.9)}
if(cls=='Paladin'&&p.soak>0&&!(p.dying>0)){const s=p.soak,g=Math.min(1,(tn()-p.soakAt)/200),e=p.soakT<1.2?.6+.4*S(tn()/60):1;p.soak=0;try{h0(H)}finally{p.soak=s}glowAt(p.x,p.y-H*.4,H*.7,'#ffd860',.2*e);draw('divine_shield',loop('divine_shield'),p.x,p.y-H*.3,H*1.12*g,0,e*(.55+.4*s/p.soakMax));return}
h0(H)}}

/* ---- where things burst ---- */
const swap=(k,f)=>{const o=OVER[k];OVER[k]=(a,q)=>on()&&f(a,q)||o?.(a,q)},fr=(n,q,X,Y,W,...r)=>{const m=meta(n);if(!m)return false;draw(n,Math.min(m.n-1,Math.floor(q*m.n)),X,Y,W,...r);return true};
swap('boom',(a,q)=>{if(cls=='Sorcerer'){if(since('cbolt',2400)&&a.pal!='fire')return fr('lightning_impact',q,a.x,a.y,Math.min(120,a.w));if(a.pal=='ice')return a.w==150?fr('frozen_orb_shatter',q,a.x,a.y,210):a.w<150&&fr('ice_impact',q,a.x,a.y,Math.min(130,a.w*1.1))}if(cls=='Paladin'&&a.pal=='holy'&&a.w<140)return fr('holy_bolt_impact',q,a.x,a.y,a.w)});
swap('fbhit',(a,q)=>cls=='Sorcerer'&&fr('fire_impact',q,a.x,a.y,130));
swap('sbolt',(a,q)=>cls=='Sorcerer'&&(glowAt(a.x2,a.y2,70,'#7a8cff',.5*(1-q)),fr('thunderstorm',.1+q*.88,a.x2,a.y2+8,128)));
const seg=(a,q)=>{const m=meta('chain_lightning'),P=V.sor;if(!m||cls!='Sorcerer')return false;const f=m.f[Math.min(m.n-1,1+Math.floor(q*9))];if(!f)return true;const dx=a.x2-a.x,dy=a.y2-a.y,l=Math.hypot(dx,dy)||1;x.save();x.translate(a.x,a.y);x.rotate(Math.atan2(dy,dx));x.globalCompositeOperation='lighter';x.globalAlpha=Math.min(1,(1-q)*2.5);const h=Math.max(20,Math.min(48,l*.3));for(let i=0;i<2;i++)x.drawImage(P.im,f[0],f[1],f[2],f[3],-4,-h/2,l+8,h);x.restore();glowAt(a.x2,a.y2,34,'#8a9aff',(1-q)*.6);return true};swap('clight',seg);swap('zap',(a,q)=>seg(a,q));
window.VFXT={V,LOOK,fxo}}
