/* =====================================================================
   BUILD 143: the heroes run
   A picture of the run is a body without a weapon. What he wears is put in his hand as in the walk, moved with his chest.
   ===================================================================== */
(()=>{const F={bar:1,pal:1,nec:1,sor:1},R={},P=new Map(),WK={};
/* how much ground each picture covers: a foot that is down stays where it is, and in the air he flies further. 0 is a picture that is passed over, because the legs in it have run together: 5 and 13 of the armoured two, and six of the Necromancer's */
const W={bar:[1,1,1.1,1.5,2.7,0,3.1,2.4],pal:[1,1,1.1,1.5,2.7,0,3.1,2.4],nec:[2,0,2.6,0,2.7,0,3.1,2.4],sor:[1,1,1.1,1.5,1.7,1.5,2.7,2.3]},SUM=25.6,AT={};for(const n in W){let s=0;AT[n]=[];for(let i=0;i<16;i++){AT[n].push(s);s+=W[n][i%8]}}
window.RUNC=n=>SUM*(n=='sor'||n=='nec'?.0515:.0545);/* ground for one whole round, in heights of his own */
window.HERO2R=(n,k,d)=>{const im=new Image();im.onload=()=>{d.im=im;d.img=0;(R[n]=R[n]||{})[k]=d;for(const r of[...H2C.keys()])if(r.run&&r.h2==n)H2C.delete(r);try{createImageBitmap(im).then(b=>d.im=b).catch(()=>{})}catch(e){}};im.src=d.img};
const ask={},need=(n,k)=>{const f='hero_'+n+'_run'+(k=='e'?'_empty':'')+'.js';if(ask[f])return;ask[f]=1;const s=document.createElement('script');s.src=f;s.onerror=()=>setTimeout(()=>ask[f]=0,5000);document.head.append(s)};
/* open hands when there is nothing to hold */
const kind=(n,g)=>g=='none'||g=='none/none'?'e':'w';
window.RUNSET=n=>{if(!F[n]||!H2[n])return null;const k=kind(n,gearOf(n));if(!R[n]?.[k]){need(n,k);return null}let S=P.get(n);if(!S){WK[n]=H2[n].fr.walk;S=Array.from({length:16},(_,f)=>Array.from({length:16},(_,r)=>{const q=[0,0,90,130,45,125];q.h2=n;q.run=1;q.f=f;q.row=r;return q}));P.set(n,S)}return S};
window.RUNPIC=(n,q)=>{const u=q*SUM;let f=15;while(AT[n][f]>u||!W[n][f%8])f--;return f};
const h0=h2Cut;h2Cut=function(r){if(!r.run)return h0(r);const n=r.h2,d=H2[n],g=gearOf(n),k=kind(n,g),e=R[n]?.[k];if(!e)return h0(WK[n][r.f>>1][r.row]);let c=H2C.get(r);if(c&&c.st==g)return c;H2C.delete(r);while(H2C.size>300)H2C.delete(H2C.keys().next().value);
const mage=n=='nec'||n=='sor',[X,Y,w,h,ox,oy,ax,ay,bx,by]=e.fr[r.f][r.row],A=WK[n][r.f>>1][r.row].b,b=A.slice(),rec={R:[X,Y,w,h],im:e.im};b[1]=0;b[2]=ox;b[3]=oy;
/* between two steps the hand is half way from the one to the other, and the weapon goes with it */
let mx=ax,my=ay,da=0;if(r.f&1){const B=WK[n][((r.f>>1)+1)%8][r.row].b;mx=(ax+bx+B[8]-A[8])/2;my=(ay+by+B[9]-A[9])/2;const t=((B[10]-A[10]+540)%360+360)%360-180;if(Math.abs(t)<40)da=t/2;else{mx=ax;my=ay}}
b[6]+=mx;b[7]+=my;b[8]+=mx;b[9]+=my;b[10]+=da;if(n=='pal'){b[12]+=ax;b[13]+=ay}
if(k=='e'){b[4]=-1}
if(mage){/* staff, body and hand as in the walk, only the body is another */const z=d.rec.slice(),e2=[X,Y,w,h];e2.im=e.im;z.push(e2);b[0]=z.length-1;const o=r.b;r.b=b;H2[n]={...d,rec:z};try{return h0(r)}finally{r.b=o;H2[n]=d}}
c=palCut(d,{b},g,rec);H2C.set(r,c);return c}
})();
/*SPLIT*/
/* ---- walking and running go by how fast he really moves: from 120 dots a second he runs, under 95 he walks. The feet keep their place in the round when the one becomes the other ---- */
const RUN={on:0,go:0,v:0,s:0,t:0,q:0,snap:0};
{const f0=figHero;figHero=function(a,H,...z){const n=HFIG[cls],d=H2[n];RUN.on=0;if(!d||GHOST)return f0(a,H,...z);const S=window.RUNSET?.(n);if(a!='walk'||p.stride==null){RUN.go=0;return f0(a,H,...z)}
const t=performance.now(),e=(t-RUN.t)/1000,m=Math.max(0,p.stride-RUN.s),s0=p.stride,ST=(n=='sor'||n=='nec'?.1:.125)*H/H2STEP[n];
if(e>.25||m>400){RUN.v=0;RUN.t=t}else if(e>.004){RUN.v+=(Math.min(m/e,900)-RUN.v)*(1-Math.exp(-e*16));RUN.t=t}
RUN.go=RUN.v>(RUN.go?95:120)?1:0;const run2=RUN.go&&S?1:0;
if(RUN.snap){RUN.q=Math.ceil(RUN.q*2-.02)/2;RUN.snap=0}/* the first picture is a foot on the ground */
else if(m<400)RUN.q+=m/(run2?RUNC(n)*H:ST*8);RUN.q%=1;RUN.s=s0;
p.stride=(Math.floor(RUN.q*8)%8+.5)*ST;const w=d.fr.walk;if(run2){RUN.f=RUNPIC(n,RUN.q);d.fr.walk=Array(8).fill(S[RUN.f])}RUN.on=run2;
try{return f0(a,H,...z)}finally{d.fr.walk=w;p.stride=s0;RUN.on=0}}}
