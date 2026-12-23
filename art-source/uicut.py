# Pieces of the stash picture: item icons, slot frame, window corner, banner, chest, close button.
import cv2,numpy as np
A=cv2.imread('/mnt/user-data/attachments/2d838212-bcb7-5fd0-86d6-10ce55cc4777/8ac6815b-image.png')
def lift(x0,y0,x1,y1,th=50,pad=2):
    c=A[y0:y1,x0:x1].copy(); fg=(c.max(2)>=th).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(fg,connectivity=8); big=s[1:,4].max(); k=np.isin(l,[i for i in range(1,n) if s[i,4]>=max(6,big*.012)]).astype(np.uint8)
    k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); inv,li,si,_=cv2.connectedComponentsWithStats(1-k,connectivity=4)
    edge=set(li[0])|set(li[-1])|set(li[:,0])|set(li[:,-1]); edge.discard(0); f=np.where(np.isin(li,list(edge)),0,1).astype(np.uint8); o=cv2.dilate(f,cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3)),iterations=2)
    ys,xs=np.nonzero(o); r=np.dstack([c,o*255])[ys.min():ys.max()+1,xs.min():xs.max()+1]; h,w=r.shape[:2]; S=max(h,w)+pad*2; q=np.zeros((S,S,4),np.uint8); q[(S-h)//2:(S-h)//2+h,(S-w)//2:(S-w)//2+w]=r; return q
def clean(q,m=60):
    n,l,st,_=cv2.connectedComponentsWithStats((q[...,3]>0).astype(np.uint8),connectivity=8); q=q.copy()
    for i in range(1,n):
        if st[i,4]<m: q[l==i]=0
    return q
I={'0':(286,212,374,304),'2':(388,212,476,304),'1':(488,212,576,304),'5':(589,212,680,304),'7':(692,212,782,304),'3':(794,212,878,304),'4':(390,317,474,399),'6':(1121,441,1215,488),'r':(489,317,576,399),'b':(592,317,680,399)}
out={}
for k,b in I.items(): out['i'+k]=lift(*b)
# slot frame, centre cleared
s=A[395:497,987:1091].copy(); a=np.full(s.shape[:2],255,np.uint8); a[11:-11,11:-11]=0; out['slot']=np.dstack([s,a])
# window corner mirrored to all four, edges stretched from its ends
c=A[711:767,1375:1431].copy(); al=np.full((56,56),255,np.uint8); inner=np.zeros((56,56),bool); inner[:43,:43]=True; al[inner&(c.max(2)<62)]=0; al[:37,:8]=0; c4=np.dstack([c,al])
W=np.zeros((124,124,4),np.uint8); W[68:,68:]=c4; eb=c4[:,8:9].copy(); eb[:43]=0; er=c4[0:1].copy(); er[:,:42]=0; W[68:,56:68]=eb; W[56:68,68:]=er; W[68:,:56]=c4[:,::-1]; W[56:68,:56]=er[:,::-1]; W[:56]=W[68:][::-1]
W[56:68,56:68]=0; out['win']=clean(W)
# banner without its word
b=A[24:122,800:934].copy(); al=np.full(b.shape[:2],255,np.uint8); f=(b[...,0].astype(int)>b[...,2]+5)&(b.max(2)<80); n,l,st,_=cv2.connectedComponentsWithStats(f.astype(np.uint8)); 
for i in range(1,n):
    if st[i,4]>25: al[l==i]=0
al[:4]=0
R=np.dstack([b,al]); mid=np.repeat(R[:,:14],2,1); out['ban']=clean(np.hstack([R[:,::-1],mid,R]),400)
out['x']=np.dstack([A[50:109,1360:1420],np.full((59,60),255,np.uint8)])
g=A[16:120,434:550].copy(); m=np.full(g.shape[:2],cv2.GC_BGD,np.uint8); P=np.array([(11,30),(18,18),(62,4),(100,10),(107,40),(106,82),(38,101),(10,88)]); cv2.fillPoly(m,[P],cv2.GC_PR_FGD); m[30:85,22:98]=cv2.GC_FGD
cv2.grabCut(g,m,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK); out['chest']=np.dstack([g,np.where((m==1)|(m==3),255,0).astype(np.uint8)])
out['gold']=lift(1181,707,1221,738,75); t=A[196:236,1050:1098].copy(); t=np.vstack([np.hstack([t,t[:,::-1]]),np.hstack([t,t[:,::-1]])[::-1]]); out['tex']=np.dstack([t,np.full(t.shape[:2],255,np.uint8)])
if __name__=='__main__':
    row=[];
    for k,q in out.items():
        cv2.imwrite(f'ui_{k}.png',q); z=np.zeros((210,q.shape[1]*2+10,3),np.uint8)+np.uint8([110,60,120]); r=cv2.resize(q,None,fx=2,fy=2,interpolation=0)[:200]; a=r[...,3:]/255.; z[:r.shape[0],:r.shape[1]]=(r[...,:3]*a+z[:r.shape[0],:r.shape[1]]*(1-a)); row.append(z)
    n=9; A1=np.hstack(row[:n]); A2=np.hstack(row[n:]); w=max(A1.shape[1],A2.shape[1]); cv2.imwrite('uiall.png',np.vstack([cv2.copyMakeBorder(i,0,0,0,w-i.shape[1],0) for i in (A1,A2)]))
