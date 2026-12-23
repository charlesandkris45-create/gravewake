import cv2,numpy as np,json,base64,io,sys
from PIL import Image,ImageDraw
N=['Sorcerer','Barbarian','Necromancer','Paladin']
SAT={'Sorcerer':1.22,'Barbarian':1.18,'Necromancer':1.2,'Paladin':1.2}; GAIN={'Sorcerer':1.22,'Barbarian':1.2,'Necromancer':1.22,'Paladin':1.12}
def build(n):
    a=cv2.imread(f'/tmp/art/{n}_idle_0.png',-1).astype(np.float32); m=a[...,3]>110; ys,xs=np.nonzero(m); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; a=cv2.copyMakeBorder(a,2,2,2,2,cv2.BORDER_CONSTANT); m=(a[...,3]>110).astype(np.uint8)
    f=a[...,:3]/255; f=cv2.inpaint((f*255).astype(np.uint8),(1-m)*255,2,cv2.INPAINT_TELEA)
    f=cv2.bilateralFilter(f,5,16,1.1).astype(np.float32)/255
    # double size with a sharp filter, then sharpen at two scales: every original speck of texture stays
    F=cv2.resize(f,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4); L=lambda q:(q@np.array([.114,.587,.299],np.float32))[...,None]
    l=L(F); d1=l-cv2.GaussianBlur(l,(0,0),1.1)[...,None]; d2=l-cv2.GaussianBlur(l,(0,0),4)[...,None]; l2=np.clip(l+.7*np.clip(d1,-.12,.12)+.22*np.clip(d2,-.2,.2),0,1)
    F=l2+(F-l)*SAT[n]*np.clip((l2+.08)/(l+.08),.6,1.5); F=np.clip(F,0,1)*GAIN[n]; F=np.where(F>.6,.6+.36*np.tanh((F-.6)/.42),F)+.012
    M=cv2.resize(m.astype(np.float32),None,fx=2,fy=2,interpolation=cv2.INTER_LINEAR)>.5; M=cv2.medianBlur(M.astype(np.uint8),3)
    e=(M-cv2.erode(M,np.ones((3,3),np.uint8)))>0; F[e]*=.45
    return (np.clip(F,0,1)*255).astype(np.uint8)[...,::-1],M*255
if __name__=='__main__':
    import faces2
    o=Image.new('RGB',(1960,1340),(40,34,56));X=0;H={};z=Image.new('RGB',(1960,560),(40,34,56))
    for n in N:
        c,A=build(n); im=Image.fromarray(np.dstack([c,A])); 
        raw=im.copy(); faces2.face(n,im)
        w,h=im.size; k=im.resize((w*3,h*3),0); o.paste(k,(X,5),k); fx,fy=faces2.F[n]; cr=(fx-30,max(0,fy-26),fx+30,max(0,fy-26)+60)
        for i,g in enumerate((raw,im)): t=g.crop(cr).resize((240,240) if i==0 else (480,480),0); (o if i==0 else z).paste(t,(X,900 if i==0 else 40),t)
        X+=490; A2=np.array(im)[...,3]; foot=np.nonzero(A2[-12:].max(0))[0]; ax=int((foot.min()+foot.max())/2)
        b=io.BytesIO(); im.save(b,'PNG'); H[n]={'u':'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode(),'x':ax,'tip':[0,0],'face':[fx,fy]}
    json.dump({'H':H},open('hd_crisp.json','w')); o.save('crisp.png'); z.save('crispf.png')
