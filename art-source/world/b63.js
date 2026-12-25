
/* =====================================================================
   BUILD 64: Whirlwind for as long as it is held and the rage lasts; snow
   that knows a floor from a wall; a picture of its own for each set power
   ===================================================================== */
/* ---- hold it and he does not stop until you let go or there is nothing left to spin on ---- */
let WHOLD=null;const WDRAIN=17;
{const down=(id,key)=>{if(id=='whirl'&&run&&!inTown&&p&&!(p.dying>0))WHOLD={key,at:performance.now(),on:0}},up=key=>{if(WHOLD&&WHOLD.key==key){if(WHOLD.on&&p){p.spin=Math.min(p.spin,.10);p.vort=0}WHOLD=null}},idAt=b=>{const S2=[...$('skills').children].indexOf(b);return S2>=0?p?.st?.bar?.[S2]:SKBYN[(b.getAttribute('aria-label')||'').replace(', from your gear','')]};
for(const box of[$('skills'),gearRow,labBox])box.addEventListener('pointerdown',e=>{const b=e.target.closest('button');if(b)down(idAt(b),'p'+e.pointerId)},true);for(const t of['pointerup','pointercancel'])addEventListener(t,e=>up('p'+e.pointerId),true);
addEventListener('keydown',e=>{if(!e.repeat&&/^[1-4]$/.test(e.key))down(p?.st?.bar?.[e.key-1],'k'+e.key)},true);addEventListener('keyup',e=>up('k'+e.key),true);addEventListener('blur',()=>{if(WHOLD)up(WHOLD.key)});
const u0=update;update=function(dt){if(WHOLD&&p&&!inTown&&p.spin>0&&performance.now()-WHOLD.at>260){WHOLD.on=1;p.r-=TM.free&&tmIs?0:(WDRAIN+C.rg)*dt;if(p.r<=0){p.r=0;p.spin=Math.min(p.spin,.12);WHOLD=null;say('No rage left')}else p.spin=Math.max(p.spin,.30)}else if(WHOLD&&WHOLD.on&&!(p?.spin>0))WHOLD=null;u0(dt)}}
SKD.whirl={...SKD.whirl,t:'Spin through your enemies and hit everything you touch. Hold it to keep spinning until your rage runs out.'};

/* ---- snow lies on the floor. It does not lie on the front of a wall ---- */
function floorCut(im,X,Y,rx,ry){const Q=6,W=Math.ceil(rx*2/Q),H=Math.ceil(ry*2/Q),c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d'),I=g.createImageData(W,H);let all=1;for(let j=0;j<H;j++)for(let i=0;i<W;i++){const f=stands(X-rx+(i+.5)*Q,Y-ry+(j+.5)*Q,1);if(!f)all=0;I.data[(j*W+i)*4+3]=f?255:0}if(all)return im;g.putImageData(I,0,0);const o=document.createElement('canvas');o.width=im.width;o.height=im.height;const h=o.getContext('2d');h.drawImage(im,0,0);h.globalCompositeOperation='destination-in';h.imageSmoothingEnabled=true;h.drawImage(c,0,0,o.width,o.height);return o}
UNDER.snowbed=(a,q)=>{const S=snowArt(),u=q*a.d,L=a.m.t0,g=Math.min(1,u*1.6)*Math.min(1,(a.d-u)/1.3),k=Math.min(2,u/L*3.4),i=Math.floor(k),f=k-i,R1=a.m.rad*1.12;if(!a.bed)a.bed=RM.grid?S.bed.map(b=>floorCut(b,a.x,a.y,R1,R1*.8)):S.bed;const P=(c,al)=>{x.globalAlpha=al*g;x.drawImage(c,a.x-R1,a.y-R1*.8,R1*2,R1*1.6)};x.save();P(a.bed[i],.92);if(i<2)P(a.bed[i+1],.92*f);x.restore();x.globalAlpha=1};
