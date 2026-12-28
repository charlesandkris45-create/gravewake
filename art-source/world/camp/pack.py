"""moon.png fire.png front.png flame.png -> bg.txt and campart.js"""
import cv2,numpy as np,base64,os,sys
D=os.path.dirname(os.path.abspath(__file__));m,f,k,s=sys.argv[1:5]
def w(im,q):return 'data:image/webp;base64,'+base64.b64encode(cv2.imencode('.webp',im,[cv2.IMWRITE_WEBP_QUALITY,q])[1]).decode()
bg=w(cv2.imread(m),84);open(D+'/bg.txt','w').write(bg)
a=cv2.imread(f,-1).astype(np.float32)/65535;c=a[...,:3]*a[...,3:];c=c/(1+.75*c.max(-1,keepdims=True)**2)*1.12   # the stones beside the flames keep their drawing
F=w((np.clip(c,0,1)*255).astype(np.uint8),78)
b=cv2.imread(k,-1);A=b[...,3];ys,xs=np.nonzero(A>400);z=b.shape[1]/1288;x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;K=w((b[y0:y1,x0:x1]/257).astype(np.uint8),84);r=[round(float(v)/z,2) for v in(x0,y0,x1-x0,y1-y0)]
S=w(cv2.imread(s),74);print([len(v)//1024 for v in(bg,F,K,S)],r)
open(D+'/campart.js','w').write("""/* the clearing: firelight as a layer of its own, the front stones of the hearth, and thirty-two pictures of a simulated fire */
const CF2={f:IM('%s'),k:IM('%s'),s:IM('%s'),r:%s};
function campLight(g,fl){if(!CF2.f.width)return;g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.74+.26*fl;g.drawImage(CF2.f,0,0,CW,CH2);g.restore()}
function campFire(g,t,fl,glow){glow(644,520,250,'#ff7a22',.13+.12*fl);const S=CF2.s;if(S.width){g.save();g.globalCompositeOperation='lighter';for(const[X,Y,z,o,v,m,al]of[[624,556,.50,9,21,-1,.75],[666,558,.46,20,23,1,.75],[645,562,.80,0,20,1,1]]){const u=(t/1000*v+o)%%32,i=Math.floor(u),q=u-i;for(const[j,w]of[[i,1-q],[(i+1)%%32,q]]){g.globalAlpha=al*w;g.save();g.translate(X,Y);g.scale(m,1);g.drawImage(S,j%%8*224+1,(j>>3)*336+1,222,334,-112*z,-318*z,224*z,336*z);g.restore()}}g.restore()}
if(CF2.k.width)g.drawImage(CF2.k,...CF2.r);glow(644,566,80,'#ff5a14',.20+.18*fl,.35)}
"""%(F,K,S,r))
