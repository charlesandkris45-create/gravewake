"""The five finished boss files, made fit for a phone: python3 split.py <ready_boss_files>. One sheet of 4096 by 5251 becomes one page for each move,
no wider or taller than 2048, and equal pictures are kept once. b3Draw finds a picture's page by itself (r.pg, feel.js)."""
import sys,re,json,base64,io,os
from PIL import Image
D=sys.argv[1];A0=os.path.dirname(os.path.abspath(__file__))+'/../../app/src/main/assets/'
for f in('boss_sexton','boss_warden','boss_silith','boss_varkhul'):
    s=open(f'{D}/{f}.js').read();u=re.search(r'data:image/\w+;base64,([A-Za-z0-9+/=]+)',s);im=Image.open(io.BytesIO(base64.b64decode(u[1]))).convert('RGBA')
    i=re.search(r'\{"\w+_idle":',s).start();A,n=json.JSONDecoder().raw_decode(s[i:]);pages=[];N='g_'+f.split('_')[1]+'2'
    for k,v in A.items():
        R=sorted({tuple(r[:4]) for fr in v for r in fr},key=lambda r:-r[3]);cur=[];X=Y=h=0;S=[cur];seen={}
        for r in R:
            if X+r[2]+2>2048:X=0;Y+=h+2;h=0
            if Y+r[3]>2048:cur=[];S.append(cur);X=Y=h=0
            cur.append((r,X,Y));X+=r[2]+2;h=max(h,r[3])
        for c in S:
            P=Image.new('RGBA',(2048,max(y+r[3] for r,x,y in c)))
            for r,x,y in c:P.paste(im.crop((r[0],r[1],r[0]+r[2],r[1]+r[3])),(x,y));seen[r]=(x,y,len(pages))
            q=io.BytesIO();P.save(q,'WEBP',quality=84,alpha_quality=80,method=5);pages.append('data:image/webp;base64,'+base64.b64encode(q.getvalue()).decode())
        A[k]=[[[*seen[tuple(r[:4])][:2],*r[2:6],seen[tuple(r[:4])][2]] for r in fr] for fr in v]
    s=s[:i]+'PAGED('+json.dumps(N)+','+json.dumps(A,separators=(',',':'))+')'+s[i+n:];a="im.src='"+u[0]+"'";assert s.count(a)==1
    s=s.replace(a,'PAGES('+json.dumps(N)+','+json.dumps(pages)+',p=>im.src=p)');open(A0+f+'.js','w').write(s);print(f,len(pages),'pages',round(len(s)/1e6,2),'MB')
s=open(D+'/bst_hulk.js').read();print('hulk',Image.open(io.BytesIO(base64.b64decode(re.search(r'data:image/\w+;base64,([A-Za-z0-9+/=]+)',s)[1]))).size)
