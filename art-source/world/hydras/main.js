import * as T from 'three';
import {mergeGeometries,mergeVertices} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(x,a,b)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t,V=(x,y,z)=>new T.Vector3(x,y,z);
const h2=(a,b)=>{const s=Math.sin(a*127.1+b*311.7)*43758.5453;return s-Math.floor(s)};
const vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),u=x-i,v=y-j,a=u*u*(3-2*u),b=v*v*(3-2*v);return mix(mix(h2(i,j),h2(i+1,j),a),mix(h2(i,j+1),h2(i+1,j+1),a),b)};
const fbm=(x,y)=>vn(x,y)*.5+vn(x*2.1,y*2.1)*.27+vn(x*4.3,y*4.3)*.15+vn(x*8.7,y*8.7)*.08;
const curve=(tab,t)=>{ // smooth table lookup [[t,v]..]
  for(let i=0;i<tab.length-1;i++)if(t<=tab[i+1][0]){const u=(t-tab[i][0])/(tab[i+1][0]-tab[i][0]);return mix(tab[i][1],tab[i+1][1],u*u*(3-2*u))}return tab[tab.length-1][1]};
const PAL={f:{top:[.15,.022,.02],mid:[.34,.05,.028],belly:[.30,.055,.022],hot:[1,.42,.05],core:[1,.86,.38],bone:[.20,.10,.075],eye:[1,.85,.3]},
 i:{maw:[.02,.10,.26],top:[.018,.07,.15],mid:[.05,.18,.32],belly:[.10,.27,.42],hot:[.10,.50,1],core:[.80,.97,1],bone:[.50,.68,.80],eye:[.85,1,1]},
 l:{maw:[.12,.03,.26],top:[.030,.020,.095],mid:[.08,.05,.23],belly:[.11,.065,.30],hot:[.42,.22,1],core:[.93,.86,1],bone:[.30,.24,.46],eye:[1,.95,1]}};
// overlapping scales: returns [height, crack, tone]
function scales(u,v){const r=Math.floor(u);let best=[-1,1,0];for(let k=0;k<2;k++){const row=r-k,fu=u-row,off=(row&1)*.5,c=Math.floor(v-off+.5),fv=v-off-c;
  const w=.62*Math.sqrt(cl(1-Math.pow(cl(fu/1.75),2.4)));if(Math.abs(fv)>w)continue;const e=Math.min((w-Math.abs(fv))/.25,1),keel=Math.exp(-fv*fv*40)*.35;
  const H=.25+.55*fu*(1)+keel*ss(fu,.1,.7)-.5*fv*fv-(k?0:.55);if(H>best[0])best=[H*(.55+.45*e),1-ss(e,0,.55),h2(row,c)]}return best}
function mesh(nu,nv,f,closed=true){const p=[],c=[],g=[],ix=[];for(let i=0;i<=nu;i++)for(let j=0;j<=nv;j++){const q=f(i/nu,j/nv);p.push(q.p.x,q.p.y,q.p.z);c.push(...q.c);g.push(q.g||0)}
 for(let i=0;i<nu;i++)for(let j=0;j<nv;j++){const a=i*(nv+1)+j,b=a+nv+1;ix.push(a,b,a+1,b,b+1,a+1)}
 const G=new T.BufferGeometry();G.setAttribute('position',new T.Float32BufferAttribute(p,3));G.setAttribute('color',new T.Float32BufferAttribute(c,3));G.setAttribute('glow',new T.Float32BufferAttribute(g,1));G.setIndex(ix);G.computeVertexNormals();
 if(closed){const n=G.attributes.normal;for(let i=0;i<=nu;i++){const a=i*(nv+1),b=a+nv,x=n.getX(a)+n.getX(b),y=n.getY(a)+n.getY(b),z=n.getZ(a)+n.getZ(b),l=Math.hypot(x,y,z)||1;n.setXYZ(a,x/l,y/l,z/l);n.setXYZ(b,x/l,y/l,z/l)}}return G}
// curved horn from a to dir, bending
function horn(o,d,bend,len,r,col,tip,glow=0){d=d.clone().normalize();const s=d.clone().cross(bend).normalize();if(!isFinite(s.x)||s.lengthSq()<.1)s.set(1,0,0);const n=s.clone().cross(d);
 return mesh(14,10,(t,a)=>{const th=a*6.2832,R=r*Math.pow(1-t,.8)*(1+.10*Math.sin(t*34)*(1-t)),k=t*t;const c=o.clone().addScaledVector(d,len*t).addScaledVector(bend,len*.5*k);
 return{p:c.addScaledVector(s,Math.cos(th)*R).addScaledVector(n,Math.sin(th)*R*.85),c:col.map((q,i)=>mix(q,tip[i],ss(t,.2,1))*(0.85+.3*vn(t*12,a*8))),g:glow*(1-t)}})}
