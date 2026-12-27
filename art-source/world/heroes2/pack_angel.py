"""The Guardian Angel (idle, slam, sweep) and the paladin's own wings (behind, front), HD, into hero_ang.js / hero_wing.js.   python3 -I pack_angel.py KITS OUTDIR"""
import sys,json,base64,io
from PIL import Image
K,OUT=sys.argv[1]+'/',sys.argv[2]+'/'
S=dict(ang={a:(f'angel/{a.capitalize()}/guardian_angel_{a}_HD.png',c,16,f) for a,c,f in(('idle',6,(129,224)),('slam',4,(154,226)),('sweep',5,(151,173)))},
 wing={a:(f'wings/paladin_wings_{a}_HD.png',6,8,(132,100)) for a in('behind','front')})
for n,A in S.items():
    Z=1.5 if n=='ang' else 2# how fine she is kept: a whole sheet at 2 would be 80 MB in memory
    parts=[];seen={};fr={}
    for a,(p,C,R,f) in A.items():
        m=Image.open(K+p).convert('RGBA');w0,h0=m.width//C,m.height//R;w,h=round(w0*Z/2),round(h0*Z/2);fr[a]=[]
        for k in range(C):
            L=[]
            for r in range(R):
                q=m.crop((k*w0,r*h0,k*w0+w0,r*h0+h0));q=q if Z==2 else q.resize((w,h),Image.LANCZOS);b=q.getchannel('A').getbbox()
                if not b:L.append([-1,0,0,0]);continue
                c=q.crop(b);o=[round(b[0]-Z*f[0],1),round(b[1]-Z*f[1],1)];key=(c.size,c.tobytes());k2=(c.size,c.transpose(0).tobytes())
                if key in seen:L.append([seen[key],0]+o)
                elif k2 in seen:L.append([seen[k2],1]+o)
                else:seen[key]=len(parts);parts.append(c);L.append([seen[key],0]+o)
            fr[a].append(L)
    W=2048 if n=='wing' else 3072;rec=[None]*len(parts);X=Y=R=0
    for i in sorted(range(len(parts)),key=lambda i:-parts[i].height):
        q=parts[i]
        if X+q.width+2>W:X=0;Y+=R;R=0
        rec[i]=[X,Y,q.width,q.height];X+=q.width+2;R=max(R,q.height+2)
    M=Image.new('RGBA',(W,Y+R))
    for q,r in zip(parts,rec):M.paste(q,(r[0],r[1]))
    b=io.BytesIO();M.save(b,'WEBP',quality=88,alpha_quality=95,method=6)
    t=f"HEROX('{n}',"+json.dumps(dict(z=Z,rec=rec,fr=fr,img='data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()),separators=(',',':'))+')'
    open(OUT+f'hero_{n}.js','w').write(t);print(n,M.size,len(parts),len(t)/1e6)
