import cairocffi as C,numpy as np,cv2,math,sys,random
sys.path.insert(0,'/tmp/up'); from eq import up
PAD=70
def rgb(h,a=1): h=h.lstrip('#'); return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))+(a,)
class P:
    def __init__(s,w,h): s.sf=C.ImageSurface(C.FORMAT_ARGB32,w,h); s.c=C.Context(s.sf); s.c.set_line_cap(C.LINE_CAP_ROUND); s.c.set_line_join(C.LINE_JOIN_ROUND)
    def path(s,p,smooth=True,close=True):
        c=s.c; c.new_path(); n=len(p)
        if not smooth:
            c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]
        else:
            g=lambda i:p[i%n] if close else p[max(0,min(n-1,i))]; c.move_to(*p[0])
            for i in range(n if close else n-1):
                a,b,d,e=g(i-1),g(i),g(i+1),g(i+2); c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
        if close: c.close_path()
    def fill(s,p,col,a=1,smooth=True,to=None,box=None):
        s.path(p,smooth)
        if to:
            x0,y0,x1,y1=box; g=C.LinearGradient(x0,y0,x1,y1); g.add_color_stop_rgba(0,*rgb(col,a)); g.add_color_stop_rgba(1,*rgb(to,a)); s.c.set_source(g)
        else: s.c.set_source_rgba(*rgb(col,a))
        s.c.fill()
    def line(s,p,col,w=2,a=1): s.path(p,True,False); s.c.set_source_rgba(*rgb(col,a)); s.c.set_line_width(w); s.c.stroke()
    def dot(s,x,y,r,col,a=1): s.c.new_path(); s.c.arc(x,y,r,0,7); s.c.set_source_rgba(*rgb(col,a)); s.c.fill()
    def glow(s,x,y,r,col,a=1):
        g=C.RadialGradient(x,y,0,x,y,r); g.add_color_stop_rgba(0,*rgb(col,a)); g.add_color_stop_rgba(1,*rgb(col,0)); s.c.set_source(g); s.c.new_path(); s.c.arc(x,y,r,0,7); s.c.fill()
    def arr(s): a=np.frombuffer(s.sf.get_data(),np.uint8).reshape(s.sf.get_height(),s.sf.get_width(),4).astype(np.float32); return a
def over(base,p):  # base BGRA straight, p premultiplied
    t=p.arr(); ta=t[...,3:]/255; ba=base[...,3:]/255; oa=ta+ba*(1-ta); rgbp=t[...,:3]+base[...,:3]*ba*(1-ta); return np.dstack([rgbp/np.maximum(oa,1e-4),oa*255])
def under(base,p): 
    t=p.arr(); ta=t[...,3:]/255; ba=base[...,3:]/255; oa=ba+ta*(1-ba); rgbp=base[...,:3]*ba+t[...,:3]*(1-ba); return np.dstack([rgbp/np.maximum(oa,1e-4),oa*255])
def load(n): a=up(f'/tmp/art/{n}_idle_0.png').astype(np.float32); return cv2.copyMakeBorder(a,PAD,0,PAD,PAD,cv2.BORDER_CONSTANT,value=(0,0,0,0))
def staff(p,x0,y0,x1,y1,dark,mid,hi):
    p.line([(x0,y0),(x1,y1)],'#0a0608',15); p.line([(x0,y0),(x1,y1)],dark,11); p.line([(x0-1.5,y0),(x1-1.5,y1)],mid,6); p.line([(x0-3,y0),(x1-3,y1)],hi,1.8,.8)
    for i in range(1,8):
        t=i/8; X,Y=x0+(x1-x0)*t,y0+(y1-y0)*t; p.line([(X-4,Y-2),(X+4,Y+3)],'#0a0608',1.4,.5)
