import json,subprocess,numpy as np,sys
from PIL import Image,ImageFilter
V=[dict(cam=[2.9,2.0,7.6],look=[.10,1.67,.95],fov=7,atk=-.25)]
J=[dict(el=e,W=900,Hh=900,time=.15,rot=0,out=f'ic_{e}{k}.png',**v) for e in 'fil' for k,v in enumerate(V)]
subprocess.run(['node','run.js',json.dumps(J)],stdout=subprocess.DEVNULL)
C=dict(f=(255,110,30),i=(70,165,255),l=(140,85,255))
M=Image.new('RGB',(3*410,3*300),(40,40,46))
for r,e in enumerate('fil'):
    for k in range(1):
        i=Image.open(f'ic_{e}{k}.png').convert('RGBA');a=np.array(i).astype('f4');a[...,:3]=255*np.clip((a[...,:3]/255)**.88*1.10,0,1);i=Image.fromarray(a.astype('u1'),'RGBA');N=900;Y,X=np.mgrid[0:N,0:N]/N;q=np.clip(1-np.hypot(X-.5,Y-.45)/.62,0,1)[...,None];bg=np.array([8,7,12])+np.array(C[e])*(.62 if e=='f' else .85)*q**1.1
        o=Image.fromarray(np.dstack([bg.clip(0,255),np.full((N,N),255)]).astype('u1'),'RGBA');sh=Image.new('RGBA',o.size);sh.putalpha(i.split()[3].filter(ImageFilter.GaussianBlur(24)).point(lambda v:int(v*.7)));o.alpha_composite(sh);o.alpha_composite(i)
        o=o.convert('RGB').resize((224,224),1).filter(ImageFilter.UnsharpMask(1,70,0));o.save(f'ic_{e}hydra.webp',quality=90,method=6);M.paste(o.resize((290,290),3),(k*410,r*300));M.paste(o.resize((74,74),1),(k*410+295,r*300));M.paste(o.resize((32,32),1),(k*410+295,r*300+90))
M.crop((0,0,400,900)).save('icv.png')
