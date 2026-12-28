"""The staffs as things in the bag, in shops and on the ground, into art-source/world/b81.js (first line).   python3 pack_staffs.py"""
import base64,io,os,json,re
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/';o={}
for k in('sorceress','skull','crystal','crescent'):
    m=Image.open(H+f'staff_{k}_HD.png').convert('RGBA');m=m.crop(m.getbbox());m=m.crop((0,0,m.width,104));m=Image.merge('RGBA',[c.point(lambda v:min(255,int(v*1.25+6))) for c in m.split()[:3]]+[m.getchannel('A')])# the head and a piece of the shaft, a little brighter: the whole staff would be a thread at this size
    c=Image.new('RGBA',(420,420));c.paste(m,(210-m.width//2,120));c=c.rotate(-38,Image.BICUBIC);c=c.crop(c.getbbox());z=124/max(c.size);c=c.resize((round(c.width*z),round(c.height*z)),Image.LANCZOS)
    S=Image.new('RGBA',(128,128));S.paste(c,((128-c.width)//2,(128-c.height)//2));b=io.BytesIO();S.save(b,'WEBP',quality=92);o[k]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
# the barbarian's axe in its four metals, out of his finished file
t=open(H+'../../../app/src/main/assets/hero_bar.js').read();d=json.loads(t[t.index(',')+1:t.rindex(')')]);A=Image.open(io.BytesIO(base64.b64decode(d['img'].split(',')[1]))).convert('RGBA')
for k in('steel','blue','gold','ember'):
    x,y,w,h=d['rec'][d['item']['axe_'+k]];m=A.crop((x,y,x+w,y+h));m=m.crop(m.getbbox());m=m.crop((0,0,m.width,round(m.height*.8)));m=Image.merge('RGBA',[c.point(lambda v:min(255,int(v*1.25+6))) for c in m.split()[:3]]+[m.getchannel('A')])
    c=Image.new('RGBA',(500,500));c.paste(m,(250-m.width//2,250-m.height//2));c=c.rotate(-38,Image.BICUBIC);c=c.crop(c.getbbox());z=122/max(c.size);c=c.resize((round(c.width*z),round(c.height*z)),Image.LANCZOS)
    S=Image.new('RGBA',(128,128));S.paste(c,((128-c.width)//2,(128-c.height)//2));b=io.BytesIO();S.save(b,'WEBP',quality=92);o['axe_'+k]='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
f=H+'../b81.js';s=open(f).read();s=re.sub(r'const STPIC=.*',lambda m:'const STPIC='+json.dumps(o)+';',s,count=1);open(f,'w').write(s)