function headGeo(P,open){const G=[];const dark=P.top.map(x=>x*.35),pal=(k,tn,b)=>P.top.map((q,i)=>mix(mix(q,P.mid[i],k),P.belly[i],b)*(.7+.55*tn));
 // z forward, y up. length 1
 const W=[[0,.235],[.16,.30],[.34,.275],[.52,.175],[.74,.135],[.90,.125],[1,.02]],Hh=[[0,.22],[.15,.265],[.33,.245],[.48,.15],[.70,.10],[.88,.115],[1,.02]];
 G.push(mesh(150,120,(t,a)=>{const th=a*6.2832-3.1416,cs=Math.cos(th),sn=Math.sin(th);let w=curve(W,t),h=curve(Hh,t);const up=cs>0;
  let y=up?Math.pow(cs,.75)*h:-Math.pow(-cs,.5)*.055*(1+ .9*(1-ss(t,.0,.25))),x=Math.sign(sn)*Math.pow(Math.abs(sn),up?.85:.6)*w;
  const ax=Math.abs(x);let sc=scales(t*17,a*22),amp=.017*(up?1:.2)*ss(t,0,.05)*(1-.45*ss(t,.6,1));
  // brow, socket, snout ridge, nostril, cheek
  const brow=Math.exp(-(((t-.36)/.13)**2+((ax-.17)/.05)**2))*.075,sock=Math.exp(-(((t-.435)/.055)**2+((ax-.185)/.06)**2+((y-.085)/.05)**2))*.07,ridge=Math.exp(-((ax/.03)**2))*.028*ss(t,.4,.6)*(1-ss(t,.85,.95)),nos=Math.exp(-(((t-.90)/.05)**2+((ax-.065)/.035)**2))*.045,hole=Math.exp(-(((t-.935)/.018)**2+((ax-.075)/.016)**2));
  if(up){y+=brow+ridge+nos;x-=Math.sign(x)*sock}
  const lip=Math.exp(-((y/.03)**2))*.012;x+=Math.sign(x)*lip;
  const l=Math.hypot(x,y)||1;const H=sc[0]*amp;x+=x/l*H;y+=y/l*H;
  const cr=sc[1]*(up?1:0);let c=pal(.35+.5*vn(t*7,a*9),sc[2],up?.12*ss(ax,.1,.25):.0);const k=(1-.6*cr)*(1-.85*sock/.07)*(1-.9*hole)*(up?1:.25)*(1+.9*(brow/.075)*.5);c=c.map(q=>q*k*.8);
  return{p:V(x,y,t),c,g:cr*.10+(sock/.07)*.25+(up?0:.35*(1-ss(t,.2,.8)))}}));
 // lower jaw
 const jaw=new T.Matrix4().makeTranslation(0,-.06,.14).multiply(new T.Matrix4().makeRotationX(open)),J=[];
 J.push(mesh(100,90,(t,a)=>{const th=a*6.2832-3.1416,cs=Math.cos(th),sn=Math.sin(th),w=curve([[0,.20],[.3,.19],[.55,.115],[.85,.095],[1,.015]],t),h=curve([[0,.15],[.3,.115],[.6,.07],[.88,.075],[1,.01]],t);const up=cs>0;
  let y=up?.012*cs:-Math.pow(-cs,.7)*h,x=Math.sign(sn)*Math.pow(Math.abs(sn),.7)*w;const sc=scales(t*14,a*20),l=Math.hypot(x,y)||1,H=up?0:sc[0]*.014;x+=x/l*H;y+=y/l*H;
  const c=up?(P.maw||[.25,.03,.02]):pal(.6,sc[2],.45).map(q=>q*.8*(1-.6*sc[1]));return{p:V(x,y,t*.80),c,g:up?.55*(1-ss(t,.1,.7)):sc[1]*.15}}));
 const bone=[.62,.52,.36],btip=[.92,.85,.68];
 for(const s of[-1,1])for(let i=0;i<7;i++){const t=.46+.074*i,w=curve(W,t)*.93,L=[.13,.075,.09,.065,.10,.15,.09][i];G.push(horn(V(s*w,.0,t),V(-s*.05,-1,.08),V(0,0,-.25),L,.017,bone,btip));
  if(i<6){const u=.36+.10*i,q=curve([[0,.20],[.3,.19],[.55,.115],[.85,.095],[1,.015]],u)*.88;J.push(horn(V(s*q,0,u*.8),V(s*.05,1,.06),V(0,0,-.25),[.06,.07,.06,.08,.12,.07][i],.014,bone,btip))}}
 // chin and jaw spikes
 for(const s of[-1,1]){for(let i=0;i<3;i++)J.push(horn(V(s*(.18-.02*i),-.06,.06+.13*i),V(s*.9,-.5,-.9),V(0,.2,-.3),.17-.03*i,.028,P.bone,P.bone.map(q=>q*.4)));J.push(horn(V(s*.03,-.07,.62),V(s*.1,-1,-.5),V(0,0,-.3),.09,.018,P.bone,P.bone.map(q=>q*.4)))}
 for(const g of J){g.applyMatrix4(jaw);G.push(g)}
 // horns & frill
 for(const s of[-1,1]){G.push(horn(V(s*.15,.20,.17),V(s*.45,.55,-1),V(s*.05,.55,-.1),.55,.055,P.bone,P.bone.map(q=>q*.35)));G.push(horn(V(s*.235,.12,.13),V(s*.95,.25,-.9),V(0,.35,-.25),.33,.042,P.bone,P.bone.map(q=>q*.35)));G.push(horn(V(s*.255,.02,.12),V(s*1,-.12,-.75),V(0,.1,-.4),.24,.034,P.bone,P.bone.map(q=>q*.35)));
  for(let i=0;i<4;i++)G.push(horn(V(s*(.185-.012*i),.20-.03*i,.29+.055*i),V(s*.35,.9,-.55),V(0,.1,-.3),.10-.014*i,.022,P.bone,P.bone.map(q=>q*.4)));
  const e=new T.SphereGeometry(.036,14,10);e.scale(.7,.85,1.35);e.translate(s*.168,.088,.44);const n=e.attributes.position.count;e.deleteAttribute('uv');e.setAttribute('color',new T.Float32BufferAttribute(new Array(n).fill(P.eye).flat(),3));e.setAttribute('glow',new T.Float32BufferAttribute(new Array(n).fill(1.25),1));G.push(e)}
 for(let i=0;i<6;i++)G.push(horn(V(0,.255-.004*i*i,.06+.065*i),V(0,.8,-.8),V(0,.1,-.3),.15-.016*i,.026,P.bone,P.bone.map(q=>q*.4)));
 return mergeGeometries(G)}
