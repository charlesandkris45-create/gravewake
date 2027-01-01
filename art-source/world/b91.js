/* =====================================================================
   BUILD 156: THE MONSTERS OF ACT THREE, drawn anew, and five more of them.
   The drawing itself is in b87.js beside Act Two's
   ===================================================================== */
/* his old pictures were six great sheets; he is one of the others now */delete BIGB.ignar;
/* nor are the old beasts fetched any more where there is a new drawing */{const b0=bstLoad;bstLoad=k=>{if(A2N[k])BGOT[k]=2;else b0(k)}}
Object.assign(BST,{slave:{n:'a Forge Slave',ht:106,hp:1.75,dm:1.15,v:.62,s:21,step:.14,small:1},reaper:{n:'a Chain Reaper',ht:104,hp:1.05,dm:1,v:.86,s:17,step:.16,small:1},ember:{n:'an Ember Witch',ht:80,hp:.7,dm:.8,v:.8,s:15,step:.14,base:'scrapper',small:1},slag:{n:'a Slag Crawler',ht:64,hp:1.35,dm:1.05,v:.78,s:21,step:.2,base:'scrapper',small:1},widow:{n:'an Ash Widow',ht:98,hp:.85,dm:1,v:.95,s:16,step:.16,small:1}});
Object.assign(BATK,{
/* the anvil comes down */slave:[{near:0,far:124,cd:2.9,w:.68,r:.5,go(e,a){const o=bAt(e,a,58);bMark(e,o.x,o.y,80,.68,1.3,'ignar0')},hit(e,a){const o=bAt(e,a,58);anim('shock',{x:o.x,y:o.y+8,r:104,c:'#ff8a3a',dust:1,d:.45});vShake(.2);sfx('boom')}}],
/* near, a slash; further off, the hook, and it drags you in */reaper:[{near:0,far:100,cd:2.2,w:.40,r:.35,go(e,a){const o=bAt(e,a,48);bMark(e,o.x,o.y,58,.40,1.1,'waker9')},hit(e,a){anim('cleave',{x:e.x,y:e.y-28,r:80,a:a-2.2,red:1,d:.30});sfx('swing')}},
{near:130,far:330,cd:6.4,w:.6,r:.6,go(){sfx('swing')},hit(e){const a=aim(e);bAll('waker9',()=>bolt(e,a,400,'#c8a080',{hook:e,r:11,t:.85,pull:e,dmg:e.dmg*.5}))}}],
/* coals out of her cage */ember:[{near:90,far:360,cd:3.3,w:.42,r:.35,go(){},hit:BATK.imp[0].hit},
{near:0,far:120,cd:4,w:.5,r:.4,go(e,a){},hit(e,a){bAll('ignar2',()=>{for(const i of[-.34,0,.34])bolt({x:e.x,y:e.y-8,dmg:e.dmg*.8},a+i,230,'#ff7a30',{r:8})});e.away=1;sfx('cast')}}],
/* a bite, or a mouthful of fire */slag:[{near:0,far:96,cd:2.5,w:.46,r:.35,go(e,a){const o=bAt(e,a,50);bMark(e,o.x,o.y,56,.46,1.2,'waker9')},hit(e,a){e.dash={vx:Math.cos(a)*300,vy:Math.sin(a)*300,t:.12,dm:.3};sfx('hit')}},BATK.hound[1]],
/* she is on you before you have turned round */widow:[{near:0,far:96,cd:2.1,w:.38,r:.35,go(e,a){const o=bAt(e,a,46);bMark(e,o.x,o.y,56,.38,1.1,'waker9')},hit(e,a){anim('cleave',{x:e.x,y:e.y-26,r:72,a:a-2.2,red:1,d:.28});sfx('swing')}},
{near:110,far:300,cd:4.6,w:.5,r:.25,go(){},hit(e,a){e.dash={vx:Math.cos(a)*520,vy:Math.sin(a)*520,t:.36,dm:1};sfx('magic')}}]});
/* in Act 3 some of the old four give way to the new five: in the city one lot, in the forge the other */
{const b0=bstTurn;bstTurn=function(e,k){if(!practice&&!window.BSTASK){const s=a2Set(wave),q=Math.random();if(s=='city')k=k=='ash'?q<.26?'reaper':q<.48?'widow':k:k=='imp'&&q<.42?'ember':k;else if(s=='forge')k=k=='ash'&&q<.38?'slave':k=='hound'&&q<.55?'slag':k}return b0(e,k)}}
{const d0=die;die=function(e){d0(e);if(e.b||!e.nu)return;const k=e.nu;if(k=='slave'||k=='slag'){zpuff(0,e.x,e.y,.9);chips(e.x,e.y-20,9,['#5a4a40','#ff8a3a','#2a2220'],.9,6)}else if(k=='ember')anim('mblast',{x:e.x,y:e.y-20,w:70,d:.42});else if(k=='widow')zpuff(0,e.x,e.y-16,.9)}}
