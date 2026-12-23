import cv2,numpy as np
from PIL import Image
S=4.5
# region: x0,y0,x1,y1 (full-picture px), colour kind
R={'Sorcerer':[(540,80,775,322,'b'),(70,345,125,440,'o'),(742,345,795,440,'o')],
'Barbarian':[(628,745,818,915,'f')],
'Necromancer':[(560,70,740,345,'g'),(62,300,112,410,'g'),(752,300,802,410,'g')],
'Paladin':[(12,585,38,625,'o'),(44,560,70,602,'o'),(70,592,94,630,'o'),(36,632,54,652,'o'),(770,592,794,630,'o'),(800,560,826,602,'o'),(828,585,852,625,'o'),(812,632,830,652,'o'),(190,400,212,432,'o')]}
WAIST={'Sorcerer':520,'Barbarian':520,'Necromancer':530,'Paladin':520}
def nat(n):
    a=cv2.imread(n+'.png'); o=np.zeros((256,192,3),np.uint8)
    for y in range(256):
        for x in range(192):
            b=a[int(y*S+1.2):int(y*S+S-.7),int(x*S+1.2):int(x*S+S-.7)].reshape(-1,3); o[y,x]=np.median(b,0)
    if n=='Sorcerer': man(o)
    return o
FACE="""......dddddd......
....ddaaaaaaadd...
...daaaabbbbaaad..
...aaabbbbbbbbaad.
..aaabbbbbbbbbbaa.
..adkkkkabbkkkkda.
..aakkkkkbckkkkal.
..aaakkgkbckgkaal.
..abaaaabcebaaabl.
..abcccbbcfcbcccl.
..abcceccefceceel.
..abcceccefeceeel.
..aabcecceffceeel.
...abcccbkefkceel.
...abbcbbkkkbbcel.
...aabcsbbbbsbcel.
...aabbskkkkkscll.
...aaabbsmmmsbcl..
....aabcbbmmbbcl..
....aaabceeecbbl..
.....aabbcefcbb...
......aabbccbb....
.......aaabba.....
........aaaa......""".split("\n")
PALF=dict(d='#120d18',a='#2e1c28',b='#523230',c='#82523e',e='#b87e5a',f='#dcaa80',l='#5878a4',k='#170d12',m='#7a3e3a',g='#62a4c8',s='#4a302e')
def man(o):
    # clear the skull, then the hooded man's face in shadow
    m=np.zeros((256,192),np.uint8); cv2.fillPoly(m,[np.array([(78+x,34+y) for x,y in[(25,13),(19,16),(14,20),(11,26),(8,32),(9,34),(14,37),(20,40),(23,40),(30,35),(32,32),(31,24),(30,16),(27,12)]],np.int32)],1); o[m>0]=(20,14,17)
    # nothing but shadow under the hood, a touch lighter near the cloth
    d=cv2.distanceTransform(m,cv2.DIST_L2,5)
    for lim,c in((1.5,(26,16,22)),(3,(18,11,15))): o[(m>0)&(d<=lim)&(d>lim-1.5)]=c
    o[(m>0)&(d>3)]=(10,6,8)
