import cv2,numpy as np,json
# the corrected Barbarian and Paladin, and the Necromancer and Sorcerer of the first pack
P={'bar':'/home/claude/in/Gravewake_Armored_Run_Correction/','pal':'/home/claude/in/Gravewake_Armored_Run_Correction/','nec':'/home/claude/in/run_pack/','sor':'/home/claude/in/run_pack/'}
D={'bar':'Barbarian','pal':'Paladin','nec':'Necromancer','sor':'Sorcerer'};GY=310   # the row his feet stand on
def load(n,k):
    d=D[n];p=P[n]+d+('/with_weapon/%s_run'%d if k else '/empty_hands/%s_empty_hands_run'%d)
    M=json.load(open(p+'.json'));return cv2.imread(p+'.png',-1),M['cell_width'],M['cell_height'],M['anchor']['x'],M['anchor']['y']
def cell(S,r,f):
    I,w,h,ax,ay=S;o=np.zeros((360,420,4),np.uint8);c=I[r*h:(r+1)*h,f*w:(f+1)*w];X,Y=210-ax,GY-ay
    ys=slice(max(0,-Y),min(h,360-Y));xs=slice(max(0,-X),min(w,420-X));o[ys.start+Y:ys.stop+Y,xs.start+X:xs.stop+X]=c[ys,xs];return o
def strip(c):   # the drawn-on dark outline is one flat colour; the game puts its own on
    o=c.copy();a=c[...,3];flat=(np.abs(c[...,:3].astype(int)-[10,8,8]).max(2)<=3)|(np.abs(c[...,:3].astype(int)-[8,8,10]).max(2)<=3)
    out=a<8;k=np.ones((3,3),np.uint8)
    for _ in range(8):
        g=(cv2.dilate(out.astype(np.uint8),k)>0)&(flat|(a<120))&~out
        if not g.any():break
        out|=g
    o[out]=0;return o
