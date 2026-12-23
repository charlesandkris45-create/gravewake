from wpart import *
def way(on,seed=7,dry=0):
    moss=(lambda *a:None) if dry else globals()['moss'];MOSS=STONE[1:5] if dry else globals()['MOSS']
    W2,H2=132,86;s=S(W2,H2);Y,X=XY(s);cx,cy=65,44;f=flags(W2,H2,64,STONE,3.0,seed,1.6);n=noise(W2,H2,3,seed+1);d=np.hypot((X-cx)/58,(Y-cy)/34)
    r=np.random.default_rng(seed);keep=np.zeros(400,bool);ds=np.array([d[f.k==i].mean() if (f.k==i).any() else 9 for i in range(f.k.max()+1)]);keep[:len(ds)]=ds+r.uniform(-.16,.16,len(ds))<.86
    st=keep[f.k]&(f.e>=1.6)&(d<1.12);gap=(d+n*.05<.66)&~st
    s.a[gap]=(12,13,14,255);s.a[st]=f.a[st];s.dark(st&(d>.72),.86)
    # dissolve the rim into whatever ground it lies on
    e=np.clip((d+n*.07-.78)/.34,0,1);B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16;s.a[(np.tile(B,(H2//4+1,W2//4+1))[:H2,:W2]<e)]=0
    moss(s,(s.a[...,3]>0)&(d>.5),seed+3,.75);moss(s,(s.a[...,3]>0),seed+5,1.7)
    ring=(np.abs(d-.60)<.022)|(np.abs(d-.33)<.026);dia=(np.abs((np.abs(X-cx)/15+np.abs(Y-cy)/9)-1)<.13)
    for i in range(8):
        a=i*.785+.39;ring|=s.line([(cx+37*math.cos(a),cy+21.5*math.sin(a)),(cx+45*math.cos(a),cy+26*math.sin(a))])
    ring=(ring|dia)&(s.a[...,3]>0)
    if on:
        g=cv2.dilate(ring.astype(np.uint8),np.ones((3,3),np.uint8))>0;s.put(g&(s.a[...,3]>0)&~ring,1.2,BLU);s.put(ring,3.6+n*.35,BLU);s.put(s.ell(cx,cy,3,2),5,BLU)
    else:s.dark(ring,.4)
    # four worn stones, sunk to different depths and leaning
    for x,y,h,l in((14,38,15,-2),(116,40,12,2),(38,17,9,-1),(93,16,11,1)):
        p=[(x-6,y),(x-5+l,y-h+3),(x-1+l,y-h),(x+4+l,y-h+2),(x+6,y)];m=s.poly(p);under(s,m,(9,10,11));solid(s,m,STONE,3.7,x,.45,1.1);moss(s,m,x,.9)
        if on:s.put(s.line([(x+l*.5,y-h+4),(x,y-3)])&m,3.8,BLU)
        for q in range(9):
            gx=x-9+q*2+r.integers(0,2);gh=int(r.integers(2,6))
            for z in range(gh):
                if 0<=gx<W2 and 0<=y+2-z<H2:s.a[y+2-z,gx]=(*MOSS[int(r.integers(0,3))],255)
        e2=s.ell(x,y+2,9,2.4)&(s.a[...,3]==0);s.a[e2]=(8,9,8,120)
    return s
G['wd0']=dict(s=way(0,dry=1),name='',g='g');G['wd1']=dict(s=way(1,dry=1),name='',g='g');G['wp0']=dict(s=way(0),name='',g='g');G['wp1']=dict(s=way(1),name='',g='g');pack(G,list(G),'sheet_way',280)
c=Image.new('RGB',(1100,640),(40,50,34));x=0
for i,k in enumerate(('wp0','wp1')):
    for j,bg in enumerate(((52,66,38),(52,46,44))):
        q=Image.new('RGB',(528,320),bg);im=G[k]['s'].img().resize((528,344),0);q.paste(im,(0,-10),im);c.paste(q,(i*545,j*320))
c.save('../z.png')
