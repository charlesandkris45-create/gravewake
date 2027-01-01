# cuts the skill-effect sheets close, a little smaller, and packs them: one file a hero, and one a hydra (app/src/main/assets/vfx_*.js)
import json,os,io,base64
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__))+'/';S=H+'src/';O=H+'../../app/src/main/assets/'
def pack(out,cells,W,meta,q=82):
    # cells: [key,i,image,ox,oy]
    cells=sorted(cells,key=lambda c:-c[2].height);X=Y=h=0;pos=[]
    for c in cells:
        w,t=c[2].size
        if X+w+2>W:X=0;Y+=h+2;h=0
        pos.append((X,Y));X+=w+2;h=max(h,t)
    A=Image.new('RGBA',(W,Y+h));M={}
    for c,(X,Y) in zip(cells,pos):
        A.paste(c[2],(X,Y));M.setdefault(c[0],{})[c[1]]=[X,Y,*c[2].size,round(c[3],1),round(c[4],1)]
    b=io.BytesIO();A.save(b,'WEBP',quality=q,method=6)
    m={k:{**meta.get(k,{}),'f':[v.get(i,0) for i in range(12)]} for k,v in M.items()}
    open(O+out+'.js','w').write('VFXGOT('+json.dumps({'n':out[4:],'img':'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode(),'m':m},separators=(',',':'))+');')
    print(out,A.size,round(A.width*A.height*4/1e6,1),'MB open',round(len(b.getvalue())/1e6,2),'MB file')
def cut(im,c,r,cw,ch,px,py,k):
    q=im.crop((c*cw,r*ch,c*cw+cw,r*ch+ch));b=q.getchannel('A').point(lambda v:255 if v>10 else 0).getbbox()
    if not b:return None
    q=q.crop(b);w,h=max(1,round(q.width*k)),max(1,round(q.height*k));q=q.convert('RGBa').resize((w,h),Image.LANCZOS).convert('RGBA');return q,(b[0]-px)*k,(b[1]-py)*k
K=.8
for d,o in(('Barbarian','vfx_bar'),('Paladin','vfx_pal'),('Necromancer','vfx_nec'),('Sorceress','vfx_sor')):
    J=json.load(open(S+d+'/'+d+'_VFX_Atlas.json'));C=[];M={};ims={}
    for n,e in J['effects'].items():
        f=S+d+'/'+os.path.basename(e['sheet']);im=ims.setdefault(f,Image.open(f).convert('RGBA'));cw,ch=e['cell_size'];w=0
        lo,hi=e.get('recommended_frame_range') or((0,9) if n=='fire_nova' else(0,11))
        for i in range(lo,hi+1):
            q=cut(im,i,e['row'],cw,ch,e['pivot']['x'],e['pivot']['y'],K)
            if q:C.append([n,i-lo,*q]);w=max(w,q[0].width)
        M[n]={'n':hi-lo+1,'ms':e['frame_duration_ms'],'w':w}
    pack(o,C,2048,M)
for k in('Fire','Ice','Lightning'):
    C=[]
    for a in('Stand','Attack'):
        im=Image.open(f'{S}Sorceress/{k}_Hydra_{a}.png').convert('RGBA')
        for r in range(8):
            for i in range(12):
                q=cut(im,i,r,240,240,120,210,.7)
                if q:C.append([a[0].lower()+str(r),i,*q])
    pack('vfx_h'+k[0].lower(),C,2048,{})
