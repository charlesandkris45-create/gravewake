
/* =====================================================================
   BUILD 69: the gear is there from the first moment (the hero screen used
   to leave it hidden behind it), and the skill tester's panel stays out of town
   ===================================================================== */
document.head.insertAdjacentHTML('beforeend','<style>#menu.heroes:not([style*="block"])~#snd,#menu.skt:not([style*="block"])~#snd{display:block}body.lab.intown #labBox{display:none!important}</style>');
{const h0=hud;hud=function(){h0();document.body.classList.toggle('intown',!!inTown)}}
