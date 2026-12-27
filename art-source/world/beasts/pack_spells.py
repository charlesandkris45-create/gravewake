# lays the loose pieces (x_bits, x_ghost) and the whirl of dust in app/src/main/assets/spells.js     OUT=<folder beasts.py wrote to> python3 pack_spells.py
import os,json,io,base64,subprocess
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__));O=os.environ['OUT'];F={}
N=['spear','','','','','long','skull','rib','blade']
def cut(p,cx,cy,k):
    im=Image.open(p).convert('RGBA');b=im.getbbox();c=im.crop(b);w,h=max(1,round(c.width*k)),max(1,round(c.height*k));return c.resize((w,h),Image.LANCZOS) if k!=1 else c,(cx-b[0])*k,(cy-b[1])*k
for i,n in enumerate(N):
    if not n:continue
    im,ax,ay=cut(f'{O}/x_bits_{i:02d}_0.png',180,300*.76,.8)
    if not n.startswith('wall') and n!='blade':ax,ay=im.width/2,im.height/2# these turn round their middle
    if n=='blade':ax,ay=im.width/2,im.height
    F[n]=(im,ax,ay)
for f in(0,1):
    for d in range(8):im,ax,ay=cut(f'{O}/x_ghost_{f:02d}_{d}.png',130,150,.72);F[f'gh{f}_{d}']=(im,ax,ay)
for i,n in enumerate(('ice','icel','hail1','hail2','hail3')):im,ax,ay=cut(f'{O}/x_ice_{i:02d}_0.png',180,120,.62);F[n]=(im,im.width/2,im.height/2)
for i in range(4):im,ax,ay=cut(f'{O}/x_iron_{i:02d}_0.png',180,300*.76,.62);F[f'iron{i+1}']=(im,im.width/2,im.height)
for i in range(7):im,ax,ay=cut(f'{O}/x_wall_{i:02d}_0.png',180,300*.76,.62);F[f'wall{i+1}']=(im,im.width/2,im.height-7);im,ax,ay=cut(f'{O}/x_gib_{i:02d}_0.png',180,180,.42);F[f'gib{i+1}']=(im,im.width/2,im.height/2)
for i in range(5):im,ax,ay=cut(f'{O}/x_frost_{i:02d}_0.png',180,360*.78,.72);F[f'frost{i+1}']=(im,im.width/2,im.height-9)
for d in range(8):im,ax,ay=cut(f'{O}/x_eye_00_{d}.png',150,150,.36);F[f'eye{d}']=(im,ax,ay)
for i in range(5):im,ax,ay=cut(f'{O}/x_tent_{i:02d}_0.png',150,420*.88,.62);F[f'tent{i+1}']=(im,ax,ay)
for i in(5,6):im,ax,ay=cut(f'{O}/x_tent_{i:02d}_0.png',150,150,.62);F[f'molten{i-4}']=(im,im.width/2,im.height/2)
W=900;x=y=r=0;P={}
for k in sorted(F,key=lambda k:-F[k][0].height):
    im=F[k][0]
    if x+im.width+2>W:x=0;y+=r+2;r=0
    P[k]=(x,y);x+=im.width+2;r=max(r,im.height)
S=Image.new('RGBA',(W,y+r));M={}
for k,(X,Y) in P.items():im,ax,ay=F[k];S.paste(im,(X,Y));M[k]=[X,Y,im.width,im.height,round(ax),round(ay)]
q=io.BytesIO();S.save(q,'WEBP',quality=84,alpha_quality=95,method=6);[subprocess.run(['python3',here+f'/../skillfx/{k}.py',f'/tmp/{k}.webp'],check=True) for k in('dust','fireball','blood','earth')];u=lambda b:'data:image/webp;base64,'+base64.b64encode(b).decode()
t='SPELLS('+json.dumps(dict(p=u(q.getvalue()),dust=u(open('/tmp/dust.webp','rb').read()),fire=u(open('/tmp/fireball.webp','rb').read()),blood=u(open('/tmp/blood.webp','rb').read()),earth=u(open('/tmp/earth.webp','rb').read()),m=M),separators=(',',':'))+')';open(here+'/../../../app/src/main/assets/spells.js','w').write(t);print(S.size,len(t))