rnd=random.Random(3)
def strands(p,A,B,cols,n,w=1.6,bow=4,a=.9):
    for i in range(n):
        t=(i+.5)/n; x0=A[0][0]+(A[1][0]-A[0][0])*t; y0=A[0][1]+(A[1][1]-A[0][1])*t; x1=B[0][0]+(B[1][0]-B[0][0])*t+rnd.uniform(-2,2); y1=B[0][1]+(B[1][1]-B[0][1])*t+rnd.uniform(-3,3); p.line([(x0,y0),((x0+x1)/2+rnd.uniform(-bow,bow),(y0+y1)/2),(x1,y1)],cols[i%len(cols)],w,a)
def sorcerer():
    im=load('Sorcerer'); H,W=im.shape[:2]; f=P(W,H); f.c.translate(PAD,PAD)
    # deep cowl, aged face, long beard
    f.fill([(146,72),(162,64),(178,70),(184,92),(180,120),(166,134),(150,130),(140,108),(139,88)],'#07060f')
    f.fill([(149,80),(162,75),(175,79),(179,94),(176,110),(164,118),(152,112),(146,96)],'#8c6654',to='#3e2a34',box=(178,80,146,112))
    f.fill([(146,74),(162,68),(180,73),(180,84),(163,80),(146,86)],'#07060f',.9)
    f.line([(149,84),(156,85),(163,89)],'#d4d6ea',3.2); f.line([(167,89),(174,84.5),(180,84)],'#d4d6ea',3.2)
    f.fill([(163,88),(168,90),(171,101),(165,103)],'#c08f74'); f.line([(165,102),(170,102)],'#2a1a20',1.6)
    f.fill([(149,103),(158,101),(165,105),(173,101),(179,104),(180,118),(173,140),(163,160),(153,140),(146,120)],'#c9cbe0',to='#6c70a0',box=(175,104,150,150))
    strands(f,((150,107),(178,107)),((157,146),(168,146)),['#ffffff','#8a8eb8','#e6e8f6','#5a5e8c'],15,1.5,3)
    f.fill([(165,104),(158,107),(152,118),(156,124),(165,111),(174,124),(178,118),(172,107)],'#eef0fa'); f.line([(165,108),(165,116)],'#8a8eb8',1.4)
    for x in(156,173): f.glow(x,91,11,'#4ab0ff',.75); f.dot(x,91,2.8,'#bfeaff'); f.dot(x,91,1.3,'#ffffff')
    f.line([(140,110),(137,88),(146,70),(163,62),(181,68)],'#8f8ae6',2.6,.75)
    # robe trim and runes
    f.line([(147,268),(148,320),(146,385)],'#c9a24a',2.4,.75); f.line([(171,268),(173,320),(176,385)],'#c9a24a',2.4,.75)
    for i,y in enumerate((292,318,344,368)): f.line([(156,y-6),(162,y+6),(168,y-6)] if i%2 else [(162,y-7),(155,y),(162,y+7),(169,y),(162,y-7)],'#7ad0ff',1.8,.9); f.glow(162,y,12,'#3aa0ff',.28)
    s=P(W,H); s.c.translate(PAD,PAD); hx,hy=214,262; staff(s,hx+6,54,hx-2,424,'#3a2416','#6e4a2c','#b88a5a')
    X=hx+6
    for q in(-1,1): s.line([(X,64),(X+q*20,46),(X+q*22,20),(X+q*9,4)],'#0a0608',10); s.line([(X,64),(X+q*20,46),(X+q*22,20),(X+q*9,4)],'#6e4a2c',5.5); s.line([(X-1,62),(X+q*18-1,45),(X+q*20-1,20)],'#c0935e',1.5,.8)
    s.glow(X,26,46,'#3aa8ff',.7); s.fill([(X,-4),(X+13,22),(X,52),(X-13,22)],'#0a1e4a',smooth=False); s.fill([(X,0),(X+10,22),(X,47),(X-10,22)],'#3a9cf4',smooth=False); s.fill([(X,0),(X,47),(X-10,22)],'#a8e6ff',smooth=False); s.fill([(X-1,10),(X-1,30),(X-6,22)],'#ffffff',smooth=False)
    s.fill([(X-9,60),(X+9,60),(X+7,74),(X-7,74)],'#d8a840',smooth=False)
    im=over(im,f); hand=im.copy(); im=over(im,s); return paste(im,hand,hx+PAD-2,hy+PAD+2,17)
