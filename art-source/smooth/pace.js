/* =====================================================================
   BUILD 133, NO MORE HITCHES. A big picture is opened off to the side, handed
   to the phone once, one at a time, and kept open only while it is needed
   ===================================================================== */
/* the bosses' pages: there from the place before his on, gone a while after */
const PGS={},PGW={captain:5,warden:14,silith:19,varkhul:10,sexton:48};
window.PAGES=(n,L,go)=>{PGS[n]={k:n.replace(/^g_|2$/g,''),b:L.slice(),on:0,t:0};go(L[0])};
const pgWant=k=>{const w=PGW[k],o=ORD(wave);return en.some(e=>e.type==k)||practice||!!FL||!inTown&&w&&o<=ORD(w)&&o>=ORD(w)-1||[...LIVE.values()].some(Z=>Z.en?.some?.(e=>e.type==k))};
async function pgOpen(n,P){P.on=1;for(let i=0;i<P.b.length;i++){if(typeof P.b[i]=='string'){P.b[i]=blobOf(P.b[i]);await rest2(20)}let m;try{m=await createImageBitmap(P.b[i])}catch(e){m=new Image();m.src=URL.createObjectURL(P.b[i]);await m.decode().catch(()=>0)}FGI[n+'#'+i]=m;warm2(m);await rest2(30)}P.on=2}
setInterval(()=>{if(!p||titleOn)return;const t=performance.now();for(const n in PGS){const P=PGS[n];if(pgWant(P.k)){P.t=t;if(!P.on){pgOpen(n,P);return}}else if(P.on==2&&t-P.t>20000&&!corpses.some(c=>c.type==P.k)){P.on=0;P.b.forEach((_,i)=>{const m=FGI[n+'#'+i];delete FGI[n+'#'+i];if(m?.close)setTimeout(()=>m.close(),1500)});return}}},300);
{const b0=b3Draw;b3Draw=function(n,r,...a){const q=r&&PGOF.get(r);if(q&&!FGI[q]?.width)return;return b0(n,r,...a)}}
