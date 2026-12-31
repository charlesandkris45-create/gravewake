"""The regular enemies' new walks and blows, and Silith's walk: python3 mobs12.py <pack folder> <rife model folder>
Act 1 (mob_act1.js): Skeleton, Bone Scrapper, Red Imp, Venom Spider, Shadow Stalker, walk 16 and blow 21. Act 2 (mob_snow.js): the blows of the Frozen Walker and the Grave Wolf."""
import sys,re,os,json
ARG=sys.argv[:];sys.argv=ARG[:3];from attack12 import *
def clean(x,y,f0,walk):
    so=(solid(x)+solid(y))/2;gh=(ghost(x)+ghost(y))/2;return solid(f0)>=so*(.95 if walk else .92) and ghost(f0)-gh<=so*.10 and pale(f0)<=max(pale(x),pale(y))+.6 and reach(f0)>=min(reach(x),reach(y))*.95
def make(c,rest,old,want,walk,lim=1.2,mir={},even=False):
    """c: the sheet's entry; rest, old: pictures (premade canvases) of his standing and his old move, for size, place and tone"""
    S=Image.open(PACK+'/'+c['file']).convert('RGBA');w,h=c['cell_width'],c['cell_height'];D=[];tone=[];Z=[];Q=[]
    for d in range(8):
        e=mir.get(d,d);v=[np.asarray(S.crop((j*w,e*h,(j+1)*w,(e+1)*h))) for j in range(12)];v=[q[:,::-1] for q in v] if d in mir else v;Q.append(v)
        A0=[np.asarray(q) for q in (old[d] if walk else [rest[d]])];ho=np.median([box(q)[3]-box(q)[1] for q in A0]);hn=np.median([box(q)[3]-box(q)[1] for q in (v if walk else v[:1])]);Z.append(min(1.12,max(.9,ho/hn)))
        q=v[0];o=np.asarray(rest[d]);a,b=o[...,3]>200,q[...,3]>200;tone.append([[o[a][:,j].mean(),o[a][:,j].std(),q[b][:,j].mean(),q[b][:,j].std()] for j in range(3)])
    T=np.array(tone).mean(0);gain=np.clip(T[:,1]/T[:,3],1/lim,lim);bias=T[:,0]-T[:,2]*gain
    if even:gain[:]=gain.mean();bias[:]=(T[:,0]-T[:,2]*gain).mean()
    for d in range(8):
        v=[np.asarray(Image.fromarray(q).resize((round(w*Z[d]),round(h*Z[d])),Image.LANCZOS)) for q in Q[d]];A0=[np.asarray(q) for q in (old[d] if walk else [rest[d]])];B=v if walk else v[:1]
        X=round(np.median([body(q) for q in A0])-np.median([body(q) for q in B]));Y=round(np.median([box(q)[3] for q in A0])-np.median([box(q)[3] for q in B]));R=[]
        for q in v:
            q=q.astype(np.float32).copy();q[...,:3]=np.clip(q[...,:3]*gain+bias,0,255);u=Image.new('RGBA',(W,H));u.paste(Image.fromarray(q.astype(np.uint8)),(X,Y));R.append(pre(u))
        D.append(R)
    G=12 if walk else 11;mv=[np.mean([np.abs(D[d][j]-D[d][(j+1)%12]).mean() for d in range(8)]) for j in range(G)];gaps=set(np.argsort(mv)[G-(want-12):].tolist());F=[];at=[];bad=0
    for j in range(12):
        at.append(j);F.append([D[d][j] for d in range(8)])
        if j in gaps:
            row=[]
            for d in range(8):
                x,y=D[d][j],D[d][(j+1)%12];f0=step(x,y,.5)
                if not clean(x,y,f0,walk):bad+=1;f0=x if walk or j<4 else y
                row.append(f0)
            F.append(row);at.append(j+.5)
    print('  ',c['file'].split('/')[-1],'size',np.round(Z,2),'gain',np.round(gain,2),'frames',len(F),'thrown away',bad,'of',len(gaps)*8);return F,at
def cutout(F,cut):
    rec=[]
    for fr in F:
        L=[]
        for q in fr:
            al=q[...,3:];p=np.dstack([np.clip(np.where(al>0,q[...,:3]/np.maximum(al,1)*255,0),0,255),np.where(q[...,3]<10,0,q[...,3])]).astype(np.uint8);ys,xs=np.where(p[...,3]>12);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
            g=p[y0:y1,x0:x1];kk=(g.shape,g.tobytes());cut.setdefault(kk,g);L.append((kk,int(CX-x0),int(CY-y0)))
        rec.append(L)
    return rec