def paste(im,src,x,y,r):
    yy,xx=np.mgrid[:im.shape[0],:im.shape[1]]; k=np.clip((r-np.hypot(xx-x,yy-y))/2,0,1)[...,None]*(src[...,3:]/255); return np.dstack([im[...,:3]*(1-k)+src[...,:3]*k,np.maximum(im[...,3:],src[...,3:]*k)])
def barbarian():
    im=load('Barbarian'); H,W=im.shape[:2]; f=P(W,H); f.c.translate(PAD,PAD)
    # face
    f.fill([(158,66),(176,61),(194,67),(199,84),(197,102),(184,110),(166,106),(156,92)],'#e59a6c',to='#8a4a34',box=(196,70,156,104))
    f.fill([(156,64),(176,55),(196,62),(200,72),(188,68),(172,70),(160,78),(154,90),(150,76)],'#2e2624')
    f.fill([(163,82),(175,79),(181,84),(174,89),(165,88)],'#3a1c18'); f.fill([(187,82),(196,80),(198,85),(191,88)],'#3a1c18')
    f.dot(173,85,2.6,'#f4ead8'); f.dot(174,85,1.4,'#1a1010'); f.dot(192,84,2.3,'#f4ead8'); f.dot(193,84,1.3,'#1a1010')
    f.line([(160,76),(171,77.5),(182,83)],'#1a1210',5.4); f.line([(185,83),(192,78.5),(200,77)],'#1a1210',5); f.line([(182.5,78),(183,83)],'#8a4a34',1.4)
    f.fill([(181,82),(186,82),(192,96),(186,100),(179,98)],'#f2b084'); f.line([(180,99.5),(186,98.6),(191,99)],'#6a2e22',2)
    f.line([(166,70),(171,84),(169,98)],'#a8342c',2.2,.9); f.line([(167,70),(172,84),(170,98)],'#ffb8a0',.8,.8)
    # beard with braids
    f.fill([(153,92),(163,100),(176,100),(187,104),(198,98),(201,112),(196,134),(180,146),(163,140),(151,122),(148,104)],'#3a302e',to='#1c1615',box=(196,96,154,140))
    strands(f,((154,100),(199,102)),((164,140),(190,142)),['#6e5c54','#2a2220','#8a746a','#463a36'],22,1.7,4)
    f.line([(175,108),(180,105.5),(189,105),(197,107.5)],'#140a08',3.4); f.line([(181,109.5),(191,109.5)],'#8a5a4a',1.4,.7)
    for x in(171,187): f.line([(x,138),(x-1,152),(x+1,166)],'#1c1615',8); f.line([(x,138),(x-1,152),(x+1,166)],'#5a4a44',4); f.fill([(x-5,157),(x+5,157),(x+5,164),(x-5,164)],'#d8a840',smooth=False); f.line([(x-4,159),(x+4,159)],'#fff0b0',1.2)
    strands(f,((128,52),(190,42)),((122,92),(196,62)),['#5a4c48','#221b1a','#766660'],20,1.6,5,.8)
    # war paint, studs
    for y in(176,186,196): f.line([(84,y),(96,y+4),(108,y+1)],'#b8322c',4,.65)
    for i in range(6): f.dot(126+i*17,262,2.6,'#1a0e08'); f.dot(125.5+i*17,261.5,1.7,'#e8c878')
    s=P(W,H); s.c.translate(PAD,PAD); hx,hy=252,276; staff(s,hx+4,86,hx-6,446,'#3a2214','#75492a','#c08a54')
    X=hx+4; Y=118
    for q in(1,-1):
        o=[(X+q*4,Y-30),(X+q*26,Y-46),(X+q*56,Y-58),(X+q*66,Y-6),(X+q*56,Y+46),(X+q*26,Y+32),(X+q*4,Y+20)] if q>0 else [(X-4,Y-24),(X-22,Y-36),(X-42,Y-44),(X-49,Y-6),(X-42,Y+32),(X-22,Y+22),(X-4,Y+14)]
        s.fill(o,'#0a0a0e'); cx=sum(a for a,b in o)/7; cy=sum(b for a,b in o)/7; i=[(cx+(a-cx)*.9,cy+(b-cy)*.92) for a,b in o]; s.fill(i,'#d4dce6',to='#4a525e',box=(X,Y-50,X+q*30,Y+50))
        e=[i[2],i[3],i[4]]; s.line(e,'#ffffff',3.4,.9); s.line([(a-q*8,b*.86+Y*.14) for a,b in e],'#5c6672',2,.8); s.line([(X+q*14,Y-10),(X+q*30,Y-4),(X+q*16,Y+6),(X+q*32,Y+12)],'#39414c',2.2,.8)
    s.fill([(X-10,Y-34),(X+10,Y-34),(X+9,Y+24),(X-9,Y+24)],'#1a1410',smooth=False); s.fill([(X-7,Y-31),(X+7,Y-31),(X+6,Y+21),(X-6,Y+21)],'#a87a38',smooth=False); s.fill([(X-5,Y-32),(X,Y-56),(X+5,Y-32)],'#c8d0da',smooth=False)
    for k in range(5): s.line([(hx-9,hy+26+k*7),(hx+7,hy+29+k*7)],'#a4323c' if k%2 else '#6a1c26',5)
    im=over(im,f); hand=im.copy(); im=over(im,s); return paste(im,hand,hx+PAD,hy+PAD,19)
