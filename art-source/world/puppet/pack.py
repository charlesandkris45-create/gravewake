# lays the recorded pictures of the Gravewaker out in sheets, the way every other boss has them: big_waker1..3.js.  python3 pack.py <folder of record.js>
import sys,os,io,json,base64,glob,re
from PIL import Image
D=sys.argv[1];O=os.path.dirname(os.path.abspath(__file__))+'/../../../app/src/main/assets/';SIDE=[1,2,2,2,1,0,0,0];K={}
for f in glob.glob(D+'/*.png'):p,a,i,y=os.path.basename(f)[:-4].split('_');K.setdefault((int(p),a),{})[int(i),int(y)]=f
ORD={1:['idle','walk','slash','plunge','cast'],2:['idle','dive','cast','storm'],3:['idle','slam','roar','die']}
for p,L in ORD.items():
    out='';tot=0
    for a in L:
        F=K[p,a];C={}
        for k,f in F.items():
            im=Image.open(f).convert('RGBA');b=im.getchannel('A').point(lambda v:255 if v>14 else 0).getbbox() or(224,404,226,406);C[k]=(im.crop(b),225-b[0],405-b[1])
        X=Y=h=0;pos={}
        for k in sorted(C,key=lambda k:-C[k][0].height):
            w,g=C[k][0].size
            if X+w+2>2040:X=0;Y+=h+2;h=0
            pos[k]=(X,Y);X+=w+2;h=max(h,g)
        S=Image.new('RGBA',(2040,Y+h),(0,0,0,0))
        for k,(c,_,_) in C.items():S.paste(c,pos[k])
        N=max(i for i,_ in F)+1;m=[[[*pos[i,s],*C[i,s][0].size,C[i,s][1],C[i,s][2]] for s in SIDE] for i in range(N)];q=io.BytesIO();S.save(q,'WEBP',quality=72,alpha_quality=30,method=4);tot+=S.width*S.height
        out+=f"GREATSET('waker{p}','{a}',"+json.dumps({'p':'data:image/webp;base64,'+base64.b64encode(q.getvalue()).decode(),'m':m},separators=(',',':'))+');\n'
        if a=='idle':print(p,'idle height',m[0][0][3],'z per size 1:',round(m[0][0][3]/(1060*.30),4))
        print(p,a,S.size,len(q.getvalue())//1000,'KB')
    open(O+f'big_waker{p}.js','w').write(out);print(p,'Mpx',round(tot/1e6,1),len(out)//1000,'KB')
