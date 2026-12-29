# 6. the moves: keys, in-betweens, and one sheet a move -> big_waker1..3.js   (python3 pack.py [phase ...])
import sys,io,base64,json,time
from rf import *
SC=.88;C={};FX={}
def key(k):
    if k not in C:C[k]=fixed(k)
    return C[k]
def tw(a,b,t):
    k=(a,b,round(t,2))
    if t<=0 or a==b:return key(a)
    if t>=1:return key(b)
    if (b,a,round(1-t,2)) in C:return C[b,a,round(1-t,2)]
    if k not in C:C[k]=step(key(a),key(b),t)
    return C[k]
def nm(a,b,t):t=round(t,2);return a if t<=0 or a==b else b if t>=1 else (a,b,t) if a<b else (b,a,round(1-t,2))
def loop(ks,n):   # n pictures from each key to the next, round and round
    L=[]
    for i,a in enumerate(ks):
        b=ks[(i+1)%len(ks)]
        for j in range(n):L.append((a,b,j/n))
    return L,None
def atk(I,A,B,CC,hit,A2=None):
    L=[(I,A,t) for t in(0,.25,.5,.75)]+[(A,A,0)];U=[0,.06,.12,.19,.27]
    if A2:L+=[(A,A2,.35),(A,A2,.7),(A2,A2,0)];U+=[.33,.38,.43];A=A2
    L+=[(A,B,.35),(A,B,.7),(B,B,0),(B,CC,.5),(CC,CC,0),(CC,I,.35),(CC,I,.7),(I,I,0)];U+=[hit-.055,hit-.028,hit-.005,hit+.20,hit+.25,.88,.93,.98];return L,U
def line(P,n=2):  # [(key,u)...] n in-betweens
    L=[];U=[]
    for (a,u),(b,v) in zip(P,P[1:]):
        for j in range(n+1):
            if a==b and j:continue
            L.append((a,b,j/(n+1)));U.append(u+(v-u)*j/(n+1))
    L.append((P[-1][0],P[-1][0],0));U.append(P[-1][1]);return L,U
def V(p,f,*a,**k):   # the same move seen from in front, from the side, from behind
    return {v:f(*[(['%d%s%s'%(p,v,q) for q in x] if isinstance(x,list) else '%d%s%s'%(p,v,x) if isinstance(x,str) else x) for x in a[i]],**{q:('%d%s%s'%(p,v,z) if isinstance(z,str) else z) for q,z in (k.get(v) or {}).items()}) for i,v in enumerate('FSR')}
