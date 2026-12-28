"""One set of weapons for everybody: the sword, axe, staffs and scythe that every hero can hold, and their pictures for the bag.
   python3 pack_weapons.py      Reads the finished hero files, writes art-source/world/weapons.js"""
import re,json,base64,io,os
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));A=H+'/../../../app/src/main/assets/';P={};G={'sword':(25,148),'axe':(80,114),'staff':(28,120),'scythe':(32,134)}
for n in('pal','bar','sor','rp'):
    t=open(A+f'hero_{n}.js').read();d=json.loads(t[t.index('{'):t.rindex('}')+1]);im=Image.open(io.BytesIO(base64.b64decode(d['img'].split(',')[1]))).convert('RGBA')
    for k,v in {**d.get('item',{}),**d.get('staff',{})}.items():
        if 'shield' in k:continue
        r=d['rec'][v];P[k]=im.crop((r[0],r[1],r[0]+r[2],r[1]+r[3]))
x=0;S=Image.new('RGBA',(sum(m.width+2 for m in P.values()),max(m.height for m in P.values())));R={}
for k,m in P.items():S.paste(m,(x,0));R[k]=[x,0,m.width,m.height,*G['sword' if 'sword' in k else 'axe' if 'axe' in k else 'scythe' if k=='scythe' else 'staff']];x+=m.width+2
def url(m,q):b=io.BytesIO();m.save(b,'WEBP',quality=q);return'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
I={}
for k,m in P.items():
    if not('sword' in k or k=='scythe'):continue
    m=m.crop(m.getbbox());m=m.crop((0,0,m.width,round(m.height*(.62 if k=='scythe' else 1))));m=Image.merge('RGBA',[c.point(lambda v:min(255,int(v*1.25+6))) for c in m.split()[:3]]+[m.getchannel('A')]);c=Image.new('RGBA',(500,500));c.paste(m,(250-m.width//2,250-m.height//2));c=c.rotate(-38,Image.BICUBIC);c=c.crop(c.getbbox());z=122/max(c.size);c=c.resize((round(c.width*z),round(c.height*z)),Image.LANCZOS);Q=Image.new('RGBA',(128,128));Q.paste(c,((128-c.width)//2,(128-c.height)//2));I[k]=url(Q,92)
o='const WPD='+json.dumps(dict(img=url(S,92),r=R),separators=(',',':'))+',WPI='+json.dumps(I,separators=(',',':'))+';\n';open(H+'/../weapons.js','w').write(o);S.save('/tmp/wpa.png');print(S.size,len(o),list(R))