function serpent(P,o){ // o: x,z base, yaw, pts [[fwd,up]..], r, open, roll
 const C=new T.CatmullRomCurve3(o.pts.map(q=>V(0,q[1],q[0])),false,'centripetal');const n=420,m=130,Lp=C.getLength(),pts=C.getSpacedPoints(n),tan=pts.map((_,i)=>C.getTangentAt(i/n));const side=V(1,0,0),G=[];
 const rad=t=>o.r*(1.16-.50*ss(t,0,.75)+.05*ss(t,.86,1))*(1+.0*t);
 G.push(mesh(n,m,(t,a)=>{const i=Math.round(t*n),c=pts[i],Tn=tan[i],N=side.clone().cross(Tn).negate();const th=a*6.2832-3.1416,cs=Math.cos(th),sn=Math.sin(th),R=rad(t);
  const bel=1-ss(cs,-.62,-.42);const sc=scales(t*Lp*17/ (o.r/.24),a*22);const pu=t*Lp*11,fp=pu-Math.floor(pu),pl=ss(fp,0,.16)*(1-.55*fp),mus=.022*Math.sin(t*9+o.x*5)*Math.cos(th*2);
  let H=mix(sc[0]*.026,pl*.018,bel)+mus;const w=(R+H)*(1+.05*Math.abs(sn)),p=c.clone().addScaledVector(side,sn*w).addScaledVector(N,cs*(R*1.04+H));
  const y=p.y,heat=1-ss(y,.0,1.05),cr=mix(sc[1],1-ss(fp,0,.14),bel),tn=mix(sc[2],.55,bel),nz=fbm(t*Lp*5,a*7);
  let c2=P.top.map((q,k)=>mix(mix(q,P.mid[k],.25+.75*ss(Math.abs(th),.5,1.7)*nz*1.6),P.belly[k],bel*.75+.16*ss(Math.abs(th),1.2,2)));c2=c2.map((q,k)=>mix(q,P.hot[k]*.75,heat*.25)*(1-.45*heat)*(.62+.6*tn)*(1-.82*cr)*(.72+.5*nz));
  return{p,c:c2,g:cr*(.05+1.35*Math.pow(heat,1.5))+Math.pow(heat,2.2)*.55*nz*nz*2}}));
 // spines in three rows
 const ns=Math.round(Lp*12);for(let k=1;k<ns;k++){const t=.05+k/ns*.94,i=Math.round(t*n),N=side.clone().cross(tan[i]).negate();for(const[an,s]of[[0,1],[.55,.72],[-.55,.72],[1.05,.45],[-1.05,.45]]){const tt=cl(t+(an?.5/ns:0)),j=Math.round(tt*n),R=rad(tt),NN=side.clone().cross(tan[j]).negate(),d=NN.clone().multiplyScalar(Math.cos(an)).addScaledVector(side,Math.sin(an)),sz=1.25*s*(.65+.35*Math.sin(tt*3.14))*o.r/.26*(.85+.3*h2(k,an*9));
  const heat=1-ss(pts[j].y,.0,.9);G.push(horn(pts[j].clone().addScaledVector(d,R*.93),d.clone().addScaledVector(tan[j],-.55),tan[j].clone().negate().multiplyScalar(.6),.19*sz,.045*sz,P.bone.map((q,z)=>mix(q,P.hot[z]*.4,heat*.5)),P.bone.map(q=>q*.35),heat*.8))}}
 const hg=headGeo(P,o.open),e=n,Te=tan[e].clone(),hd=new T.Matrix4(),pit=o.pitch||0,dir=V(0,Te.y*Math.cos(pit)-Te.z*Math.sin(pit),Te.z*Math.cos(pit)+Te.y*Math.sin(pit)).normalize(),up=side.clone().cross(dir).negate();hd.makeBasis(side,up,dir);const sc=o.r*3.75;
 hg.applyMatrix4(new T.Matrix4().makeScale(sc,sc,sc*.98));const mth=V(0,-.12,.98).multiplyScalar(sc).applyMatrix4(hd).add(pts[e]);hg.translate(0,-.01,-.10*sc);hg.applyMatrix4(hd);hg.translate(pts[e].x,pts[e].y,pts[e].z);
 G.push(hg);const all=mergeGeometries(G.map(g=>g.index?g:mergeVertices(g)));
 all.rotateY(o.yaw);all.translate(o.x,0,o.z);const M=new T.Matrix4().makeRotationY(o.yaw).setPosition(o.x,0,o.z);
 return{mouth:mth.applyMatrix4(M),geo:all,spine:pts.map((q,i)=>q.clone().addScaledVector(side.clone().cross(tan[i]).negate(),rad(i/n))).map(q=>q.applyMatrix4(M))}}
