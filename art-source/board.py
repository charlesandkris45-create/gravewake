# The town quest board: weathered timber, sagging shingle roof, torn parchment. One cell = 2 town pixels.
import numpy as np,cv2,math
rng=np.random.default_rng(11); W,H=68,70; im=np.zeros((H,W,4),np.uint8)
hx=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5))
def px(x,y,c):
    if 0<=x<W and 0<=y<H: im[y,x]=(*hx(c),255) if isinstance(c,str) else (*[int(max(0,min(255,v))) for v in c],255)
def mul(c,k): return tuple(v*k for v in hx(c))
WOOD=['#6a4a34','#5d4130','#73523a','#54392a','#664833']
def post(x,top,bot,lean):
    for y in range(top,bot):
        o=round(lean*(y-top)/(bot-top))
        for i in range(5):
            k=[1.18,1,.88,.72,.5][i]*(1-.25*(y-top)/(bot-top))+rng.normal(0,.05)
            if rng.random()<.07: k*=.65
            px(x+o+i,y,mul('#5a3f2e',k))
    for y in range(top+5,bot,9): px(x+2+round(lean*(y-top)/(bot-top)),y,'#241711')
post(9,12,65,-1); post(54,13,65,1)
# braces
for i in range(9):
    for w in range(3): px(15+i,57-i+w,mul('#4a3325',1-.15*w)); px(52-i,57-i+w,mul('#3f2b20',1-.15*w))
# planks
y=18
for n,h in enumerate((6,7,6,6,6)):
    x0=5+int(rng.integers(0,3)); x1=63-int(rng.integers(0,3)); br=n==4
    if n==1: x0=4
    edge0=[int(rng.integers(0,2)) for _ in range(h)]; edge1=[int(rng.integers(0,3)) for _ in range(h)]
    if br: edge1=[9,11,8,12,14,13]
    grain=rng.normal(0,.05,(h,W)); grain=cv2.blur(grain,(9,1))*2.2
    for j in range(h):
        for x in range(x0+edge0[j],x1-edge1[j]):
            k=1+grain[j,x]+(.17 if j==0 else -.42 if j==h-1 else 0)-.004*(x-34)
            if rng.random()<.03: k*=.7
            sag=round(1.2*math.sin(math.pi*(x-5)/58)) if n<2 else 0
            px(x,y+j+sag,mul(WOOD[n],k))
    for q in range(3):                                    # splits
        cx=int(rng.integers(x0+4,x1-14)); cy=y+int(rng.integers(2,h-2))
        for i in range(int(rng.integers(5,11))): px(cx+i,cy+(1 if i>5 else 0),mul(WOOD[n],.42))
    for nx in (11,56 if not br else 13): px(nx,y+2,'#9a9488'); px(nx+1,y+3,'#1c1412'); px(nx,y+3,'#4d4a46')
    y+=h
for a,b in((40,45),(41,45),(42,46),(22,30)): px(a,b,'#1a110d')
# roof: three rows of crooked shingles, some gone
for row in range(3):
    base=4+row*4
    for s in range(11):
        x0=1+s*6+(3 if row%2 else 0)-1
        if (row,s) in((2,7),(1,3)): continue
        drop=int(rng.integers(0,2)); c=['#4b4038','#54473c','#43382f','#5b4a3a'][int(rng.integers(0,4))]
        for j in range(5+drop):
            for i in range(6):
                x=x0+i
                if x<1+(2-row) or x>66-(2-row): continue
                yy=base+j+round(2.2*math.sin(math.pi*x/67))-1
                k=(1.25 if j==0 else 1 if j<4 else .6)*(.6 if i==5 else 1)+rng.normal(0,.05)-.08*(2-row)*0
                px(x,yy,mul(c,k))
for x in range(4,64): 
    yy=3+round(2.2*math.sin(math.pi*x/67)); 
    if rng.random()<.93: px(x,yy-1,mul('#6d5a48',1+rng.normal(0,.08))); px(x,yy,mul('#3c3028',1))
