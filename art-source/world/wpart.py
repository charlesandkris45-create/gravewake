from world import *
from pack import pack
def way(on):
    s=S(84,58)
    m=s.ell(41,38,39,17);solid(s,m,STONE,2.6,1,.3,1);t=s.ell(41,33,37,16);solid(s,t,STONE,4.2,2,.35,1.1);engr(s,s.ell(41,33,30,12.4)&~s.ell(41,33,28.4,11.4))
    for i in range(8):
        a=i*.785;engr(s,s.line([(41+30*math.cos(a),33+12.4*math.sin(a)),(41+36*math.cos(a),33+15.4*math.sin(a))]))
    c=s.ell(41,33,19,8)&~s.ell(41,33,16.5,6.6);d=s.poly([(41,27.5),(52,33),(41,38.5),(30,33)])&~s.poly([(41,30),(47,33),(41,36),(35,33)])
    for q in(c,d):
        if on:s.put(q,3.8,BLU)
        else:s.dark(q,.45)
    if on:s.put(s.ell(41,33,2.6,1.6),5,BLU)
    for x,h in((8,26),(74,26),(24,14),(58,14)):
        y=33 if x in(8,74) else 23;r=s.poly([(x-4,y),(x-3,y-h+4),(x,y-h),(x+3,y-h+4),(x+4,y)]);solid(s,r,STONE,3.9,x,.3,1.1)
        if on:s.put(s.rect(x,y-h+7,1,max(4,h-14)),4.2,BLU)
    s.outline();return s.shadow(43,51,40,6)
def sign():
    s=S(62,70);m=s.poly([(28,10),(34,9),(35,64),(28,64)]);solid(s,m,WOOD,3.3,1,.5,1)
    for y,p in((14,[(8,14),(46,12),(56,19),(46,26),(8,26)]),(31,[(14,32),(50,31),(58,37),(50,43),(14,43)])):b=s.poly(p);solid(s,b,WOOD,4,y,.5,1.2);[s.dark(s.rect(q,y+5,5,1)|s.rect(q,y+8,4,1),.45) for q in(16,24,32)]
    s.outline();return s.shadow(32,65,11,3)
G={}
for k,f in(('wp0',lambda:way(0)),('wp1',lambda:way(1)),('sgn',sign)):G[k]=dict(s=f(),name=k,g='g')
pack(G,list(G),'sheet_way',200)
