/* the Gravebound Hulk: his own drawings with in-between pictures. Timing, reach and damage are what they always were */
BSTSET('hulk',{"p":"@IMG@","m":@MAP@});
if(!window.HULK2){window.HULK2=1;const sp=(v,P)=>{for(let i=1;i<P.length;i++)if(v<P[i][0]){const[a,b]=P[i-1],[c,d]=P[i];return b+(d-b)*(v-a)/(c-a)}return P.at(-1)[1]};
const m0=minion;minion=function(e,X,Y,ht,...z){const F=e.nu=='hulk'&&FG.b_hulk;if(!F||!F.hulk_atk)return m0(e,X,Y,ht,...z);const D=F.D2||(F.D2={idle:F.hulk_idle.slice(),walk:F.hulk_walk.slice(),atk:F.hulk_atk.slice()}),S=F.S2||(F.S2={});
/* the game asks for one of 4, 8 or 5 pictures; whichever it asks for, it gets the right one of the many */
if(F.hulk_idle.length!=4){F.hulk_idle=Array(4).fill(D.idle[0]);F.hulk_walk=Array(8).fill(D.walk[0]);F.hulk_atk=Array(5).fill(D.atk[0])}
const t=performance.now(),nI=D.idle.length,nW=D.walk.length;F.hulk_idle.fill(D.idle[Math.floor(t/210+e.seed*nI)%nI]);F.hulk_walk.fill(D.walk[Math.floor((e.gone||0)/(ht*BST.hulk.step)*nW/6)%nW]);let P=1;const c=e.cast;
if(e.dash)P=3;else if(c){const A=c.A;P=!c.done?sp(c.w?c.t/c.w:1,[[0,0],[.45,1],[1,1]]):sp(A.r?(c.t-c.w)/A.r:1,[[0,1.4],[.12,3],[.45,3.1],[.75,4.4],[1,6]])}else if(e.atk>0)P=sp(1-Math.min(1,e.atk/.4),[[0,.5],[.2,1],[.4,3],[.58,3.1],[.8,4.4],[1,6]]);
F.hulk_atk.fill(D.atk[Math.max(0,Math.min(D.atk.length-1,Math.round(P*(D.atk.length-1)/6)))]);return m0(e,X,Y,ht,...z)}}
