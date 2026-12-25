# the five monsters as each land made them: crystal (1), fire (2), the abyss (3), hell (4).  K9=path to k  python3 packacts.py look | crys | burn | void | hell
import os,sys
os.environ.setdefault('K9','./k');here=os.path.dirname(os.path.abspath(__file__));_a=sys.argv;sys.argv=['x','none'];_s=open(here+'/packnorth.py').read();exec(_s[:_s.index("if 'look' in")]);sys.argv=_a
N=[('walker',20),('scrapper',21),('cimp',22),('crawler',23),('stalker',24)];TH=dict(crys=1,burn=2,void=3,hell=4)
if 'look' in sys.argv:
    J=[(MOB[n][1][a][i],y,22,1000+100*t+k,230,230,68,3) for t in(1,2,3,4) for n,k in N for a,i,y in(('idle',0,30),('atk',1,320))];F=_m(J);o=Image.new('RGB',(2300,920),(58,56,60))
    for j,f in enumerate(F):im=Image.fromarray(f);o.paste(im,((j%10)*230,(j//10)*230),im)
    o.save(os.environ.get('OUT','/tmp')+'/acts.png')
for t in TH:
    if t in sys.argv:go([(n,1000+100*TH[t]+k,MOB[n][1]) for n,k in N],'mob_'+t,240,68,2,1.8 if t=='burn' else 1.3,84)
