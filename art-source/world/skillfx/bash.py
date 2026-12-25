# the paladin's shield bash, three frames from sixteen sides, off the same figure as the rest of him.   K9=<compiled k.c> OUT=<folder> python bash.py [test]
import os,sys,json,re
h=os.path.dirname(os.path.abspath(__file__));exec(open(h+'/../fig/r.py').read().split('if __name__')[0].replace("'/home/claude/fig/k'","os.environ['K9']"))
from PIL import Image
OUT=os.environ['OUT']+'/'
B=[pose(bob=-.045,lean=-7,twist=40,hl=-14,hr=22,kl=14,kr=24,srp=-10,srr=26,er=50,wp=40,wy=10,slp=18,slr=4,el=104,sw=.3,fl=.4),
   pose(bob=-.085,lean=24,twist=-42,hl=40,hr=-28,kl=40,kr=6,srp=-44,srr=30,er=36,wp=20,wy=0,slp=84,slr=-14,el=26,sw=-.3,fl=1.6),
   pose(bob=-.06,lean=15,twist=-26,hl=30,hr=-18,kl=28,srp=-24,srr=24,er=40,wp=30,wy=10,slp=62,slr=-4,el=52,sw=.1,fl=2.6)]
if len(sys.argv)>1:
    o=Image.new('RGBA',(8*150,3*150),(60,60,66,255));F=many([(q,d*45) for q in B for d in range(8)])
    for k,f in enumerate(F):f=Image.fromarray(f);o.paste(f,((k%8)*150-13,(k//8)*150-16),f)
    o.save(OUT+'bash_test.png')
else:
    F=many([(q,d*22.5) for q in B for d in range(16)])
    for k,f in enumerate(F):Image.fromarray(f).save(OUT+f'b_{k//16}_{k%16:02d}.png')
