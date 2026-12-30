"""The three hubs, put together from ChatGPT's separate pieces (Gravewake_Act2/3/4 tilesets, release art-1).
python3 build.py <folder with the opened zips> [1 2 3]   ->  app/src/main/assets/hub1..3.js
Every piece stands on its foot. The picture is lit and baked once; which piece stands in front of whom is worked out in the game from
the outlines that go along with it (b86.js, HUB). Numbers are steps in the town; he is 86 tall."""
import sys,json,os,base64,io,math
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as nd
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
W,H,K,CS=2400,1500,1.25,8
SRC={1:('Act2_Stillbone','Stillbone'),2:('Act3_Quenchwell','Quenchwell'),3:('Act4_Lastlight','Lastlight')}
def noise(w,h,step,seed,oct=3):
    r=np.random.default_rng(seed);o=np.zeros((h,w),np.float32);a=1;t=0
    for k in range(oct):
        s=max(2,step/2**k);g=r.random((int(h/s)+4,int(w/s)+4)).astype(np.float32);z=nd.zoom(g,(s,s),order=3,mode='nearest')[:h,:w];o+=z*a;t+=a;a*=.5
    return o/t
def smooth(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def stamp(name,d):
    """the small numbers the game needs at once (where one can walk, what stands where) live in hubmeta.js; assemble.py puts it in the page"""
    f=HERE+'/../world/hubmeta.js';M=json.loads('{'+','.join('"%s":%s'%tuple(l[6:].rstrip(';').split('=',1)) for l in open(f).read().strip().split('\n'))+'}') if os.path.exists(f) else {}
    M.setdefault(name,{}).update({str(k):v for k,v in d.items()});open(f,'w').write('\n'.join('const %s=%s;'%(k,json.dumps(v,separators=(',',':'))) for k,v in sorted(M.items()))+'\n')
class Town:
    def __init__(s,n,root):
        s.n=n;z,f=SRC[n];s.D=f'{root}/x_Gravewake_{z}_Tileset/{f}/';s.M=json.load(open(s.D+'manifest.json'))['assets'];s.cache={}
        s.pw,s.ph=int(W*K),int(H*K);s.items=[];s.lights=[];yy,xx=np.mgrid[0:s.ph,0:s.pw].astype(np.float32);s.X=xx/K;s.Y=yy/K
    def im(s,k):
        if k not in s.cache:s.cache[k]=Image.open(s.D+s.M[k]['file']).convert('RGBA')
        return s.cache[k]
    def tex(s,k,sc=.7):
        t=s.im(k).convert('RGB');z=int(512*sc*K);t=np.asarray(t.resize((z,z),Image.LANCZOS),np.float32);return np.tile(t,(s.ph//z+1,s.pw//z+1,1))[:s.ph,:s.pw]
    # how far from a line of points, in town steps
    def line(s,P):
        d=np.full((s.ph//4+1,s.pw//4+1),1e9,np.float32);X=s.X[::4,::4];Y=s.Y[::4,::4];d=d[:X.shape[0],:X.shape[1]]
        for(a,b),(c,e) in zip(P,P[1:]):
            L=(c-a)**2+(e-b)**2 or 1;t=np.clip(((X-a)*(c-a)+(Y-b)*(e-b))/L,0,1);d=np.minimum(d,np.hypot(X-a-t*(c-a),(Y-b-t*(e-b))*1.25))
        return nd.zoom(d,(s.ph/d.shape[0],s.pw/d.shape[1]),order=1)[:s.ph,:s.pw]
    def poly(s,P):
        """signed distance to a closed outline: above 0 inside"""
        m=Image.new('L',(s.pw//2,s.ph//2));ImageDraw.Draw(m).polygon([(x*K/2,y*K/2) for x,y in P],fill=255);m=np.asarray(m)>0;d=(nd.distance_transform_edt(m)-nd.distance_transform_edt(~m))*2/K
        return np.asarray(Image.fromarray(d.astype(np.float32)).resize((s.pw,s.ph),Image.BILINEAR))
    def lay(s,g,k,mask,sc=.7):return g*(1-mask[...,None])+s.tex(k,sc)*mask[...,None]
    def put(s,k,x,y,w,f=0,l=0,solid=None,li=None,al=1,nc=0):
        """k piece, x y foot, w width, f mirrored, l -1 lies on the floor / 0 stands, solid: None as the kit says, 0 never, [..] own boxes in shares of width and steps up"""
        s.items.append(dict(k=k,x=x,y=y,w=w,f=f,l=l,solid=solid,al=al,nc=nc))
        if li:s.lights.append((x+li[0],y+li[1],li[2],li[3],li[4]))
    def size(s,o):a=s.M[o['k']];return o['w'],o['w']*a['height']/a['width'],o['w']/a['width']
    def box(s,o):
        """where its picture lies: left, top, width, height"""
        a=s.M[o['k']];w,h,z=s.size(o);px,py=a['pivot'];px=a['width']-px if o['f'] else px
        if o['l']==-1:py=a['height']/2;px=a['width']/2
        return o['x']-px*z,o['y']-py*z,w,h
    def feet(s,o):
        """what cannot be walked through"""
        if o['l']<0 or o['solid']==0:return[]
        w,h,z=s.size(o);X,Y=o['x'],o['y']
        if isinstance(o['solid'],list):return[(X+a*w,Y-c,X+b*w,Y-d) for a,b,c,d in[(-q[1],-q[0],q[2],q[3]) if o['f'] else q for q in o['solid']]]
        a=s.M[o['k']];c=a.get('collision')
        if a['layer'].startswith('light'):return[(X-min(w*.34,26),Y-min(22,h*.2),X+min(w*.34,26),Y+2)]
        if not c:return[]
        l,t,cw,ch=c['rect'];l=a['width']-l-cw if o['f'] else l;bx,by,_,_=s.box(o);return[(bx+l*z,by+t*z,bx+(l+cw)*z,by+(t+ch)*z)]
    def bake(s,ground,amb,walk,shade=.5,glow=.55,hole=None,rim=None):
        g=ground.copy();img=Image.fromarray(np.clip(g,0,255).astype(np.uint8)).convert('RGBA');L=sorted(s.items,key=lambda o:(o['l'],o['y']));top=None
        if hole is not None:top=img.copy();top.putalpha(Image.fromarray((hole*255).astype(np.uint8)))
        for o in L:
            if o['l']>-2 and top is not None:img.alpha_composite(top);top=None
            x,y,w,h=s.box(o);q=s.im(o['k']);q=q.transpose(Image.FLIP_LEFT_RIGHT) if o['f'] else q;a,b=max(1,round(w*K)),max(1,round(h*K));q=q.resize((a,b),Image.LANCZOS)
            if o['al']<1:q.putalpha(q.getchannel('A').point(lambda v:int(v*o['al'])))
            if o['l']==0 and o.get('solid')!=0:# where it stands the ground is dark
                sw,sh=int(w*K*1.12),int(min(h*.34,70)*K);S=Image.new('L',(sw,sh*2));ImageDraw.Draw(S).ellipse((sw*.07,sh*.45,sw*.93,sh*1.55),fill=int(255*shade));S=S.filter(ImageFilter.GaussianBlur(sh*.22));D=Image.new('RGBA',S.size,(4,3,8,255));D.putalpha(S);img.alpha_composite(D,(max(0,int(o['x']*K-sw/2)),max(0,int(o['y']*K-sh*1.18)))) if o['x']*K-sw/2>-sw/2 and o['y']*K-sh*1.18<s.ph-2 else 0
            X,Y=round(x*K),round(y*K);cx,cy=max(0,-X),max(0,-Y)
            if cx<a and cy<b and X<s.pw and Y<s.ph:img.alpha_composite(q.crop((cx,cy,a,b)),(max(0,X),max(0,Y)))
        c=np.asarray(img.convert('RGB'),np.float32);A=np.empty((s.ph//4,s.pw//4,3),np.float32);A[:]=amb;Xs=s.X[2::4,2::4][:A.shape[0],:A.shape[1]];Ys=s.Y[2::4,2::4][:A.shape[0],:A.shape[1]]
        for x,y,r,p,col in s.lights:A+=(np.exp(-((Xs-x)**2+((Ys-y)*1.3)**2)/(r*r))*p)[...,None]*np.array(col,np.float32)
        A=np.stack([np.asarray(Image.fromarray(A[...,i]).resize((s.pw,s.ph),Image.BICUBIC)) for i in range(3)],-1);o=c*np.minimum(A,1.);o=o+(255-o)*np.clip(A-1,0,1)*(c/255)*glow
        s.pic=Image.fromarray(np.clip(o,0,255).astype(np.uint8));s.grid(walk);return s.pic
    def grid(s,walk):
        gw,gh=W//CS,H//CS;m=Image.new('L',(gw*4,gh*4));d=ImageDraw.Draw(m);q=4/CS
        for P in walk:d.polygon([(x*q,y*q) for x,y in P],fill=255)
        for o in s.items:
            for a,b,c,e in s.feet(o):d.rectangle(((a-9)*q,(b-4)*q,(c+9)*q,(e+5)*q),fill=0)
        s.g=np.asarray(m.resize((gw,gh),Image.BOX))>127
    def reach(s,start):
        lab,_=nd.label(s.g);x,y=start;v=lab[int(y/CS),int(x/CS)];assert v,('start blocked',start);s.g=lab==v;return lambda x,y:bool(s.g[int(y/CS),int(x/CS)])
    def near(s,x,y,r=60):
        """the closest free step to a point"""
        yy,xx=np.nonzero(s.g);d=np.hypot((xx+.5)*CS-x,(yy+.5)*CS-y);i=d.argmin();return d[i]
    def debug(s,f,pts={}):
        im=s.pic.copy().convert('RGBA');r=Image.fromarray((~s.g*90).astype(np.uint8)).resize(im.size,0);q=Image.new('RGBA',im.size,(255,30,20,255));q.putalpha(r);im.alpha_composite(q);d=ImageDraw.Draw(im)
        for k,(x,y) in pts.items():d.ellipse((x*K-9,y*K-9,x*K+9,y*K+9),fill='#4fd');d.text((x*K+12,y*K-6),k,fill='white')
        im.convert('RGB').resize((1600,1000),Image.LANCZOS).save(f,quality=86)
    def out(s,f,info):
        # the outlines of what stands, small: only their shapes are needed
        S=[o for o in s.items if o['l']==0 and not o['nc']];Z=.75;U={}
        for o in S:U[o['k']]=max(U.get(o['k'],0),o['w'])
        bx=[];
        for k,w in sorted(U.items(),key=lambda q:-q[1]*s.M[q[0]]['height']/s.M[q[0]]['width']):a=s.M[k];bx.append((k,max(2,round(w*Z)),max(2,round(w*Z*a['height']/a['width']))))
        AW=1024;x=y=rh=0;at={}
        for k,a,b in bx:
            if x+a+2>AW:x=0;y+=rh+2;rh=0
            at[k]=[x,y,a,b];x+=a+2;rh=max(rh,b)
        A=Image.new('RGBA',(AW,y+rh+2))
        for k,(a,b,c,d) in at.items():q=s.im(k).resize((c,d),Image.LANCZOS);B=Image.new('RGBA',q.size,(0,0,0,255));B.putalpha(q.getchannel('A'));A.paste(B,(a,b))
        def u(im,**k):b=io.BytesIO();im.save(b,'WEBP',**k);return'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
        I=[]
        for o in sorted(S,key=lambda o:o['y']):x,y,w,h=s.box(o);I.append([list(at).index(o['k']),round(x),round(y),round(w),round(h),round(o['y']),o['f']])
        meta=dict(info,w=W,h=H,cs=CS,g=base64.b64encode(np.packbits(s.g).tobytes()).decode(),m=list(at.values()),i=I,l=[[round(a),round(b),round(r),'#%02x%02x%02x'%tuple(int(min(1,v/max(c))*255) for v in c)] for a,b,r,p,c in s.lights]);stamp('HUBM',{s.n:meta})
        t='HUBSET('+str(s.n)+','+json.dumps({'pic':u(s.pic,quality=86,method=6),'mask':u(A,quality=60,alpha_quality=70,method=6)},separators=(',',':'))+')\n';open(f,'w').write(t);return len(t)
WARM,GOLD,BLUE,VIO,RED=(1.15,.66,.28),(1.05,.8,.5),(.3,.62,1.1),(.7,.38,1.12),(1.2,.42,.14)
if __name__=='__main__':
    import layouts;root=sys.argv[1]
    for n in[int(q) for q in sys.argv[2:]] or[1,2,3]:layouts.make(n,Town(n,root),HERE+'/../../app/src/main/assets/')
