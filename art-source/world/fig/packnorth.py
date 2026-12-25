# who walks the frozen road: Hroth (96), the pack mother (99), the frozen abbot (27 gone cold), wolves (97) and the frosted dead.
# +300 is snow lying on them.  K9=path to k  python3 packnorth.py boss|mini|mob|look
import os,sys
os.environ.setdefault('K9','./k');here=os.path.dirname(os.path.abspath(__file__));_s=open(here+'/packsex.py').read();exec(_s[:_s.index('import sys\nif')])
_r=open(here+'/r10.py').read();exec(_r[_r.index('from math'):].split('from PIL')[0]);_m=many;SEX=None
def be(**k):d=pose(lean=0,twist=0,srp=0,head=0,spread=3,sw=0,bob=0,root=0,fl=0);d.update(k);return d
def beast(h):return dict(idle=[be(fl=1.57*i,bob=-.012*(i%2),head=4*(i in(1,2)),twist=5*(i-1.5),sw=.03,spread=3+4*(i%2)) for i in range(4)],
 walk=[be(sw=1,fl=2*pi*i/8,bob=-.03*abs(sin(2*pi*i/8)),lean=2.5*sin(4*pi*i/8),head=-4*sin(4*pi*i/8),spread=5) for i in range(8)],
 atk=[be(lean=-26,srp=58,head=-16,spread=36,bob=.13*h,fl=.6),be(lean=13,srp=-14,head=10,spread=30,bob=-.06*h,fl=1.6),be(lean=15,srp=-22,head=20,spread=8,bob=-.1*h,twist=16,fl=2.2)],
 call=[be(lean=-7,head=-52,spread=34,bob=.02,fl=1.2)],die=[be(lean=10,root=34,bob=-.24*h,spread=26,head=14,fl=.4),be(root=84,bob=-.6*h,spread=16,head=24,fl=1.4)])
def go(L,name,W,Z,SS,gam,q=84):
    J=[];T=[]
    for n,k,Q in L:
        for a,P in Q.items():
            for i,p in enumerate(P):
                for d in range(8):J.append((p,d*45,22,k,W,W,Z,SS));T.append((n+'_'+a,i,d))
    sheet(J,T,W,W,2048,gam,name,q)
WOLF={a:v[::1] for a,v in beast(.6).items() if a!='call'};WOLF['idle']=WOLF['idle'][:2]
if 'look' in sys.argv:
    J=[(q,y,22,k,z*4,z*4,z,2) for k,z,B in((396,96,beast(1)),(399,76,beast(.86)),(397,68,WOLF)) for q in(B['idle'][0],B['atk'][0],B['atk'][1],B['die'][0],B['die'][1]) for y in(60,)]+[(MINI['herald'][1]['idle'][0],30,22,327,300,300,76,2),(MOB['walker'][1]['idle'][0],30,22,320,300,300,68,2),(MOB['stalker'][1]['idle'][0],30,22,324,300,300,68,2)]
    F=_m(J);o=Image.new('RGB',(1920,1300),(60,64,78));x=y=h=0
    for f in F:
        if x+f.shape[1]>1920:x=0;y+=h;h=0
        im=Image.fromarray(f);o.paste(im,(x,y),im);x+=f.shape[1];h=max(h,f.shape[0])
    o.save(os.environ.get('OUT','/tmp')+'/north_who.png')
if 'boss' in sys.argv:go([('hroth',396,beast(1))],'g_hroth',460,92,2,1.25,82)
if 'mini' in sys.argv:go([('mother',399,beast(.86)),('abbot',327,MINI['herald'][1])],'mini2',330,76,2,1.35)
if 'mob' in sys.argv:go([('walker',320,MOB['walker'][1]),('scrapper',321,MOB['scrapper'][1]),('cimp',322,MOB['cimp'][1]),('crawler',397,WOLF),('stalker',324,MOB['stalker'][1])],'mob2',240,68,2,1.25,86)
