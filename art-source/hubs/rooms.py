"""The Weaver's Web, the Skull Throne and the two hero screens, from Gravewake_Act1_Environment_Redesign (release art-1).
python3 rooms.py <the folder that holds manifest.json>  ->  app/src/main/assets/room_silith.js, room_varkhul.js, menuart.js"""
import sys,os,json,base64,io
import numpy as np
from PIL import Image,ImageDraw
import build
D=sys.argv[1]+'/';A=os.path.dirname(os.path.abspath(__file__))+'/../../app/src/main/assets/';M=json.load(open(D+'manifest.json'))['scenes'];CS=8
def uri(im,**k):b=io.BytesIO();im.save(b,'WEBP',**k);return'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
GATE=[(1290,1105),(1275,1110),(1275,1180),(1300,1190),(1300,1320),(1100,1320),(1100,1190),(1125,1180),(1125,1110),(1110,1105)]
R={'silith':dict(dir='03_Weavers_Web',door=(1110,338),arch=(1052,130,116,214),gate='violet_web',boss=(1200,640),wp=(860,880),
 walk=[(440,590),(440,410),(590,450),(660,450),(700,432),(960,420),(1030,420),(1030,330),(1190,330),(1190,420),(1390,412),(1560,446),(1800,452),(1860,505),(2010,520),(2000,600),(1940,660),(1935,800),(1905,840),(1905,1000),(1905,1050),(1750,1055),(1720,1105)]+GATE+[(700,1105),(660,1055),(615,1050),(615,900),(380,890),(375,600)],
 solid=[(395,735,470,778),(470,755,520,790),(1770,555,1835,592),(1845,580,1890,612)],lights=[(684,395,'#9a4aff'),(972,345,'#9a4aff'),(1378,345,'#9a4aff'),(1864,545,'#9a4aff'),(492,733,'#9a4aff'),(972,1050,'#ff9a3a'),(1428,1050,'#ff9a3a'),(600,725,'#8a3aff'),(400,1055,'#9a4aff'),(1965,780,'#9a4aff'),(250,535,'#9a4aff'),(1610,395,'#9a4aff')]),
'varkhul':dict(dir='04_Skull_Throne',door=(1682,330),arch=(1632,150,100,190),gate='portcullis',boss=(1200,560),wp=(860,880),slab=(1570,440),
 walk=[(1010,335),(1390,335),(1390,464),(1500,474),(1520,372),(1635,350),(1635,285),(1730,285),(1730,350),(1745,440),(1830,480),(2000,500),(2005,640),(1990,760),(1990,880),(1900,925),(1790,1060),(1750,1060),(1700,1105)]+GATE+[(700,1105),(650,1060),(600,1060),(500,925),(410,880),(410,760),(395,640),(400,500),(570,480),(655,440),(655,350),(880,372),(900,474),(1010,464)],
 solid=[(400,715,470,752),(1930,715,2005,752),(580,425,650,457),(1755,425,1830,457),(495,1015,575,1052),(1830,1015,1905,1052)],lights=[(985,290,'#ff7a2a'),(1412,290,'#ff7a2a'),(612,390,'#ff7a2a'),(1786,390,'#ff7a2a'),(434,675,'#ff7a2a'),(1967,675,'#ff7a2a'),(532,980,'#ff7a2a'),(1868,980,'#ff7a2a'),(972,1055,'#ff9a3a'),(1428,1055,'#ff9a3a'),(334,295,'#ff7a2a'),(2066,295,'#ff7a2a')])}
