/* Morveth: Grok's new drawings. She glides; 16 pictures for that, 21 for a blow, 19 for a spell, 16 for her fall (art-source/bosses/morveth.py).
   Timing, reach, damage and size are what they always were: the staff lands when the blow counts. */
(()=>{const K='morveth',N='g_morveth2',A=PAGED(N,/*MAP*/),L={walk:A[K+'_walk'],atk:A[K+'_atk'],call:A[K+'_call'],die:A[K+'_die']},im=new Image();
im.onload=()=>{im.onload=null;const g0=L.walk[0],F=FG[N]={[K+'_idle']:[g0,g0,g0,g0],[K+'_walk']:Array(8).fill(g0),[K+'_atk']:[g0,g0,g0],[K+'_call']:[g0],[K+'_die']:[L.die[0],L.die.at(-1)]};
FGI[N]=im;B3[K]=N;const at=(a,v)=>a[Math.max(0,Math.min(a.length-1,Math.round(v)))],E=u=>{u=Math.max(0,Math.min(1,u));return u*u*(3-2*u)};
const m0=monB;monB=function(e,X,Y,ht,left,o){if(e.type==K&&!(e.frz>0)){const t=performance.now(),m=e.mv,s0=(e.seed||0)*16;F[K+'_idle'].fill(L.walk[Math.floor(t/125+s0)%16]);F[K+'_walk'].fill(L.walk[Math.floor(t/72+s0)%16]);
if(m){const q=Math.min(1,m.t/m.w),s=(m.t-m.w)/.42,go=1-.075/m.w;/* wind up, hang, strike in the last instant, stay, straighten */
const a=s<0?q<go?6*E(q/(.72*go)):6+6*(q-go)/(1-go):s<.35?12+2*s/.35:14+6*E((s-.35)/.85),c=s<0?q<go?12.4*E(q/(.8*go)):12.4+3.6*(q-go)/(1-go):s<.45?16:16+2*E((s-.45)/.5);
F[K+'_atk'].fill(m.pose=='throw'?at(L.call,c):at(L.atk,a));F[K+'_call'][0]=at(L.call,c)}else F[K+'_atk'].fill(g0)}return m0(e,X,Y,ht,left,o)};
const f0=fallen;fallen=function(c){if(c.type==K)F[K+'_die'][0]=F[K+'_die'][1]=at(L.die,(12-c.t)/1.15*(L.die.length-1));return f0(c)};
try{const c=MS[K],r=g0[1];if(c&&c.getContext){c.width=r[2];c.height=r[3];c.getContext('2d').drawImage(im,r[0],r[1],r[2],r[3],0,0,r[2],r[3])}}catch(e){}};
PAGES(N,/*PAGES*/,p=>im.src=p)})();
