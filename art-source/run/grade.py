# The sheets were taken from the game with its warm light and the shade at the feet already on them. The game lays both on again,
# so here they are taken off: v = F(c) * HAM * G(y)  ->  c
import numpy as np
c=np.arange(256)/255.;F=.25*c+.75*np.where(c<=.5,c-(1-2*c)*c*(1-c),c+(2*c-1)*(np.sqrt(c)-c))
HAM=np.array([.877,.932,.963]);LO=np.array([0x98,0x9c,0xa0])/255.   # blue, green, red
def ungrade(p,y1=270):
    o=p.copy();y=np.arange(p.shape[0])[:,None,None];t=np.clip((y-(y1-90))/94.,0,1);g=HAM*(1-t+t*LO)
    o[...,:3]=np.round(np.interp(np.clip(p[...,:3]/255./g,0,1),F,c)*255);return o