out=[]
for n in R:
    a=nat(n); f=a.astype(int); B,G,Rr=f[...,0],f[...,1],f[...,2]; mask=np.zeros((256,192),bool)
    for x0,y0,x1,y1,k in R[n]:
        c={'o':(Rr>150)&(Rr-B>70),'f':(Rr>165)&(Rr-B>95)&(Rr-G>18),'b':(B>150)&(B-Rr>55),'g':(G>105)&(G-Rr>38)}[k]
        m=np.zeros_like(mask); X0,Y0,X1,Y1=[int(v/S) for v in(x0,y0,x1,y1)]; m[Y0:Y1,X0:X1]=1
        if k in'og f'or 1: c=c|((f.min(2)>170) if k!='f' else (Rr>200)&(G>150)&(Rr-B>40))
        mask|=m&c
    if n=='Barbarian':
        sp=np.zeros_like(mask)
        for q in((640,395,840,582),(655,582,690,625),(790,790,840,820),(612,800,632,822)): sp[int(q[1]/S):int(q[3]/S),int(q[0]/S):int(q[2]/S)]=1
        sp&=(Rr>150)&(Rr-B>80); mask[:int(845/S),:int(640/S)]=False
        mask&=~((Rr<235)&(np.mgrid[:256,:192][0]<int(842/S))&(np.mgrid[:256,:192][1]>int(700/S))&(np.mgrid[:256,:192][1]<int(772/S)))
    if n=='Sorcerer': mask[int(318/S):,int(620/S):int(730/S)]=False
    if n=='Necromancer':
        yy,xx=np.mgrid[:256,:192]; sk=((xx-144)/11.8)**2+((yy-56.5)/14.5)**2<1; sk|=((xx-143)/8.5)**2+((yy-67)/8)**2<1; mask&=~sk
        Image.fromarray(np.dstack([a[...,::-1],(sk*255).astype(np.uint8)])).save(n+'_skull.png')
        inp=mask|sk
    else: inp=mask|sp if n=='Barbarian' else mask
    d=cv2.dilate(inp.astype(np.uint8),np.ones((3,3),np.uint8)) if n!='Barbarian' else inp.astype(np.uint8)
    base=cv2.inpaint(a,(inp*255).astype(np.uint8),4,cv2.INPAINT_TELEA)
    lum=a.max(2); front=np.zeros_like(mask)
    for x0,y0,x1,y1,k in R[n]:
        X0,Y0,X1,Y1=[int(v/S) for v in(x0,y0,x1,y1)]; front[Y0-3:Y1+3,max(0,X0-4):X1+4]=1
    sat=f.max(2)-f.min(2); front&=~inp&(lum>(95 if n=='Barbarian' else 90))&(sat<(200 if n=='Barbarian' else 60))
    P={'Sorcerer':[(345,145),(500,145),(590,300),(590,400),(530,520),(220,520),(225,400),(240,285)],'Barbarian':[(330,90),(530,90),(625,330),(655,520),(160,520),(165,400),(190,225)],'Necromancer':[(345,145),(500,145),(585,310),(585,400),(530,530),(215,530),(230,400),(240,285)],'Paladin':[(355,150),(505,150),(630,270),(630,395),(530,430),(525,520),(225,520),(270,300)]}[n]
    hm=np.zeros((256,192),np.uint8); cv2.fillPoly(hm,[np.array([(x/S,y/S) for x,y in P],np.int32)],1); h=(hm>0)&~inp
    g2=np.zeros_like(mask)
    if n=='Paladin': g2[int(380/S):int(760/S),int(530/S):int(745/S)]=1; g2&=(Rr>150)&(G>110)&(Rr-B>35)
    if n=='Necromancer': g2[int(890/S):]=1; g2&=(G-Rr>22)&(G>95)
    if n=='Barbarian': g2[int(900/S):,int(560/S):]=1; g2&=(Rr-B>45)&(Rr>90)
    rgb=lambda q,m:Image.fromarray(np.dstack([q[...,::-1],(m*255).astype(np.uint8)]))
    Image.fromarray(a[...,::-1]).save(n+'_nat.png');Image.fromarray(base[...,::-1]).save(n+'_base.png');rgb(a,mask).save(n+'_flame.png');rgb(a,front).save(n+'_front.png');rgb(a,h).save(n+'_hero.png');rgb(a,g2).save(n+'_glow.png')
    row=Image.new('RGB',(192*5,256),(200,60,160)); row.paste(Image.open(n+'_nat.png'),(0,0));row.paste(Image.open(n+'_base.png'),(192,0))
    for i,s in enumerate(('flame','front','glow')): q=Image.open(f'{n}_{s}.png');row.paste(q,(192*(2+i),0),q)
    out.append(row)
W=Image.new('RGB',(1920,1024*1))
for i,r in enumerate(out): W.paste(r,(i%2*960,i//2*256))
W=W.crop((0,0,1920,512)); W.save('cut.png')

import base64,io,json
D={}
for n in R:
    D[n]={}
    for k in('base','flame','front','hero','glow')+(('skull',) if n=='Necromancer' else ()):
        im=Image.open(f'{n}_{k}.png'); 
        if im.mode=='RGBA':
            b=im.getchannel('A').getbbox(); 
            if not b: continue
            c=im.crop(b); z=Image.new('RGBA',c.size,(0,0,0,0)); z.paste(c,(0,0),c); im=z
        else: b=(0,0)
        o=io.BytesIO(); im.save(o,'WEBP',lossless=True,quality=100); D[n][k]={'u':'data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode(),'x':b[0],'y':b[1]}
json.dump(D,open('por.json','w')); print({n:{k:len(v['u']) for k,v in D[n].items()} for n in D})
