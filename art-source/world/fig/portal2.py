import numpy as np,cv2
from PIL import Image
W,H,N=96,132,12;rng=np.random.default_rng(3);T=np.zeros((H,W*N,4),np.uint8);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
X=(xx-48)/25;Y=(yy-66)/50;q=np.hypot(X,Y)
pal=np.array([[96,58,18],[150,98,34],[204,148,58],[238,194,100],[252,224,150],[255,242,204],[255,252,240],[255,255,255]],np.float32)
for n in range(N):
    p=2*np.pi*n/N
    # light falling straight down inside a clean oval, soft in the middle
    st=.5+.5*np.sin(xx*.62+1.3*np.sin(xx*.21))*np.cos(xx*.37+p);fl=.5+.5*np.sin(yy*.085-p+xx*.05)
    v=4.1+1.5*np.clip(1-q,0,1)+.75*(st-.5)+.7*(fl-.5)
    rim=np.exp(-((q-.99)/.05)**2);v=v+rim*3.2;inn=np.exp(-((q-.86)/.05)**2);v=v-inn*2.1
    halo=np.clip(1-(q-1)/.2,0,1)**1.6*(.9+.1*np.sin(p));v=np.where(q>1.05,2.2+halo*2.2,v)
    al=np.where(q<=.84,.80,np.where(q<=1.05,1,halo*.62));al=np.where(al<.06,0,al)
    i=np.clip(v+((xx+yy)%2-.5)*.28,0,7).astype(int);T[:,n*W:(n+1)*W]=np.dstack([pal[i],np.round(al*8)/8*255]).astype(np.uint8)
Image.fromarray(T).save('tp.webp',lossless=True,quality=100,method=6);q=Image.fromarray(T[:,:W*4])
c=Image.new('RGB',(W*4,H),'#2c3a26');c.paste(q,(0,0),q);c.resize((W*12,H*3),0).save('/home/claude/z3.png')