def Fo(p,P,n=2):return {'F':line([('%dF%s'%(p,a),u) for a,u in P],n)}
ACT={1:{
 'idle':V(1,loop,(['00','01','02','01'],3),(['00','10','20','10'],3),(['30','40','50','40'],3)),
 'walk':V(1,loop,(['03','04','05','04'],3),(['01','02','11','12','21','22'],2),(['31','32','41','42','51','52'],2)),
 'slash':V(1,atk,('00','10','11','12',.60),('00','03','04','05',.60),('30','33','34','35',.60)),
 'over':V(1,atk,('00','13','15','12',.61),('00','13','14','15',.61),('30','43','44','45',.61),F={'A2':'14'},S={'A2':'13'},R={'A2':'43'}),
 'plunge':V(1,atk,('00','20','21','22',.61),('00','13','14','15',.61),('30','43','44','45',.61)),
 'cast':V(1,atk,('00','23','24','25',.52),('00','23','24','25',.52),('30','53','54','55',.52)),
 'crown':Fo(1,[('00',0),('13',.07),('14',.15),('14',.30),('54',.36),('54',.44),('53',.50),('51',.56),('52',.68),('51',.76),('52',.86),('55',.92),('00',1)]),
 'hurt':Fo(1,[('00',0),('30',.10),('31',.22),('32',.34),('33',.46),('34',.58),('35',.80),('00',1)],1),
 'fall':Fo(1,[('35',0),('40',.12),('41',.26),('42',.38),('42',.56),('41',.62),('43',.70),('44',.80),('45',.90),('45',1)])},
2:{'idle':V(2,loop,(['03','04','05','04'],3),(['00','01','02','01'],3),(['30','31','32','31'],3)),
 'walk':V(2,loop,(['10','11','12','11'],3),(['03','04','05','04'],3),(['33','34','35','34'],3)),
 'claw':V(2,atk,('03','13','14','15',.60),('00','10','11','12',.60),('30','40','41','42',.60)),
 'dive':V(2,atk,('03','23','24','25',.60),('00','13','14','15',.60),('30','43','44','45',.60)),
 'cast':V(2,atk,('03','30','31','32',.54),('00','20','21','22',.54),('30','50','51','52',.54)),
 'wing':{'F':atk('2F03','2F20','2F21','2F22',.58)},
 'storm':{'F':atk('2F03','2F33','2F34','2F35',.55)},
 'bone':Fo(2,[('03',0),('50',.05),('51',.12),('52',.17),('53',.22),('54',.28),('53',.38),('54',.48),('53',.58),('51',.66),('50',.72),('33',.78),('34',.85),('35',.93),('03',1)]),
 'hurt':Fo(2,[('03',0),('40',.18),('41',.45),('42',.8),('03',1)]),
 'fall':V(2,line,([],),([],),([],)) if 0 else {'F':line([('2F42',0),('2F43',.25),('2F44',.55),('2F45',.85),('2F45',1)],3),'S':line([('2S22',0),('2S23',.25),('2S24',.55),('2S25',.85),('2S25',1)],3),'R':line([('2R52',0),('2R53',.25),('2R54',.55),('2R55',.85),('2R55',1)],3)},
 'rise':Fo(2,[('00',0),('01',.4),('02',.75),('03',1)],3)},
3:{'idle':V(3,loop,(['03','04','05','04'],3),(['05','15'],6),(['35','45'],6)),
 'walk':V(3,loop,(['10','11','12','11'],3),(['02','12','22','12'],3),(['35','52'],6)),
 'slam':V(3,atk,('03','13','14','15',.61),('05','03','04','05',.61),('35','43','55','35',.61)),
 'claw':V(3,atk,('03','20','21','22',.60),('05','21','22','05',.60),('35','43','52','35',.60)),
 'roar':V(3,atk,('03','23','24','25',.52),('05','15','13','05',.52),('35','45','43','35',.52)),
 'blast':V(3,atk,('03','30','31','32',.52),('05','23','24','25',.52),('35','53','54','55',.52)),
 'wake':Fo(3,[('03',0),('23',.05),('24',.12),('25',.24),('24',.36),('25',.48),('24',.56),('30',.64),('30',.76),('31',.80),('31',.87),('32',.93),('03',1)]),
 'hurt':Fo(3,[('03',0),('33',.18),('34',.5),('35',.8),('03',1)]),
 'rise':Fo(3,[('00',0),('01',.4),('02',.75),('03',1)],3),
 'die':Fo(3,[('40',0),('41',.10),('42',.22),('43',.36),('43',.42),('44',.54),('45',.67),('50',.79),('51',.90),('52',1)]),
 'souls':Fo(3,[('53',0),('54',.5),('55',1)],3)}}
def trim(f,flip):
    al=f[...,3:];c=np.where(al>0,f[...,:3]/np.maximum(al,1)*255,0);g=np.dstack([np.clip(c,0,255),f[...,3]])
    p=np.dstack([f[...,:3],f[...,3]]);p=cv2.resize(p,None,fx=SC,fy=SC,interpolation=cv2.INTER_AREA)
    a=p[...,3];rgb=np.where(a[...,None]>0,p[...,:3]/np.maximum(a[...,None],1)*255,0);o=np.dstack([np.clip(rgb,0,255),np.where(a<6,0,a)]).astype(np.uint8);ax,ay=AX*SC,AY*SC
    if flip:o=o[:,::-1];ax=o.shape[1]-ax
    ys,xs=np.where(o[...,3]>12)
    if not len(ys):ys,xs=np.array([int(ay)-2,int(ay)]),np.array([int(ax)-1,int(ax)+1])
    x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;return Image.fromarray(o[y0:y1,x0:x1]),round(ax-x0),round(ay-y0)
