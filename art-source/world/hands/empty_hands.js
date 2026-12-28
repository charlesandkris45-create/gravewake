/* EMPTY HANDS: the heroes stand and walk with their arms down and hands open when nothing is worn.
   The Paladin also lowers his left arm when he wears a sword but no shield.
   Load this after index.html's own script. Each hero's pictures (hero_bar_empty.js and so on) are fetched only when they are needed.
   Same frames, timing and feet as the pictures with a weapon. Every other move is left as it is. */
(()=>{const E={},F={bar:'hero_bar_empty.js',nec:'hero_nec_empty.js',sor:'hero_sor_empty.js',pal:'hero_pal_empty.js'},M=new Map();
const drop=n=>{for(const r of[...H2C.keys()])if(r.h2==n)H2C.delete(r);for(const k in ROLLC)if(k.startsWith(n))delete ROLLC[k]};
window.HERO2E=(n,d)=>{const im=new Image();im.onload=()=>{d.im=im;d.img=0;E[n]=d;drop(n);try{createImageBitmap(im).then(b=>d.im=b).catch(()=>{})}catch(e){}};im.src=d.img};
const need=n=>{const f=F[n];if(!f)return;F[n]=0;const s=document.createElement('script');s.src=f;s.onerror=()=>{setTimeout(()=>F[n]=f,5000)};document.head.append(s)};
/* which picture of which move is this one? */
const swap=r=>{const n=r.h2,d=H2[n],e=E[n];let m=M.get(n);if(!m||m.d!=d){m={d,m:new Map()};for(const a in e.fr)d.fr[a].forEach((L,k)=>L.forEach((q,w)=>m.m.set(q,[e.fr[a][k][w],e.frS?.[a][k][w]])));M.set(n,m)}return m.m.get(r)};
const h0=h2Cut;h2Cut=function(r){const n=r.h2,g=n in F?gearOf(n):'',v=g=='none'||g=='none/none'?0:n=='pal'&&g.endsWith('/none')?1:-1;if(v<0)return h0(r);if(!E[n]){need(n);return h0(r)}
const s=swap(r)?.[v];if(!s)return h0(r);const c=H2C.get(r);if(c&&c.st==g)return c;
const b=r.b,d=H2[n],q=n=='pal'?[...s,...b.slice(8)]:s.slice();if(n=='nec'||n=='sor')q.splice(8,2,b[8],b[9]);r.b=q;H2[n]={...d,rec:E[n].rec,im:E[n].im};try{return h0(r)}finally{r.b=b;H2[n]=d}}})();