def sheet(cut,SW,q=84):
    X=Y=hh=0;pos={}
    for k in sorted(cut,key=lambda k:-k[0][0]):
        gh,gw=k[0][:2]
        if X+gw+2>SW:X=0;Y+=hh+2;hh=0
        pos[k]=(X,Y);X+=gw+2;hh=max(hh,gh)
    I=Image.new('RGBA',(SW,Y+hh))
    for k in cut:I.paste(Image.fromarray(cut[k]),pos[k])
    b=io.BytesIO();I.save(b,'WEBP',quality=q,alpha_quality=80,method=6);return I.size,pos,'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
def on(im,r):q=Image.new('RGBA',(W,H));q.paste(im.crop((r[0],r[1],r[0]+r[2],r[1]+r[3])),(CX-r[4],CY-r[5]));return q
def entry(n):return [c for c in MAN if c['file'].endswith(n+'.png')][0]
def act1():
    f=A+'mob_act1.js';s=open(f).read();L0=len(s);IM={k:(b,op(b)) for k,b in re.findall(r'"(\w+)": "data:image/\w+;base64,([A-Za-z0-9+/=]+)"',s)};i=re.search(r'\{"\w+_idle":',s).start();G,n=json.JSONDecoder().raw_decode(s[i:]);WP={}
    for k,N in dict(walker='Skeleton',scrapper='Bone_Scrapper',cimp='Red_Imp',crawler='Venom_Spider',stalker='Shadow_Stalker').items():
        im=IM[k][1];rest=[on(im,G[k+'_idle'][0][d]) for d in range(8)];cut={};R={}
        for a in('idle','die'):R[a]=cutout([[pre(on(im,r)) for r in fr] for fr in G[k+'_'+a]],cut)
        F,WP[k]=make(entry(f'Act1_{N}_walk'),rest,[[on(im,fr[d]) for fr in G[k+'_walk']] for d in range(8)],16,True);R['walk']=cutout(F,cut)
        F,AT=make(entry(f'Act1_{N}_attack'),rest,None,21,False);R['atk']=cutout(F,cut);WP[k+'_b']=AT
        SW=1024 if sum(v.shape[0]*v.shape[1] for v in cut.values())<1.9e6 else 2048;size,pos,u=sheet(cut,SW)
        for a in R:G[k+'_'+a]=[[[*pos[q],q[0][1],q[0][0],x,y] for q,x,y in v] for v in R[a]]
        s=s.replace(IM[k][0],u.split(',')[1],1);print('  ',k,size)
    i=re.search(r'\{"\w+_idle":',s).start();_,n=json.JSONDecoder().raw_decode(s[i:]);s=s[:i]+json.dumps(G,separators=(',',':'))+s[i+n:]
    a=s.index('/* when each of the six drawings');b=s.index('const m0=minion',a)
    s=s[:a]+'''/* where each picture lies among the twelve drawings of a step and of a blow. The weapon is at its highest at .3 of a blow and lands at .5, as ever */
const WP='''+json.dumps(WP,separators=(',',':'))+''',pick=(L,v)=>{let i=L.length-1;while(i&&L[i]>v+1e-6)i--;return i},blow=(k,u)=>pick(WP[k+'_b'],u<.3?u/.3*4:u<.5?4+(u-.3)*20:Math.min(11,8+(u-.5)*6.4));
'''+s[b:]
    for a,b in(("fill(W[Math.floor((e.gone||0)/(ht*MOBSTEP[k])*2)%16])","fill(W[pick(WP[k],(e.gone||0)/(ht*MOBSTEP[k])%8*1.5)])"),("[blow(1-Math.min(1,e.atk/.4))]","[blow(k,1-Math.min(1,e.atk/.4))]")):assert s.count(a)==1,a;s=s.replace(a,b)
    open(f,'w').write(s);print('  mob_act1',L0//1024,'->',len(s)//1024,'KB')
def snow():
    s=open(A+'act2.js').read();im=op(re.search(r'"mob2": ?"data:image/\w+;base64,([A-Za-z0-9+/=]+)"',s)[1]);get=lambda n:json.JSONDecoder().raw_decode(s[s.index('"%s":'%n)+len(n)+3:])[0];cut={};R={};AT={}
    for k,N in dict(walker='Frozen_Walker',crawler='Grave_Wolf').items():
        rest=[on(im,get(k+'_idle')[0][d]) for d in range(8)];F,AT[k]=make(entry(f'Act2_Snow_{N}_attack'),rest,None,21,False,1.6);R[k]=cutout(F,cut)
    size,pos,u=sheet(cut,2048);G={k:[[[*pos[q],q[0][1],q[0][0],x,y] for q,x,y in v] for v in R[k]] for k in R}
    t='''/* THE FROZEN WALKER AND THE GRAVE WOLF of Act 2: 21 pictures for a blow (art-source/bosses/mobs12.py). Damage, reach and timing are unchanged */
(()=>{const A=@A@,AT=@T@,im=new Image();im.onload=async()=>{let I=im,D=halfDark(im);try{I=await createImageBitmap(im);D=await createImageBitmap(D)}catch(e){}
const pick=(L,v)=>{let i=L.length-1;while(i&&L[i]>v+1e-6)i--;return i};FGI.snow12=I;FGD.snow12=D;
const m0=minion;minion=function(e,X,Y,ht,...z){const k=e.type;if(!MOBN||!A2.ok||FG.mob!==A2.mob||!A[k]||!(e.atk>0)||e.frz>0||!FG.mob[k+'_atk'])return m0(e,X,Y,ht,...z);const u=1-Math.min(1,e.atk/.4),v=u<.3?u/.3*4:u<.5?4+(u-.3)*(k=='crawler'?15:20):Math.min(11,(k=='crawler'?7:8)+(u-.5)*7);
if(!MOBPX[k])MOBPX[k]=FG.mob[k+'_idle'][0][1][3];const F=FG.mob,o=F[k+'_atk'],i=FGI.mob,d=FGD.mob;F[k+'_atk']=Array(3).fill(A[k][pick(AT[k],v)]);FGI.mob=I;FGD.mob=D;try{return m0(e,X,Y,ht,...z)}finally{F[k+'_atk']=o;FGI.mob=i;FGD.mob=d}}};im.src='@I@'})();
'''.replace('@A@',json.dumps(G,separators=(',',':'))).replace('@T@',json.dumps(AT)).replace('@I@',u)
    open(A+'mob_snow.js','w').write(t);print('  mob_snow',size,len(t)//1024,'KB')
def bosswalk(K,NM,mir={},even=False):
    f=A+f'boss_{K}.js';s=open(f).read();L0=len(s);pg=re.findall(r'"(data:image/\w+;base64,[A-Za-z0-9+/=]+)"',s);P=[op(p.split(',')[1]) for p in pg];i=re.search(r'\{"\w+_idle":',s).start();G,n=json.JSONDecoder().raw_decode(s[i:])
    rest=[on(P[r[6]],r) for r in G[K+'_idle'][0]];F,at=make(entry(NM+'_walk'),rest,[[on(P[fr[d][6]],fr[d]) for fr in G[K+'_walk']] for d in range(8)],16,True,1.2,mir,even);cut={};R=cutout(F,cut)
    use={r[6] for v in G[K+'_walk'] for r in v};keep=[p for p in range(len(pg)) if p not in use];ren={p:j for j,p in enumerate(keep)};nw=[pg[p] for p in keep]
    for a in G:
        if a!=K+'_walk':G[a]=[[[*r[:6],ren[r[6]]] for r in v] for v in G[a]]
    X=Y=hh=0;C=[{}];pos={}
    for k in sorted(cut,key=lambda k:-k[0][0]):
        gh,gw=k[0][:2]
        if X+gw+2>2048:X=0;Y+=hh+2;hh=0
        if Y+gh>2048:C.append({});X=Y=hh=0
        C[-1][k]=cut[k];X+=gw+2;hh=max(hh,gh)
    for c in C:
        _,q,u=sheet(c,2048,82);pos.update({k:(*v,len(nw)) for k,v in q.items()});nw.append(u)
    G[K+'_walk']=[[[*pos[q][:2],q[0][1],q[0][0],x,y,pos[q][2]] for q,x,y in v] for v in R];t=s[i+n:];q0=t.index('[',t.index('PAGES('));t=t[:q0]+json.dumps(nw)+t[t.index('],p=>')+1:]
    a="L.walk[(e.dash||m&&m.t>=m.w?Math.floor(t/55*W/8):Math.floor((e.gone||0)/(ht*B3ST[K])*W/8))%W]";assert t.count(a)==1
    t=t.replace(a,"L.walk[(v=>{let i=15;while(i&&WP[i]>v+1e-6)i--;return i})(((e.dash||m&&m.t>=m.w?t/55:(e.gone||0)/(ht*B3ST[K]))%8)*1.5)]").replace('im.onload=()=>{const L={};','const WP='+json.dumps(at)+';/* where each walking picture lies among the twelve drawings */\nim.onload=()=>{const L={};',1)
    open(f,'w').write(s[:i]+json.dumps(G,separators=(',',':'))+t);print('  ',K,'walk',L0//1024,'->',len(s[:i]+t)//1024,'KB +map')
if __name__=='__main__':
    act1();snow();bosswalk('silith','Queen_Silith')
    # Malgrim holds the lantern in the hand towards us when he faces right; the two sheets that swap his hands are taken from the other side
    bosswalk('sexton','Malgrim',{1:7,2:6},True)