FLAT=('brood_exit','blood','crack','stairs','masonry_debris','throne','web.','web_n','terrain')
def main():
    meta={}
    for k,q in R.items():
        S=M[q['dir']];pic=Image.open(D+q['dir']+'/assembled.png').convert('RGB');W,H=pic.size;gw,gh=W//CS,H//CS+1;m=Image.new('L',(gw*4,gh*4));d=ImageDraw.Draw(m);z=4/CS;d.polygon([(x*z,y*z) for x,y in q['walk']],fill=255)
        for a,b,c,e in q['solid']:d.rectangle(((a-6)*z,(b-4)*z,(c+6)*z,(e+4)*z),fill=0)
        g=np.asarray(m.resize((gw,gh),Image.BOX))>127;I=[]
        for o in S['placements']:
            n=o['file'].split('/')[1];l,t,w,h=o['left'],o['top'],o['width'],o['height'];f=t+h
            if any(v in n for v in FLAT):continue
            c=g[max(0,int(t/CS)):max(0,int((f-6)/CS)),max(0,int((l-24)/CS)):int((l+w+24)/CS)]
            if not c.any():continue
            I.append((n,o['source'],round(l),round(t),round(w),round(h),int(o['flipX'])))
        # their outlines on one sheet
        x=y=rh=0;P=[]
        for i,o in sorted(enumerate(I),key=lambda v:-v[1][5]):
            if x+o[4]+2>1400:x=0;y+=rh+2;rh=0
            P.append((i,x,y));x+=o[4]+2;rh=max(rh,o[5])
        s=Image.new('RGBA',(1400,y+rh+2));it=[0]*len(I)
        for i,x,y in P:
            n,src,l,t,w,h,f=I[i];im=Image.open(D+q['dir']+'/pieces/'+n).convert('RGBA').crop((src[0],src[1],src[0]+src[2],src[1]+src[3]));im=im.transpose(Image.FLIP_LEFT_RIGHT) if f else im;im=im.resize((w,h),Image.LANCZOS);B=Image.new('RGBA',(w,h),(0,0,0,255));B.putalpha(im.getchannel('A'));s.paste(B,(x,y));it[i]=[x,y,w,h,l,t]
        G=Image.open(D+q['dir']+'/pieces/'+q['gate']+'.png').convert('RGBA');G=G.crop(G.getbbox())
        if k=='varkhul':G=G.crop((98,92,226,304))
        else:
            w0=G.resize((232,290),Image.LANCZOS);v=Image.new('RGBA',(232,428))
            for q2 in(w0,w0.transpose(Image.FLIP_LEFT_RIGHT)):v.alpha_composite(q2,(0,0))
            for q2 in(w0,w0.transpose(Image.FLIP_LEFT_RIGHT)):q2=q2.transpose(Image.FLIP_TOP_BOTTOM);v.alpha_composite(q2,(0,428-q2.height))
            v2=v.resize((150,214),Image.LANCZOS);v.alpha_composite(v2,(41,107));G=v
        G.save('/tmp/gate_%s.png'%k)
        meta[k]=dict(w=W,h=H,cs=CS,gw=gw,g=base64.b64encode(np.packbits(g).tobytes()).decode(),i=it,door=q['door'],arch=q['arch'],boss=q['boss'],wp=q['wp'],l=q['lights'],**({'slab':q['slab']} if 'slab' in q else {}))
        t='ROOMSET('+json.dumps(k)+','+json.dumps(dict(pic=uri(pic,quality=88,method=6),mask=uri(s,quality=50,alpha_quality=70,method=6),gate=uri(G,quality=85,method=6)),separators=(',',':'))+')\n';open(A+'room_%s.js'%k,'w').write(t)
        r=Image.fromarray((~g*100).astype(np.uint8)).resize((W,gh*CS),0).crop((0,0,W,H));v=pic.convert('RGBA');Q=Image.new('RGBA',(W,H),(255,20,20,255));Q.putalpha(r);v.alpha_composite(Q);v.convert('RGB').resize((1200,675)).save('/tmp/room_%s.jpg'%k,quality=85);print(k,len(t)/1e6,len(it))
    build.stamp('RMM',meta)
    u=lambda n:uri(Image.open(D+n+'/background.png').convert('RGB'),quality=88,method=6)
    t='MENUART('+json.dumps(dict(sel=u('01_Selection'),man=u('02_Management')),separators=(',',':'))+')\n';open(A+'menuart.js','w').write(t);print('menu',len(t)/1e6)
main()
