from PIL import Image
import numpy as np,base64,io,json
im=Image.open('/mnt/user-data/uploads/5af8c396-1000018947.png').convert('RGB')
g=lambda c,r,n=1:(68+64*c,581+64*r,122+64*c,635+64*r)
B={'brim':(53,55,128,135),'cliff':(53,230,128,304),'cliff2':(391,230,467,304),'lava':(139,400,212,506),'jag0':(718,56,795,136),'jag1':(805,56,881,136),'jag2':(891,56,968,136),
'pil0':(518,345,610,508),'pil1':(620,345,716,509),'pil2':(726,344,834,508),'pil3':(846,344,961,509),
'fl0':g(0,0),'fl1':g(1,0),'fl2':g(2,0),'hot':g(0,5),'eye0':g(0,1),'eye1':g(1,1),'eye2':g(2,1),'gem':g(12,0),'sk0':g(11,3),'sk1':g(12,3),'st0':g(0,3),'st1':g(1,3),'st2':g(2,3),'st3':g(0,4),'st4':g(1,4),'st5':g(2,4),
'ba0':(68,0,0,0),'ba1':0,'ba2':0}
del B['ba0'],B['ba1'],B['ba2']
for i in range(3): x0,y0,x1,y1=g(11+i,2); B['ba%d'%i]=(x0,y0+20,x1,y1-2)
R=[(c,r) for r in range(3) for c in range(4,10)]+[(4,3),(5,3),(6,3),(7,3),(4,4),(5,4),(6,4)]
for i,(c,r) in enumerate(R): B['ru%d'%i]=g(c,r)
KEY={'jag0','jag1','jag2','pil0','pil1','pil2','pil3','st0','st1','st2','st3','st4','st5'}
out={}; W=512; X=Y=H=0; at=Image.new('RGBA',(W,900),(0,0,0,0))
for k,b in sorted(B.items(),key=lambda q:-(q[1][3]-q[1][1])):
    t=np.array(im.crop(b)).astype(int)
    a=np.full(t.shape[:2],255)
    if k in KEY: a[(np.abs(t-np.array([48,60,75])).sum(2)<46)&(t[...,2]>t[...,0]+6)]=0
    q=Image.fromarray(np.dstack([t,a]).astype(np.uint8)); w,h=q.size
    if X+w+2>W: X=0;Y+=H+2;H=0
    at.paste(q,(X,Y)); out[k]=[X,Y,w,h]; X+=w+2; H=max(H,h)
at=at.crop((0,0,W,Y+H)); z=Image.new('RGBA',at.size,(0,0,0,0)); z.paste(at,(0,0),at); o=io.BytesIO(); z.save(o,'WEBP',quality=88,alpha_quality=100,method=6); print(at.size,len(o.getvalue()))
json.dump({'u':'data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode(),'m':out},open('hell.json','w')); bg=Image.new('RGB',at.size,(200,60,160)); bg.paste(z,(0,0),z); bg.save('atlas.png')
