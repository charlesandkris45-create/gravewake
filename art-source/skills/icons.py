# Charles's complete skill artwork, made ready for the skill screen: python3 icons.py -> icons_bar.json, icons_pal.json
# The paintings are square with a frame of their own and the tiles are wide, so the frame goes, the whole
# painting stays, and the sides fade into a soft dark copy of it. Nothing is stretched.
from PIL import Image,ImageFilter,ImageDraw,ImageEnhance
import os,io,json,base64
H=os.path.dirname(os.path.abspath(__file__))+'/';S=H+'src_icons/'
def uri(im,q=84):
    b=io.BytesIO();im.save(b,'WEBP',quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def load(f):
    m=Image.open(f).convert('RGBA');m=m.crop(m.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox());k=Image.new('RGBA',m.size,(8,5,6,255));k.alpha_composite(m);return k.convert('RGB')
def inside(m,c=.075):w,h=m.size;return m.crop((round(w*c),round(h*c),round(w*(1-c)),round(h*(1-c))))
W,HT=320,192
MASK=Image.new('L',(HT*2,HT*2),0);ImageDraw.Draw(MASK).rounded_rectangle((16,0,HT*2-17,HT*2),88,fill=255);MASK=MASK.filter(ImageFilter.GaussianBlur(13)).resize((HT,HT),Image.LANCZOS)
def wide(f):
    m=load(f);a=inside(m).resize((HT,HT),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,45,2))
    b=inside(m,.17).resize((W,HT),Image.BICUBIC).filter(ImageFilter.GaussianBlur(15));b=ImageEnhance.Brightness(b).enhance(.62)
    b.paste(a,((W-HT)//2,0),MASK);return uri(b)
def square(f):return uri(inside(load(f),.085).resize((144,144),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,45,2)),86)
def framed(f):return uri(load(f).resize((112,112),Image.LANCZOS),86)
ROLE=['common_1','common_2','common_3','specialization_a','followup_a','specialization_b','followup_b','capstone']
HERO={'bar':('Barbarian','bcleave:cleave leap:leap dswing:double_swing whirl:whirlwind split:earthsplitter howl:howl ishout:iron_shout roar:battle_roar bcall:bloodcall whorn:war_horn blust:bloodlust frenz:frenzy unstop:unstoppable ramp:rampage zerk:berserk'),
'pal':('Paladin','slam:aegis_slam zeal:zeal charge:charge cleave:holy_cleave judge:judgment hammer:blessed_hammer bolt:holy_bolt holy:consecrate ward:divine_shield fist:heaven_s_fist light:holy_light_aura fire:holy_fire_aura cold:holy_cold_aura might:might_aura retri:retribution_aura'),
'nec':('Necromancer','bspear:bone_spear pnova:poison_nova bwall:bone_wall orain:ossuary_rain cexp:corpse_explosion rskel:raise_skeleton smage:skeleton_mage golem:golem hound:grave_hound revive:revive amp:amplify_damage weak:weaken gaze:hollow_gaze decrep:decrepify pact:grave_pact'),
'sor':('Sorcerer','fball:fireball fwall:fire_wall fhydra:fire_hydra fnova:fire_nova meteor:meteor ibolt:ice_bolt farmor:frozen_armour ihydra:ice_hydra orb:frozen_orb blizz:blizzard cbolt:charged_bolt tele:teleport lhydra:lightning_hydra chain:chain_lightning tstorm:thunderstorm')}
def dye(im,m):
    """turn the red cloth and plates to another colour and leave the stone and the candles alone"""
    import numpy as np
    a=np.asarray(im).astype(float);r,g,b=a[...,0],a[...,1],a[...,2];k=np.clip((r-np.maximum(g,b)*1.35-6)/22,0,1)*np.clip((1.55-(g+1)/(b+1))/.35,0,1)
    return Image.fromarray(np.stack([a[...,i]*(1-k)+k*r*m[i] for i in range(3)],-1).clip(0,255).astype('uint8'))
ALL=json.load(open(S+'icons.json'));ALL=ALL['icons'] if isinstance(ALL,dict) else ALL
def path(e):h,_,r=e['file'].split('/',2);return S+h+'/'+r
if __name__=='__main__':
    lock=Image.open(S+'ui/lock_badge.png').convert('RGBA');lock=lock.crop(lock.getbbox());lock.thumbnail((72,72),Image.LANCZOS)
    B=json.load(open(H+'pics.json'))
    img=lambda u:Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB')
    for n,(cl,ids) in HERO.items():
        E=[e for e in ALL if e['class']==cl];ic,sq,names={},{},{}
        for q in ids.split():
            k,s=q.split(':');b=[e for e in E if e['kind']=='base' and e['skill_id']==s];assert len(b)==1,s
            ic[k]=wide(path(b[0]));sq[k]=square(path(b[0]))
            for i,r in enumerate(ROLE):
                u=[e for e in E if e['id'].endswith(f'.{s}.{r}')];assert len(u)==1,(s,r);ic[f'{k}_{i}']=wide(path(u[0]));names[f'{k}_{i}']=u[0]['name']
        for kd,p,c in(('passive','all_',8),('synergy','syn_',4)):
            u=[e for e in E if e['kind']==kd];assert len(u)==c,(kd,len(u))
            for i,e in enumerate(u):ic[p+str(i)]=framed(path(e));names[p+str(i)]=e['name']
        ic['dodge']=B['ic']['dodge'];ic['lock']=uri(lock)
        bg,plq=B['bg'],B['plq']
        if n=='pal':
            # as in the approved picture: his banners are gold, the plates stay red
            a=img(bg);g=img(json.load(open(H+'palpics.json'))['bg']);k=a.width/1672
            for x0,x1,y1 in((230,332,140),(1340,1446,170)):
                bx=tuple(round(v*k) for v in(x0,0,x1,y1));a.paste(g.crop(bx),bx[:2])
            bg=uri(a,80)
        if n=='nec':bg,plq=uri(dye(img(bg),(.16,.62,.34)),80),uri(dye(img(plq),(.12,.5,.28)),82)
        if n=='sor':
            a=img(bg);v=dye(a,(.62,.34,1.05));z=dye(a,(.2,.24,.85));k=a.width/1672
            for x0,x1,y1 in((230,332,140),(1340,1446,170)):
                bx=tuple(round(q*k) for q in(x0,0,x1,y1));z.paste(v.crop(bx),bx[:2])
            bg,plq=uri(z,80),uri(dye(img(plq),(.2,.24,.8)),82)
        json.dump({'ic':ic,'sq':sq,'bg':bg,'plq':plq},open(H+f'icons_{n}.json','w'));json.dump(names,open(f'/tmp/names_{n}.json','w'));print(n,len(ic),len(sq),os.path.getsize(H+f'icons_{n}.json'))
