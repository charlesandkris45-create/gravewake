
/* =====================================================================
   BUILD 73: the four great ones who still had no curse of their own get
   one. Who lays which, and how often, stands in DEBBY (b43.js)
   Grave Warden: grave rot, healing halved · Silith: webbed, slowed, and
   held if she keeps hitting · Ignar: burning · the Maw: armor broken
   ===================================================================== */
Object.assign(DEB,{rot:{d:6,c:'#a8c070',n:'Grave rot'},snare:{d:4,c:'#d8d0e8',n:'Webbed'},burn:{d:4,c:'#ff8a3a',n:'Burning'}});
Object.assign(FXPIC,{rot:SKIC.decrep,snare:FXPIC.web,burn:SKIC.fire});
FXS.splice(FXS.length-1,0,['rot','Grave rot, healing halved',()=>p.deb?.rot?.t,0,1],['snare','Webbed',()=>p.deb?.snare?.t,0,1],['burn','Burning',()=>p.deb?.burn?.t,0,1]);
{const m0=mod;mod=k=>m0(k)-(k=='spd'&&debOn('snare')?35:0);
const s0=SOAK;SOAK=function(v){const w=WHO,e=w?.e||w?.by,on=debOn('snare'),r=s0(v),t=performance.now();if(on&&e?.type=='silith'&&!w.pool&&r>0){const q=p.deb.snare;if(!(q.at>t-450)){q.at=t;q.n=(q.n||0)+1;if(q.n>=2){q.t=0;q.n=0;p.root=Math.max(p.root||0,1);p.webbed=1;fx.push({x:p.x,y:p.y-78,txt:'Held fast',c:'#d8d0e8',t:1})}}}return r};
/* grave rot takes half of every healing, wherever it comes from; burning works like poison: a little at a time, and never the last blow */
let hp1=0,on1=0,of1=null;const half=()=>{if(debOn('rot')&&on1&&of1==p&&p.hp>hp1)p.hp=hp1+(p.hp-hp1)*.5};const u0=update;update=function(dt){if(!p||inTown||p.dying>0){on1=0;return u0(dt)}half();hp1=p.hp;u0(dt);if(!p||inTown||p.dying>0||p.hp<=0){on1=0;return}half();hp1=p.hp;on1=debOn('rot');of1=p;
const q=p.deb?.burn;if(!debOn('snare')&&p.deb?.snare)p.deb.snare.n=0;if(run&&q?.t>0&&!HEAVEN){q.k=(q.k||0)-dt;if(q.k<=0){q.k=.5;const d=Math.min(maxHp()*(.004+.007*Math.max(0,Math.min(1,(p.lv-5)/30)))*RESF(),p.hp-1);if(d>0){p.hp-=d;hp1=p.hp;fx.push({x:p.x+R()*16-8,y:p.y-60,txt:Math.max(1,Math.round(d)),c:'#ff9a4a',t:.5})}}}};
/* a small mark over his head for each one that is on him, and flames while he burns */
const IC={},h0=hero;hero=function(H){if(inTown||!p?.deb||p.dying>0)return h0(H);const L=Object.keys(DEB).filter(debOn);if(debOn('burn')&&SKX){h0(H);const g=Math.min(1,p.deb.burn.t*2);for(let i=0;i<4;i++)flamePic(p.x-15+i*10,p.y+10-(i%2)*9,30+i%3*7,i*2.7+1,.8*g)}else h0(H);if(!L.length)return;const s=19,y=p.y-H*1.18-s;L.forEach((k,i)=>{const im=IC[k]||(IC[k]=IM(FXPIC[k])),X=p.x+(i-(L.length-1)/2)*(s+4),a=Math.min(1,p.deb[k].t*2);if(!im.width)return;x.save();x.globalAlpha=a;x.beginPath();x.arc(X,y,s/2,0,7);x.fillStyle='#0b0708';x.fill();x.save();x.clip();x.drawImage(im,X-s/2,y-s/2,s,s);x.restore();x.lineWidth=1.8;x.strokeStyle=DEB[k].c;x.stroke();x.restore()})}}

