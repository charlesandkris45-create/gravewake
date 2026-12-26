
/* =====================================================================
   BUILD 70: the Gravewaker is the painting. The three pictures of him are
   cut into their parts (art-source/world/puppet/cut.py); every part has a
   depth, hangs on a skeleton, and is drawn by the graphics chip, so he
   turns, breathes, burns and strikes without a single frozen frame
   ===================================================================== */
const PUP={ok:0,ask:0,S:{},gl:null,cv:null,N:0},PUPW=1500;
const PUPV='attribute vec3 p;attribute vec2 u;varying vec2 v;varying float z;void main(){v=u;z=p.z;gl_Position=vec4(p.x,p.y,0.,1.);}';
const PUPF=`precision highp float;varying vec2 v;varying float z;uniform sampler2D c,a,d;uniform vec2 px;uniform float t,fl,bl,ic,sh,al;uniform vec3 L;
float h(vec2 q){return fract(sin(dot(q,vec2(127.1,311.7)))*43758.5453);}
float n(vec2 q){vec2 i=floor(q),f=fract(q);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1.,0.)),f.x),mix(h(i+vec2(0.,1.)),h(i+vec2(1.,1.)),f.x),f.y);}
void main(){float fm=texture2D(d,v).g;vec2 q=v/px;/* fire climbs: the picture of it is bent by something that is always rising */
vec2 w=vec2(n(q*.030+vec2(0.,t*2.6))-.5,n(q*.034+vec2(7.,t*3.1))-.5)*vec2(15.,20.)+vec2(n(q*.09+vec2(3.,t*6.))-.5,n(q*.1+vec2(9.,t*7.))-.5)*7.;vec2 k=v+w*px*smoothstep(.12,.6,fm)*(.75+.5*fl);
vec3 col=texture2D(c,k).rgb;float A=texture2D(a,k).r;float f2=texture2D(d,k).g;
float e=2.2;float gx=texture2D(d,v+vec2(px.x*e,0.)).r-texture2D(d,v-vec2(px.x*e,0.)).r,gy=texture2D(d,v+vec2(0.,px.y*e)).r-texture2D(d,v-vec2(0.,px.y*e)).r;
vec3 N=normalize(vec3(-gx*7.,gy*7.,1.));float li=dot(N,normalize(L));float so=1.-smoothstep(.2,.7,f2);
col*=mix(1.,.66+.62*max(0.,li),so);/* the light of his own fire on the undersides */col+=vec3(.22,.020,.008)*so*A*max(0.,-N.y)*(.45+fl)*(.8+.4*n(vec2(t*5.,1.)));
float fk=.92+.38*n(q*.02+vec2(0.,t*3.4))+.55*fl;col=mix(col*1.14,col*fk*vec3(1.06,.90,.86),smoothstep(.15,.6,f2));
col=mix(col,vec3(1.,.86,.78)*A,bl);col=mix(col,(vec3(.30,.55,.85)*dot(col,vec3(.5))*1.6+vec3(.05,.10,.16)*A),ic);
if(sh>0.){gl_FragColor=vec4(0.,0.,0.,A*sh);return;}gl_FragColor=vec4(min(col,vec3(1.)),A)*al;}`;
window.PUPSET=d=>{const J=[];for(const k in d)for(const n in d[k]){const o=d[k][n],I=['c','a','d'].map(q=>IM('data:image/webp;base64,'+o[q]));J.push(Promise.all(I.map(i=>i.decode())).then(()=>{(PUP.S[k]||(PUP.S[k]={}))[n]={b:o.b,I}}))}Promise.all(J).then(pupInit).catch(()=>{PUP.ok=-1})};
function pupInit(){try{const cv=PUP.cv||(PUP.cv=document.createElement('canvas'));cv.width=cv.height=PUP.N=Math.min(900,Math.round(560*Math.max(1,Math.min(1.6,devicePixelRatio||1))));if(!PUP.gl)cv.addEventListener('webglcontextlost',e=>{e.preventDefault();PUP.ok=0});if(!PUP.gl)cv.addEventListener('webglcontextrestored',()=>pupInit());const g=PUP.gl=cv.getContext('webgl',{alpha:true,premultipliedAlpha:true,antialias:false,depth:false,preserveDrawingBuffer:true});if(!g)throw 0;
const S=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);if(!g.getShaderParameter(o,g.COMPILE_STATUS))throw Error(g.getShaderInfoLog(o));return o},P=PUP.P=g.createProgram();g.attachShader(P,S(g.VERTEX_SHADER,PUPV));g.attachShader(P,S(g.FRAGMENT_SHADER,PUPF));g.linkProgram(P);if(!g.getProgramParameter(P,g.LINK_STATUS))throw Error('link');g.useProgram(P);PUP.U={};for(const n of['c','a','d','px','t','fl','bl','ic','sh','al','L'])PUP.U[n]=g.getUniformLocation(P,n);g.uniform1i(PUP.U.c,0);g.uniform1i(PUP.U.a,1);g.uniform1i(PUP.U.d,2);g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);PUP.ap=g.getAttribLocation(P,'p');PUP.au=g.getAttribLocation(P,'u');
const tc=document.createElement('canvas'),q=tc.getContext('2d',{willReadFrequently:true});
for(const k in PUP.S)for(const n in PUP.S[k]){const o=PUP.S[k][n],[x0,y0,x1,y1]=o.b,nx=Math.max(5,Math.round((x1-x0)/26)),ny=Math.max(5,Math.round((y1-y0)/26));o.T=o.I.map(i=>{const T=g.createTexture();g.bindTexture(g.TEXTURE_2D,T);g.pixelStorei(g.UNPACK_COLORSPACE_CONVERSION_WEBGL,g.NONE);g.texImage2D(g.TEXTURE_2D,0,g.RGB,g.RGB,g.UNSIGNED_BYTE,i);for(const[a,b]of[[g.TEXTURE_MIN_FILTER,g.LINEAR],[g.TEXTURE_MAG_FILTER,g.LINEAR],[g.TEXTURE_WRAP_S,g.CLAMP_TO_EDGE],[g.TEXTURE_WRAP_T,g.CLAMP_TO_EDGE]])g.texParameteri(g.TEXTURE_2D,a,b);return T});
tc.width=nx+1;tc.height=ny+1;q.drawImage(o.I[2],0,0,nx+1,ny+1);const D=q.getImageData(0,0,nx+1,ny+1).data,V=[],uv=[],E=[];for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){V.push([x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny,D[(j*(nx+1)+i)*4]/255]);uv.push(i/nx,j/ny)}for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i,b=a+nx+1;E.push(a,a+1,b,a+1,b+1,b)}
o.V=V;o.n=E.length;o.px=[1/o.I[0].naturalWidth,1/o.I[0].naturalHeight];o.A=new Float32Array(V.length*3);o.vb=g.createBuffer();o.ub=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,o.ub);g.bufferData(g.ARRAY_BUFFER,new Float32Array(uv),g.STATIC_DRAW);o.ib=g.createBuffer();g.bindBuffer(g.ELEMENT_ARRAY_BUFFER,o.ib);g.bufferData(g.ELEMENT_ARRAY_BUFFER,new Uint16Array(E),g.STATIC_DRAW)}
PUP.ok=1;for(const k of['waker1','waker2','waker3'])if(bigAsk[k])pupHave(k)}catch(e){PUP.ok=-1;PUP.err=String(e);for(const k of['waker1','waker2','waker3'])if(bigAsk[k]){delete bigAsk[k];bigLoad(k)}}}
const pupHave=k=>{BGOTS[k]={};for(const a in BIGB[k].act)BGOTS[k][a]=1};
{const l0=bigLoad;bigLoad=function(k){if(!k.startsWith('waker')||PUP.ok<0)return l0(k);if(bigAsk[k])return;bigAsk[k]=1;if(PUP.ok)return pupHave(k);if(PUP.ask)return;PUP.ask=1;const s=document.createElement('script');s.src='pup.js';s.onload=()=>s.remove();s.onerror=()=>{s.remove();PUP.ok=-1;delete bigAsk[k];l0(k)};document.head.append(s)}}

