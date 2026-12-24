import sys;sys.path.insert(0,'/tmp')
from r10 import *;import json,base64,io
from PIL import Image
Z=lambda **q:pose(**dict(dict(twist=0,lean=0,root=0,hipy=0,bob=0),**q))
N=48
def hue(c,f):   # c float rgb 0..1 -> recoloured by f(luma, c)
    return np.clip(f(c@np.float32([.3,.55,.15]),c),0,1)
def ramp(*cs):
    P=np.float32([[int(k[i:i+2],16)/255 for i in(1,3,5)] for k in cs])
    def f(l,c):
        q=np.clip(l*1.15,0,1)*(len(P)-1);i=np.minimum(q.astype(int),len(P)-2);t=(q-i)[...,None];return P[i]*(1-t)+P[i+1]*t
    return f
def pix(f,rc=None,size=44):
    x,y,w,h=cv2.boundingRect(f[...,3]);c=f[y:y+h,x:x+w].astype(np.float32)/255;c[...,:3]*=c[...,3:]
    s=size/max(w,h);w2,h2=max(1,round(w*s)),max(1,round(h*s));c=cv2.resize(c,(w2,h2),interpolation=cv2.INTER_AREA);o=np.zeros((N,N,4),np.float32);X,Y=(N-w2)//2,(N-h2)//2;o[Y:Y+h2,X:X+w2]=c
    a=o[...,3]>.38;rgb=o[...,:3]/np.maximum(o[...,3:],1e-3);rgb=1-(1-np.clip(rgb,0,1))**1.45
    if rc:rgb=hue(rgb,rc)
    rgb=np.round(rgb*22)/22;k=cv2.dilate(a.astype(np.uint8),np.ones((3,3),np.uint8))>0;out=np.zeros((N,N,4),np.uint8);out[k]=(14,9,12,255);out[a,:3]=(rgb[a]*255).astype(np.uint8);out[a,3]=255
    return out
def big(o):return np.repeat(np.repeat(o,2,0),2,1)
O={}
def add(n,o,glow=None):
    if glow:  # a soft halo behind it
        a=cv2.GaussianBlur((o[...,3]>0).astype(np.float32),(0,0),5)*1.1;c=np.float32([int(glow[i:i+2],16) for i in(1,3,5)]);h=np.zeros_like(o);h[...,:3]=c;e=np.minimum.reduce(np.mgrid[0:h.shape[0],0:h.shape[1]].tolist()+[(h.shape[0]-1-np.mgrid[0:h.shape[0],0:h.shape[1]][0]).tolist(),(h.shape[1]-1-np.mgrid[0:h.shape[0],0:h.shape[1]][1]).tolist()]);h[...,3]=np.clip(a*150,0,150)*np.clip(e/9,0,1);m=o[...,3]>0;h[m]=o[m];o=h
    b=io.BytesIO();Image.fromarray(o).save(b,'webp',quality=90,alpha_quality=90,method=6);O[n]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
    IMGS.append((n,o))
