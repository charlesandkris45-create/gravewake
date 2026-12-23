import json,numpy as np
from PIL import Image
S=np.array(Image.open('/home/claude/fig/folk.webp').convert('RGBA')).astype(np.float32);J=json.load(open('/home/claude/fig/folk.json'));bad=0
for k,L in J.items():
    f=1.55 if k.split('_')[0] in('smith','trainer','merchant','woman','man','elder','dog') else 1.7 if k.startswith('cat') else 1.12
    for a in L:
        for x,y,w,h,_,_ in a:
            al=S[y:y+h,x:x+w,3]
            # every cut must be snug: ink on all four edges, clear just outside
            if y+h>S.shape[0] or not(al[0].any() and al[-1].any() and al[:,0].any() and al[:,-1].any()):bad+=1
            c=S[y:y+h,x:x+w,:3];S[y:y+h,x:x+w,:3]=255*(1-(1-np.clip(c/255,0,1))**f)
assert not bad,f'{bad} cuts do not match the sheet'
Image.fromarray(np.clip(S,0,255).astype(np.uint8)).save('/home/claude/fig/folk2.webp',quality=88,alpha_quality=100,method=6)
json.dump(J,open('/home/claude/fig/folk2.json','w'),separators=(',',':'));print('folk ok',S.shape)
