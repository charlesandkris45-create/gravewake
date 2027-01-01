/* =====================================================================
   BUILD 151: the way out of the Frozen Star is the ice cave itself. While she
   lives, ice fills its mouth; when she falls, a cold light comes up from inside
   ===================================================================== */
{const CAVE=IM('data:image/webp;base64,@STARGATE@'),w0=wayOut;let was=null,T0=0;wayOut=function(c){if(RM.arena!='morveth'||FL||!CAVE.width)return w0(c);const t=performance.now(),Y=108,z=.96,w=CAVE.width*z,h=CAVE.height*z;if(was!==open){T0=was==null?0:t;was=open}const u=T0?Math.min(1,(t-T0)/1100):1,o=open?u:0;
x.fillStyle='#0006';x.beginPath();x.ellipse(c,Y-16,w*.45,16,0,0,7);x.fill();x.drawImage(CAVE,c-w/2,Y-h,w,h);
if(open){glowAt(c,Y-120,120,'#4aa8ee',.5*o+.06*Math.sin(t/500));glowAt(c,Y-40,130,'#6ab8ff',.42*o);for(let i=0;i<12;i++){const v=(t/2800+i/12)%1;x.globalAlpha=Math.sin(v*3.14)*.6*o;x.fillStyle='#bfe4ff';x.fillRect(c+Math.sin(i*2.3+v*2)*50,Y-20-v*150,2,2)}x.globalAlpha=1}
if(o<1&&GRT){x.save();x.globalAlpha=1-o;grit('w_ice0',c-36,Y-22,1.05);grit('w_ice1',c+38,Y-20,1.1);grit('w_ice0',c+2,Y-12,1.2);x.restore()}}}
