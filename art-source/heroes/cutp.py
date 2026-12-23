import cv2,numpy as np
A=cv2.imread('/mnt/user-data/uploads/1a71c966-1000018949.png');B=cv2.imread('/mnt/user-data/uploads/0cd50ef7-1000018948.png')
ROW=[(0,190),(192,383),(384,574),(574,768)]
def cells(im,r):
    y0,y1=ROW[r]; s=im[y0:y1]; m=(s.max(2)>20).astype(np.uint8); m=cv2.dilate(m,np.ones((5,5),np.uint8)); n,l,st,c=cv2.connectedComponentsWithStats(m); 
    return [(st[i][0],st[i][1]+y0,st[i][2],st[i][3],st[i][4]) for i in sorted(range(1,n),key=lambda i:st[i][0]) if st[i][4]>1500]
if __name__=='__main__':
    for nm,im in(('A',A),('B',B)):
        for r in range(4): print(nm,r,[tuple(int(v) for v in c[:4]) for c in cells(im,r)])
    print(A[5,5],A[380,700],B[100,280])
    for r in range(4):
        y0,y1=ROW[r]; o=np.vstack([A[y0:y1],B[y0:y1]]); o=cv2.convertScaleAbs(o,alpha=1.5,beta=22); cv2.imwrite(f'r{r}.png',cv2.resize(o,None,fx=1.45,fy=1.45,interpolation=cv2.INTER_NEAREST))
