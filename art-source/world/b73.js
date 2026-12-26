
/* =====================================================================
   BUILD 74: the Gravewaker is sheets of pictures like everybody else, so
   anybody can redraw him. They are recordings of the moving painting of
   b68.js (art-source/world/puppet/record.js and pack.py), which is no
   longer played live
   ===================================================================== */
PUP.ok=-1;
Object.assign(BIGB.waker1,{z:.992,act:{idle:[12,3.7],walk:[12,0],slash:[22,.60,.55],plunge:[22,.61,.85],cast:[16,.52,.6]}});
Object.assign(BIGB.waker2,{z:1.0393,act:{idle:[12,3.7],dive:[22,.60,.6],cast:[16,.54,.6],storm:[16,.55,.7]}});
Object.assign(BIGB.waker3,{z:1.1139,act:{idle:[12,3.9],slam:[22,.61,.85],roar:[14,.52,.7],die:[14,2.2]}});
/* a blow has most of its pictures where it is fast (S in record.js), and one picture never fades into the next: two swords would be seen */
const WKU=[0,.05,.10,.15,.20,.25,.30,.35,.42,.50,.52,.54,.56,.58,.60,.62,.68,.74,.80,.86,.91,.96];
/* the second of him flies: he hangs above his own shadow */
{const b0=bigDraw;bigDraw=function(k,a,f,hd,X,Y,ht,o={}){if(k[0]!='w')return b0(k,a,f,hd,X,Y,ht,o);if(BIGB[k].act[a].length>2||a=='die'){const N=BIGB[k].act[a][0],u=Math.max(0,Math.min(1,f/(N-1)));if(N==22){let i=0;for(let j=1;j<22;j++)if(Math.abs(WKU[j]-u)<Math.abs(WKU[i]-u))i=j;f=i}else f=Math.round(u*(N-1))}const fl=k=='waker2'?ht*.10:0,H=ht*.98;x.save();x.globalAlpha=(fl?.42:.55)*(o.al??1);x.translate(X,Y);x.scale(1,.32);const q=x.createRadialGradient(0,0,0,0,0,H*.36);q.addColorStop(0,'#000');q.addColorStop(.55,'#000b');q.addColorStop(1,'#0000');x.fillStyle=q;x.beginPath();x.arc(0,0,H*.36,0,7);x.fill();x.restore();b0(k,a,f,hd,X,Y-fl,ht,{...o,shade:0})}}

