import cv2,numpy as np,base64,json
from PIL import Image
J={};row=[]
for n in['Sorcerer','Barbarian','Necromancer','Paladin']:
    a=cv2.imread(f'full_{n}.png',-1).astype(np.float32); al=a[...,3:]/255; pm=a[...,:3]*al
    sc=.52; pm=cv2.resize(pm,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); A=cv2.resize(al,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); c=pm/np.maximum(A[...,None],1e-3)
    c=c+.55*(c-cv2.GaussianBlur(c,(0,0),1.0)); by=np.array([[0,2],[3,1]])/4-.375; H,W=A.shape; d=np.tile(by,(H//2+1,W//2+1))[:H,:W,None]*9; c=np.clip(c+d,0,255).astype(np.uint8)
    solid=A>.5; glow=(A>.05)&~solid; im=Image.fromarray(cv2.cvtColor(c,cv2.COLOR_BGR2RGB)); q=np.array(im.quantize(72,method=Image.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB'))
    out=np.dstack([q,np.where(solid,255,0)]).astype(np.uint8)
    ys,xs=np.nonzero(solid); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; out=out[y0:y1,x0:x1]; Image.fromarray(out).quantize(128,method=Image.FASTOCTREE).save(f'px_{n}.png',optimize=False)
    J[n]=dict(u='data:image/png;base64,'+base64.b64encode(open(f'px_{n}.png','rb').read()).decode(),x=float((70+{'Sorcerer':150,'Barbarian':154,'Necromancer':152,'Paladin':166}[n])*sc-x0),tip=[float((70+t[0])*sc-x0) if i==0 else float((70+t[1])*sc-y0) for i,t in enumerate([{'Sorcerer':(220,24),'Barbarian':(256,118),'Necromancer':(231,18),'Paladin':(72,350)}[n]]*2)],face=[float((70+{'Sorcerer':161,'Barbarian':176,'Necromancer':166,'Paladin':186}[n])*sc-x0),float((70+92)*sc-y0)])
    b=out[...,3:]/255; v=(out[...,:3][...,::-1]*b+np.array([52,36,46])*(1-b)).astype(np.uint8); g=np.zeros((275,235,3),np.uint8)+np.array([52,36,46],np.uint8); g[275-v.shape[0]:,:v.shape[1]]=v[:275]; row.append(cv2.resize(g,None,fx=2,fy=2,interpolation=cv2.INTER_NEAREST)); print(n,out.shape,len(J[n]['u']))
cv2.imwrite('px.png',np.hstack(row))
# metal sign frames, drawn pixel by pixel
def frame(hi,mid,lo,fill,fill2,rv):
    N=24; p=np.zeros((N,N,4),np.uint8); K=(10,8,12,255)
    def R(x0,y0,x1,y1,c): p[y0:y1,x0:x1]=c
    h=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5))+(255,)
    R(2,0,N-2,N,K);R(0,2,N,N-2,K);R(1,1,N-1,N-1,K); R(3,1,N-3,N-1,h(mid));R(1,3,N-1,N-3,h(mid));R(2,2,N-2,N-2,h(mid)); R(3,1,N-3,2,h(hi));R(1,3,2,N-3,h(hi)); R(3,N-2,N-3,N-1,h(lo));R(N-2,3,N-1,N-3,h(lo)); R(3,3,N-3,N-3,h(lo)); R(4,4,N-4,N-4,K); R(5,5,N-5,N-5,h(fill))
    R(5,5,N-5,6,h(fill2))
    for x in(2,N-5):
        for y in(2,N-5): R(x,y,x+3,y+3,K); R(x+1,y+1,x+2,y+2,h(rv))
    im=Image.fromarray(p); import io; b=io.BytesIO(); im.save(b,'PNG'); return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
F=dict(plate=frame('#9a948c','#6a645e','#3a3632','#17141c','#241f2c','#c8c0b4'),gold=frame('#ffe49a','#c08c34','#6a4412','#2a1c1a','#40281e','#fff4c8'),red=frame('#c8766a','#8a3a34','#4a1614','#2c0e10','#4a1a1a','#ffb8a8'),blood=frame('#ffe49a','#c08c34','#6a4412','#5a171c','#8a2a2c','#fff4c8'))
json.dump(dict(H=J,F=F),open('hd.json','w'))
