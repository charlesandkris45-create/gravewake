import cv2,numpy as np,base64,json,sys
from PIL import Image
sys.path.insert(0,'/tmp/up'); from eq import up
from paint import P
def over(b,p): t=np.frombuffer(p.sf.get_data(),np.uint8).reshape(b.shape).astype(np.float32); a=t[...,3:]/255; ba=b[...,3:]/255; oa=a+ba*(1-a); return np.dstack([(t[...,:3]+b[...,:3]*ba*(1-a))/np.maximum(oa,1e-4),oa*255])
def face(n,p):
    # the original face stays; just a firm brow, a glint in the eye and a straight mouth
    if n=='Sorcerer':
        p.fill([(149,77),(162,71),(175,75),(179,90),(171,98),(154,98),(147,88)],'#b98a6c',to='#54363a',box=(178,76,148,98)); p.fill([(148,75),(162,70),(176,73),(178,80),(163,79),(149,82)],'#0c0a1c',.75)
        p.fill([(163,85),(167,86),(170,95),(163,96)],'#d8a686'); p.line([(151,84),(157,84),(163,87)],'#e2deee',2.6); p.line([(167,87),(172,83.5),(177,84)],'#e2deee',2.4); p.dot(157,88.5,1.7,'#8cd0ff'); p.dot(172,88.5,1.6,'#8cd0ff')
        p.fill([(147,95),(157,94),(165,97),(174,94),(179,97),(176,110),(168,121),(160,123),(151,113)],'#efecf6',to='#8a84a8',box=(176,95,150,120)); p.line([(154,99),(156,109),(161,118)],'#a49ebc',2,.8); p.line([(174,99),(171,109),(166,118)],'#a49ebc',2,.8); p.line([(160,101),(165,100),(170,101)],'#4a4060',2.2,.9)
    if n=='Barbarian': p.line([(162,79),(172,79.5),(181,83)],'#1a1210',4.4); p.line([(185,83),(191,80),(197,80)],'#1a1210',4); p.dot(174,86,1.8,'#efe2cc'); p.dot(191,86,1.6,'#efe2cc'); p.line([(177,107),(185,106),(193,107)],'#161010',2.6,.85)
    if n=='Necromancer':
        p.fill([(151,79),(159,79),(166,84),(162,89),(154,89)],'#04140e'); p.fill([(170,84),(177,79),(183,79),(181,87),(173,89)],'#04140e'); p.dot(160,85,1.5,'#8affb4'); p.dot(176,85,1.4,'#8affb4'); p.line([(149,75),(158,76.5),(166,81.5)],'#1c5038',3); p.line([(169,81.5),(177,76),(184,75)],'#1c5038',2.8)
        p.fill([(167,91),(171,99),(163,99)],'#1c5a40',.85); p.line([(159,107),(167,106),(175,107)],'#0a2c20',2.6); p.line([(154,92),(158,99),(158,106)],'#4a9a74',2.4,.7)
    if n=='Paladin':
        p.fill([(173,80),(188,79),(203,81),(204,91),(197,97),(181,97),(173,90)],'#c98d5e',to='#8a5636',box=(204,80,172,97)); p.fill([(187,80),(192,80),(195,90),(191,93),(186,92)],'#e2ab7c'); p.line([(186,93.5),(194,93)],'#6a3c26',1.6)
        p.fill([(176,96),(188,94),(200,96),(200,107),(191,114),(181,109)],'#a8a4a6',to='#5e5a62',box=(200,95,176,112))
        p.line([(171,73),(180,73.5),(187,77)],'#2e201a',3.6); p.line([(191,77),(197,73.5),(203,73.5)],'#2e201a',3.2); p.fill([(174,77),(181,75.5),(187,79),(180,82)],'#1c1210'); p.fill([(191,79),(197,75.5),(203,77),(198,81.5)],'#1c1210'); p.dot(182,78.6,1.5,'#f0e8d8'); p.dot(197.5,78.4,1.4,'#f0e8d8')
        p.line([(180,100),(188,98.8),(196,100)],'#2e2420',2.6,.95)
J=json.load(open('hd.json'));row=[];OFF={'Sorcerer':162,'Barbarian':176,'Necromancer':166,'Paladin':188}
for n in OFF:
    a=up(f'/tmp/art/{n}_idle_0.png').astype(np.float32); H,W=a.shape[:2]; p=P(W,H); face(n,p); a=over(a,p)
    # the campfire look: brighter lights, richer colour, deep shadows
    c=np.clip(a[...,:3],0,255)/255; g=c.mean(2,keepdims=True); c=np.clip(g+(c-g)*1.1,0,1); c=np.clip((.93 if n=='Paladin' else 1.0 if n=='Necromancer' else 1.05)*c**(1.1 if n=='Paladin' else 1.0),0,1); a[...,:3]=c*255
    al=a[...,3:]/255; sc=.54; pm=cv2.resize(a[...,:3]*al,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); A=cv2.resize(al,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); c=pm/np.maximum(A[...,None],1e-3); c=np.clip(c+.8*(c-cv2.GaussianBlur(c,(0,0),1.0)),0,255).astype(np.uint8); solid=A>.5
    q=np.array(Image.fromarray(c[...,::-1]).quantize(56,method=Image.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')); ys,xs=np.nonzero(solid); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    e=solid&~cv2.erode(solid.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool); q[e]=(q[e]*.35).astype(np.uint8)
    o=np.dstack([q,np.where(solid,255,0)]).astype(np.uint8)[y0:y1,x0:x1]; Image.fromarray(o).quantize(128,method=Image.FASTOCTREE).save(f'fx_{n}.png'); ff=o[max(0,int(92*sc-y0)-34):int(92*sc-y0)+26,max(0,int(OFF[n]*sc-x0)-30):int(OFF[n]*sc-x0)+30]; Z=globals().setdefault('Z',[]); t=np.zeros((60,60,3),np.float32)+48; k=ff[...,3:]/255.; t[:ff.shape[0],:ff.shape[1]]=ff[...,:3][...,::-1]*k+48*(1-k); Z.append(cv2.resize(t.astype(np.uint8),None,fx=7.9,fy=7.9,interpolation=cv2.INTER_NEAREST)); J['H'][n]=dict(u='data:image/png;base64,'+base64.b64encode(open(f'fx_{n}.png','rb').read()).decode(),x=float((xs[ys>y1-14].min()+xs[ys>y1-14].max())/2-x0),face=[float(OFF[n]*sc-x0),float(92*sc-y0)],tip=[0,0])
    old=cv2.imread(f'/tmp/art/{n}_idle_0.png',-1); old=cv2.resize(old,None,fx=5,fy=5,interpolation=cv2.INTER_NEAREST)
    for im,k in((old,1),(cv2.cvtColor(o,cv2.COLOR_RGBA2BGRA),None)):
        if k is None: im=cv2.resize(im,None,fx=2.3,fy=2.3,interpolation=cv2.INTER_NEAREST)
        z=np.zeros((560,330,3),np.float32)+np.array([58,42,48]); h,w=im.shape[:2]; w2=min(w,330); b=im[:560,:w2,3:]/255.; z[560-min(h,560):,:w2]=im[:560,:w2,:3]*b+z[560-min(h,560):,:w2]*(1-b); row.append(z.astype(np.uint8))
json.dump(J,open('hd_faith.json','w')); top=cv2.resize(np.hstack(row),None,fx=.72,fy=.72,interpolation=cv2.INTER_AREA)
zz=np.hstack(Z); w=min(top.shape[1],zz.shape[1]); cv2.imwrite('faith.png',np.vstack([top[:,:w],zz[:,:w]]))
