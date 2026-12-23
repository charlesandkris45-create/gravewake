import cv2,numpy as np,json,base64,io
from PIL import Image
from cutp import A,B,cells
S={'A':A,'B':B}
def key(img):
    f=img.astype(np.float32); mx=f.max(2); solid=(mx>26).astype(np.uint8); solid=cv2.morphologyEx(solid,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    H,W=solid.shape; p=np.zeros((H+2,W+2),np.uint8); p[1:-1,1:-1]=solid; m=np.zeros((H+4,W+4),np.uint8); fl=p.copy(); cv2.floodFill(fl,m,(0,0),2); ins=(fl[1:-1,1:-1]!=2)
    # empty black trapped between arms, staffs and capes
    dark=(mx<=9).astype(np.uint8); dark=cv2.morphologyEx(dark,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); nd,ld,sd,_=cv2.connectedComponentsWithStats(dark)
    for i in range(1,nd):
        if sd[i][4]>70: ins&=~(ld==i)
    # soft light keeps soft edges, the body stays solid
    core=cv2.morphologyEx((mx>58).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); core=(cv2.dilate(core,np.ones((3,3),np.uint8))>0)&ins
    sat=f.max(2)-f.min(2); glow=ins&~core&(sat>30)
    a=np.where(ins,255,0).astype(np.float32); a[glow]=np.clip(mx[glow]*2.0,0,255); c=f.copy(); g=glow; c[g]=np.clip(f[g]*(255/np.maximum(a[g],30))[:,None],0,255)
    # slivers of the next pose along
    n2,l2,s2,_=cv2.connectedComponentsWithStats((a>30).astype(np.uint8),connectivity=8); big=max(range(1,n2),key=lambda i:s2[i][4])
    for i in range(1,n2):
        X0,w2=s2[i][0],s2[i][2]
        if i!=big and (X0<=1 or X0+w2>=W-1): a[l2==i]=0
    return np.dstack([c,a]).astype(np.uint8)
def cut(s,x0,x1,r):   # a pose, on a canvas whose floor is the row's floor
    from cutp import ROW
    y0,y1=ROW[r]; return key(S[s][y0:y1,x0:x1])
FL=[187,382-192,571-384,766-574]
def lum(q,x0):   # spell light: brightness is its opacity, so no dark rim
    f=q[:,x0:].astype(np.float32); mx=f[...,:3].max(2); a=np.clip((mx-14)*1.9,0,255)*(f[...,3]>0); f[...,:3]=np.clip(f[...,:3]*(255/np.maximum(np.minimum(a+40,255),60))[...,None],0,255); f[...,3]=a; q=q.copy(); q[:,x0:]=f.astype(np.uint8); return q
def trim(q,floor,cx):
    a=q[...,3]>40; n,l,st,_=cv2.connectedComponentsWithStats(a.astype(np.uint8)); 
    ys,xs=np.nonzero(a); y0,x0,x1=ys.min(),xs.min(),xs.max()+1; y1=min(floor,ys.max()+1); r=q[y0:y1,x0:x1]; return r,(cx-x0)/(x1-x0)
def over(b,t):
    a=t[...,3:].astype(np.float32)/255; ba=b[...,3:].astype(np.float32)/255; oa=a+ba*(1-a); c=(t[...,:3]*a+b[...,:3]*ba*(1-a))/np.maximum(oa,1e-3); return np.dstack([c,oa[...,0]*255]).astype(np.uint8)
def shift(q,dx,dy): return cv2.warpAffine(q,np.float32([[1,0,dx],[0,1,dy]]),(q.shape[1],q.shape[0]),flags=cv2.INTER_NEAREST)
OUT={}
def add(n,k,q,r,cx,floor=None): OUT.setdefault(n,{}).setdefault(k,[]).append(trim(q,floor or FL[r],cx))
def rot(q,cx,cy,deg,dy=0): m=cv2.getRotationMatrix2D((cx,cy),deg,1); m[1,2]+=dy; return cv2.warpAffine(q,m,(q.shape[1],q.shape[0]),flags=cv2.INTER_NEAREST)
def robes(n,r,top,bots,cutY,poles):
    # upper body and staff from the armed pose, skirts and boots from the walking poses
    t=cut('A',top[0],top[1],r); W=t.shape[1]; tc=top[2]-top[0]; up=t.copy(); keep=np.zeros(up.shape[:2],bool); keep[:cutY]=1; keep[:,poles[0]-top[0]:]=1; up[~keep]=0
    for i in range(8):
        s,x0,x1,cx=bots[[0,0,1,1,0,0,2,2][i]]; b=cut(s,x0,x1,r); lo=np.zeros_like(t); d=tc-(cx-x0)
        for y in range(cutY-1,b.shape[0]):
            xs=np.arange(b.shape[1])+d; ok=(xs>=0)&(xs<min(W,poles[0]-top[0]+2)); lo[y,xs[ok]]=b[y,ok]
        bob=[0,1,2,1,0,1,2,1][i]; add(n,'step',over(lo,shift(up,0,-bob)),r,tc)
def puppet(n,r,src,legs,front):
    # one leg swings forward while the other trails; the body rides above
    s,x0,x1,cx=src; q=cut(s,x0,x1,r); H,W=q.shape[:2]; yy,xx=np.mgrid[:H,:W]; L=[]; body=q.copy()
    for poly,hip in legs:
        m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array([(a-x0,b) for a,b in poly],np.int32)],1); f=np.zeros((H,W),np.uint8); cv2.fillPoly(f,[np.array([(a-x0,b) for a,b in p],np.int32) for p in front],1)
        g=q.copy(); g[(m==0)|(f>0)]=0; L.append((g,hip[0]-x0,hip[1])); mm=(m>0)&(f==0)&(yy>hip[1]+9); body[mm]=0
    for i in range(8):
        w=np.sin(i*np.pi/4); o=np.zeros_like(q); lift=[max(0,np.cos(i*np.pi/4))*5,max(0,-np.cos(i*np.pi/4))*5]
        for (g,hx,hy),sg,lf in ((L[1],-1,lift[1]),(L[0],1,lift[0])): o=over(o,rot(g,hx,hy,sg*w*15,-lf))
        add(n,'step',over(o,shift(body,0,-[0,1,2,1,0,1,2,1][i])),r,cx-x0)