/* ---- how he holds himself. Times 0..1, eased from one to the next ---- */
const pupK=(t,K)=>{for(let i=1;i<K.length;i++)if(t<=K[i][0]){const[a,A]=K[i-1],[b,B]=K[i];let u=(t-a)/(b-a);u=u*u*(3-2*u);const o={};for(const k in A)o[k]=A[k]*(1-u);for(const k in B)o[k]=(o[k]||0)+B[k]*u;return o}return{...K.at(-1)[1]}};
/* a1 a2 a3 shoulder, elbow, wrist of the sword arm · h0 h1 the other · ln lean into you · cr crouch · tw turn · rl tip · hr hn head · wd cloth blown · fl fire · fw fo wings up, wings folded · r1 r2 arms · jw jaw · up height · sc size */
const PACT={
1:{slash:[[0,{}],[.34,{a1:1.15,a2:.55,a3:.75,tw:-.42,rl:-.05,ln:-.10,h0:-.25,h1:.2,wd:-60,fl:.4,hr:-.06}],[.50,{a1:1.35,a2:.65,a3:.95,tw:-.52,rl:-.07,ln:-.14,h0:-.3,h1:.25,wd:-75,fl:.7,hr:-.08}],[.62,{a1:-.35,a2:-.35,a3:-.75,tw:.40,rl:.09,ln:.30,cr:.07,h0:.35,h1:-.3,wd:110,fl:1,hr:.08,sc:.05}],[.78,{a1:-.55,a2:-.45,a3:-1.05,tw:.50,rl:.10,ln:.26,cr:.06,h0:.35,h1:-.3,wd:80,fl:.7,hr:.08,sc:.04}],[1,{}]],
plunge:[[0,{}],[.34,{a1:1.75,a2:.75,a3:.35,ln:-.16,up:26,h0:-.7,h1:-.4,wd:-20,fl:.6,hn:-10,tw:-.1}],[.50,{a1:1.95,a2:.80,a3:.45,ln:-.22,up:44,h0:-.85,h1:-.5,wd:-30,fl:1,hn:-14,tw:-.12}],[.62,{a1:-.42,a2:-.30,a3:-.02,ln:.34,cr:.20,h0:.30,h1:-.25,wd:55,fl:1.3,hn:16,sc:.06,tw:.10}],[.86,{a1:-.42,a2:-.30,a3:-.02,ln:.30,cr:.19,h0:.28,h1:-.2,wd:30,fl:.9,hn:8,sc:.05,tw:.10}],[1,{}]],
cast:[[0,{}],[.28,{h0:.45,h1:.65,ln:.14,cr:.05,a1:.10,tw:.22,fl:.3,hn:10,wd:25}],[.52,{h0:-.55,h1:-.42,ln:-.18,up:18,a1:-.12,a3:-.2,tw:-.16,fl:1.6,hn:-14,wd:-50,hr:.05}],[.84,{h0:-.5,h1:-.36,ln:-.15,up:16,a1:-.1,a3:-.2,tw:-.12,fl:1.2,hn:-10,wd:-40,hr:.05}],[1,{}]]},
2:{dive:[[0,{fw:0,fo:.32}],[.32,{fw:.55,fo:-.05,r1:.9,r2:.5,ln:-.24,up:95,hn:-14,fl:.7,wd:-10,sc:-.04}],[.48,{fw:.68,fo:-.10,r1:1.05,r2:.6,ln:-.30,up:125,hn:-18,fl:1,wd:-14,sc:-.05}],[.62,{fw:-.55,fo:.75,r1:-.40,r2:-.5,ln:.50,up:-62,cr:.08,hn:22,fl:1.5,wd:26,sc:.12}],[.80,{fw:-.40,fo:.60,r1:-.30,r2:-.4,ln:.40,up:-55,cr:.06,hn:16,fl:.9,sc:.09}],[1,{fw:0,fo:.32}]],
cast:[[0,{fo:.32}],[.32,{fw:-.25,fo:.95,r1:-.55,r2:-.75,ln:.22,up:-14,hn:20,fl:.4,cr:.04}],[.54,{fw:.30,fo:-.12,r1:.62,r2:.30,ln:-.16,up:30,hn:-14,fl:1.8,sc:.05}],[.86,{fw:.26,fo:-.08,r1:.55,r2:.26,ln:-.13,up:26,hn:-10,fl:1.3,sc:.04}],[1,{fo:.32}]],
storm:[[0,{fo:.32}],[.36,{fw:.45,fo:.10,r1:1.3,r2:.4,ln:-.20,up:50,hn:-20,fl:.9}],[.55,{fw:.62,fo:-.14,r1:1.75,r2:.35,ln:-.26,up:78,hn:-26,fl:1.8,sc:.05}],[.86,{fw:.56,fo:-.10,r1:1.68,r2:.35,ln:-.24,up:72,hn:-24,fl:1.5,sc:.05}],[1,{fo:.32}]]},
3:{slam:[[0,{fo:.18}],[.34,{r1:1.15,r2:.3,ln:-.20,up:46,fw:.30,fo:-.06,hn:-18,jw:.7,fl:.7}],[.49,{r1:1.35,r2:.35,ln:-.26,up:60,fw:.38,fo:-.10,hn:-24,jw:1,fl:1}],[.62,{r1:-.16,r2:-.18,ln:.44,up:-46,fw:-.30,fo:.45,hn:26,jw:1.2,fl:1.8,sc:.08}],[.84,{r1:-.12,r2:-.14,ln:.36,up:-40,fw:-.22,fo:.36,hn:18,jw:.9,fl:1.1,sc:.06}],[1,{fo:.18}]],
roar:[[0,{fo:.18}],[.30,{ln:.24,up:-26,fw:-.22,fo:.60,hn:26,jw:-.6,r1:-.1,fl:.2}],[.52,{ln:-.22,up:34,fw:.36,fo:-.12,hn:-22,jw:1.7,r1:.35,fl:2.0,sc:.07}],[.86,{ln:-.18,up:28,fw:.32,fo:-.08,hn:-18,jw:1.6,r1:.3,fl:1.7,sc:.06}],[1,{fo:.18}]],
die:[[0,{ln:-.30,up:40,fw:.4,fo:-.1,hn:-30,jw:1.8,r1:.8,fl:2.4,sc:.08}],[.30,{ln:-.12,up:10,fw:.1,fo:.2,hn:-10,jw:1.4,r1:1.2,fl:1.2,hr:.2,rl:.08}],[.62,{ln:.40,up:-190,fw:-.5,fo:.8,hn:30,jw:1.,r1:.5,fl:.2,hr:-.2,rl:-.10}],[1,{ln:.62,up:-470,fw:-1.0,fo:1.1,hn:60,jw:.6,r1:-.1,fl:-.7,hr:-.3,rl:-.16}]]}};
function pupPose(ph,a,u,t){const s=Math.sin,b={fl:.12+.10*s(t*1.7),hn:3*s(t*1.6+1),hr:.018*s(t*.9),rl:.010*s(t*.8)},o={};
if(ph==1){Object.assign(b,{a1:.035*s(t*1.6),a3:.05*s(t*1.6-.6),h0:.05*s(t*1.4),h1:.07*s(t*1.4-.7),wd:14*s(t*.7),cr:.008*s(t*1.6)});if(a=='walk'){const w=u*6.2832;Object.assign(b,{a1:.14*s(w),a3:.10*s(w-.7),h0:.10*s(w+.5),tw:.13*s(w),rl:.035*s(w),up:9*Math.abs(Math.cos(w)),ln:.12,wd:46*s(w-.8)+18,cr:0,st:1})}}
else if(ph==2)Object.assign(b,{fw:.20*s(t*3.4),fo:.32-.16*s(t*3.4-.8),r1:.07*s(t*1.8),r2:.08*s(t*1.8-.7),up:14*s(t*3.4+2.4)});
else Object.assign(b,{fw:.07*s(t*1.9),fo:.18+.08*s(t*1.9-.7),r1:.02*s(t*1.5),up:9*s(t*1.6),jw:.35+.35*s(t*1.6+.4),ln:.03*s(t*1.6)});
const K=PACT[ph][a];if(K){const m=pupK(Math.max(0,Math.min(1,u)),K),w=a=='die'?0:.35;for(const k in b)o[k]=b[k]*(k in m||k=='fo'||k=='fw'?0+(k=='fo'||k=='fw'?.35:w):w);if(ph>1&&!('fo'in m))m.fo=.2;for(const k in m)o[k]=(k=='fo'?0:o[k]||0)+m[k]}else Object.assign(o,b);
return new Proxy(o,{get:(q,k)=>q[k]||0})}
const pr2=(v,cx,cy,a)=>{const c=Math.cos(a),s=Math.sin(a),X=v[0]-cx,Y=v[1]-cy;v[0]=cx+X*c-Y*s;v[1]=cy+X*s+Y*c},pss=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)};
const PORD={1:['body','upper','fore','sword','pad','head','hand'],2:['wingl','wingr','halo','body','head','arml','armr'],3:['wingl','wingr','body','head','arml','armr','base']};
/* where one point of one part goes */
function pupPt(ph,n,v,P,t,g){const x0=v[0],y0=v[1],m=x0>540?-1:1;let z=v[2]*78;const s=Math.sin;
if(ph==1){if(n=='sword'){z+=40;pr2(v,345,566,P.a3);pr2(v,372,405,P.a2);pr2(v,425,285,P.a1)}else if(n=='fore'){z+=34;pr2(v,372,405,P.a2);pr2(v,425,285,P.a1)}
else if(n=='upper'){/* the same plate, worn a little higher */z+=26;v[0]=425+(x0-372)*.80;v[1]=285+(y0-405)*.80;pr2(v,425,285,.24+P.a1)}
else if(n=='pad'){z+=46;pr2(v,440,250,P.a1*.22)}else if(n=='head'){z+=56;pr2(v,540,222,P.hr);v[1]+=P.hn;z+=P.hn*1.6}
else if(n=='hand'){z+=52;const f=pss(330,60,y0);v[0]+=f*9*s(t*3+y0*.02);pr2(v,752,345,P.h1);pr2(v,668,262,P.h0)}
else{const w=pss(430,1080,y0),e=pss(150,330,Math.abs(x0-540));v[0]+=P.wd*w*w*(1+.5*e)+w*(9+15*e)*s(t*2.3-y0*.011+x0*.013)+P.st*w*16*s(t*7+x0*.02);v[1]+=w*e*10*s(t*1.9+x0*.017);z+=w*(16+22*e)*s(t*2.0-y0*.012+x0*.019)-e*w*50;const r=pss(230,300,y0)*pss(400,330,y0);z+=r*8*s(t*1.6);v[0]+=(x0-540)*r*.012*s(t*1.6);const sl=pss(640,740,x0)*pss(480,300,y0);if(sl)pr2(v,668,262,P.h0*sl*.8)}}
else if(n[0]=='w'){const L=n=='wingl',cx=L?356:724,cy=ph==2?300:335,q=L?1:-1,d=Math.hypot(x0-cx,y0-cy)/520;z=v[2]*30-30;v[1]+=d*d*9*s(t*3.1-d*4+x0*.01);z+=d*18*s(t*2.7-d*5+y0*.012);if(ph==3){const b=.5+.5*s(y0*.02+x0*.013+t*1.3);v[0]+=4*b*s(t*2.2+y0*.03)}pr2(v,cx,cy,q*P.fw*(.55+.6*d));const X=v[0]-cx,F=P.fo*(.7+.5*d);v[0]=cx+X*Math.cos(F);z-=Math.abs(X)*Math.sin(F)}
else if(n[0]=='a'){const L=n=='arml',q=L?1:-1,X=L?0:1080;if(ph==2){z+=48;const w=pss(420,520,y0);pr2(v,L?378:702,L?462:462,q*P.r2*w);pr2(v,L?405:675,345,q*P.r1);z+=Math.max(0,-P.r1)*160*w}else{z+=60;pr2(v,L?338:742,505,q*P.r1*(.85+.15*pss(560,700,y0)));z+=Math.max(0,-P.r1)*120*pss(540,700,y0)}}
else if(n=='halo'){z=-34;pr2(v,540,158,t*.22);v[1]+=P.hn*.5}
else if(n=='head'){z+=ph==2?60:86;if(ph==3){const j=pss(272,372,y0)*pss(130,60,Math.abs(x0-540));v[1]+=P.jw*30*j-(1-j)*P.jw*4;const f=pss(150,20,y0);v[0]+=f*14*s(t*4+y0*.03)}pr2(v,540,ph==2?285:350,P.hr);v[1]+=P.hn;z+=P.hn*1.8}
else if(n=='base'){z=v[2]*46+70-(1078-y0)*.10}
else if(ph==2){const w=pss(560,1090,y0),e=pss(120,320,Math.abs(x0-540));v[0]+=w*(12+16*e)*s(t*2.8-y0*.012+x0*.012)+P.wd*w;v[1]+=w*8*s(t*2.2+x0*.02);z+=w*30*s(t*2.4-y0*.01+x0*.016)-w*e*70;const c=pss(130,0,Math.hypot(x0-540,y0-440));z+=c*18*(.5+.5*s(t*3.4))}
else{const w=pss(560,900,y0);v[0]+=w*7*s(t*2.6-y0*.02+x0*.02);const c=pss(120,0,Math.hypot(x0-540,y0-540));z+=c*26*(.5+.5*s(t*3.2))}
/* and then all of him */
if(n!='base'){const F=ph==3?930:1070;let H=F-v[1];H*=1-P.cr*pss(0,500,H);const bend=ph==3?pss(0,620,H):.35+.65*pss(0,760,H),A=P.ln*bend;z+=H*Math.sin(A)*.62;v[1]=F-H*Math.cos(A)-P.up*(ph==1?pss(-40,300,H)*.6+.4:1);pr2(v,540,F,P.rl);if(ph==3&&v[1]>985)v[1]=985+(v[1]-985)*.03}
const y=g.yaw+(n=='base'?0:P.tw)*1,Yw=n=='base'?g.yaw*.35:y,X=v[0]-540,c=Math.cos(Yw),k=Math.sin(Yw),wx=X*c+z*k,wz=z*c-X*k*.9,q=1+wz/2300;return[wx*q,(v[1]-(ph==3?1000:1060))*q+wz*.20,wz]}
function pupDraw(K,a,u,hd,X,Y,ht,o={}){const g=PUP.gl,ph=+K[5],S=PUP.S[ph],N=PUP.N,t=performance.now()/1000,ice=o.ice?1:0,T=ice?0:t,P=pupPose(ph,a,u,T),U=PUP.U,back=Math.sin(hd)<-.2?.55:1,G={yaw:Math.cos(hd)*.50*back},Z=2/PUPW;
g.viewport(0,0,N,N);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);g.useProgram(PUP.P);g.uniform1f(U.t,T%600);g.uniform1f(U.fl,Math.max(-.7,P.fl));g.uniform1f(U.bl,o.blink||0);g.uniform1f(U.ic,ice);g.uniform1f(U.al,1);g.uniform1f(U.sh,0);g.uniform3f(U.L,-.55-Math.sin(G.yaw+P.tw)*.9,.55,.9);
const sc=1+P.sc;for(const n of PORD[ph]){const o2=S[n=='upper'?'fore':n];if(!o2||n=='upper'&&Math.abs(P.a1)<.22)continue;const A=o2.A;for(let i=0;i<o2.V.length;i++){const v=o2.V[i],r=pupPt(ph,n,[v[0],v[1],v[2]],P,T,G);A[i*3]=r[0]*Z*sc;A[i*3+1]=-(r[1]*sc+PUPW*.40)*Z+.0+0;A[i*3+2]=r[2]}
/* the feet stand a tenth from the bottom of the picture */for(let i=1;i<A.length;i+=3)A[i]+=0;
o2.T.forEach((q,i)=>{g.activeTexture(g.TEXTURE0+i);g.bindTexture(g.TEXTURE_2D,q)});g.uniform2f(U.px,o2.px[0],o2.px[1]);g.bindBuffer(g.ARRAY_BUFFER,o2.vb);g.bufferData(g.ARRAY_BUFFER,A,g.DYNAMIC_DRAW);g.enableVertexAttribArray(PUP.ap);g.vertexAttribPointer(PUP.ap,3,g.FLOAT,false,0,0);g.bindBuffer(g.ARRAY_BUFFER,o2.ub);g.enableVertexAttribArray(PUP.au);g.vertexAttribPointer(PUP.au,2,g.FLOAT,false,0,0);g.bindBuffer(g.ELEMENT_ARRAY_BUFFER,o2.ib);g.drawElements(g.TRIANGLES,o2.n,g.UNSIGNED_SHORT,0)}
const H=ht*[0,.98,1.02,1.08][ph],s=H/1060*PUPW,fly=ph==2?ht*.10:0,w=s*(o.sx||1),h=s*(o.sy||1);
/* his shadow, and the light he throws on the floor */
if(ph<3){x.save();x.globalAlpha=(.55-(ph==2?.12+P.up/700:0))*(o.al??1);x.translate(X+P.wd*.05,Y);x.scale(1,.32);const q=x.createRadialGradient(0,0,0,0,0,H*.36);q.addColorStop(0,'#000');q.addColorStop(.55,'#000b');q.addColorStop(1,'#0000');x.fillStyle=q;x.beginPath();x.arc(0,0,H*.36,0,7);x.fill();x.restore()}
x.save();x.globalAlpha=o.al??1;x.imageSmoothingEnabled=true;x.drawImage(PUP.cv,X-w/2,Y-fly-h*.90,w,h);x.restore();
const fy=[0,.45,.55,.45][ph];glowAt(X,Y-H*fy,H*(.55+.12*P.fl),'#ff2a1a',Math.max(0,.09*(P.fl-.3)))}
{const b0=bigDraw;bigDraw=function(k,a,f,hd,X,Y,ht,o={}){if(k[0]!='w'||PUP.ok!=1)return b0(k,a,f,hd,X,Y,ht,o);const A=BIGB[k].act[a],L=A.length<3;pupDraw(k,a,L?f/A[0]:f/(A[0]-1),hd,X,Y,ht,o)}}
