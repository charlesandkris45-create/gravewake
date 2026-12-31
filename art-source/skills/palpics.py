# the Paladin's pictures from Charles (Grok), trimmed and made small: python3 palpics.py -> palpics.json
from PIL import Image,ImageFilter
import os,io,json,base64,glob
H=os.path.dirname(os.path.abspath(__file__))+'/'
def uri(im,q=80):
    b=io.BytesIO();im.save(b,'WEBP',quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
ic={}
for f in sorted(glob.glob(H+'src_paladin/*.webp')):
    m=Image.open(f).convert('RGBA');k=Image.new('RGBA',m.size,(5,4,6,255));k.alpha_composite(m);m=k.convert('RGB')
    # some have a wide dark margin: cut to the part with light in it, kept square
    b=m.convert('L').filter(ImageFilter.GaussianBlur(3)).point(lambda v:255 if v>26 else 0).getbbox();w,h=m.size
    s=min(w,int(max(b[2]-b[0],b[3]-b[1])*1.04));x=max(0,min(w-s,(b[0]+b[2]-s)//2));y=max(0,min(h-s,(b[1]+b[3]-s)//2))
    ic[os.path.basename(f)[8:-5]]=uri(m.crop((x,y,x+s,y+s)).resize((168,168),Image.LANCZOS))
# the second pack: his 15 skills, made like the Barbarian's, and a few upgrades
def fit(n):
    m=Image.open(H+'src_paladin/base/'+n+'.png').convert('RGBA');b=m.getchannel('A').getbbox();m=m.crop(b);k=Image.new('RGBA',m.size,(5,4,6,255));k.alpha_composite(m);m=k.convert('RGB');w,h=m.size
    # some still have the top of their old lettering along the bottom
    return m.crop((2,2,w-2,int(h*{'divine_shield':.80,'heaven_s_fist':.82,'holy_bolt':.80,'followup_b':.74,'holy_cleave':.96}.get(n,.97))))
SK={'slam':'aegis_slam','zeal':'zeal','charge':'charge','cleave':'holy_cleave','judge':'judgment','hammer':'blessed_hammer','bolt':'holy_bolt','holy':'consecrate','ward':'divine_shield','fist':'heaven_s_fist','light':'holy_light','fire':'holy_fire','cold':'holy_cold','might':'might','retri':'retribution'}
sq={}
for k,n in SK.items():
    m=fit(n);m=m.resize((int(m.width*1.7),int(m.height*1.7)),Image.LANCZOS);ic['n_'+k]=uri(m,86);h=m.height;x=(m.width-h)//2;sq[k]=uri(m.crop((x,0,x+h,h)).resize((128,128),Image.LANCZOS),86)
for n in['common_1','common_2','common_3','branch_a','branch_b','followup_a','followup_b','capstone']:m=fit(n);ic['n_'+n]=uri(m.resize((int(m.width*1.7),int(m.height*1.7)),Image.LANCZOS),86)
for n in['u_blessed_hammer','u_charge','u_consecration','u_holy_shield','u_aegis_slam']:ic[n]=uri(fit(n).resize((168,168),Image.LANCZOS),82)
# Holy Cold is ice: the same paintings with gold turned to blue
for n in['holy_cold_chilling_wind','holy_cold_brittle','holy_cold_frozen_breath']:
    m=Image.open(io.BytesIO(base64.b64decode(ic[n].split(',')[1]))).convert('RGB');r,g,b=m.split();ic[n]=uri(Image.merge('RGB',(b,g,r)),82)
# the same frame as the Barbarian's, with its red cloth and plates turned to old gold
def gild(u):
    import numpy as np
    im=Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB');a=np.asarray(im).astype(float);r,g,b=a[...,0],a[...,1],a[...,2]
    red=np.clip((r-np.maximum(g,b)*1.35-6)/22,0,1)*np.clip((1.55-(g+1)/(b+1))/.35,0,1)
    out=a.copy();L=r;out[...,0]=r*(1-red)+red*L*.86;out[...,1]=g*(1-red)+red*L*.60;out[...,2]=b*(1-red)+red*L*.20
    return Image.fromarray(out.clip(0,255).astype('uint8'))
B=json.load(open(H+'pics.json'));bg=gild(B['bg']);pl=gild(B['plq']);bg.save('/home/claude/pal/bg.png')
out={'ic':ic,'sq':sq,'bg':uri(bg,80),'plq':uri(pl,82)};json.dump(out,open(H+'palpics.json','w'));print(len(ic),os.path.getsize(H+'palpics.json'))
