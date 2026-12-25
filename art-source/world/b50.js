/* =====================================================================
   BUILD 50: the town folk made like the heroes, a road into the Gloomwood
   instead of a gate, a picture that stays still, and places with names
   ===================================================================== */
/* ---- nothing bends the picture any more ---- */
tilt=()=>{};unTilt=(X,Y)=>[X,Y];
/* ---- the same people, better made ---- */
{const f0=folkFig;folkFig=function(f){const T=FG.town1;if(!FGI.town1.width||!T[f.k+'_idle'])return f0(f);if(!townSees(f.x,f.y-40,90))return;
if(f.k=='alch'){const t=performance.now(),a=Math.hypot(p.x-f.x,p.y-f.y)<150?Math.atan2(p.y-f.y,p.x-f.x):1.45+Math.sin(t/2600)*.75;if(f.sa==null)f.sa=a;const d=((a-f.sa+Math.PI)%6.28319+6.28319)%6.28319-Math.PI;f.sa+=d*.12;figure('town1',T.alch_idle[Math.floor(t/420)%4][sideOf(f.sa,8)],f.x,f.y,.8,1,.36);return}
const a=FG.folk,b=FGI.folk;FG.folk=T;FGI.folk=FGI.town1;x.save();x.translate(f.x,f.y);x.scale(.77,.77);x.translate(-f.x,-f.y);try{f0(f)}finally{x.restore();FG.folk=a;FGI.folk=b}}}
/* ---- out of town on foot: the road runs east between the lanterns, then north into the trees ---- */
{const W=[[200,380],[300,310],[560,285],[900,290],[1128,424],[1142,560],[1150,664],[1212,690],[1290,664],[1400,602],[1540,590],[1660,574],[1736,520],[1792,430],[1812,330],[1816,215],[1916,215],[1912,370],[1884,480],[1826,590],[1730,660],[1600,682],[1552,712],[1552,884],[1370,880],[1240,838],[1120,820],[1100,880],[900,945],[560,985],[340,925],[290,800],[290,745],[90,560],[90,420]];WALK.splice(0,WALK.length,...W);
const gone=[[1118,512],[1118,655],[1222,640],[1262,540],[1380,540],[1384,690]];for(let i=BLOCK.length-1;i>=0;i--)if(gone.some(g=>g[0]==BLOCK[i][0]&&g[1]==BLOCK[i][1]))BLOCK.splice(i,1);BLOCK.push([1424,700,1532,806],[1226,744,1300,776],[1332,724,1420,756])}
SPOTS[4][0]=-999;SPOTS[4][1]=-999;SPOTS[4][2]='Into the Gloomwood';NPC[4]=[-999,-999];SPOTS.find(s=>s[2]=='Open the test gate')[1]=836;
{const w0=walkHome;walkHome=function(note,at){return w0(note,at&&at[0]==1322?[1862,330]:at)}}
{const u0=update;update=function(dt){u0(dt);if(p&&inTown&&run&&!moving&&p.y<262&&p.x>1780)goZone(1)}}
{const f0=townFx;townFx=function(){f0();const t=performance.now();for(const[X,Y]of TROAD.lamps)if(townSees(X,Y,150))glowAt(X+18,Y-48,96,'#ffb04a',.24+.04*Math.sin(t/260+X));if(townSees(1864,250,300)){for(let i=0;i<14;i++){const u=(t/6200+i/14)%1,X=1740+(i*97%250)+Math.sin(t/1100+i*2)*22,Y=600-(i*61%330)-u*60;x.globalAlpha=Math.sin(u*3.14)*.8;x.fillStyle='#d8ff8a';x.fillRect(Math.round(X),Math.round(Y),2,2)}x.globalAlpha=1;if(Math.hypot(p.x-1862,p.y-300)<260)sayAt('To the Gloomwood',1864,238)}}}
/* ---- every place has a name ---- */
const ZNAME=['The Lantern Road','The Hollow Oak','Dog\u2019s Crossing','The Drowned Stand','The Captain\u2019s Clearing','The Broken Doors','The Long Nave','The Choir of Ash','The Candle Vaults','The Skull Throne','The Back Gate','Widow\u2019s Row','The Open Plots','The Warden\u2019s Watch','The Bone Stair','The Stacked Halls','The Bell Crypt','The Silent Loom','The Weaver\u2019s Web','The Split Mountain','Cinder Street','The Merchant\u2019s Ruin','Ashfall Square','The Herald\u2019s Steps','The Forge Gate','Edric\u2019s Hall','The Spade Works','The Burning Caldera','The Cold Shaft','The Singing Dark','Miner\u2019s Rest','The Broodmother\u2019s Hollow','The Chorus','The Frozen Seam','The Frozen Star','The Last Ladder','The Watching Wall','The Drowned Chapel','The Bile Pit','The Thousand Lids','The Narrow Way','The Open Eye','The Red Shore','The Field of Hooks','The Second Burial','The Ember Toll','The Last Door','The Last Grave'];
function zoneN(w){return ZNAME[w-1]||areaTitle(Math.max(1,Math.min(LASTW,w)))}
