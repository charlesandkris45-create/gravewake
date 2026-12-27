import json,sys,math
mode=sys.argv[1];J=[]
for e in 'fil':
    for d in range(8):
        for f in range(16):
            if mode=='test' and not((f==0 and d in(0,1,2,4)) or (d==1 and f in(13,15))):continue
            t=f/12 if f<12 else [.1,.25,.4,.55][f-12]; a=0 if f<12 else [-.55,-.8,1.,.55][f-12]
            J.append(dict(el=e,W=1152,Hh=1152,game=1,rot=d*math.pi/4,time=t,atk=a,out=f'fr/{e}_{f:02d}_{d}.png'))
a,b=int(sys.argv[2]),int(sys.argv[3]);print(json.dumps(J[a::b]))
