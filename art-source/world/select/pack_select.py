"""The character select screen: the four hero pictures at the fire, into art-source/world/select.js (put into the page by ins.py).
   python3 pack_select.py      From the Hero Changes chat, build 89b"""
import base64,io,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/'
D=dict(Sorcerer=('Sorceress',268,.44,0,[.93,.10],'#8f7cff'),Barbarian=('Barbarian',250,.60,0,None,None),Necromancer=('Necromancer',240,.54,1,[.89,.10],'#28e070'),Paladin=('Paladin',268,.52,0,[.86,.47],'#ffd35a')); HEAD=dict(Sorcerer=(.32,.11),Barbarian=(.63,.0),Necromancer=(.47,.08),Paladin=(.505,.0))
o=[]
for n,(f,h,ax,fl,gl,c) in D.items():
  im=Image.open(H+f'{f}.png'); b=io.BytesIO(); im.save(b,'WEBP',quality=90,method=6,alpha_quality=100); print(n,im.size,len(b.getvalue()))
  o.append(f"{n}:{{i:IM('data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}'),h:{h},ax:{ax},f:{fl},gl:{'['+str(gl[0])+','+str(gl[1])+']' if gl else 0},c:'{c or ''}',hd:[{HEAD[n][0]},{HEAD[n][1]}]}}")
new="/* the four heroes at the fire are their own hero pictures; the old ones stay underneath in case a picture will not load */\nconst CAMPNEW={"+',\n'.join(o)+"""};
function campWarm(n){const N=CAMPNEW[n];if(N.w)return N.w;const i=N.i,c=document.createElement('canvas');c.width=i.width;c.height=i.height;const g=c.getContext('2d'),L=CAMPAT[n].x<644!=!!N.f,q=g.createLinearGradient(L?0:i.width,0,L?i.width:0,0);q.addColorStop(.25,'#000');q.addColorStop(1,'#ff8a3a');g.drawImage(i,0,0);g.globalCompositeOperation='source-in';g.fillStyle=q;g.fillRect(0,0,i.width,i.height);return N.w=c}
function campDraw(g,n,q,on,fl,t,glow){const N=CAMPNEW[n],i=N.i,z=N.h/i.height*(1+.004*Math.sin(t/900+q.x)),w=i.width*z,ox=N.f?-1:1;g.save();g.translate(q.x,q.y);g.scale(ox,1);g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';g.globalAlpha=1;g.drawImage(i,-w*N.ax,-i.height*z,w,i.height*z);g.globalCompositeOperation='lighter';g.globalAlpha=(on?.13:.03)+.10*fl;g.drawImage(campWarm(n),-w*N.ax,-i.height*z,w,i.height*z);g.restore();if(N.gl)glow(q.x+ox*w*(N.gl[0]-N.ax),q.y-N.h*(1-N.gl[1]),n=='Paladin'?60:70,N.c,(n=='Paladin'?.14:.26)+.10*Math.sin(t/280))
if(on){const X3=q.x+ox*w*(N.hd[0]-N.ax),Y3=q.y-N.h*(1-N.hd[1])-16+Math.sin(t/180)*5;g.fillStyle='#ffd98a';g.strokeStyle='#120a16';g.lineWidth=4;g.beginPath();g.moveTo(X3-15,Y3-16);g.lineTo(X3+15,Y3-16);g.lineTo(X3,Y3+2);g.closePath();g.stroke();g.fill()}}
"""
open(H+'../select.js','w',encoding='utf8').write(new)