def necromancer():
    im=load('Necromancer'); H,W=im.shape[:2]; f=P(W,H); f.c.translate(PAD,PAD)
    f.fill([(148,58),(166,48),(184,56),(190,84),(184,114),(170,130),(154,122),(143,100),(142,76)],'#050a0c')
    f.fill([(150,64),(166,56),(181,63),(186,80),(182,94),(177,99),(174,112),(164,117),(155,111),(153,99),(147,90),(146,76)],'#d6ffd8',to='#3e8a64',box=(182,64,148,112))
    f.fill([(149,80),(157,75),(164,80),(163,91),(154,93),(149,88)],'#041410'); f.fill([(169,79),(177,75),(184,80),(182,90),(174,92),(169,88)],'#041410')
    f.fill([(166,90),(170,99),(162,99)],'#041410',smooth=False); f.line([(152,97),(157,101),(158,108)],'#2a6a4c',2.4,.9); f.line([(180,96),(176,101),(175,108)],'#2a6a4c',2.4,.9)
    f.line([(155,107),(166,106),(177,107)],'#082018',2.2); f.line([(148,77),(156,78),(164,83)],'#7ab898',3); f.line([(169,83),(177,77.5),(185,76)],'#7ab898',3)
    for i in range(7): f.line([(157+i*3,102.5),(157+i*3,110)],'#0c2c20',1.1)
    f.line([(160,58),(163,66),(160,72)],'#2a6a4c',1.6,.8)
    for x,y in((157,85),(176,84)): f.glow(x,y,13,'#40ff90',.9); f.dot(x,y,3,'#d0ffdc'); f.dot(x,y,1.4,'#ffffff')
    f.line([(142,104),(140,78),(149,57),(167,47),(186,55)],'#b8c8c8',2.4,.6)
    f.line([(150,262),(152,320),(148,400)],'#7a5ab0',2,.6); f.line([(186,262),(186,320),(192,400)],'#7a5ab0',2,.6)
    for x,y in((132,150),(150,158),(168,160),(184,152)): f.dot(x,y,5,'#0a140e'); f.dot(x-.5,y-.5,3.6,'#e8e4cc'); f.dot(x-1.4,y,1,'#0a140e'); f.dot(x+1,y,1,'#0a140e')
    s=P(W,H); s.c.translate(PAD,PAD); hx,hy=226,266; X=hx+5; staff(s,X,56,hx-3,436,'#1e1a22','#4a4252','#9088a0')
    s.glow(X,22,52,'#2fe07a',.65)
    for q in(-1,1): s.line([(X+q*8,40),(X+q*28,30),(X+q*30,4),(X+q*16,-14)],'#0a0a0e',9); s.line([(X+q*8,40),(X+q*28,30),(X+q*30,4),(X+q*16,-14)],'#cfc6a4',5); s.line([(X+q*10,38),(X+q*27,28),(X+q*28,6)],'#fff8dc',1.4)
    s.fill([(X-19,14),(X-12,-4),(X,-9),(X+12,-4),(X+19,14),(X+15,30),(X+10,34),(X+9,46),(X-9,46),(X-10,34),(X-15,30)],'#0a0a0e'); s.fill([(X-16,14),(X-10,-1),(X,-6),(X+10,-1),(X+16,14),(X+12,28),(X+7,32),(X+7,42),(X-7,42),(X-7,32),(X-12,28)],'#f0ead0',to='#8e8464',box=(X+14,-4,X-12,44))
    for q in(-1,1): s.fill([(X+q*3,12),(X+q*9,8),(X+q*13,14),(X+q*10,21),(X+q*4,20)],'#07120c'); s.glow(X+q*8,15,9,'#40ff90',.95); s.dot(X+q*8,15,2,'#e8ffee')
    s.fill([(X,22),(X+3,29),(X-3,29)],'#07120c',smooth=False); [s.line([(X+i*3.4,34),(X+i*3.4,42)],'#3a3222',1.2) for i in range(-2,3)]
    im=over(im,f); hand=im.copy(); im=over(im,s); return paste(im,hand,hx+PAD-2,hy+PAD,17)
