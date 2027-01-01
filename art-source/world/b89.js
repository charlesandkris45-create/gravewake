/* =====================================================================
   BUILD 152: LESS LAG in a crowd and against the great ones. Nothing here changes
   how the game plays. Sparks, glows, numbers, bits of ice, white flashes and
   the bosses' shadows are drawn the cheap way: from pictures made once, not afresh
   ===================================================================== */
/* a whole sheet as one flat colour, made once and small; a flash or a shadow takes its piece of it */
const SILS=new WeakMap();
function silOf(n,im,r,col){if(!(im instanceof ImageBitmap||im instanceof HTMLImageElement))return[b3Tint(n,r,col),0,0,r[2],r[3]];let m=SILS.get(im);if(!m)SILS.set(im,m={});let c=m[col];if(!c){const z=im.width*im.height>3e6?.34:.5;c=m[col]=document.createElement('canvas');c.width=Math.ceil(im.width*z);c.height=Math.ceil(im.height*z);c.z=z;const g=c.getContext('2d');g.imageSmoothingQuality='medium';g.drawImage(im,0,0,im.width*z,im.height*z);g.globalCompositeOperation='source-in';g.fillStyle=col;g.fillRect(0,0,c.width,c.height)}const z=c.z;return[c,r[0]*z,r[1]*z,r[2]*z,r[3]*z]}
/* glows: one board of soft round lights, one for each colour */
const GLB=document.createElement('canvas'),GLC=new Map();GLB.width=GLB.height=1024;
function glowSpr(X,Y,r,c,al){if(!(al>0)||!(r>0))return;let i=GLC.get(c);if(i==null){if(GLC.size>=256){GLC.clear();GLB.width=1024}i=GLC.size;GLC.set(c,i);const g=GLB.getContext('2d'),a=(i&15)*64+32,b=(i>>4)*64+32,q=g.createRadialGradient(a,b,0,a,b,30);q.addColorStop(0,c);q.addColorStop(1,c+'00');g.fillStyle=q;g.fillRect(a-31,b-31,62,62)}
const o=x.globalCompositeOperation,l=x.globalAlpha,s=x.imageSmoothingEnabled;x.globalCompositeOperation='lighter';x.globalAlpha=Math.min(1,al);x.imageSmoothingEnabled=true;x.drawImage(GLB,(i&15)*64+2,(i>>4)*64+2,60,60,X-r,Y-r,r*2,r*2);x.globalCompositeOperation=o;x.globalAlpha=l;x.imageSmoothingEnabled=s}
/* a bit of ice */
const ICEBIT=(()=>{const c=document.createElement('canvas'),l=44,w=l*.26,g=c.getContext('2d');c.width=80;c.height=28;g.translate(33,14);for(const[k,P]of[['#3f7fb4',[[-l*.7,0],[l*.1,w],[l,0],[l*.1,w*.15]]],['#8fcdf0',[[-l*.7,0],[l*.1,w*.15],[l,0],[l*.05,-w*.45]]],['#eefaff',[[-l*.7,0],[l*.05,-w*.45],[l,0],[0,-w]]]]){g.fillStyle=k;g.beginPath();P.forEach(([X,Y],i)=>g[i?'lineTo':'moveTo'](X,Y));g.fill()}return c})();
window.ICI=l=>{const k=l/44,s=x.imageSmoothingEnabled;x.imageSmoothingEnabled=true;x.drawImage(ICEBIT,-33*k,-14*k,80*k,28*k);x.imageSmoothingEnabled=s};
/* sparks: thin turned boxes, and never more than the eye can follow */
const SLOWPIC=()=>DCAP<1.7;
function drawMotes(){let n=0;for(const f of fx)if(f.vx!=null)n++;if(!n)return;let skip=Math.max(0,n-(SLOWPIC()?90:190));x.save();const M=x.getTransform();for(const f of fx){if(f.vx==null)continue;if(skip>0){skip--;f.t=0;continue}if(Math.abs(f.x-p.x)>VWK+60||Math.abs(f.y-p.y)>VHK+120)continue;const v=Math.hypot(f.vx,f.vy)||1,l=Math.min(9,2+v*.045),c=-f.vx/v,s=-f.vy/v,al=Math.min(1,f.t*5);x.setTransform(M.a*c,M.a*s,-M.a*s,M.a*c,M.a*f.x+M.e,M.a*f.y+M.f);x.globalAlpha=al;x.fillStyle=f.c;x.fillRect(-.8,-1.05,l+1.6,2.1);x.globalAlpha=al*.8;x.fillStyle='#fff';x.fillRect(-.4,-.45,l*.4+.8,.9)}x.restore()}
/* numbers: each figure is drawn once for each colour and size. In a great crush only the newest show */
const NUMC=new Map();function numSet(big,c){const k=big+c;let q=NUMC.get(k);if(q)return q;if(NUMC.size>40)NUMC.clear();const z=2,S=big?28:19,e=document.createElement('canvas'),g=e.getContext('2d'),f='bold '+S+'px system-ui';g.font=f;const W=[...'0123456789!'].map(d=>g.measureText(d).width),cw=Math.ceil(Math.max(...W))+8;e.width=cw*11*z;e.height=(S+12)*z;g.scale(z,z);g.font=f;g.lineWidth=4;g.lineJoin='round';g.strokeStyle='#120a08';g.fillStyle=c;[...'0123456789!'].forEach((d,i)=>{g.strokeText(d,i*cw+4,S+3);g.fillText(d,i*cw+4,S+3)});NUMC.set(k,q={e,W,cw,z,h:S+12,b:S+3});return q}
let NUMN=0;const numCount=()=>{NUMN=0;for(const f of fx)if(f.vx==null&&f.txt!=null&&!f.big)NUMN++;NUMN-=SLOWPIC()?14:26};
function drawNum(f,X,Y){const t=String(f.txt);if(!/^\d+!?$/.test(t))return 0;if(!f.big&&NUMN-->0)return 1;const q=numSet(f.big?1:0,f.c),D=[...t].map(d=>d=='!'?10:+d);let w=0;for(const d of D)w+=q.W[d];X-=w/2;const s=x.imageSmoothingEnabled;x.imageSmoothingEnabled=true;for(const d of D){x.drawImage(q.e,d*q.cw*q.z,0,q.cw*q.z,q.h*q.z,X-4,Y-q.b,q.cw,q.h);X+=q.W[d]}x.imageSmoothingEnabled=s;return 1}
window.LAGOK=1;