for x,y0,n in((8,14,5),(9,14,3),(27,17,3),(47,16,6),(48,16,4),(60,14,4)):   # hanging moss
    for j in range(n): px(x,y0+j,['#5d6b38','#4b5a30','#39472a'][min(2,j//2)])
for x in (12,13,14,20,21,33,34,35,44,55,56):
    px(x,3+round(2.2*math.sin(math.pi*x/67))-1,'#66753c'); px(x,4+round(2.2*math.sin(math.pi*x/67)),'#4b5a30')
# parchment
def paper(cx,cy,w,h,ang,kind,tone=1):
    c,s=math.cos(ang),math.sin(ang); nz=rng.integers(0,3,(4,40)); inside={}
    for yy in range(int(cy-h),int(cy+h)):
        for xx in range(int(cx-w),int(cx+w)):
            u=(xx-cx)*c+(yy-cy)*s; v=-(xx-cx)*s+(yy-cy)*c
            tl=nz[0,int(v+h/2)%40]*.5; tr=nz[1,int(v+h/2)%40]*.5; tb=nz[2,int(u+w/2)%40]*.9
            if -w/2+tl<=u<=w/2-tr and -h/2<=v<=h/2-tb: inside[(xx,yy)]=(u,v)
    for (xx,yy) in inside:
        if (xx+1,yy+1) not in inside: px(xx+1,yy+1,'#21150f')
    for (xx,yy),(u,v) in inside.items():
        e=min(u+w/2,w/2-u,v+h/2,h/2-v); k=tone*(1.02-.05*v/h*2)+rng.normal(0,.025)
        if e<1: k*=.78
        if rng.random()<.05: k*=.84
        if v>h/2-3 and u>w/2-3.5: k*=.7
        px(xx,yy,mul('#cdb98a',k))
    ink=lambda u,v,q='#4a3522':px(round(cx+u*c-v*s),round(cy+u*s+v*c),q)
    if kind=='text' or kind=='seal':
        for r in range(int(-h/2)+3,int(h/2)-(4 if kind=='seal' else 2),2):
            for u in range(int(-w/2)+2,int(w/2)-1-int(rng.integers(0,3))):
                if rng.random()<.82: ink(u,r)
    if kind=='seal':
        for a,b in((0,0),(1,0),(0,1),(1,1),(-1,0),(0,-1)): ink(a,h/2-4+b,'#8e1f1c')
        ink(0,h/2-5,'#cf4a3a'); ink(1,h/2-2,'#5a1010')
    if kind=='skull':
        for r,l in enumerate(('.###.','#####','#.#.#','##.##','.###.','.#.#.')):
            for i,q in enumerate(l):
                if q=='#': ink(i-2,r-4)
        for u in range(-4,5): ink(u,4,'#7a1f1a' if abs(u)<4 else '#cdb98a')
        for u in range(-3,4): ink(u,6)
    ink(0,-h/2+1,'#b8b2a4'); ink(0,-h/2+2,'#1a1210')
paper(18,29,11,15,-.10,'text',.95); paper(33,31,13,18,.05,'skull',1.05); paper(48,28,11,13,.13,'seal',.98); paper(20.5,42,9,7,.2,'text',.8); paper(45,41,8,8,-.28,'text',.86)
# the scrap a nail lost hold of, and feet in the mud
for x0 in (6,52):
    for x in range(x0,x0+10):
        t=int(3*math.sin(math.pi*(x-x0+.5)/10)+rng.integers(0,2))
        for j in range(t+1): px(x,66-j,['#4a5a30','#3b3a34','#565048','#5f6d3a'][int(rng.integers(0,4))])
# dark outline all round
a=im[...,3]>0; o=cv2.dilate(a.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3)))>0; im[o&~a]=(15,10,9,255)
im[...,:3]=np.clip(im[...,:3]*np.array([1.0,.97,.95]),0,255)
cv2.imwrite('board.png',cv2.cvtColor(im,cv2.COLOR_RGBA2BGRA))