if __name__=='__main__':
    n='Sorcerer'; add(n,'idle',cut('A',570,686,0),0,45); add(n,'atk',lum(cut('A',968,1236,0),132),0,68); add(n,'wind',cut('A',570,686,0),0,45); add(n,'cast',lum(cut('A',968,1236,0),132),0,68); add(n,'hurt',cut('A',570,686,0),0,45); add(n,'die',cut('A',1246,1350,0),0,48); add(n,'run',cut('A',816,948,0),0,70)
    robes(n,0,(570,686,615),[('A',166,254,212),('A',299,392,347),('A',434,522,480)],136,(650,))
    n='Necromancer'; add(n,'idle',cut('A',22,150,2),2,50); add(n,'wind',cut('A',22,150,2),2,50); add(n,'atk',cut('B',848,1018,2),2,57); add(n,'cast',cut('B',704,845,2),2,60); add(n,'cast',cut('B',985,1106,2),2,52); add(n,'hurt',cut('A',22,150,2),2,50); add(n,'die',cut('B',1232,1356,2),2,56); add(n,'run',cut('B',1108,1216,2),2,56)
    robes(n,2,(22,150,72),[('A',161,253,207),('A',294,387,342),('A',428,523,474)],142,(112,))
    n='Barbarian'; add(n,'idle',cut('A',5,173,1),1,73); add(n,'wind',cut('B',845,1004,1),1,60); add(n,'atk',cut('A',549,721,1),1,80); add(n,'cast',cut('B',1110,1244,1),1,54); add(n,'spin',cut('A',965,1155,1),1,97); add(n,'hurt',cut('A',5,173,1),1,73); add(n,'die',cut('A',1230,1358,1),1,64)
    puppet(n,1,('A',5,173,78),[([(32,122),(78,122),(78,150),(66,192),(30,192)],(60,126)),([(78,122),(116,122),(122,192),(84,192)],(96,126))],[[(66,100),(92,100),(92,162),(66,162)],[(5,100),(178,100),(178,164),(114,164),(108,132),(5,132)]])
    n='Paladin'; add(n,'idle',cut('A',17,142,3),3,63); add(n,'wind',cut('B',838,988,3),3,60); add(n,'atk',cut('A',1111,1238,3),3,56); add(n,'cast',cut('A',975,1125,3),3,58); add(n,'hurt',cut('A',1239,1368,3),3,60); add(n,'die',cut('B',1236,1350,3),3,64); add(n,'run',cut('A',1239,1368,3),3,60)
    # sword and gauntlet from the standing pose, shield from the first walking pose
    q=cut('A',17,142,3); H,W=q.shape[:2]; m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array([(4,102),(36,108),(60,112),(122,152),(122,168),(104,168),(44,134),(24,130),(4,116)],np.int32)],1); sw=q.copy(); sw[m==0]=0
    F1=cut('A',150,268,3); sh=F1.copy(); sh[:,:80]=0; sh[:62]=0; sh[150:]=0
    def onto(b,t,dx,dy): o=np.zeros((b.shape[0],max(b.shape[1],t.shape[1]+max(0,dx)),4),np.uint8); tt=o.copy(); o[:,:b.shape[1]]=b; ys,xs=np.nonzero(t[...,3]); Y=ys+dy; X=xs+dx; k=(Y>=0)&(Y<o.shape[0])&(X>=0)&(X<o.shape[1]); tt[Y[k],X[k]]=t[ys[k],xs[k]]; return over(o,tt)
    W1=onto(F1,sw,24,-4); F2=cut('A',276,390,3); W2_=onto(onto(F2,sh,9,0),sw,28,-3); F3=cut('A',412,544,3); W3=onto(F3,sw,36,-4)
    for w,c in((W1,64),(W1,64),(W2_,62),(W2_,62),(W3,74),(W3,74),(W2_,62),(W2_,62)): add(n,'step',w,3,c)
    J={}; tot=0; rows=[]
    BH={'Sorcerer':159,'Barbarian':174,'Necromancer':162,'Paladin':166}
    for n in OUT:
        if 'run' not in OUT[n]: OUT[n]['run']=[OUT[n]['step'][2]]
        OUT[n]['walk']=[OUT[n]['step'][0],OUT[n]['step'][2]]; OUT[n]['idle']*=2; J[n]={'bh':BH[n],'f':{}}; row=np.zeros((210,1900,4),np.uint8); X=5; seen={}
        for k,v in OUT[n].items():
            J[n]['f'][k]=[]
            for q,ax in v:
                kk=q.tobytes()
                if kk not in seen:
                    z=(q[...,:3].astype(np.float32)/255); z=np.clip(z**.74*1.13,0,1); q=np.dstack([z*255,q[...,3]]).astype(np.uint8)
                    o=io.BytesIO(); Image.fromarray(q[...,[2,1,0,3]]).save(o,'WEBP',quality=90,alpha_quality=100,method=6); seen[kk]=(len(seen),base64.b64encode(o.getvalue()).decode()); tot+=len(seen[kk][1])
                    if X+q.shape[1]<1900 : row[205-q.shape[0]:205,X:X+q.shape[1]]=q; X+=q.shape[1]+4
                J[n]['f'][k].append([seen[kk][0],round(ax,4)])
        J[n]['im']=[b for _,b in sorted(seen.values())]; rows.append(row)
    json.dump(J,open('heroes.json','w')); print('size',tot,{n:len(J[n]['im']) for n in J})
    R=np.vstack(rows).astype(np.float32); al=R[...,3:]/255; cv2.imwrite('poses.png',(R[...,:3]*al+np.array([92,74,70])*(1-al)).astype(np.uint8))