def paladin():
    im=load('Paladin'); H,W=im.shape[:2]; f=P(W,H); f.c.translate(PAD,PAD)
    f.fill([(168,70),(186,66),(205,70),(210,86),(207,102),(196,110),(178,108),(167,94)],'#e6a878',to='#8a5238',box=(208,72,168,106))
    f.fill([(172,84),(183,81),(188,86),(181,90),(174,89)],'#4a2820'); f.fill([(197,84),(206,82),(208,87),(200,90)],'#4a2820'); f.dot(181,86,2.4,'#f4f0e4'); f.dot(182,86,1.3,'#24405e'); f.dot(202,86,2.2,'#f4f0e4'); f.dot(203,86,1.2,'#24405e')
    f.line([(170,79),(179,80),(188,84)],'#77736f',4.2); f.line([(196,84),(202,80.5),(210,79)],'#77736f',4)
    f.fill([(169,96),(180,101),(192,100),(208,97),(211,110),(204,128),(192,136),(177,130),(167,112)],'#c6c6c8',to='#6e6e78',box=(206,98,170,128)); strands(f,((171,101),(208,101)),((180,129),(202,130)),['#f2f2f2','#7c7c86','#dcdcde','#5a5a64'],18,1.5,3); f.line([(182,108),(187,107),(197,107),(203,107.6)],'#3a2420',3); f.line([(181,103),(175,109)],'#6e6e78',2.2); f.line([(204,103),(209,108)],'#6e6e78',2.2)
    # helm with nose guard and gold band
    f.fill([(160,76),(158,56),(168,40),(186,33),(204,40),(213,56),(213,76),(200,72),(186,70),(172,73)],'#f0f4fa',to='#5e6a7c',box=(200,38,160,74)); f.line([(186,34),(188,52),(188,70)],'#8a96a8',3); f.line([(185,34),(186,52),(186,70)],'#ffffff',1.4)
    f.line([(160,75),(173,71),(187,69),(201,71),(213,75)],'#2a1a08',7.5); f.line([(160,75),(173,71),(187,69),(201,71),(213,75)],'#dba63c',5); f.line([(161,73.5),(173,69.5),(187,67.5),(201,69.5)],'#fff0b0',1.3)
    f.fill([(188,70),(195,70),(196,95),(192,99),(188,95)],'#20262e',smooth=False); f.fill([(189.5,70),(193.5,70),(194.5,94),(192,97),(189.5,94)],'#cfd8e4',smooth=False)
    for i in range(5): f.dot(166+i*10.5,74-abs(i-2)*-0.2,1.3,'#7a4e12')
    f.line([(160,80),(160,104),(168,124)],'#aab4c4',5,.9); f.line([(158,80),(158,104)],'#f4f8ff',1.4,.8)
    # tabard cross, pauldron trim
    f.fill([(182,286),(192,286),(192,302),(204,302),(204,311),(192,311),(192,342),(182,342),(182,311),(171,311),(171,302),(182,302)],'#5a3a08',.9,False); f.fill([(184,288),(190,288),(190,304),(202,304),(202,309),(190,309),(190,340),(184,340),(184,309),(173,309),(173,304),(184,304)],'#ffd86a',1,False)
    s=P(W,H); s.c.translate(PAD,PAD); hx,hy=78,268
    # longsword, point down
    def poly(p,c,**k): s.fill(p,c,smooth=False,**k)
    X=hx-6; poly([(X-13,hy+18),(X+13,hy+18),(X+10,418),(X,446),(X-10,418)],'#0a0c12'); poly([(X-10,hy+18),(X+10,hy+18),(X+7.5,416),(X,438),(X-7.5,416)],'#eef4fc',to='#8494aa',box=(X-10,0,X+10,0)); poly([(X,hy+18),(X+10,hy+18),(X+7.5,416),(X,438)],'#7c8ca4'); s.line([(X-1,hy+26),(X-1,404)],'#4a586e',2.6); s.line([(X-7.5,hy+24),(X-6,412)],'#ffffff',1.6,.95)
    s.line([(X-36,hy+14),(X,hy+18),(X+36,hy+14)],'#2a1a08',14); s.line([(X-36,hy+14),(X,hy+18),(X+36,hy+14)],'#dba63c',9.5); s.line([(X-36,hy+11),(X,hy+15),(X+36,hy+11)],'#fff0b0',2); s.dot(X,hy+17,8,'#2a1a08'); s.dot(X,hy+17,5.6,'#3a86e0'); s.dot(X-1.6,hy+15,1.8,'#d8f0ff')
    s.line([(X,hy+8),(X,hy-26)],'#1a0e08',11); s.line([(X,hy+8),(X,hy-26)],'#6a3c22',7); s.dot(X,hy-33,9,'#2a1a08'); s.dot(X,hy-33,6.5,'#dba63c'); s.dot(X-2,hy-35,2,'#fff0b0'); s.glow(X,350,46,'#ffd86a',.22)
    im=over(im,f); hand=im.copy(); im=over(im,s); return paste(im,hand,hx+PAD-4,hy+PAD-6,17)
