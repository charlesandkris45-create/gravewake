# 2. twice the size, drawn clean instead of in blocks
import ncnn,numpy as np,cv2,time,sys,os
M='/home/claude/work/grave/m/models/'
def net(n):
    N=ncnn.Net();N.opt.num_threads=2;N.load_param(M+n+'.param');N.load_model(M+n+'.bin');return N
def run(N,rgb,sc,T=209):
    H,W=rgb.shape[:2];out=np.zeros((H*2,W*2,3),np.uint8);b=cv2.copyMakeBorder(rgb,8,8+T,8,8+T,cv2.BORDER_REPLICATE)
    for y in range(0,H,T):
        for x in range(0,W,T):
            h,w=min(T,H-y),min(T,W-x);p=b[y:y+h+16,x:x+w+16].copy(order='C');m=ncnn.Mat.from_pixels(p,ncnn.Mat.PixelType.PIXEL_RGB,p.shape[1],p.shape[0]);m.substract_mean_normalize([],[1/255.]*3);e=N.create_extractor();e.input('data',m);_,o=e.extract('output');o=(np.clip(np.array(o).transpose(1,2,0),0,1)*255).astype(np.uint8);k=8*sc;o=o[k:-k,k:-k];out[y*2:(y+h)*2,x*2:(x+w)*2]=o if sc==2 else cv2.resize(o,(w*2,h*2),interpolation=cv2.INTER_AREA)
    return out
