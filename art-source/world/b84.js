/* =====================================================================
   BUILD 104: Zeal plants his feet, Ice Bolt freezes what outlives it, a war horn that does not shake, the limits of every stat, no test doorway
   ===================================================================== */
{const u0=update;update=function(dt){if(p?.halt>0)p.halt-=dt;u0(dt)}}
/* Zeal: he stops to swing. Walking on is only possible once the first blows are in */
{const c0=SKDO.zeal,stop=()=>{if(p&&!inTown)p.halt=.5};if(c0)SKDO.zeal=function(q){const r=c0.call(SKDO,q);if(r!==false)stop();return r};else{const s0=skDo;skDo=function(id,...a){const r=s0(id,...a);if(id=='zeal'&&r!==false)stop();return r}}}
{const r0=roll;roll=function(){if(p)p.halt=0;return r0()}}
/* Ice Bolt: every hit bites deeper, and whoever is strong enough to outlive them freezes solid for two seconds */
{const h0=hit;hit=function(e,d){const ib=CUR?.ibn,a=e.hp;h0(e,d);if(!ib||!(e.hp>0)||!(e.hp<a)||e.inv>0||e.icF>0||e.icW>0)return;
const t=performance.now(),N=e.b?10:e.elite?7:5;if(!(e.icT>t))e.icN=0;e.icT=t+4000;e.icN++;
if(e.icN>=N){e.icN=0;e.icF=2;if(e.b)e.icW=10;e.cold=0;FROSTA({x:e.x,y:e.y+e.s*.6,r:Math.max(46,e.ht*.6),d:.7});snd('icehit',{v:1,o:e});return}
const k=Math.min(.75,(e.coldBy||.3)*(e.b?.5:1)+.4*e.icN/N*(e.b?.6:1));e.cold=t+2500;e.coldBy=Math.max(e.coldBy||0,k)}}
{const u0=update;update=function(dt){if(run&&p&&!inTown)for(const e of en){if(e.icF>0){e.icF-=dt;e.frz=Math.max(e.frz||0,Math.min(.4,e.icF+dt))}else if(e.icW>0)e.icW-=dt}u0(dt)}}
/* the war horn: one horn, not two on top of each other, and the ground keeps still */
{const s0=shout;shout=function(k){if(k!='horn')s0(k)};const c0=SKDO.whorn;SKDO.whorn=function(q){const k=p.shake||0,r=c0.call(SKDO,q);p.shake=k;return r}}
/* the doorway to the test room is gone from Hollowmere; the gear menu and the test chest still lead there */
{const i=SPOTS.findIndex(s=>s[2]=='Open the test gate');if(i>=0){SPOTS[i][0]=SPOTS[i][1]=-999;const n=NPC.findIndex(q=>q[0]==1467&&q[1]==765);if(n>=0)NPC[n]=[-999,-999]}
const b=BLOCK.findIndex(q=>q[0]==1424&&q[1]==700);if(b>=0)BLOCK[b]=[1436,784,1520,806]}
/* ---- how high every stat can go ---- */
function capRows(){const A=Object.fromEntries(statsWith(p.eq).map(([n,v,u=''])=>[n,v+u])),ar=HISARMOR(),f=v=>+(+v).toFixed(1),N='No limit';return[
['Damage',A.Damage,N,'Grows with your level, weapon, gloves and bonuses.'],
['Crit chance',A['Crit chance'],'100%','A critical hit does double damage.'],
['Burn a second',A['Burn a second'],N,'Fire damage your hits leave behind.'],
['Faster cooldowns',A['Faster cooldowns'],'50%','More than 50% does nothing.'],
['Max health',A['Max health'],N,''],
['Armor',A.Armor,N,`You block ${f(ar/(60+ar)*100)}% of each blow. 60 armor blocks 50%, 180 blocks 75%, 540 blocks 90%. It never reaches 100%.`],
['Magic resist',A['Magic resist'],'60%','More than 60% does nothing.'],
['Life on hit',A['Life on hit'],N,''],['Health a second',A['Health a second'],N,''],
['Move speed',A['Move speed'],N,'Boots alone give up to 15%. Bonuses on items add to that.'],
['Gold found',A['Gold found'],N,'']]}
function capsScreen(back){const add=screen(''),m=$('menu'),close=()=>{m.style.display='none';run=1};add('\u2715',close);m.lastChild.className='x';const d=document.createElement('div');d.className='sheet caps';
d.innerHTML=`<div class="who2"><h1>Stat limits</h1><p>How high each stat can go, and where yours is now. Gold means you are at the limit.</p></div><div><table><thead><tr><th>Stat</th><th>Yours</th><th>Limit</th></tr></thead><tbody>${capRows().map(([n,v,c,t])=>{const full=c!='No limit'&&parseFloat(v)>=parseFloat(c);return`<tr><td>${n}${t?`<small>${t}</small>`:''}</td><td><b${full?' style="color:#ffd34d"':''}>${v}</b></td><td>${c}</td></tr>`}).join('')}</tbody></table></div>`;m.append(d);
const L=d.firstChild,B=(t,f)=>{const b=document.createElement('button');b.textContent=t;b.onclick=f;L.append(b)};B('Back to stats',()=>statsScreen(back))}
{const s0=statsScreen;statsScreen=function(back){s0(back);const L=document.querySelector('#menu .sheet .who2');if(!L)return;const b=document.createElement('button');b.textContent='Stat limits';b.onclick=()=>capsScreen(back);L.insertBefore(b,L.querySelector('button'))}}
/* Meteor Storm: every star that lands goes off like a shell (its blast had changed its name, and the sound never heard of it) */
ANS.mblast=a=>STORM&&a.pal=='fire'&&snd('rock'+(1+(Math.random()*3|0)),{v:1.05,gap:110,o:a,r:.12});
