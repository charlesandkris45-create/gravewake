# cuts Charles's skill tree art into the pieces the game uses: python3 make.py  ->  pics.json
from PIL import Image,ImageFilter,ImageDraw
import os,io,json,base64,random
H=os.path.dirname(os.path.abspath(__file__))+'/';S=H+'src/'
random.seed(4)
def uri(im,q=82):
    b=io.BytesIO();im.save(b,'WEBP',quality=q,method=6);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
im=Image.open(S+'full_ui_mockup.jpg').convert('RGB');dg=Image.open(S+'layout_diagram.jpg').convert('RGB')
bg=im.copy()
def soft(box,tex,f=14):
    """lay a clean piece of stone over a box, with a soft edge"""
    w,h=box[2]-box[0],box[3]-box[1];t=Image.new('RGB',(w,h));tw,th=tex.size
    for j in range(0,h,th):
        for i in range(0,w,tw):
            c=tex
            if (i//tw)%2:c=c.transpose(Image.FLIP_LEFT_RIGHT)
            if (j//th)%2:c=c.transpose(Image.FLIP_TOP_BOTTOM)
            t.paste(c,(i,j))
    m=Image.new('L',(w,h),0);ImageDraw.Draw(m).rectangle((f,f,w-f,h-f),fill=255);m=m.filter(ImageFilter.GaussianBlur(f/2));bg.paste(t,box[:2],m)
stone=im.crop((1052,372,1200,540))
r,g,b=stone.split();from PIL import ImageChops
stone=Image.merge('RGB',(ImageChops.darker(r,ImageChops.add(g,g.point(lambda v:v//8))),g,b))
soft((770,168,1484,876),stone,8)
bg.paste(im.crop((900,848,1010,888)),(1072,848));bg.paste(im.crop((900,848,950,888)),(1150,848))
soft((42,126,556,880),stone.point(lambda v:int(v*.72)),10)
bar=im.crop((770,914,806,990)).resize((72,76))
soft((132,899,1760,1001),bar.resize((72,102)),3)
def wipe(x0,y0,x1,y1,sx):
    """rub lettering off a plaque with the plain strip beside it"""
    c=im.crop((sx,y0,sx+14,y1)).resize((x1-x0,y1-y0),Image.BICUBIC);m=Image.new('L',c.size,0);ImageDraw.Draw(m).rectangle((5,1,c.width-6,c.height-2),fill=255);bg.paste(c,(x0,y0),m.filter(ImageFilter.GaussianBlur(2)))
wipe(806,8,1016,50,786);wipe(742,62,1086,92,730)
wipe(1050,124,1262,178,1268)
plq=bg.crop((872,104,1370,196))
# the name plaque is drawn by itself, so the wall behind it is wiped too
soft((872,98,1372,200),stone,8)
out={'bg':uri(bg.resize((1344,756),Image.LANCZOS),80),'plq':uri(plq,82)}
ic={}
for f in sorted(os.listdir(S)):
    if not f.endswith('.png'):continue
    m=Image.open(S+f).convert('RGBA');n=f[:-4];b=m.getchannel('A').getbbox();m=m.convert('RGB').crop(b);w,h=m.size
    if b[2]-b[0]>120 and h>120:c=m.crop((4,4,w-4,h-4))
    elif n=='dodge':c=m.crop((14,1,w-1,h-1));c=c.resize((int(c.width*2),int(c.height*2)),Image.LANCZOS)
    else:k=int(h*.86);c=m.crop((2,2,w-2,k))
    ic[n]=c
for n,b in {'u_dmg':(794,232,928,312),'u_wide':(1060,232,1192,312),'u_rage':(1323,232,1460,312),'u_bone':(1246,404,1340,464),'u_shat':(1240,560,1350,628)}.items():ic[n]=im.crop(b)
for n,(x,y,r) in {'d_swords':(588,358,34),'d_slash':(894,358,34),'d_flame':(1184,358,34),'d_moon':(586,542,34),'d_bones':(1184,542,34),'d_drip':(586,726,34),'d_skull':(1183,726,34),'d_reap':(895,745,58)}.items():ic[n]=dg.crop((x-r,y-r,x+r,y+r)).resize((112,112),Image.LANCZOS)
out['ic']={k:uri(v,84) for k,v in ic.items()}
# the round buttons in the fight want a square one
sq={}
for n in 'cleave leap double_swing whirlwind earthsplitter howl iron_shout battle_roar bloodcall war_horn bloodlust frenzy unstoppable rampage berserk'.split():
    c=ic[n];k=c.height;x={'cleave':20,'war_horn':10}.get(n,(c.width-k)//2);sq[n]=uri(c.crop((x,0,x+k,k)).resize((128,128),Image.LANCZOS),84)
out['sq']=sq
json.dump(out,open(H+'pics.json','w'));print(os.path.getsize(H+'pics.json'),{k:v.size for k,v in ic.items()})
bg.save('/home/claude/barb/bg.png')