if __name__=='__main__':
    row=[];zoom=[]
    for n,fn in(('Sorcerer',sorcerer),('Barbarian',barbarian),('Necromancer',necromancer),('Paladin',paladin)):
        a=np.clip(fn(),0,255).astype(np.uint8); cv2.imwrite(f'/tmp/up/final_{n}.png',a); h,w=a.shape[:2]; c=np.zeros((570,460,3),np.float32)+np.array([48,34,42]); k=a[...,3:]/255.; q=c[:h,:min(w,460)]; q[:]=a[:,:460,:3]*k[:,:460]+q*(1-k[:,:460]); row.append(c.astype(np.uint8))
        fx={'Sorcerer':162,'Barbarian':176,'Necromancer':166,'Paladin':188}[n]+PAD; z=c[PAD+20:PAD+180,fx-75:fx+75].astype(np.uint8); zoom.append(cv2.resize(z,None,fx=3.06,fy=3.06,interpolation=cv2.INTER_CUBIC))
    cv2.imwrite('/tmp/up/final.png',np.vstack([np.hstack(row),np.hstack(zoom)[:,:1840]]) if np.hstack(zoom).shape[1]>=1840 else np.hstack(row)); cv2.imwrite('/tmp/up/zoom.png',np.hstack(zoom))