const NOISE=`float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+1.),f.x),f.y);}float fb(vec2 p){float a=.5,s=0.;for(int i=0;i<5;i++){s+=a*n(p);p=p*2.03+7.1;a*=.5;}return s;}`;
export function build(o){const P=PAL[o.el],S=new T.Scene(),t=o.time||0,at=o.atk||0;const root=new T.Group();root.rotation.y=o.rot||0;S.add(root);
 const sw=(p,a)=>Math.sin(t*6.2832+p)*a;
 const N=[
  {x:-.52,z:-.16,yaw:-.85,r:.150,open:.42+at*.3,pitch:.12+sw(1,.05),pts:[[.05,-.12],[-.10,.45],[-.26+sw(0,.02),.98],[-.12+sw(0,.03),1.46],[.24+sw(0,.04)+at*.30,1.60-at*.05+sw(.6,.02)],[.55+at*.50,1.42-at*.20+sw(.6,.03)]]},
  {x:.55,z:-.12,yaw:.95,r:.145,open:.55+at*.2,pitch:-.18+sw(3,.05),pts:[[.02,-.12],[-.16,.38],[-.30+sw(2,.02),.84],[-.16+sw(2,.03),1.24],[.17+sw(2,.04)+at*.30,1.42-at*.03+sw(2.6,.02)],[.50+at*.50,1.44-at*.16+sw(2.6,.03)]]},
  {x:.02,z:.30,yaw:.02,r:.155,open:.60+at*.25,pitch:-.12+sw(5,.05),pts:[[-.10,-.12],[-.25,.42],[-.40+sw(4,.02),.98],[-.28+sw(4,.03),1.50],[.06+sw(4,.04)+at*.34,1.80-at*.08+sw(4.6,.02)],[.42+at*.52,1.66-at*.24+sw(4.6,.03)]]}];
 const GP=new T.Plane(V(0,1,0),0),TI=o.el=='f'?0:o.el=='i'?1:2;
 const mat=new T.MeshStandardMaterial({vertexColors:true,roughness:.46,metalness:.25,side:T.DoubleSide,clippingPlanes:TI?[GP]:[]});mat.onBeforeCompile=s=>{s.uniforms.H={value:new T.Vector3(...P.hot)};s.uniforms.K={value:new T.Vector3(...P.core)};s.vertexShader='attribute float glow;varying float vG;varying float vY;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nvG=glow;vY=position.y;');s.fragmentShader='varying float vG;varying float vY;uniform vec3 H,K;\n'+s.fragmentShader.replace('#include <emissivemap_fragment>','float g=max(vG,0.);totalEmissiveRadiance+=H*mix(vec3(1.),H,.55)*min(g,1.3)*.95+K*vec3(1.,.8,.45)*pow(clamp(g-.75,0.,1.6),1.4)*.8;')};
 const sp=[],mo=[];for(const q of N){const r=serpent(P,q);const m=new T.Mesh(r.geo,mat);m.castShadow=m.receiveShadow=true;root.add(m);sp.push(r.spine);mo.push(r.mouth)}
 const key=new T.DirectionalLight(0xffeedd,4.6);key.position.set(-3,5.5,3.2);key.castShadow=true;key.shadow.mapSize.set(2048,2048);Object.assign(key.shadow.camera,{left:-2.4,right:2.4,top:2.4,bottom:-2.4});key.shadow.bias=-.0015;key.shadow.normalBias=.015;S.add(key);
 const rim=new T.DirectionalLight(new T.Color(...P.core),1.7);rim.position.set(3.5,2.5,-3.5);S.add(rim);S.add(new T.HemisphereLight(0x8890a8,new T.Color(...P.hot.map(q=>q*q)),.55));
 const f1=new T.PointLight(new T.Color(...P.hot.map(q=>q*q)),1.6,3.2,1.6);f1.position.set(0,.15,.95);S.add(f1);const f2=f1.clone();f2.position.set(0,.1,0);root.add(f2);
 const add={transparent:true,depthWrite:false,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,blendEquation:T.AddEquation,side:T.DoubleSide};
 const U={ti:{value:TI},t:{value:t},H:{value:new T.Vector3(...P.hot)},K:{value:new T.Vector3(...P.core)}};
 // burning ground
 const pool=new T.Mesh(new T.PlaneGeometry(3.3,3.3),new T.ShaderMaterial({...add,uniforms:U,vertexShader:'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:NOISE+`varying vec2 u;uniform float t,ti;uniform vec3 H,K;void main(){float r=length(u),a=atan(u.y,u.x);vec2 c=vec2(cos(t*6.2832),sin(t*6.2832))*.18;
  float w=fb(u*3.2+c),q=fb(u*5.5+w*2.4-c);float ed=.80+.26*(fb(u/max(r,.01)*2.3+9.)-.5)*2.;float m=1.-smoothstep(ed-.42,ed,r+(q-.5)*.55);float v=1.-abs(fb(u*6.+w*3.)*2.-1.);v=pow(v,7.);float core=1.-smoothstep(.12,.62,r);
  float ec=1.-smoothstep(.90,.99,r);m*=ec;core*=ec;vec3 col=H*vec3(.75,.5,.4)*m*(.35+.8*q)+H*v*m*1.3+K*(v*.9*m+core*pow(q+.22,2.2)*1.5);col=min(col,1.);float al=clamp(max(max(col.r,col.g),col.b)+m*.35,0.,1.);gl_FragColor=vec4(min(col,al),al);
  if(ti==1.){vec2 g=u*4.2+w*.5;float d1=9.,d2=9.;for(int i=-1;i<2;i++)for(int j=-1;j<2;j++){vec2 k=floor(g)+vec2(i,j);vec2 o=k+vec2(h(k),h(k+7.3))-g;float d=length(o);if(d<d1){d2=d1;d1=d;}else if(d<d2)d2=d;}float e=d2-d1;float ck=1.-smoothstep(.0,.07,e);float m2=(1.-smoothstep(.90,.99,r))*(1.-smoothstep(ed-.10,ed+.02,r+(q-.5)*.5));
   float sn=smoothstep(.40,.75,q+.25*r);vec3 ic=mix(vec3(.05,.20,.38),vec3(.28,.60,.82),q*.9+.2*d1);ic=mix(ic,vec3(.80,.93,1.),sn*.75);ic+=ck*vec3(.55,.85,1.)*.55+K*.35*pow(core,2.);float a2=m2*(.80+.2*ck);gl_FragColor=vec4(min(ic,1.)*a2,a2);}
  if(ti==2.){vec3 z=H*m*(.22+.45*q)*vec3(.6,.5,.8)+(H*1.2+K*.9)*pow(v,1.3)*m*1.6+H*core*q*.9;z=min(z,1.);float a3=clamp(max(z.b,z.r)+m*.30,0.,1.);gl_FragColor=vec4(min(z,a3),a3);}}`}));pool.rotation.x=-1.5708;pool.position.y=.012;pool.renderOrder=-1;root.add(pool);
 const FM=(vr,fr,al,fl,cut)=>new T.ShaderMaterial({...add,blendDst:T.OneMinusSrcColorFactor,uniforms:{m:{value:window.FT},o:{value:new T.Vector2(fr/20,1-(vr+1)/4)},al:{value:al},fl:{value:fl},cut:{value:cut},ti:{value:o.el=='f'?0:o.el=='i'?1:2}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec2 u;uniform sampler2D m;uniform vec2 o;uniform float al,fl,ti,cut;void main(){vec2 q=vec2(fl>0.?u.x:1.-u.x,mix(cut,.97,u.y));vec4 c=texture2D(m,o+vec2(.002+q.x*.996,.004+q.y*.992)*vec2(.05,.25));float L=dot(c.rgb,vec3(.4,.45,.15));if(ti==0.)c.rgb*=vec3(1.,.90,.62);if(ti==1.)c.rgb=mix(vec3(.02,.10,.35),vec3(.75,.96,1.),smoothstep(.05,.8,L))*(.3+L);if(ti==2.)c.rgb=mix(vec3(.12,.04,.4),vec3(.93,.88,1.),smoothstep(.05,.8,L))*(.3+L);
  float a=c.a*al*smoothstep(0.,.10,u.y);vec3 z=c.rgb*a*smoothstep(.04,.42,L);gl_FragColor=vec4(z,max(max(z.r,z.g),z.b));}`});
 const cam=new T.PerspectiveCamera(o.game?6:20,o.W/o.Hh,.1,60),el=o.pitch??(o.game?.52:.60),ds=o.game?38.16:9.2;cam.position.set(0,.80+Math.sin(el)*ds,Math.cos(el)*ds);cam.lookAt(0,.80,0);if(o.cam){cam.position.set(...o.cam);cam.lookAt(...o.look);cam.fov=o.fov;cam.updateProjectionMatrix()}cam.updateMatrixWorld();
 let sd=0;const flame=(p,h,al,cut=.035,w=.52)=>{sd++;const W=h*w,m=new T.Mesh(new T.PlaneGeometry(W,h).translate(0,h/2,0),FM(sd%4,(Math.floor(t*20)+sd*7)%20,al,h2(sd,3)-.5,cut));m.position.copy(p);root.add(m);m.rotation.y=-root.rotation.y;m.renderOrder=2};
 const R=k=>h2(k,o.seed||4);
 if(TI==0){
 // the ring: thick and tall behind, low in front so the heads stay clear
 for(let k=0;k<20;k++){const a=k/20*6.2832+R(k)*.22,c=Math.cos(a),z=Math.sin(a),w=o.rot||0,f=z*Math.cos(w)-c*Math.sin(w),rr=.80+.20*R(k+50);flame(V(c*rr*1.08,-.02,z*rr),(f>0?.42:.86)+.42*R(k+77),f>0?.72:.9)}
 for(const q of N)for(let k=0;k<7;k++){const a=k*.8976+R(k+q.x*7)*.5;flame(V(q.x+Math.cos(a)*.25,-.03,q.z+Math.sin(a)*.25),.34+.34*R(k+3),.72)}
 // along the backs, all the way up to the head
 sp.forEach((s,b)=>{for(let k=0;k<11;k++){const u=.30+.60*k/10,i=Math.round(u*s.length),q=ss(u,.24,.62);flame(s[i].clone().add(V(0,-.05,0)),(.34+.34*q)*(.55+.95*R(k*3+b*31)),.9,.05,.52)}});
 }
 if(TI==1){
  const cry=(p,d,len,rr,k)=>{d=d.clone().normalize();const a=V(0,1,0).cross(d);if(a.lengthSq()<1e-4)a.set(1,0,0);a.normalize();const b=a.clone().cross(d),n=6,P0=[],tri=[],c=[];const at=(t,q,i)=>{const th=i/n*6.2832+k,R=q*rr*(.8+.4*h2(i+k*3,k));return p.clone().addScaledVector(d,t*len).addScaledVector(a,Math.cos(th)*R).addScaledVector(b,Math.sin(th)*R)};
   const L=[[0,.85],[.30+.2*h2(k,2),1],[.66+.14*h2(k,5),.78]],tip=p.clone().addScaledVector(d,len).addScaledVector(a,rr*.3*(h2(k,8)-.5));
   for(let j=0;j<3;j++)for(let i=0;i<n;i++){const v0=at(...L[j],i),v1=at(...L[j],(i+1)%n);const f=(x,y,z,t)=>{tri.push(x,y,z);const s=.75+.5*h2(i+j*7,k*5);for(const tt of t)c.push(...[.10,.34,.56].map((q,e)=>mix(q,[.62,.86,.97][e],tt)*s))};const t0=L[j][0];if(j<2){const w0=at(...L[j+1],i),w1=at(...L[j+1],(i+1)%n),t1=L[j+1][0];f(v0,v1,w0,[t0,t0,t1]);f(v1,w1,w0,[t0,t1,t1])}else f(v0,v1,tip,[t0,t0,1])}
   const G=new T.BufferGeometry().setFromPoints(tri);G.setAttribute('color',new T.Float32BufferAttribute(c,3));G.computeVertexNormals();return G};
  const cs=[];let k=1;for(let i=0;i<17;i++){const a=i/17*6.2832+R(i)*.3,rr=.84+.20*R(i+50),c=Math.cos(a),z=Math.sin(a),w=o.rot||0,f=z*Math.cos(w)-c*Math.sin(w);const big=(f>.25?.26:.46)+.26*R(i+77);const n=3+Math.floor(R(i+9)*2);for(let j=0;j<n;j++){k++;const q=j?.35+.4*R(k):1;cs.push(cry(V(c*rr*1.05+(R(k+2)-.5)*.16,-.17,z*rr+(R(k+3)-.5)*.16),V(c*(f>.25?.22:.45)+(R(k+4)-.5)*1.1*(j?1:.4),1,z*(f>.25?.15:.45)+(R(k+5)-.5)*1.1*(j?1:.4)),big*q+.13,.05+.045*big*q*2,k))}}
  for(const q of N)for(let i=0;i<9;i++){k++;const a=i*.698+R(k)*.4;cs.push(cry(V(q.x+Math.cos(a)*.20,-.13,q.z+Math.sin(a)*.20),V(Math.cos(a)*.75,1,Math.sin(a)*.75),.30+.20*R(k+6),.055,k))}
  sp.forEach((s,b)=>{for(let i=0;i<19;i++){k++;const j=Math.round((.14+.80*i/18)*s.length),c=s[j],pv=s[Math.max(0,j-6)],nx=s[Math.min(s.length-1,j+6)],tg=nx.clone().sub(pv).normalize(),yw=N[b].yaw,sd2=V(Math.cos(yw),0,-Math.sin(yw)),up=sd2.clone().cross(tg).negate();for(const e of i%2?[0]:[-.55,.55]){k++;cs.push(cry(c.clone().addScaledVector(up,-.045).addScaledVector(sd2,e*.12),up.clone().addScaledVector(tg,-.55).addScaledVector(sd2,e+(R(k)-.5)*.3),(e?.17:.27)*(.75+.6*R(k+8))*(1-.35*i/18),e?.026:.038,k))}}});
  const im=new T.MeshStandardMaterial({vertexColors:true,flatShading:true,roughness:.16,metalness:.1,transparent:true,opacity:.93,clippingPlanes:[GP]});im.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <emissivemap_fragment>','float fr=pow(1.-abs(dot(normalize(vNormal_),normalize(vViewPosition))),2.2);totalEmissiveRadiance+=vec3(.25,.62,1.)*fr*.55+vColor.rgb*.16;').replace('#include <normal_fragment_begin>','#include <normal_fragment_begin>\nvNormal_=normal;').replace('void main() {','vec3 vNormal_;\nvoid main() {')};
  const M=new T.Mesh(mergeGeometries(cs),im);M.castShadow=M.receiveShadow=true;root.add(M);
  // cold breath, low and thin
  for(let i=0;i<16;i++){const a=i/16*6.2832+R(i),rr=.55+.45*R(i+31);flame(V(Math.cos(a)*rr,-.03,Math.sin(a)*rr),.34+.30*R(i+7),.20,.035,1.5)}
  for(const s of sp)for(let i=0;i<5;i++)flame(s[Math.round((.42+.5*i/5)*s.length)],.24+.14*R(i+3),.09,.05,1.3);
 }
 if(TI==2){
  const cl=cam.position.clone().applyAxisAngle(V(0,1,0),-(o.rot||0)),tick=Math.floor(t*6),gm=(w,c,a)=>new T.ShaderMaterial({...add,blendDst:T.OneMinusSrcColorFactor,uniforms:{c:{value:new T.Vector3(...c)},a:{value:a}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;uniform vec3 c;uniform float a;void main(){float d=1.-abs(u.y*2.-1.);float g=pow(d,'+w+')*a;gl_FragColor=vec4(c*g,g*max(max(c.r,c.g),c.b));}'});
  const mg=gm('2.4',[.42,.20,1],.62),mc=gm('.8',[.96,.90,1],1);const gg=[],gc=[];let k=tick*131+5;const rn=()=>{k++;return h2(k,o.seed||4)-.5};
  const rib=(p,w,L)=>{const v=[],uv=[],ix=[];p.forEach((q,i)=>{const d=p[Math.min(i+1,p.length-1)].clone().sub(p[Math.max(i-1,0)]),n=d.cross(cl.clone().sub(q)).normalize(),ww=w*(1-.65*i/(p.length-1));for(const e of[-1,1]){const z=q.clone().addScaledVector(n,e*ww);v.push(z.x,z.y,z.z);uv.push(i,e*.5+.5)}if(i)ix.push(2*i-2,2*i-1,2*i,2*i-1,2*i+1,2*i)});const G=new T.BufferGeometry();G.setAttribute('position',new T.Float32BufferAttribute(v,3));G.setAttribute('uv',new T.Float32BufferAttribute(uv,2));G.setIndex(ix);L.push(G)};
  const bolt=(a,b,am,w,dep=0)=>{let p=[a,b],m=am;while(p.length<26){const q=[p[0]];for(let i=1;i<p.length;i++){q.push(p[i-1].clone().lerp(p[i],.5+rn()*.3).add(V(rn()*m,rn()*m,rn()*m)),p[i])}p=q;m*=.56}rib(p,w*7,gg);rib(p,w,gc);if(dep<2)for(let i=0;i<(dep?1:3);i++){const j=4+Math.floor((rn()+.5)*(p.length-8)),s=p[j],d=p[Math.min(j+3,p.length-1)].clone().sub(s).normalize().multiplyScalar(a.distanceTo(b)*(.28+.25*(rn()+.5)));d.multiplyScalar(.85).add(V(rn()*.4,rn()*.3,rn()*.4));bolt(s,s.clone().add(d),am*.5,w*.6,dep+1)}};
  // off the backs into the air, from neck to neck, down to the ground, and across it
  sp.forEach((s,b)=>{for(let i=0;i<5;i++){const c=s[Math.round((.36+.55*i/4)*s.length)];bolt(c,c.clone().add(V(rn()*.6+(b==0?-.08:b==1?.08:0),.26+.26*(rn()+.5),rn()*.3)),.20,.0085)}for(let i=0;i<3;i++){const j=Math.round((.05+.25*(rn()+.5))*s.length),c=s[j],a=(rn()+.5)*6.28;bolt(c,V(c.x+Math.cos(a)*.65,.02,c.z+Math.sin(a)*.65),.26,.0085)}
   // crawling along the scales
   for(let i=0;i<4;i++){const j=Math.round((.15+.7*(rn()+.5))*s.length),e=Math.min(s.length-1,j+50);const q=cl.clone().sub(s[j]).normalize().multiplyScalar(.12);bolt(s[j].clone().add(q),s[e].clone().add(q),.14,.006,1)}});
  bolt(sp[0][Math.round(sp[0].length*.62)],sp[2][Math.round(sp[2].length*.70)],.30,.012);bolt(sp[2][Math.round(sp[2].length*.66)],sp[1][Math.round(sp[1].length*.60)],.30,.012);
  for(let i=0;i<11;i++){const a=i/11*6.2832+rn()*.4,r1=1.02+.28*(rn()+.5);bolt(V(Math.cos(a)*.25,.03,Math.sin(a)*.25),V(Math.cos(a)*r1,.03+.12*(rn()+.5),Math.sin(a)*r1),.26,.010)}
  const A=new T.Mesh(mergeGeometries(gg),mg),B=new T.Mesh(mergeGeometries(gc),mc);A.renderOrder=2;B.renderOrder=3;root.add(A,B);
  for(let i=0;i<14;i++){const a=i/14*6.2832+R(i),rr=.5+.45*R(i+31);flame(V(Math.cos(a)*rr,-.03,Math.sin(a)*rr),.34+.34*R(i+7),.22,.035,1.3)}
 }
 if(at>.3){const gl=new T.ShaderMaterial({...add,blendDst:T.OneMinusSrcColorFactor,uniforms:U,vertexShader:'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:NOISE+'varying vec2 u;uniform vec3 H,K;void main(){float r=length(u),a=atan(u.y,u.x);float n1=fb(u/max(r,.05)*2.2+4.);float g=pow(clamp(1.-r/(.62+.6*n1),0.,1.),1.6);vec3 c=min(H*g*1.5+K*pow(g,1.7)*1.6,1.);gl_FragColor=vec4(c,max(max(c.r,c.g),c.b));}'});
  for(const q of mo){const m=new T.Mesh(new T.PlaneGeometry(.78*at,.78*at),gl);m.position.copy(q).add(cam.position.clone().normalize().applyAxisAngle(V(0,1,0),-root.rotation.y).multiplyScalar(.16));m.rotation.y=-root.rotation.y;m.renderOrder=5;root.add(m)}}
 // embers
 const eg=new T.SphereGeometry(.009,6,5);for(let k=0;k<46;k++){const a=R(k+200)*6.2832,r=.25+.95*R(k+300),y=((R(k+400)+t)%1);const m=new T.Mesh(eg,new T.MeshBasicMaterial({color:new T.Color(...(R(k)>.5?P.core:P.hot))}));m.position.set(Math.cos(a)*r,y*y*1.5,Math.sin(a)*r);m.scale.setScalar((.6+R(k+20))*(1-.6*y));root.add(m)}
 return{S,cam}}
let ren;window.shot=async o=>{if(!window.FT){window.FT=await new T.TextureLoader().loadAsync(window.FURL);FT.generateMipmaps=false;FT.minFilter=T.LinearFilter;FT.premultiplyAlpha=false}if(!ren){ren=new T.WebGLRenderer({alpha:true,antialias:true,preserveDrawingBuffer:true,premultipliedAlpha:true});ren.shadowMap.enabled=true;ren.localClippingEnabled=true;ren.shadowMap.type=T.PCFSoftShadowMap;ren.toneMapping=T.ACESFilmicToneMapping;ren.toneMappingExposure=1.0;document.body.append(ren.domElement)}ren.setSize(o.W,o.Hh);ren.setClearColor(0,0);const b=build(o);ren.render(b.S,b.cam);const u=ren.domElement.toDataURL('image/png');b.S.traverse(m=>{m.geometry?.dispose()});return u};
