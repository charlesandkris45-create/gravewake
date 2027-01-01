import numpy as np
from PIL import Image
from scipy import ndimage as N
S={'072596a7':['tusk','hut','rack','pineA','pineB','skull','fire','torch','spears'],'824dbe09':['throne','wallA','wallB','cave','pillar','iceman','crysA','ice','bones']}
import glob
pk=lambda c:np.minimum(c[...,0],c[...,2])-c[...,1]
out=[]
for h,names in S.items():
    a=np.asarray(Image.open(glob.glob(f'sheets/{h}*')[0]).convert('RGB'),float)
    b=np.stack([N.median_filter(a[...,i][::16,::16],9) for i in range(3)],-1);e=np.concatenate([a[:12].reshape(-1,3),a[-12:].reshape(-1,3),a[:,:12].reshape(-1,3),a[:,-12:].reshape(-1,3)]);bg=np.median(e,0);print(h,bg)
    d=np.sqrt(((a-bg)**2).sum(-1));hard=d>70;hard=N.binary_opening(hard,iterations=1)
    # alpha from how much background pink is left
    k=np.clip(pk(a)/pk(bg),0,1);al=1-np.clip((k-.10)/.75,0,1)
    al=np.where(hard|N.binary_dilation(hard,iterations=2),al,0)
    c=(a-(1-al)[...,None]*bg)/np.maximum(al,.08)[...,None];c=np.clip(c,0,255);ex=np.clip(pk(c),0,None);c[...,0]-=ex;c[...,2]-=ex*.8
    for i,n in enumerate(names):
        y,x=i//3,i%3;s=1408/3;L=N.label(al>.35)[0]
        m=np.zeros(al.shape,bool)
        for j,sl in enumerate(N.find_objects(L),1):
            cy=(sl[0].start+sl[0].stop)/2;cx=(sl[1].start+sl[1].stop)/2
            if int(cy//s)==y and int(cx//s)==x and (L[sl]==j).sum()>25:m[sl]|=L[sl]==j
        A=al*N.binary_dilation(m,iterations=2);im=Image.fromarray(np.dstack([c,A*255]).clip(0,255).astype('uint8'),'RGBA').crop(Image.fromarray((A*255).astype('uint8')).point(lambda v:255*(v>20)).getbbox());im.save(f'cut/{n}.png');out.append(im);print(n,im.size,end=' ')
c=Image.new('RGB',(6*320,3*330),(96,104,112))
for i,im in enumerate(out):
    t=im.copy();t.thumbnail((310,320));c.paste(t,(i%6*320+5,i//6*330+5),t)
c.save('/tmp/o.jpg',quality=92)