def sheet(p,a,VW):
    T={};use={}
    for v,(L,U) in VW.items():
        use[v]=[nm(*q) for q in L]
        for q,n in zip(L,use[v]):
            if (v,n) not in T:T[v,n]=trim(tw(*q),v!='F')
    ks=sorted(T,key=lambda k:-T[k][0].height);X=Y=h=0;pos={}
    for k in ks:
        w,g=T[k][0].size
        if X+w+2>2040:X=0;Y+=h+2;h=0
        pos[k]=(X,Y);X+=w+2;h=max(h,g)
    S=Image.new('RGBA',(2040,Y+h));[S.paste(T[k][0],pos[k]) for k in ks]
    r=lambda k:[int(z) for z in(*pos[k],*T[k][0].size,T[k][1],T[k][2])]
    n=len(use['F']);assert all(len(u)==n for u in use.values()),(p,a,{v:len(u) for v,u in use.items()})
    m=[[r((d,use[d][i])) for d in 'FSSRR'] if 'S' in use else [r(('F',use['F'][i]))]*8 for i in range(n)]
    q=io.BytesIO();S.save(q,'WEBP',quality=80,alpha_quality=55,method=5);U=VW['F'][1]
    S.resize((S.width//2,S.height//2)).save(D+f'w/sheet_{p}_{a}.png')
    return q.getvalue(),m,U,S.size
def fxsheet(p):   # the blades, the skulls and the souls, taken out of his own pictures
    k,lo,hi=({1:('1F51',250,4000),2:('2F54',900,9000),3:('3F55',700,9000)})[p];f=key(k);a=f[...,3]>(70 if p!=2 else 120);l,n=nd.label(a);O=[]
    for i,sl in enumerate(nd.find_objects(l),1):
        s=(l==i).sum()
        if not lo<s<hi:continue
        y,x_=sl;
        if p==1 and x_.start<430:continue
        m=nd.binary_dilation(l==i,iterations=3);g=f*m[...,None];O.append((s,g[max(0,y.start-3):y.stop+3,max(0,x_.start-3):x_.stop+3]))
    O.sort(key=lambda z:-z[0]);O=[o for _,o in O[:5]];print(p,'fx',[o.shape for o in O]);W=sum(o.shape[1]+2 for o in O);H=max(o.shape[0] for o in O);S=np.zeros((H,W,4),np.uint8);X=0;m=[]
    for o in O:
        c=np.where(o[...,3:]>0,o[...,:3]/np.maximum(o[...,3:],1)*255,0);h,w=o.shape[:2];S[:h,X:X+w]=np.dstack([np.clip(c,0,255),o[...,3]]);m.append([[X,0,w,h,w//2,h//2]]*8);X+=w+2
    q=io.BytesIO();Image.fromarray(S).save(q,'WEBP',quality=88);Image.fromarray(S).save(D+f'w/fx_{p}.png');return q.getvalue(),m
if __name__=='__main__':
    for p in [int(z) for z in sys.argv[1:]] or [1,2,3]:
        out='';mp=0;t=time.time();C.clear()
        L={**ACT[p]}
        for a,VW in L.items():
            q,m,U,sz=sheet(p,a,VW);mp+=sz[0]*sz[1]/1e6;out+=f"GREATSET('waker{p}','{a}',"+json.dumps({'p':'data:image/webp;base64,'+base64.b64encode(q).decode(),'m':m,**({'u':[round(u,3) for u in U]} if U else {})},separators=(',',':'))+');\n';print(p,a,len(m),sz,len(q)//1000,'KB',round(time.time()-t),flush=True)
        q,m=fxsheet(p);out+=f"GREATSET('waker{p}','fx',"+json.dumps({'p':'data:image/webp;base64,'+base64.b64encode(q).decode(),'m':m},separators=(',',':'))+');\n'
        open(D+f'big_waker{p}.js','w').write(out);print(p,'Mpx',round(mp,1),len(out)//1000,'KB',flush=True)
