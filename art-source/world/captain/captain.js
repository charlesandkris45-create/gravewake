/* THE CAPTAIN OF BONES: bone shield, saw sword. His own sheet, with three times the steps (art-source/world/captain/smooth.py).
   His timing, reach, damage and size are what they always were. */
(()=>{const N='g_captain',A=@A,im=new Image();
im.onload=()=>{const L={};for(const k in A)L[k]=A[k].slice();const F=FG[N]={captain_idle:Array(4).fill(A.captain_idle[0]),captain_walk:Array(8).fill(A.captain_walk[0]),captain_atk:[A.captain_atk[2],A.captain_atk[8],A.captain_atk[10]],captain_call:[A.captain_call[4]],captain_die:[A.captain_die[4],A.captain_die[14]]};
FGI[N]=im;B3Z.captain=0.9413;B3.captain=N;const at=(a,v)=>a[Math.max(0,Math.min(a.length-1,Math.round(v)))],sp=(v,P)=>{/* v along a list of [moment, picture] */for(let i=1;i<P.length;i++)if(v<P[i][0]){const[a,b]=P[i-1],[c,d]=P[i];return b+(d-b)*(v-a)/(c-a)}return P.at(-1)[1]};
const m0=monB;monB=function(e,X,Y,ht,left,o){if(e.type=='captain'&&!(e.frz>0)){const t=performance.now(),m=e.mv,W=L.captain_walk,n=W.length;
F.captain_idle.fill(L.captain_idle[Math.floor(t/82+(e.seed||0)*16)%16]);
/* the step he is on, in whole and in part */F.captain_walk.fill(W[Math.floor(e.dash||m?.pose=='rush'?t/18.3:(e.gone||0)/(ht*B3ST.captain)*n/8)%n]);
if(m){const q=Math.min(1,m.t/m.w),s=(m.t-m.w)/.42,K=L.captain_atk;F.captain_atk[0]=m.pose=='rush'?at(K,q*3):at(K,sp(q,[[0,0],[.35,2],[.65,4.4],[1,6]]));F.captain_atk[1]=at(K,sp(s,[[0,6.4],[.09,8],[.2,10],[.4,10]]));F.captain_atk[2]=at(K,sp(s,[[0,10],[.55,10.6],[.95,12.4],[1.25,14]]));
F.captain_call[0]=at(L.captain_call,s>.7?10:q<.42?q/.42*4:4+Math.abs((t/55)%8-4))}}return m0(e,X,Y,ht,left,o)};
const f0=fallen;fallen=function(c){if(c.type=='captain')F.captain_die[0]=F.captain_die[1]=at(L.captain_die,(12-c.t)/.0575);return f0(c)};
try{const c=MS.captain,r=A.captain_idle[0][0];if(c){c.width=r[2];c.height=r[3];c.getContext('2d').drawImage(im,r[0],r[1],r[2],r[3],0,0,r[2],r[3])}}catch(e){}};
im.src='data:image/webp;base64,@U'})();
