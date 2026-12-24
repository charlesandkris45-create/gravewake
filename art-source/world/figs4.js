
/* =====================================================================
   THE MINI BOSSES AND GREAT BOSSES AS FIGURES: eight sides, own walks,
   wind-ups, blows, calls and falls. Their moves and timing are unchanged
   ===================================================================== */
var B3={};{const big={/*GREATJ*/};
FG.mini=/*MINIJ*/;FGI.mini=IM('/*MINII*/');for(const k of['captain','brood','herald','warden','bile'])B3[k]='mini';
/*GREATI*/
for(const k in big){FG['g_'+k]=big[k];B3[k]='g_'+k}}
/* size against the old drawing, and how far one step carries */
const B3Z={captain:1.06,brood:.98,herald:1.08,warden:1.08,bile:1.05,varkhul:1.05,silith:.84,ignar:1,morveth:1.2,maw:1.02,waker:1.06},B3ST={captain:.11,brood:.1,herald:.13,warden:.095,bile:.09,varkhul:.12,silith:.11,ignar:.105,morveth:.13,maw:.12,waker:.13},B3FLOAT={herald:5,morveth:5,maw:9,waker:4};
const B3SINK=['herald','morveth','maw','waker'];
const b3Scale=(k,ht)=>ht*B3Z[k]/FG[B3[k]][k+'_idle'][0][1][3];
/* one small canvas each for the shadow and the blink, so the big sheets are never copied */
const B3C={};function b3Tint(n,r,col){const o=B3C[col]||(B3C[col]={c:document.createElement('canvas'),k:''}),k=n+r[0]+','+r[1],g=o.g||(o.g=o.c.getContext('2d'));if(o.k!=k){o.k=k;if(o.c.width<r[2]||o.c.height<r[3]){o.c.width=Math.max(o.c.width,r[2]);o.c.height=Math.max(o.c.height,r[3])}g.globalCompositeOperation='source-over';g.clearRect(0,0,o.c.width,o.c.height);g.drawImage(FGI[n],r[0],r[1],r[2],r[3],0,0,r[2],r[3]);g.globalCompositeOperation='source-in';g.fillStyle=col;g.fillRect(0,0,o.c.width,o.c.height)}return o.c}
function b3Draw(n,r,X,Y,s,{al=1,shade=.4,sx=1,sy=1,lift=0,blink=0,ice=0}={}){const im=FGI[n];x.save();x.translate(X,Y);x.imageSmoothingEnabled=true;if(shade){x.save();x.transform(1,0,-.62,.3,0,0);x.globalAlpha=shade*al*Math.max(.25,1-lift/500);x.drawImage(b3Tint(n,r,'#05030a'),0,0,r[2],r[3],-r[4]*s,-r[5]*s,r[2]*s,r[3]*s);x.restore()}x.translate(0,-lift);x.scale(sx,sy);x.globalAlpha=al;const D=(i,a,b)=>x.drawImage(i,a,b,r[2],r[3],-r[4]*s,-r[5]*s,r[2]*s,r[3]*s);D(im,r[0],r[1]);if(ice){x.globalAlpha=.34;x.globalCompositeOperation='lighter';D(im,r[0],r[1]);x.globalCompositeOperation='source-over'}if(blink){x.globalAlpha=blink;D(b3Tint(n,r,'#fff4e0'),0,0)}x.restore()}
{const m0=monB;monB=function(e,X,Y,ht,left,o){const k=e.type,n=B3[k];if(!n||!FGI[n].width)return m0(e,X,Y,ht,left,o);const t=performance.now(),F=FG[n],still=e.frz>0,m=e.mv,E2=v=>v*v*(3-2*v),fl=B3FLOAT[k]||0;
if(e.lx==null){e.lx=e.x;e.ly=e.y;e.gone=0;e.vx1=e.vy1=0;e.mt=0}if(t-(e.lt||0)>12){const dx=e.x-e.lx,dy=e.y-e.ly,d=Math.hypot(dx,dy);if(d<90){e.gone+=d;e.vx1+=(dx-e.vx1)*.16;e.vy1+=(dy-e.vy1)*.16;if(d>.1)e.mt=t}e.lx=e.x;e.ly=e.y;e.lt=t}
if(e.dash&&Math.hypot(e.vx1,e.vy1)>1)e.dir=Math.atan2(e.vy1,e.vx1);else if(!(m&&m.t>m.w)||e.dir==null)e.dir=aim(e);if(!still)easeTo(e,'hd',e.dir,m?5:4);
let L=F[k+'_idle'],i=still?0:Math.floor(t/330+(e.seed||0)*4)%4,sx=1,sy=o.sy||1,lift=0,charge=0,push=0;const hd=e.hd??1.57;
if(still){}else if(e.dash){L=F[k+'_walk'];i=Math.floor(t/55)%8;sy*=.96}
else if(m&&m.t<m.w+.6){const q=Math.min(1,m.t/m.w),s=(m.t-m.w)/.42,back=s>0?1-E2(Math.min(1,s)):0;charge=s<0?q:back;const A=F[k+'_atk'];
if(m.pose=='slam'||m.pose=='throw'){if(s<0){if(q>.12){L=A;i=0}sy*=1+.05*E2(q);push=-ht*.05*E2(q)}else if(s<.4){L=A;i=1;push=ht*.12*Math.min(1,s*5);sy*=1-.05*back}else if(s<1.25){L=A;i=2;push=ht*.12*back}}
if(m.pose=='rush'){if(s<0){L=q>.2?A:L;if(q>.2)i=0;sy*=1-.07*E2(q)}else{L=F[k+'_walk'];i=Math.floor(t/55)%8}}
if(m.pose=='call'){if(s<1){L=F[k+'_call'];i=0}const j=s<0?q:back;sy*=1+.05*j;X+=Math.sin(t/22)*2.4*j}
if(m.pose=='jump'){if(q<.25){sy*=1-.16*q*4;sx=1+.08*q*4;L=A;i=2}else{L=F[k+'_call'];i=0;if(q<.45){lift=E2((q-.25)/.2)*760;sy*=1.1}else if(q<.86)lift=760;else if(s<0){lift=(1-(q-.86)/.14)*760;L=A;i=0}else{L=A;i=s<.5?1:2;sy*=1-.16*back;sx=1+.1*back}}}}
else if(t-e.mt<150){L=F[k+'_walk'];i=Math.floor(e.gone/(ht*B3ST[k]))%8}
if(!still&&fl)lift+=fl+Math.sin(t/420+(e.seed||0))*fl*.7;if(e.hurt>0&&!m&&!still)X+=Math.sin(t/18)*1.4;
if(charge>0)glowAt(X,Y-ht*.55,ht*.75,TH[k].g,.5*charge);else if(k=='herald'||k=='ignar')glowAt(X,Y-ht*.5,ht*.62,TH[k].g,.16+.05*Math.sin(t/130));else if(k=='warden')glowAt(X,Y-ht*.55,ht*.7,TH[k].g,.2+.05*Math.sin(t/260));
if(lift>40){x.save();x.strokeStyle='#f0e8ff';x.lineWidth=3;x.globalAlpha=.8;x.beginPath();x.moveTo(X,Y-lift-ht*.6);x.lineTo(X,Y-lift-1400);x.stroke();x.restore()}
let blink=0;if(e.hurt>.07&&!(e.flAt&&t-e.flAt>90&&t-e.flAt<420)){if(!e.flAt||t-e.flAt>420)e.flAt=t;blink=.36}
if(e.inv>0&&k=='warden')tombs(e,X,Y,false);
b3Draw(n,L[i][sideOf(hd,8)],X+Math.cos(hd)*push,Y+Math.sin(hd)*push*.6,b3Scale(k,ht),{sx,sy,lift,blink,ice:still,al:o.al<1&&!blink?Math.max(.85,o.al):1});
if(e.inv>0&&k=='warden')tombs(e,X,Y,true)};
const f0=fallen;fallen=function(c){const n=B3[c.type];if(!n||!FGI[n].width)return f0(c);const u=12-c.t,k=c.type,a=c.hd??(c.left?0:3.1),L=FG[n][k+'_die'],s=b3Scale(k,c.ht),sl=Math.min(1,u*2.4),back=(1-(1-sl)**2)*c.ht*.12;if(u<.5)glowAt(c.x,c.y-c.ht*.4,c.ht*.8,TH[k].g,.6*(1-u*2));const X=c.x-Math.cos(a)*back,Y=c.y+c.s*.8-Math.sin(a)*back*.7,sink=B3SINK.includes(k);x.save();
/* those that sink go into the ground: nothing shows below the pool they leave */
if(sink){const w=c.ht*.42,h=c.ht*.1;x.fillStyle=TH[k].d;x.globalAlpha=Math.min(.55,u*2)*Math.min(1,c.t/3);x.beginPath();x.ellipse(X,Y,w,h,0,0,7);x.fill();x.globalAlpha=1;x.beginPath();x.rect(X-c.ht*2,Y-c.ht*3,c.ht*4,c.ht*3);x.ellipse(X,Y,w,h,0,0,7);x.clip()}
b3Draw(n,L[u<.34?0:1][sideOf(a,8)],X,Y,s,{al:Math.min(1,c.t/3),shade:sink?0:u<.34?.3:.15,blink:u<.08?.5:0});x.restore()}}
