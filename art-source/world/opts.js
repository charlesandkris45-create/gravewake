
/* =====================================================================
   OPTIONS: sound, screen, map, fighting and buttons, kept on this phone
   ===================================================================== */
var OPTDEF={all:100,music:70,sfx:70,voice:70,amb:50,pic:'auto',fps:60,bright:100,shake:1,motes:1,count:0,map:1,mapa:90,maps:100,dmg:2,bars:'std',names:'rare',pick:0,pot:0,vib:0,size:100,see:100,left:0},OPT={...OPTDEF},OPTON=false,OUTK='',BUS=null,OPTTAB='sound';
try{const o=JSON.parse(localStorage.getItem('gw_opts')||'{}');for(const k in OPTDEF)if(typeof o[k]==typeof OPTDEF[k])OPT[k]=o[k]}catch(e){}
const optSave=()=>{try{localStorage.setItem('gw_opts',JSON.stringify(OPT))}catch(e){}};
/* ---- each kind of sound has its own tap ---- */
function outBus(k=OUTK||'sfx'){if(!BUS){BUS={};for(const n of['music','sfx','voice','amb']){BUS[n]=AC.createGain();BUS[n].connect(master)}optSound()}return BUS[k]}
function optSound(){if(!AC||!BUS)return;const t=AC.currentTime,set=(g,v)=>g.gain.setTargetAtTime(v,t,.02);for(const k in BUS)set(BUS[k],OPT[k]/OPTDEF[k]);master.gain.cancelScheduledValues(t);master.gain.value=muted?0:.9*OPT.all/100}
{const m0=music;music=function(){OUTK='music';try{m0()}finally{OUTK=''}}}
{const s0=sfx,CRY={hurt:1,die:1,roar:1};let vt=0;sfx=function(n){if(OPT.vib&&(n=='hurt'||n=='legend')&&performance.now()-vt>220){vt=performance.now();try{navigator.vibrate?.(n=='hurt'?28:[40,50,70])}catch(e){}}OUTK=CRY[n]?'voice':'sfx';try{s0(n)}finally{OUTK=''}}}
/* ---- what the game asks before it draws or picks up ---- */
function numOn(f){return OPT.dmg==2||typeof f.txt!='number'&&!/^\d+!?$/.test(f.txt)||OPT.dmg==1&&!!f.big}
function barOn(e,u){return!!e.b||OPT.bars=='all'||OPT.bars=='std'&&(!e.idle||u<1)||OPT.bars=='hurt'&&u<1}
function nameOn(i,r){return OPT.names=='all'||OPT.names=='rare'&&r>1}
function wantIt(d){return d.pot!=null||!!d.ch||!!d.mine||d.rar>=OPT.pick}
{const m0=motes;motes=function(){if(OPT.motes)m0()}}
{const m0=dmap;dmap=function(){if(OPT.map)m0()}}
{const u0=update;let at=0;update=function(dt){u0(dt);if(OPT.pot&&p&&run&&!inTown&&!(p.dying>0)&&p.hp>0&&p.hp<maxHp()*.35&&p.pots[0]>0&&performance.now()-at>1200){at=performance.now();drink(0)}}}
/* frames a second, in the corner */
const fpsBox=document.createElement('div');fpsBox.id='fps';document.body.append(fpsBox);{const d0=draw;let n=0,at=0;draw=function(){d0();if(!OPT.count)return;n++;const t=performance.now();if(t-at>500){fpsBox.textContent=Math.round(n*1000/(t-at))+' fps';at=t;n=0}}}
/* ---- the buttons: how big, how solid, which hand ---- */
function optLayout(){for(const id of['pots','skills','roll','atkBtn','tpBtn','auraBtn','setBtn']){const b=$(id);if(!b)continue;b.style.left=b.style.right='';const c=getComputedStyle(b),R0=parseFloat(c.right)||0,B0=parseFloat(c.bottom)||0;if(OPT.left){b.style.left=R0+'px';b.style.right='auto'}b.style.scale=OPT.size==100?'':OPT.size/100;b.style.transformOrigin=OPT.size==100?'':`${OPT.left?-R0+'px':`calc(100% + ${R0}px)`} calc(100% + ${B0}px)`;b.style.filter=OPT.see<100?`opacity(${OPT.see/100})`:''}
const bg=$('bagBtn');bg.style.filter=OPT.see<100?`opacity(${OPT.see/100})`:'';sndBtn.style.left=OPT.left?'auto':'calc(8px + env(safe-area-inset-left))';sndBtn.style.right=OPT.left?'calc(8px + env(safe-area-inset-right))':'auto'}
function optApply(){optSound();cv.style.filter=OPT.bright==100?'':`brightness(${OPT.bright/100})`;fpsBox.style.display=OPT.count?'block':'none';optLayout()}
addEventListener('resize',()=>setTimeout(optLayout,60));
/* ---- the screen itself ---- */
const OPTS=[
['sound','Sound',[['mute','Sound','On or off, all at once','sw'],['all','Overall volume','','sl',0,100],['music','Music','','sl',0,100],['sfx','Sound effects','Swings, spells, loot and drinks','sl',0,100],['voice','Cries and roars','You, the monsters and war cries','sl',0,100],['amb','Background sounds','Wind, fire, crows, bells and the rest','sl',0,100]]],
['screen','Screen',[['pic','Sharpness','Fast is easiest on the phone','ch',[['auto','Auto'],['sharp','Sharp'],['fast','Fast']]],['fps','Frames a second','30 saves battery','ch',[[60,'Full'],[30,'30']]],['bright','Brightness','','sl',60,150],['shake','Screen shake','When something big lands','sw'],['motes','Floating lights','Fireflies and dust in the air','sw'],['count','Show frames a second','Handy if it ever lags','sw']]],
['map','Mini map',[['map','Mini map','','sw'],['mapa','How solid it is','Lower is more see-through','sl',10,100],['maps','Size','','sl',60,130],['','','','map']]],
['fight','Fighting',[['dmg','Damage numbers','','ch',[[2,'All'],[1,'Crits only'],[0,'None']]],['bars','Monster health bars','Bosses always show theirs','ch',[['all','Always'],['std','In a fight'],['hurt','When hurt'],['off','Never']]],['names','Names on dropped items','','ch',[['all','All'],['rare','Rare and up'],['off','None']]],['pick','Pick up','Charms and potions are always picked up','ch',[[0,'Everything'],[1,'Magic and up'],[2,'Rare and up']]],['pot','Drink by itself','Uses a health potion when you drop under a third','sw'],['vib','Buzz when hit','If your phone can','sw']]],
['btn','Buttons',[['size','Button size','','sl',75,130],['see','How solid they are','Lower is more see-through','sl',25,100],['left','Left-handed','Puts the buttons on the left side','sw']]]];
const optBox=document.createElement('div');optBox.id='opts';optBox.className='screen win v-opts';document.body.append(optBox);let optWas=0;
const optGet=k=>k=='mute'?!muted:OPT[k],optSet=(k,v)=>{if(k=='mute'){muted=!v;audio();try{localStorage.setItem('gw_mute',muted?'1':'0')}catch(e){}}else OPT[k]=v;optSave();optApply()};
function optOpen(){if(OPTON||typeof moving!='undefined'&&moving)return;OPTON=true;optWas=run;run=0;joy=null;keys={};MOUSE.down=false;audio();optBox.style.display='flex';optDraw()}
function optClose(){if(!OPTON)return;OPTON=false;optBox.style.display='none';if(optWas&&p)run=1;optSave()}
function optHear(k){if(muted||!AC)return;if(k=='sfx'||k=='all')sfx('hit');else if(k=='voice')sfx(SFX.roar?'roar':'hurt');else if(k=='amb'&&AMB.key){const L=PLACE[AMB.key][1];SND[L[0][0]]()}}
function optDraw(){const E=(q,t,c,h,f)=>{const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;if(f)e.onclick=f;q.append(e);return e};optBox.innerHTML='';E(optBox,'button','x','',optClose).setAttribute('aria-label','Close');E(optBox,'div','wtitle','<b>Options</b>');const B=E(optBox,'div','wbody'),L=E(B,'div','otabs'),R0=E(B,'div','orows');
for(const[k,n]of OPTS)E(L,'button',k==OPTTAB?'on':'',n,()=>{OPTTAB=k;optDraw()});E(L,'button','oreset','Reset all',function(){if(!this.sure){this.sure=1;this.textContent='Tap again';return}Object.assign(OPT,OPTDEF);muted=false;try{localStorage.setItem('gw_mute','0')}catch(e){}optSave();optApply();optDraw()});
for(const[k,n,d,ty,a,b]of OPTS.find(o=>o[0]==OPTTAB)[2]){if(ty=='map'){const c=E(R0,'canvas','omap');c.width=360;c.height=150;c.id='omap';optMap();continue}
const r=E(R0,'div','orow '+ty);E(r,'div','on1',`<b>${n}</b>${d?`<small>${d}</small>`:''}`);
if(ty=='sl'){const i=E(r,'input'),o=E(r,'output','',OPT[k]);i.type='range';i.min=a;i.max=b;i.step=5;i.value=OPT[k];i.setAttribute('aria-label',n);const fill=()=>i.style.setProperty('--f',(i.value-a)/(b-a)*100+'%');fill();i.oninput=()=>{o.textContent=i.value;fill();optSet(k,+i.value);if(OPTTAB=='map')optMap()};i.onchange=()=>optHear(k)}
else if(ty=='sw'){const v=!!optGet(k),s=E(r,'button','osw'+(v?' on':''),`<i></i><span>${v?'On':'Off'}</span>`,()=>{optSet(k,k=='mute'?!v:v?0:1);if(k=='vib'&&!v)try{navigator.vibrate?.(60)}catch(e){}optDraw()});s.setAttribute('role','switch');s.setAttribute('aria-checked',v);s.setAttribute('aria-label',n)}
else{const g=E(r,'div','och');for(const[v,t]of a)E(g,'button',OPT[k]===v?'on':'',t,()=>{optSet(k,v);optDraw()})}}}
/* a look at the map as it will be */
function optMap(){const c=$('omap');if(!c)return;const g=c.getContext('2d'),W=c.width,H=c.height;g.globalAlpha=1;for(let y=0;y<H;y+=30)for(let q=0;q<W;q+=60){g.fillStyle=(q/60+y/30)%2?'#3b3440':'#332c38';g.fillRect(q+(y/30%2)*30-30,y,59,29)}if(!OPT.map)return;const k=OPT.maps/100*1.35,w=164*k*.7,h=114*k*.7,X=W-w-10,Y=8;g.globalAlpha=OPT.mapa/100;g.fillStyle='#0003';g.fillRect(X-4,Y-4,w+8,h+8);{g.fillStyle='#b4a6c888';g.strokeStyle='#f0c468';g.lineWidth=2;for(const[a,b,d,e]of[[.05,.55,.3,.35],[.4,.1,.25,.3],[.7,.5,.25,.4]]){g.fillRect(X+a*w,Y+b*h,d*w,e*h);g.strokeRect(X+a*w,Y+b*h,d*w,e*h)}}g.fillStyle='#ff4a58';for(const[a,b]of[[.5,.2],[.55,.3],[.8,.7]])g.fillRect(X+a*w,Y+b*h,4,4);g.fillStyle='#fff';g.beginPath();g.arc(X+w*.2,Y+h*.7,5,0,7);g.fill();g.globalAlpha=1}
/* the gear in the corner opens it, and it works everywhere the sound button did */
sndBtn.innerHTML='<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path fill="#e8c890" stroke="#1a1008" stroke-width=".8" d="M10.3 1.5h3.4l.5 3 1.9.8 2.5-1.8 2.4 2.4-1.8 2.5.8 1.9 3 .5v3.4l-3 .5-.8 1.9 1.8 2.5-2.4 2.4-2.5-1.8-1.9.8-.5 3h-3.4l-.5-3-1.9-.8-2.5 1.8-2.4-2.4 1.8-2.5-.8-1.9-3-.5v-3.4l3-.5.8-1.9-1.8-2.5 2.4-2.4 2.5 1.8 1.9-.8z"/><circle cx="12" cy="12" r="3.7" fill="#1a1412"/></svg>';sndBtn.style.padding='6px 8px';sndBtn.style.lineHeight='0';sndBtn.setAttribute('aria-label','Options');sndBtn.onclick=optOpen;
addEventListener('keydown',e=>{if(!OPTON){if(e.key.toLowerCase()=='o'&&e.target.tagName!='INPUT'&&!e.repeat&&$('menu').style.display!='block')optOpen();return}if(e.key=='Escape')optClose();e.stopImmediatePropagation()},true);
{const s0=start;start=function(n){s0(n);setTimeout(optLayout,50)}}
optApply();
