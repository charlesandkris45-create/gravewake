import json,base64,io,numpy as np,cv2
from PIL import Image
from scipy import ndimage as nd
D='/home/claude/work/lg/';B=json.load(open(D+'box.json'));I={}
def sheet(n):
    if n not in I:
        import glob;I[n]=np.array(Image.open(glob.glob(D+n+'_*.png')[0]).convert('RGBA'))
    return I[n]
def clean(a,blood=0):
    a=a.copy();A=a[...,3]
    # close the pin holes, then take off the pale fringe the cut-out left
    solid=A>60;fill=nd.binary_closing(np.pad(solid,6),iterations=4)[6:-6,6:-6]|solid;l,c=nd.label(~solid)
    sz=nd.sum(~solid,l,range(1,c+1)) if c else []
    hole=np.isin(l,[i+1 for i,s in enumerate(sz) if s<700])
    if not blood and hole.any():
        rgb=cv2.inpaint(a[...,:3].copy(),(nd.binary_dilation(hole,iterations=2)).astype(np.uint8)*255,3,cv2.INPAINT_TELEA);h2=nd.binary_dilation(hole,iterations=2);a[h2,:3]=rgb[h2];A=np.where(hole,255,A)
    r,g,b=[a[...,i].astype(int) for i in range(3)];edge=nd.binary_dilation(A<90,iterations=3);mn=np.minimum(np.minimum(r,g),b)
    A=np.where(edge&(mn>150),0,A)
    if blood:A=np.where((r>g*1.7+8)&(mn<90),A,0)
    a[...,3]=A;return a
def cut(n,k,blood=0,extra=None):
    x,y,w,h=B[n][k];a=sheet(n)[y:y+h,x:x+w]
    if extra is not None:
        X,Y,W,H=B[n][extra];e=sheet(n)[Y:Y+H,X:X+W];c=np.zeros((h+H-6,max(w,X-x+W),4),np.uint8);c[:h,:w]=a;ox=X-x;m=e[...,3:]>40;yy=h-6;t=c[yy:yy+H,ox:ox+W];c[yy:yy+H,ox:ox+W]=np.where(m,e,t);a=c
    a=clean(a,blood);ys,xs=np.where(a[...,3]>40);return a[ys.min():ys.max()+1,xs.min():xs.max()+1]
P={}
P['gate']=cut('04',0);P['arch']=cut('04',1);P['bars']=cut('04',2);P['door']=cut('04',3);P['col']=cut('04',6);P['colb']=cut('04',7)
P['altar']=cut('05',0);P['saint']=cut('05',1);P['shrine']=cut('05',2);P['ban']=cut('05',3);P['nic']=cut('05',4)
P['cross']=cut('06',0,0,6);P['angel']=cut('06',1,0,7);P['tomb']=cut('06',2,0,4);P['tombo']=cut('06',3,0,5);P['hs1']=cut('06',8,0,12);P['hs2']=cut('06',9);P['pit']=cut('06',10);P['mound']=cut('06',11,0,16);P['fence']=cut('06',13);P['skull']=cut('06',17)
for k,i in dict(can1=0,can2=1,can3=2,torch=3,rock1=4,rock2=7,tree=5,bush=6).items():P[k]=cut('07',i)
P['circ']=cut('02',0);P['wheel']=cut('02',3);P['bl1']=cut('02',1,1);P['bl2']=cut('02',5,1);P['bl3']=cut('02',6,1);P['mist']=sheet('02')[585:950,1074:1487].copy()
# mist: soft edges
m=P['mist'];al=cv2.GaussianBlur((m[...,3]>40).astype(np.float32),(0,0),26);m[...,3]=(np.clip((al-.45)*2,0,1)*190).astype(np.uint8)
# straight walls out of the slanted ones: the slant is taken out column by column
s=sheet('03');x,y,w,h=B['03'][0];a=clean(s[y:y+h,x:x+w]);sl=(455-335)/(432-103);out=np.zeros((h+150,w,4),np.uint8)
for i in range(w):
    d=max(0,int(round((i-50)*sl)))
    out[d+0:d+h,i]=a[:,i]
face=out[:, 98:346]
ys=np.where(face[...,3].max(1)>40)[0];face=face[ys.min():ys.max()+1]
P['wall']=face;post=a[:,2:104];ys=np.where(post[...,3].max(1)>40)[0];P['post']=post[ys.min():ys.max()+1]
P['steps']=sheet('05')[752:893,92:420]
import os
for k,v in P.items():Image.fromarray(v).save(D+f'out/{k}.png')
print({k:v.shape[:2][::-1] for k,v in P.items()})
W=1500;bg=Image.new('RGB',(W,520),(70,80,110));X=0
for k in('wall','wall','post','steps','cross','tomb','tombo','bl1'):
    i=Image.fromarray(P[k]);bg.paste(i,(X,20),i);X+=i.width+(0 if k=='wall' else 14)
bg.save('/tmp/w.png')
P['wall']=P['wall'][28:274,12:216]
P['cap']=P['post'][:98].copy();c=P['cap'];c[84:,:,3]=(c[84:,:,3]*np.linspace(1,.2,14)[:,None]).astype(np.uint8)
v=np.rot90(P['wall'][2:76]).copy();P['capv']=v
def pack(P,W=2048):
    it=sorted(P,key=lambda k:-P[k].shape[0]);x=y=rh=0;m={}
    for k in it:
        h,w=P[k].shape[:2]
        if x+w>W:x=0;y+=rh+2;rh=0
        m[k]=[x,y,w,h];x+=w+2;rh=max(rh,h)
    A=np.zeros((y+rh,W,4),np.uint8)
    for k,(x,y,w,h) in m.items():A[y:y+h,x:x+w]=P[k]
    return A,m
A,m=pack(P);b=io.BytesIO();Image.fromarray(A).save(b,'WEBP',quality=86,method=6);enc=lambda b:'data:image/webp;base64,'+base64.b64encode(b).decode()
fl=sheet('01')[...,:3];T={}
for k,(x,y) in dict(a=(0,0),b=(512,0),c=(0,512),d=(512,512)).items():
    q=io.BytesIO();Image.fromarray(fl[y:y+512,x:x+512]).resize((400,400),Image.LANCZOS).save(q,'WEBP',quality=82);T[k]=enc(q.getvalue())
s=open('/home/claude/work/dev/hallkit.js').read().split('\n/*GRAVE*/')[0].rstrip()
j=json.dumps({'p':enc(b.getvalue()),'m':m,'t':T},separators=(',',':'));open('/home/claude/work/dev/hallkit.js','w').write(s+'\n/*GRAVE*/;window.HALLKIT&&(HALLKIT.g='+j+');\n');print(A.shape,len(j))
