"""The Captain of Bones from his kit (Sheets/*_HD.png), with pictures made in between his own: walk 24, idle 16, swing 15, call 11, fall 15.
   python3 smooth.py <kit>/Sheets   -> app/src/main/assets/boss_captain.js"""
import cv2,numpy as np,json,base64,sys,os
D=sys.argv[1]+'/';h=os.path.dirname(os.path.abspath(__file__));L=json.load(open(D+'captain_layout.json'));S=156/250
fl=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);fl.setFinestScale(0);fl.setPatchSize(12);fl.setPatchStride(4)
def gray(p):return np.clip(cv2.cvtColor(p[...,:3],cv2.COLOR_BGR2GRAY)*1.6+p[...,3]*70,0,255).astype(np.uint8)
def between(a,b,t):
    A,B=gray(a),gray(b);f=fl.calc(A,B,None);g=fl.calc(B,A,None);H,W=A.shape;Y,X=np.mgrid[0:H,0:W].astype(np.float32)
    w=lambda p,F,k:cv2.remap(p,X-F[...,0]*k,Y-F[...,1]*k,cv2.INTER_LINEAR)
    # flow is read at the source; carry it to where the picture will be
    f1=cv2.remap(f,X-f[...,0]*t,Y-f[...,1]*t,cv2.INTER_LINEAR);g1=cv2.remap(g,X-g[...,0]*(1-t),Y-g[...,1]*(1-t),cv2.INTER_LINEAR)
    p,q=w(a,f1,t),w(b,g1,1-t);o=p*(1-t)+q*t
    # where the two disagree about what is solid, trust the nearer picture instead of a ghost
    d=np.abs(p[...,3:]-q[...,3:]);n=p if t<=.5 else q;m=np.clip((d-.35)/.3,0,1);bad=(m>.5).sum()/max(1,(n[...,3]>.5).sum());BAD.append(bad)
    # a blade that moves too far tears: there his own picture stands
    return (a if t<=.5 else b) if bad>LIM else o*(1-m)+n*m
OUT={};BAD=[];LIM=.012
for k,(name,rep,loop) in dict(walk=('walk',3,1),idle=('idle',2,1),attack=('atk',2,0),call=('call',2,0),die=('die',2,0)).items():
    LIM=.05 if k=='walk' else .012
    I=cv2.imread(D+f'captain_{k}_HD.png',-1).astype(np.float32)/255;I[...,:3]*=I[...,3:];cw,ch=L[k]['cell_HD'];n=L[k]['columns_frames'];gx,gy=[v*2 for v in L[k]['ground_point']];F=[]
    P=[[I[j*ch:j*ch+ch,i*cw:i*cw+cw] for j in range(8)] for i in range(n)]
    for i in range(n if loop else n-1):
        for r in range(rep):F.append([P[i][j] if r==0 else between(P[i][j],P[(i+1)%n][j],r/rep) for j in range(8)])
    if not loop:F.append(P[-1])
    OUT['captain_'+name]=[[(q,gx,gy) for q in f] for f in F];print(name,len(F),'torn',sum(v>LIM for v in BAD),'of',len(BAD),np.round(np.percentile(BAD,[50,90,100]),4),flush=True);BAD.clear()
cells=[];M={k:[[None]*8 for _ in F] for k,F in OUT.items()}
for k,F in OUT.items():
    for i,f in enumerate(F):
        for j,(q,gx,gy) in enumerate(f):
            W,H=round(q.shape[1]*S),round(q.shape[0]*S);s=cv2.resize(q,(W,H),interpolation=cv2.INTER_AREA);ys,xs=np.nonzero(s[...,3]>.03);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
            s=s[y0:y1,x0:x1];a=np.maximum(s[...,3:],1e-4);s=np.dstack([np.clip(s[...,:3]/a,0,1),s[...,3]]);cells.append((k,i,j,s,round(gx*S)-x0,round(gy*S)-y0))
cells.sort(key=lambda c:-c[3].shape[0]);SW=3000;x=y=r=0;pos=[]
for k,i,j,s,ax,ay in cells:
    if x+s.shape[1]+1>SW:x=0;y+=r+1;r=0
    pos.append((x,y));M[k][i][j]=[int(v) for v in(x,y,s.shape[1],s.shape[0],ax,ay)];x+=s.shape[1]+1;r=max(r,s.shape[0])
Z=np.zeros((y+r,SW,4),np.uint8)
for (x,y),c in zip(pos,cells):s=c[3];Z[y:y+s.shape[0],x:x+s.shape[1]]=(s*255+.5).astype(np.uint8)
u=base64.b64encode(cv2.imencode('.webp',Z,[cv2.IMWRITE_WEBP_QUALITY,82])[1]).decode();js=open(h+'/captain.js').read().replace('@A',json.dumps(M,separators=(',',':'))).replace('@U',u)
o=h+'/../../../app/src/main/assets/boss_captain.js';open(o,'w').write(js);print(Z.shape,os.path.getsize(o)//1024,'KB')
C=lambda k,i,j:OUT['captain_'+k][i][j][0]
if len(sys.argv)>2:
    row=lambda k,r,j:np.hstack([C(k,i,j)[...,:3] for i in r]);im=lambda f,R:cv2.imwrite(f,((np.vstack(R)*1.6+.12).clip(0,1)*255).astype(np.uint8))
    im('/tmp/a.png',[row('atk',range(4,12),j) for j in(0,1,2)]);im('/tmp/b.png',[row('walk',range(12,19),j) for j in(0,3,4,6)])
