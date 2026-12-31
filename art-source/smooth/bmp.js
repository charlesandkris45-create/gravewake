/* build 133: big pictures, opened off to the side (first in the page, everything after may need it) */
const blobOf=u=>{const i=u.indexOf(','),s=atob(u.slice(i+1)),b=new Uint8Array(s.length);for(let k=0;k<b.length;k++)b[k]=s.charCodeAt(k);return new Blob([b],{type:u.slice(5,u.indexOf(';'))})};
const WARMQ=[],warm2=i=>{if(i?.width)WARMQ.push(i)};setInterval(()=>{const i=WARMQ.shift();if(!i?.width)return;try{x.save();x.globalAlpha=.004;x.drawImage(i,0,0,2,2,0,0,1,1);x.restore()}catch(e){}},90);
const rest2=ms=>new Promise(r=>setTimeout(r,ms));
/* a picture opened away from the game's own thread. An old phone gets it the old way */
window.BMPOF=u=>{let b=null;try{b=blobOf(u)}catch(e){}return(b&&window.createImageBitmap?createImageBitmap(b):Promise.reject()).catch(()=>{const i=IM(u);return i.decode().then(()=>i)}).then(i=>{warm2(i);return i})};
