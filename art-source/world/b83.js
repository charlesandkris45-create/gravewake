
/* =====================================================================
   BUILD 102: the Gloomwood is one open stretch of country instead of
   clearings joined by tunnels. All four parts of it are laid out together
   as one piece of land, eighty cells wide and two hundred and twenty eight
   long, so there is no gate and no corridor between them. Trees stand in
   copses you walk round on any side, a river runs across the middle with
   three bridges, and there are places to find (pictures: art-source/world/gloom)
   ===================================================================== */
/* his own two sheets (art-source/world/tiles): trees, rocks, ruins and ground */
let TILG=null;const HISK={gw_well:'t_well',gw_sign:'t_sign',gw_fe0:'t_fence',gw_fe1:'t_fence',gw_fire:'t_fire',gw_arch0:'t_arch0',gw_arch1:'t_arch1',gw_ruin:'t_ruin',gw_rubble:'t_rubble',gw_barn:'t_barn',gw_hay:'t_hay'};
window.HISTILES=d=>{const im=IM(d.p),G=Object.entries(d.g).map(([k,u])=>[k,IM(u)]);Promise.all([im,...G.map(g=>g[1])].map(i=>i.decode())).then(()=>{im.zk=1;const T={};for(const[k,i]of G){const c=document.createElement('canvas');c.width=i.width;c.height=i.height;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(i,0,0);T[k]={w:c.width,h:c.height,d:g.getImageData(0,0,c.width,c.height).data}}for(const k in d.m)SCN[k]=[im,d.m[k]];for(const k in HISK){SCN[k]=[im,d.m[HISK[k]]];delete PSH[k]}TILG={g0:T.grass,g1:T.moss,cl:T.grass,cl1:T.moss,dirt:T.dirt,cob:T.cobd}}).catch(()=>0)};
{const go=()=>{const s=document.createElement('script');s.src='tiles.js';s.onload=()=>s.remove();s.onerror=()=>{s.remove();setTimeout(go,8000)};document.head.append(s)};setTimeout(go,250)}
/* what grows: his pieces in place of the old ones. The deep of a thicket is thinned, nobody sees it */
const HISP={pine:['pine0','pine1'],oak:['oak0','oak1'],elm:['oak1','oak0','oak2'],dead0:['dead'],dead1:['dead'],dead2:['tree'],dead3:['tree'],snag:['log1'],bush:['bush0','bush1','bush3'],thorn:['bush3','mound'],stump:['stump1'],stump1:['stump0'],rock0:['rock0','rock1'],rock1:['rock2','rock4'],log0:['log0'],log1:['slab','log1'],moss0:['rock3'],moss1:['rock4']};
function hisProp(W,k,X,Y,z,dep){const tall=/^(pine|oak|elm|dead[01])/.test(k),m=mixProp(tall,X,Y);if(m){W.trees.push(m);return}const d=dep[Math.min(GR-1,Math.max(0,Y/TS|0))*GC+Math.min(GC-1,X/TS|0)];if(tall&&d>2.6&&R()<.42)return;let n=HISP[k];n=n?n[R()*n.length|0]:'bush1';if(tall&&n!='dead'&&vn(X/520+W.sd,(Y+W.yo*3)/430)>.70&&R()<.5)n='red';W.trees.push({k:'t_'+n,x:X,y:Y+9,z:tall?z*(.98+R()*.12):n=='mound'?.8:1,f:R()<.5,big:240})}
/* night over his colours; the water keeps its own */
function gloomHis(D,w,h){const q=RM.w/w/3,sd=RM.wood.sd,yo=RM.wood.yo;for(let y=0,n=0;y<h;y++)for(let X=0;X<w;X++,n+=4){const r=D[n],g=D[n+1],b=D[n+2];if(r+g+b<33)continue;if(b>r+14&&b>g-14){D[n]=r*.42;D[n+1]=g*.52;D[n+2]=b*.60;continue}const k=.60+.16*vn(X*q/23+sd,(y*q+yo)/17);const e=r>g*1.12?1:0;D[n]=r*k*(e?.74:1);D[n+1]=g*k*(e?.90:.94);D[n+2]=b*k*(e?1.16:.98)}}
{const im=new Image(),E0=[new Image(),[0,0,1,1]],s0=sprOf;sprOf=k=>typeof k=='string'&&/^(gw|t)_/.test(k)?SCN[k]||E0:s0(k);
window.GLOOM=d=>{im.src=d.p;im.decode().then(()=>{im.zk=1/d.k;for(const k in d.m)if(!HISK[k]||!TILG){SCN[k]=[im,d.m[k]];delete PSH[k]}}).catch(()=>0)};
const go=()=>{const s=document.createElement('script');s.src='gloomwood.js';s.onload=()=>s.remove();s.onerror=()=>{s.remove();setTimeout(go,8000)};document.head.append(s)};setTimeout(go,900)}
/* cells it stands on (wide, rows either side of the middle), how far up its picture the middle is, the light it has */
const GWL={farm:[11,1,.27,558,{lit:150,lift:60,lx:-150,gl:'#ff8a3a'},1],barn:[8,1,.29,450,0,1],tower:[6,1,.20,660,{lit:150,lift:290,lx:50,gl:'#ffb050'},1],chapel:[10,0,.20,585,0,1],oak:[5,1,.17,900,{lit:130,lift:70,gl:'#8affa0'},1],wagon:[5,0,.36,264],tent0:[4,1,.34,300],tent1:[4,1,.34,300],fire:[2,0,.32,140,{lit:210,lift:30,gl:'#ff8a3a'}],logs:[5,0,.36,207],st0:[1,0,.13,225,{lit:46,lift:88,gl:'#6affb0'},1],st1:[1,0,.13,186,{lit:40,lift:76,gl:'#6affb0'},1],st2:[1,0,.13,255,{lit:50,lift:100,gl:'#6affb0'},1],altar:[3,0,.22,156,{lit:110,lift:90,lx:40,gl:'#ffb050'}],well:[3,0,.24,219],arch0:[4,0,.22,195],arch1:[4,0,.26,218],ruin:[8,1,.34,168],rubble:[5,0,.30,143],hay:[3,0,.22,228],scare:[1,0,.13,225],fe0:[3,0,.12,134],fe1:[3,0,.12,134],sign:[1,0,.08,128],cairn:[2,0,.13,168],bones:[0,0,.36,168]};
const GWW=[1,2,3,5],GWY=228,gwRow=n=>(3-n)*GR;let GWPL=null;
/* the whole wood, worked out once for each hero's world and always the same for him */
function gwPlan(){const seed=wd().seed;if(GWPL?.seed==seed)return GWPL;for(let t=0;;t++){const P=gwTry(seeded(seed*3+9176+t*7717),t);if(P){P.seed=seed;return GWPL=P}}}
function gwTry(r,t){const W=GC,U=(a,b)=>a+r()*(b-a),half=v=>Math.floor(v)+.5;
/* the river: in from the east, out to the west, further south */
const rp=r()*7,rq=r()*7,rxc=y=>90-98*((y-66)/94)+Math.sin(y/7+rp)*3.2+Math.sin(y/3.3+rq)*1.1,rwc=y=>2.55+.35*Math.sin(y/3.6+rq);
/* the ways from one part to the next: straight ahead, off to the left or off to the right, each as likely as the others, every time anew */
const LS=()=>{const v=r();return v<.334?0:v<.667?-1:1},L0=LS(),L1=LS(),L2=LS(),far=(q,m=0)=>half(q<0?U(12,18):q>0?U(62,68):m?U(49,54):U(35,46)),mb=L1<0?2:1,seams=[171,114,57];
const B=[83,101,131].map((y,i)=>({y:Math.round(y+U(-2,2))+.5,main:i==mb}));for(const b of B)b.x=rxc(b.y);
/* the road from the town to the cathedral */
const S=[far(L0),far(L1,1),far(L2)],x0=half(U(30,54)),xe=half(L2<0?U(46,62):L2>0?U(18,34):U(26,54)),b1=B[mb],wv=(y,a,b,q)=>a+(b-a)*q,cl=v=>Math.max(13,Math.min(67,v)),over=[[b1.x+9.5,b1.y],[b1.x+5,b1.y],[b1.x-5,b1.y],[b1.x-Math.min(9.5,b1.x-9),b1.y]];
const way=[[x0,236],[x0,222],[cl(x0-L0*U(4,14)),208],[cl(40-L0*U(-4,16)),190],[S[0],179],[S[0],163],...(mb==2?[[cl(S[0]+U(14,30)),150],[Math.max(b1.x+16,cl(b1.x+U(16,30))),138],...over,[S[1],121],[S[1],107],[cl(S[1]+U(0,16)),92]]:[[cl(40-L1*U(0,18)),148],[cl(S[1]-U(4,14)),133],[S[1],122],[S[1],110],...over,[Math.max(16,b1.x-U(14,24)),90]]),[cl(40-L2*U(-4,16)),76],[S[2],65],[S[2],49],[cl(40+L2*U(-8,8)),36],[cl(xe+U(-14,14)),24],[xe,14],[xe,11]];
const smooth=Q=>{const o=[];for(let i=0;i<Q.length-1;i++){const a=Q[Math.max(0,i-1)],b=Q[i],c=Q[i+1],d=Q[Math.min(Q.length-1,i+2)],n=Math.max(2,Math.round(Math.hypot(c[0]-b[0],c[1]-b[1])));for(let k=0;k<n;k++){const u=k/n,u2=u*u,u3=u2*u,f=j=>.5*(2*b[j]+(c[j]-a[j])*u+(2*a[j]-5*b[j]+4*c[j]-d[j])*u2+(3*b[j]-a[j]-3*c[j]+d[j])*u3);o.push([f(0),f(1)])}}o.push(Q.at(-1));return o};
const road=smooth(way);for(const q of road)seams.forEach((v,i)=>{if(Math.abs(q[1]-v)<6)q[0]=S[i]});for(const q of road)if(Math.abs(q[1]-b1.y)<3&&Math.abs(q[0]-b1.x)<5.2)q[1]=b1.y;
const side=(x,y)=>x>rxc(y)?1:-1,offR=(x,y)=>Math.abs(x-rxc(y))*.70,near=(L,x,y)=>{let b=null,m=1e9;for(const q of L){const d=Math.hypot(q[0]-x,q[1]-y);if(d<m){m=d;b=q}}return[m,b]};
/* the road may only cross the water on its bridge */
for(const q of road)if(offR(q[0],q[1])<2.9&&!(Math.abs(q[1]-b1.y)<1.2&&Math.abs(q[0]-b1.x)<9))return null;
/* ---- places. How big, which part of the wood, how near the road ---- */
const POI=[],place=(k,n,R1,a,b,nm)=>{for(let z=0;z<420;z++){const y0=gwRow(n),x=U(R1+6.5,W-R1-6.5),y=U(y0+(n==3?16:R1*.8+3),y0+GR-(n==0?R1+7:R1*.8+3)),d=near(road,x,y)[0],s=z>260?.7:1;if(d<a*s||d>b/s||offR(x,y)<R1*.8+3||B.some(o=>Math.hypot(o.x-x,o.y-y)<R1+8)||POI.some(o=>Math.hypot(o.x-x,o.y-y)<(R1+o.r+5)*s))continue;POI.push({k,n,x:Math.round(x),y:Math.round(y),r:R1,nm});return true}return false};
const L=[['farm',0,10,11.5,30,'The Burnt Farm'],['wagon',0,4.5,5.5,8,'A Broken Wagon'],['camp0',0,6,9,24,'An Empty Camp'],['ring',0,7,10,34,'The Whispering Stones'],['pond',0,6,8.5,34],['cairn',0,3.5,5,30],['oak',1,9.5,11,20,'The Hollow Oak'],['logs',1,6.5,8,30,'The Woodcutter\u2019s Yard'],['camp1',1,6,8,30,'The Hunters\u2019 Camp'],['graves',1,6.5,8,34,'Unmarked Graves'],['bones',1,3.5,5,34],['well',1,4,6,30,'The Old Well'],['tower',2,8.5,10,30,'The Fallen Watchtower'],['wagon',2,4.5,5.5,8,'A Broken Wagon'],['barn',2,7.5,9,34,'The Old Barn'],['camp0',2,6,8,30,'An Empty Camp'],['pond',2,6,8,34],['chapel',3,9.5,11,30,'The Roofless Chapel'],['graves',3,6.5,8,30,'The Empty Graves'],['camp1',3,6,8,30,'A Dead Man\u2019s Camp'],['tower',3,8.5,10,34,'The North Watch'],['arches',3,8,8,32,'The Fallen Gate'],['wall',2,6.5,7,34,'The Old Wall'],['bones',3,3.5,5,34],['cairn',3,3.5,5,34]];
let miss=0;for(const a of L)if(!place(...a))miss++;if(miss>(t<30?2:6)||!['farm','oak','chapel'].every(k=>POI.some(o=>o.k==k)))return null;
/* ---- small paths: one to most places, and two more ways over the river ---- */
const part=y=>y<57?3:y<114?2:y<171?1:0,own=q=>{const n=part(q[q.length-1][1]);return q.every(([x,y])=>part(y)==n&&seams.every(v=>Math.abs(y-v)>4.6))},paths=[],bend=(a,b,k)=>{const o=[],n=Math.max(4,Math.round(Math.hypot(b[0]-a[0],b[1]-a[1]))),px=-(b[1]-a[1])*k,py=(b[0]-a[0])*k;for(let i=0;i<=n;i++){const u=i/n,w=Math.sin(u*Math.PI);o.push([a[0]+(b[0]-a[0])*u+px*w,a[1]+(b[1]-a[1])*u+py*w])}return o},dry=q=>q.every(([x,y])=>offR(x,y)>2.5&&x>5&&x<W-5);
for(const o of POI){o.fy=o.y+(GWL[o.k]?.[1]??1)+3;if(o.k=='pond')continue;const s=side(o.x,o.y),c=near(road.filter(q=>side(q[0],q[1])==s&&offR(q[0],q[1])>4&&part(q[1])==part(o.fy)&&seams.every(v=>Math.abs(q[1]-v)>5)),o.x,o.fy)[1];if(!c)continue;for(let z=0;z<8;z++){const q=bend(c,[o.x,o.fy],U(-.16,.16));if(dry(q)&&own(q)){paths.push(q);break}}}
for(let z=0,c=0;z<160&&c<8;z++){const a=road[8+(r()*(road.length-16)|0)],t0=r()*6.283,l=U(8,17),e=[a[0]+Math.cos(t0)*l,a[1]+Math.sin(t0)*l*.8];if(e[0]<9||e[0]>W-9||e[1]<18||e[1]>GWY-14||near(road,e[0],e[1])[0]<6)continue;const q=bend(a,e,U(-.3,.3));if(!dry(q)||!own(q))continue;q.stray=1;paths.push(q);c++}
for(const b of B){if(b.main)continue;const n=part(b.y),at=(s,dy)=>{const L=road.filter(q=>side(q[0],q[1])==s&&offR(q[0],q[1])>5&&part(q[1])==n&&seams.every(v=>Math.abs(q[1]-v)>5));if(!L.length){/* nobody's road over there: a pocket of land only this bridge leads to */const X=Math.max(8,Math.min(W-8,b.x+s*U(10,14)));for(let z=0;z<30;z++){const y=b.y+U(-7,7);if(offR(X,y)>3.4&&side(X,y)==s&&seams.every(v=>Math.abs(y-v)>6))return[X,y]}return null}return L.reduce((m,q)=>{const d=Math.hypot(q[0]-b.x-s*8,q[1]-b.y-dy);return d<m[0]?[d,q]:m},[1e9,null])[1]};
const e=at(1,6),w=at(-1,-6);if(!e||!w)return null;const q=[...bend(e,[b.x+7,b.y],U(-.10,.10)),[b.x+5,b.y],[b.x+3,b.y],[b.x,b.y],[b.x-3,b.y],[b.x-5,b.y],...bend([b.x-7,b.y],w,U(-.10,.10))];if(q.some(([x,y])=>offR(x,y)<2.4&&Math.abs(y-b.y)>.8||x<4||seams.some(v=>Math.abs(y-v)<4)))return null;paths.push(q)}
/* ---- ground: what is open and what is not ---- */
const onW=[road,...paths],off=new Float32Array(W*GWY).fill(99);for(const Q of onW)for(const[x,y]of Q){const f=Q==road?0:.55;for(let j=Math.max(0,Math.floor(y)-9);j<=Math.min(GWY-1,Math.floor(y)+9);j++)for(let i=Math.max(0,Math.floor(x)-9);i<=Math.min(W-1,Math.floor(x)+9);i++){const d=Math.hypot(i+.5-x,j+.5-y)+f,n=j*W+i;if(d<off[n])off[n]=d}}
const V=[],rm=(x,y,a)=>{if(x<4||x>W-4||y<9||y>GWY-7)return false;const f=off[Math.floor(y)*W+Math.floor(x)];if(f<99&&f<a+2.3)return false;if(offR(x,y)<a*.6+2.6)return false;if(POI.some(o=>Math.hypot(o.x-x,(o.fy-1-y)*1.15)<o.r+a*.9))return false;if(Math.hypot(x-xe,y-12)<11+a||Math.hypot(x-x0,y-221)<8+a)return false;return!V.some(o=>Math.hypot(o.x-x,(o.y-y)*1.2)<o.a+a+3.0)};
for(const[lo,hi,want,tries]of[[6.5,10,20,1100],[3.6,6,44,1800],[1.9,3.2,60,2200]]){let c=0;for(let z=0;z<tries&&c<want;z++){const a=U(lo,hi),x=U(4,W-4),y=U(9,GWY-7);if(rm(x,y,a)){V.push({x,y,a,b:a*U(.62,.86),s:r()*7,m:r()*3|0,t:U(-.6,.6)});c++}}}
const n1=r()*50,g=new Uint8Array(W*GWY),rim=(q,z)=>4.2+2.6*vn(q/7+n1,z)+1.4*vn(q/2.6+n1,z+3);
for(let j=0;j<GWY;j++)for(let i=0;i<W;i++){const x=i+.5,y=j+.5,n=j*W+i,o=off[n];let k=1;if(x<rim(y,1)||W-x<rim(y,5)||y>GWY-rim(x,9)-1.5||y<rim(x,12)+3.4)k=0;
if(k)for(const v of V){const dx=x-v.x,dy=y-v.y;if(Math.abs(dx)>v.a*1.4||Math.abs(dy)>v.a*1.4)continue;const c=Math.cos(v.t),s=Math.sin(v.t),u=(dx*c+dy*s)/v.a,w=(dy*c-dx*s)/v.b,a=Math.atan2(w,u);if(Math.hypot(u,w)<1+.17*Math.sin(a*3+v.s)+.10*Math.sin(a*5+v.s*2.3)){k=0;break}}
if(!k&&y<GWY-6&&POI.some(p1=>Math.hypot(p1.x-x,(p1.fy-1-y)*1.2)<p1.r))k=1;for(let v=0;v<3;v++){const sy=seams[v];if(Math.abs(y-sy)<3.1+1.7*vn(x/6+n1,v+20)&&Math.abs(x-S[v])>3.1)k=0}if(o<2.35)k=1;if(Math.hypot((x-xe)/9,(y-12)/5)<1)k=1;if(i<2||i>W-3||j<6)k=0;if(Math.abs(x-rxc(y))<rwc(y)+.4)k=0;g[n]=k}
for(const b of B){const j=Math.floor(b.y);for(let q=-1;q<2;q++)for(let i=Math.floor(b.x-rwc(b.y))-2;i<=Math.ceil(b.x+rwc(b.y))+1;i++)g[(j+q)*W+i]=1;/* and nobody climbs on over the railing */for(const q of[-2,2])for(let i=Math.floor(b.x-3.2);i<=Math.floor(b.x+3.2);i++)g[(j+q)*W+i]=0}
/* ---- what stands at each place ---- */
const low=new Uint8Array(W*GWY),hard=new Uint8Array(W*GWY),out=[],ponds=[],spots=[],put=(k,x,y,f)=>{const[w,d,ft,H,L1,hd]=GWL[k],i0=Math.round(x-w/2),j0=Math.round(y-.5);if(j0-d<8||j0+d>=GWY-3)return;/* never across the line between two parts */for(let j=j0-d;j<=j0+d;j++)for(let i=i0;i<i0+w;i++){const n=j*W+i;if(!g[n]&&!low[n]&&k!='bones')return;}
for(let j=j0-d;j<=j0+d;j++)for(let i=i0;i<i0+w;i++){const n=j*W+i;g[n]=0;low[n]=1;if(hd)hard[n]=1}
const zz=k=='fire'&&TILG?.58:1,X=w?(i0+w/2)*TS:x*TS,Y=(j0+d+1)*TS-8;out.push({k:'gw_'+k,x:X,y:w?Y:Y-30,z:zz,f:!!f,big:Math.max(330,H*.9),dy:(j0+.5)*TS+ft*H*zz-Y,...(L1||{}),...(f&&L1?.lx?{lx:-L1.lx}:{})})},
stuff=(k,x,y,z,o={})=>{const i=Math.floor(x),j=Math.floor(y),n=j*W+i;if(!g[n])return;g[n]=0;low[n]=1;out.push({k,x:(i+.5)*TS,y:(j+.5)*TS+16,z,f:r()<.4,big:240,...o})},dirt=(x,y,a,w)=>{const q=[];for(let i=0;i<=6;i++)q.push([x-a+i*a/3,y+Math.sin(i)*.4]);q.w=w;q.dark=1;spots.push(q)};
for(const o of POI){const{x,y,k}=o;
if(k=='farm'){const s=r()<.5?1:-1;put('farm',x,y-3);put('barn',x+s*10.2,y+1.5,s<0);put('well',x-s*6.6,y+2.6);for(let i=0;i<3;i++){put(i==1?'fe1':'fe0',x-s*(4+i*4),y+8);put(i==2?'fe1':'fe0',x-s*(4+i*4),y+4.2)}put('scare',x-s*8,y+6);put('hay',x+s*4.5,y+5.5);put('hay',x+s*8,y+6.5);dirt(x,y+1.5,3,1)}
if(k=='barn'){put('barn',x,y-2);put('hay',x-5.5,y+1);put('fe0',x+6,y+1.5);put('fe1',x+4,y+4);dirt(x,y+1.5,2,.9)}
if(k=='wagon'){put('wagon',x,y,r()<.5);put('sign',x+4,y+2)}
if(k=='camp0'||k=='camp1'){const a=k=='camp0'?0:1;put('tent'+a,x-4.6,y-1.6);put('tent'+(1-a*(r()<.5)),x+4.4,y-1.2,1);if(r()<.6)put('tent'+a,x,y-4.2);put('fire',x,y+1);if(a)put('logs',x+5,y+4);dirt(x,y+1,2.4,.9)}
if(k=='ring'){for(let i=0;i<9;i++){if(i==2)continue;const a=i*.698+.4;put('st'+(i*2+1)%3,x+Math.cos(a)*5.4,y+Math.sin(a)*4)}dirt(x,y+.4,2.2,.9)}
if(k=='pond')ponds.push({x:x*TS,y:y*TS,a:U(2.4,3.6)*TS,b:U(1.6,2.3)*TS,s:r()*7});
if(k=='cairn')put('cairn',x,y);if(k=='bones')put('bones',x,y);if(k=='well'){put('well',x,y-.5);dirt(x,y+1,1.2,.7)}
if(k=='oak'){put('oak',x,y-1);stuff('z_gv0',x-6,y+4,1);stuff('z_gv1',x+5.5,y+4.5,1)}
if(k=='logs'){put('logs',x-3.4,y-1);put('logs',x+3.2,y-1.8,1);for(let i=0;i<9;i++)stuff(r()<.5?'stump':'stump1',x+U(-6,6),y+U(-4,5),.95);put('tent0',x-1,y-4.5);dirt(x,y+1.5,2.6,.9)}
if(k=='graves'){for(let j=0;j<3;j++)for(let i=0;i<5;i++)if(r()<.82)stuff(['z_gv0','z_gv1','z_hs3','z_hs4','z_hs2','z_hs1'][r()*6|0],x-5+i*2.4,y-3+j*2.6,.95);put('fe0',x-3,y-5);put('fe1',x+2,y-5)}
if(k=='tower'){put('tower',x,y-2);put('fire',x-4.8,y+3);dirt(x-1,y+2,2,.9);if(r()<.6)put('tent1',x+6,y+1.5)}
if(k=='arches'){put('arch0',x-3.5,y-3);put('arch1',x+4,y-1.5,1);put('ruin',x-2.5,y+2.2);put('rubble',x+5.5,y+3.4,1);dirt(x+1,y+.5,1.6,.7)}
if(k=='wall'){put('ruin',x-1.5,y-1);put('arch1',x+4.8,y+.6);put('rubble',x-3,y+3)}
if(k=='chapel'){put('chapel',x,y-3);for(let j=0;j<2;j++)for(const s of[-1,1])for(let i=0;i<2;i++)stuff(['z_gv0','z_gv1','z_hs3','z_hs2'][r()*4|0],x+s*(3+i*2.6),y+2+j*2.8,.95);put('altar',x,y+.6);dirt(x,y+3,1.4,.8)}}
/* a signpost where the ways part, and trees that stand alone in the open */
for(const q of paths.slice(-2))put('sign',q[0][0]+2.6,q[0][1]+2.4);
const lone=[],LK=['oak','oak','pine','elm','elm','dead1','moss0','moss1','rock1'];for(let z=0,c=0;z<4200&&c<92;z++){const i=5+(r()*(W-10)|0),j=10+(r()*(GWY-20)|0),m=j%GR;if(m<3||m>GR-5||off[j*W+i]<3.2||POI.some(o=>Math.hypot(o.x-i,(o.fy-1-j)*1.1)<o.r*.95)||Math.hypot(i-xe,j-12)<9||Math.hypot(i-x0,j-221)<6||lone.some(o=>Math.hypot(o.i-i,o.j-j)<4.6))continue;let ok=true;for(let b=-2;b<=3&&ok;b++)for(let a=-2;a<=3;a++)if(!g[(j+b)*W+i+a]){ok=false;break}if(!ok)continue;for(const[a,b]of[[0,0],[1,0],[0,1],[1,1]])g[(j+b)*W+i+a]=0;lone.push({i,j,x:(i+1)*TS,y:(j+1)*TS+20,k:LK[r()*LK.length|0]});c++}
/* everything open must be reachable */
const pw=(x,y)=>ponds.some(o=>{const u=(x*TS-o.x)/o.a,v=(y*TS-o.y)/o.b;return Math.hypot(u,v)<1.12});for(let n=0;n<g.length;n++)if(g[n]&&pw(n%W+.5,(n/W|0)+.5))g[n]=0;
const seen=new Uint8Array(W*GWY),q=[221*W+Math.floor(x0)];seen[q[0]]=1;for(let h=0;h<q.length;h++){const i=q[h]%W;for(const d of[1,-1,W,-W]){const n=q[h]+d;if(n<0||n>=g.length||d==1&&i==W-1||d==-1&&!i)continue;if(g[n]&&!seen[n]){seen[n]=1;q.push(n)}}}
if(!seen[12*W+Math.floor(xe)])return null;for(const o of POI)if(!seen[Math.min(GWY-1,Math.round(o.fy))*W+o.x]&&o.k!='pond')return null;for(let n=0;n<g.length;n++)if(g[n]&&!seen[n])g[n]=0;
/* the road is old: it shows for a while, goes under the grass, and comes up again further on. Small paths give out sooner, and some never arrive */
const vis=[],wear=(Q,main)=>{let i=0,n=Q.length,on=true,end=main?n:Q.stray?n*U(.5,.8):r()<.4?n*U(.5,.75):n;const keep=q=>q[1]>GWY-9||q[1]<14||B.some(b=>Math.abs(q[0]-b.x)<8.5&&Math.abs(q[1]-b.y)<3);while(i<end-1){const l=on?U(main?8:5,main?17:11):U(main?4:3,main?9:7);let j=Math.min(end,i+l)|0;if(on){while(j<end-1&&keep(Q[j]))j++;const q=Q.slice(i,j+1);q.w=main?1.02:.64;q.main=main;if(q.length>1)vis.push(q)}else{while(j>i+1&&Q.slice(i,j+1).some(keep))j--;/* a few worn patches on the way */for(let k=i+1;k<j;k+=U(1.5,3)){const a=Q[k|0],q=[[a[0]+U(-.5,.5),a[1]+U(-.3,.3)],[a[0]+U(-1,1),a[1]+U(-.7,.7)]];q.w=U(.42,.62);vis.push(q)}}i=j>i?j:i+1;on=!on}};
wear(road,true);for(const q of paths)wear(q,false);
return{road,vis,paths,spots,B,rxc,rwc,g,low,hard,out,ponds,lone,POI,S,x0,xe,sd:r()*16}}
/* one of the four parts, cut out of the whole */
function openWood(n){const P=gwPlan(),W=GC,y0=gwRow(n),g=P.g.slice(y0*W,(y0+GR)*W),low=P.low.slice(y0*W,(y0+GR)*W),hard=P.hard.slice(y0*W,(y0+GR)*W),at=(i,j)=>{j+=y0;return i<0||i>=W||j<0||j>=GWY?0:P.g[j*W+i]},soft=new Float32Array(W*GR);
for(let j=0;j<GR;j++)for(let i=1;i<W-1;i++){let s=0;for(let b=-1;b<2;b++)for(let a=-1;a<2;a++)s+=at(i+a,j+b);soft[j*W+i]=low[j*W+i]?0:s/9*.62+at(i,j)*.38}
for(let k=0;k<g.length;k++)g[k]=soft[k]>=.5?1:0;
const cut=(q,w,dark)=>{const o=q.map(([X,Y])=>[X*TS,(Y-y0)*TS]).filter(c=>c[1]>-7*TS&&c[1]<(GR+7)*TS);if(w)o.w=w;if(dark)o.dark=1;return o},trails=[...P.vis.map(q=>cut(q,q.w,n>0||!q.main)),...P.spots.map(q=>cut(q,q.w,1))].filter(q=>q.length>1);
const rx=Y=>P.rxc(Y/TS+y0)*TS,rw=Y=>P.rwc(Y/TS+y0)*TS,ponds=P.ponds.map(o=>({...o,y:o.y-y0*TS})).filter(o=>o.y>-300&&o.y<GR*TS+300);
const wet=(X,Y)=>{let m=Math.abs(X-rx(Y))/rw(Y);for(const o of ponds){const u=(X-o.x)/o.a,v=(Y-o.y)/o.b;if(u<-2||u>2||v<-2||v>2)continue;const a=Math.atan2(v,u);m=Math.min(m,Math.hypot(u,v)/(1+.12*Math.sin(a*3+o.s)+.07*Math.sin(a*5-o.s)))}return m};
const bridges=P.B.map(b=>({x:b.x*TS,y:(b.y-y0)*TS,w:P.rwc(b.y)*TS+40,h:66})).filter(o=>o.y>0&&o.y<GR*TS);
const rooms=[],room=(i,j,a,b,o={})=>rooms.push({cx:1,cy:1,i:Math.round(i),j:Math.round(j),a,b,s:0,x0:Math.round(i-a*.7),y0:Math.round(j-b*.7),w:Math.round(a*1.4),h:Math.round(b*1.4),d:rooms.length,...o}),sx=n==0?P.x0:P.S[n-1],nx=n==3?P.xe:P.S[n];
room(Math.floor(sx),n==0?50:GR-7,5,4);for(const o of P.POI)if(o.n==n)room(o.x,o.fy-y0,o.r*.9,Math.min(5,o.r*.62),{nm:o.nm,k:o.k,fl:0});
/* open country between the places counts as somewhere too */
const rr=seeded(P.seed+n*37+5);for(let z=0,c=0;z<900&&c<6;z++){const i=9+rr()*(W-18),j=7+rr()*(GR-14);if(!g[Math.floor(j)*W+Math.floor(i)]||rooms.some(o=>Math.hypot(o.i-i,(o.j-j)*1.2)<11.5)||n==3&&j<18)continue;let s=0;for(let b=-3;b<=3;b++)for(let a=-4;a<=4;a++)s+=g[(Math.floor(j)+b)*W+Math.floor(i)+a]||0;if(s<56)continue;room(i,j,5,4);c++}
const ex=n==3?{i:Math.floor(P.xe),j:12}:{i:Math.floor(nx),j:6};room(ex.i,ex.j,n==3?8:4,n==3?4.4:3,{exit:1});rooms.at(-1).par=rooms[0];
const loc=o=>({...o,y:o.y-y0*TS}),inR=o=>o.y>0&&o.y<=GR*TS+40,zz=0;
const tiled=!!TILG,GV={z_gv0:'t_grave',z_gv1:'t_cross',z_hs1:'t_seat',z_hs2:'t_grave',z_hs3:'t_cross',z_hs4:'t_seat',stump:'t_stump1',stump1:'t_stump0'},F={low,out:P.out.map(loc).filter(inR).map((o,i)=>tiled&&GV[o.k]?{...o,k:o.k=='z_hs1'&&i%3==0?'t_statue':GV[o.k],z:1}:o)},c=o=>({x:(o.i+.5)*TS,y:(o.j+.5)*TS}),e=c(ex);
return{grid:g,soft,rooms,start:c(rooms[0]),exitRoom:e,door:{x:e.x,y:e.y},top:e.y,chest:{x:(rooms[0].i+3.5)*TS,y:(rooms[0].j+.5)*TS},back:{x:(Math.floor(sx)+.5)*TS,y:(GR-3.6)*TS,south:1},torches:[],wood:{open:1,tiled,sd:P.sd,yo:y0*TS/3,hard,river:n==1||n==2,rx,rw,wet,ponds,bridges,trails,lone:P.lone.map(loc).filter(inR),trees:[],small:[],low:F.low,extra:F.out,decals:[],front:null}}}
{const w0=woodTry;woodTry=function(t){const n=GWW.indexOf(wave);return WORLD&&!practice&&!AREA&&n>=0?openWood(n):w0(t)}}
/* a landmark is sorted by where it stands, not by the bottom of its picture; a camp fire burns */
{const p0=prop;prop=function(o){if(o.dy==null)return p0(o);x.save();x.translate(0,o.dy);try{p0(o)}finally{x.restore()}if(o.k=='gw_fire'&&SFL&&inView(o,120)){const t=o.x*.013,z=o.z||1;flamePic(o.x-9*z,o.y-20*z-(z<1?6:0),34*z,t,.85);flamePic(o.x+10*z,o.y-19*z-(z<1?6:0),30*z,t+2.1,.8);flamePic(o.x+1,o.y-15*z-(z<1?6:0),44*z,t+4.4,.95)}}}
/* smaller bands, and more of them, spread over the country; every named place holds something */
{const s0=spawn;spawn=function(){s0();const W=RM?.wood;if(!W?.open||practice)return;const G=new Map(),S0={x:p.x,y:p.y};let id=0;for(const e of en)if(!e.b&&!e.lair&&e.pack>0){(G.get(e.pack)||G.set(e.pack,[]).get(e.pack)).push(e);id=Math.max(id,e.pack)}
const C=[...G.values()].map(L=>({x:L[0].hx??L[0].x,y:L[0].hy??L[0].y})),free=[];for(const q of RM.rooms.slice(1))free.push({x:(q.i+.5)*TS,y:(q.j+.5)*TS,v:q.nm?1:.6});
for(const L of[...G.values()].sort((a,b)=>b.length-a.length)){while(L.length>8){const M=L.splice(5+(R()*2|0)),far=o=>Math.min(Math.hypot(o.x-S0.x,o.y-S0.y)*.8,...C.map(c=>Math.hypot(c.x-o.x,c.y-o.y)));let b=null;for(const o of free){const q=far(o)*o.v;if(far(o)>470&&(!b||q>b.q))b={x:o.x,y:o.y,q}}if(!b)for(let k=0;k<60&&!b;k++){const o=spotIn(560);if(far(o)>470)b=o}if(!b){L.push(...M);break}id++;C.push(b);for(const e of M){e.pack=id;e.idle=1;e.hx=b.x;e.hy=b.y;e.gx=null;for(let k=0;k<20;k++){const a=R()*6.283,d=20+Math.sqrt(R())*105,X=b.x+Math.cos(a)*d,Y=b.y+Math.sin(a)*d;if(stands(X,Y,20)||k==19){e.x=X;e.y=Y;break}}fix(e,e.s)}L.push(...[]);if(M.length>8)G.set(id,M)}}
for(const e of en)e.gx=null}}
{const r0=rollFinds;rollFinds=function(){r0();if(!RM.wood?.open)return;for(const q of RM.rooms)if(q.nm){const X=(q.i+.5)*TS,Y=(q.j+.5)*TS;if(!RM.finds.some(f=>Math.hypot(f.x-X,f.y-Y)<330))for(let k=0;k<30;k++){const a=R()*6.283,d=k*9,o={x:X+Math.cos(a)*d,y:Y+Math.sin(a)*d*.7};if([[0,0],[44,0],[-44,0],[0,34],[0,-40]].every(([m,n])=>stands(o.x+m,o.y+n,12))){RM.finds.push({...o,seed:R()*9,kind:'cache',look:R()<.45?'chest':['crate','barrel','sack'][R()*3|0],luck:1});break}}}}}
/* he sees what a place is called the first time he comes to it */
{const u0=update;update=function(dt){u0(dt);const W=RM?.wood;if(!W?.open||inTown||!run||!p)return;for(const q of RM.rooms)if(q.nm&&!q.fl&&Math.hypot((q.i+.5)*TS-p.x,(q.j+.5)*TS-p.y)<330){q.fl=1;if(!en.some(e=>!e.idle&&e.hp>0&&D(e,p)<420)||msgT<=0)say(q.nm)}}}
/* nothing marks the line between two parts: no light, no bar, and the hair of dark where the two pictures meet is painted over */
{const d0=woodDoor;woodDoor=function(){if(RM.wood?.open&&RM.seamN)return;d0()};
const r0=room;room=function(){r0();if(GHOST||!RM.wood?.open||!RM.bg?.width)return;const c=RM.bg,s=(Y,sy)=>{x.imageSmoothingEnabled=false;x.drawImage(c,0,sy,c.width,1,0,Y-1.5,RM.w,3)};if(RM.seamN&&p.y<900)s(0,0);if(RM.seamS&&p.y>RM.h-900)s(RM.h,c.height-1)}}
/* the cathedral's stones begin only on its own doorstep, not all through the wood */
{const g0=blendGround;blendGround=function(g,s,skip){if(!RM.wood?.open)return g0(g,s,skip);if(wave==5)g0(g,s,(X,Y)=>Y>(7+9*vn(X/210,3))*TS||skip&&skip(X,Y))}}