IMGS=[]
def R3(k,S=170,**q):return shot(Z(**q),0,14,k,300,300,S,2)
add('ch1',big(pix(R3(70,lean=10,twist=20))));add('ch2',big(pix(R3(71,twist=16,root=6,lean=4))));add('ch3',big(pix(R3(72,twist=18,lean=-9),size=46)))
add('m0',big(pix(R3(73))));add('m1',big(pix(R3(74))));add('m2',big(pix(R3(75),ramp('#1c0618','#6a1436','#d8482a','#ffb84a','#fff2c0'))));add('m3',big(pix(R3(76))))
add('rift',big(pix(R3(80,130,lean=-42),size=46)),'#a05cff');add('cinder',big(pix(R3(81,130,lean=-40),size=46)),'#ff6a1a');add('tooth',big(pix(R3(82,120,lean=-38),size=46)),'#7ae05a')
add('crown',big(pix(R3(83,twist=8,root=8))),'#a05cff');add('stag',big(pix(R3(84,150,twist=14),size=46)),'#ff9a3a')
G=[np.array(Image.open(f'/tmp/gear{i}.{e}').convert('RGBA')) for i in range(8) for e in('png','webp') if os.path.exists(f'/tmp/gear{i}.{e}')]
def tint(n,s,glow,*cs,mix=1,keep=None):
    g=G[s].copy();c=g[...,:3].astype(np.float32)/255;q=hue(c,ramp(*cs))
    if keep:hs=cv2.cvtColor(g[...,:3],cv2.COLOR_RGB2HSV);m=keep(hs)[...,None];q=np.where(m,q,c)
    g[...,:3]=np.clip((c*(1-mix)+q*mix)*255,0,255);h,w=g.shape[:2];o=np.zeros((96,96,4),np.uint8);o[(96-h)//2:(96-h)//2+h,(96-w)//2:(96-w)//2+w]=g;add(n,o,glow)
gem=lambda hs:((hs[...,0]>90)&(hs[...,0]<165)&(hs[...,1]>60))
tint('drown',1,'#2ab8a8','#06100f','#0e3a3c','#2a7a74','#8ad8b8','#eafff0');tint('thorn',1,'#d83a2a','#0c0506','#3a0e12','#7e1f1c','#c8604a','#ffd8b0')
tint('ember',3,'#ff7a1a','#200604','#8a1c08','#ff6a10','#ffd050','#fffbe0',keep=gem);tint('twin',3,'#5ae0ff','#04141c','#0c5a7a','#2ac8e8','#b0fbff','#ffffff')
tint('storm',4,'#ffe05a','#1a1204','#7a5a08','#f0c020','#fff090','#ffffff',keep=gem);tint('dawn',4,'#ff8ab0','#24060e','#8a1c3a','#f05a7a','#ffc0c8','#ffffff',keep=gem)
tint('digger',5,'#8ab87a','#0a0c08','#2c3426','#5c6a4c','#a8b088','#eef0d0');tint('butcher',5,'#e02a2a','#0c0404','#420c0e','#8a1a1a','#d05a4a','#ffd0b8')
tint('wyrm',6,'#4ac05a','#050e08','#0e3a20','#2a7a3c','#80c860','#f0ffb0');tint('ash',7,'#ff7a2a','#0c0808','#2a1c1c','#5a3a34','#d8602a','#ffd070');tint('stride',7,'#6aa8ff','#060a16','#182a58','#3a5ca8','#8ab8f8','#ffffff')
# the alchemist's portrait: himself at the bench, painted like the other three
def port():
    P=fp(bob=0,lean=5,srp=30,er=72,srr=4,slp=60,el=86,slr=10,head=-6,sw=.1)
    a=shot(P,14,8,48,460,620,300,2).astype(np.float32);b=shot(Z(),0,24,49,900,420,330,2).astype(np.float32);W,H=230,250;bg=np.zeros((500,460,3),np.float32)
    yy,xx=np.mgrid[0:500,0:460].astype(np.float32);rng=np.random.default_rng(4);n=cv2.resize(rng.random((50,24)).astype(np.float32),(460,500),interpolation=cv2.INTER_NEAREST)
    g=np.exp(-(((xx-330)/150)**2+((yy-250)/170)**2));bg=np.float32([26,17,30])*(.55+.6*n[...,None])+g[...,None]*np.float32([48,120,34])*(.8+.4*n[...,None])
    for i,(X,c) in enumerate([(40,(150,230,60)),(82,(240,70,130)),(120,(90,200,250)),(392,(250,170,50)),(428,(150,90,240))]):
        cv2.ellipse(bg,(X,128),(14,16),0,0,360,c,-1);cv2.rectangle(bg,(X-4,94),(X+4,116),(170,170,180),-1);cv2.circle(bg,(X-5,122),3,(255,255,255),-1)
    for x0,x1 in((14,148),(368,460)):cv2.rectangle(bg,(x0,144),(x1,154),(74,48,30),-1);cv2.rectangle(bg,(x0,154),(x1,157),(20,12,8),-1)
    def lay(f,x,y,s):
        h,w=f.shape[:2];f=cv2.resize(f,(int(w*s),int(h*s)),interpolation=cv2.INTER_AREA);h,w=f.shape[:2];X0,Y0=max(0,x),max(0,y);X1,Y1=min(460,x+w),min(500,y+h);c=f[Y0-y:Y1-y,X0-x:X1-x];al=c[...,3:]/255;bg[Y0:Y1,X0:X1]=bg[Y0:Y1,X0:X1]*(1-al)+c[...,:3]*1.2*al
    x,y,w,h=cv2.boundingRect(a[...,3].astype(np.uint8));a=a[y:y+h,x:x+w];s=780/h;lay(a,215-int(w*s*.5),40,s)
    x,y,w,h=cv2.boundingRect(b[...,3].astype(np.uint8));b=b[y:y+h,x:x+int(w*.64)];lay(b,-20,360,500/b.shape[1])
    q=cv2.resize(np.clip(bg,0,255),(115,125),interpolation=cv2.INTER_AREA);bl=cv2.GaussianBlur(q,(0,0),1.2);q=np.clip(q+(q-bl)*.9,0,255);q=255*(1-(1-q/255)**1.25);q=(q//10)*10+4;v=1-.55*np.clip(np.hypot((np.mgrid[0:125,0:115][1]-57)/70,(np.mgrid[0:125,0:115][0]-62)/78)-.55,0,1)[...,None]
    return np.repeat(np.repeat(np.clip(q*v,0,255).astype(np.uint8),2,0),2,1)
im=port();Image.fromarray(im).save('alch_face.jpg',quality=86)
json.dump(O,open('icons3.json','w'));print(len(O),sum(map(len,O.values())))
W=np.full((430,1010,3),(24,20,24),np.uint8)
for n,(k,o) in enumerate(IMGS):
    a=o[...,3:]/255.;x,y=(n%7)*100+2,(n//7)*100+2;h,w=o.shape[:2];q=W[y:y+h,x:x+w];q[:]=(q*(1-a)+o[...,:3]*a)[:q.shape[0],:q.shape[1]] if q.shape[:2]==(h,w) else q
W[0:250,770:1000]=im
Image.fromarray(W).save('/tmp/ic3.png')
