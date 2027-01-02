# rebuilds app/src/main/assets/index.html from the sources in this folder. Safe to run again and again. act2data.py makes act2.js
import os,json,base64
import subprocess,re
import os
R=os.path.dirname(os.path.abspath(__file__))+'/../../';f=R+'app/src/main/assets/index.html';s=open(f).read()
# ---- build 152: less lag (the new ways of drawing are in b89.js) ----
LAG152=(
 # the drawing surface is set to whole dots. With a part of a dot it never matched, and the whole screen was made anew every frame
 ("if(cv.width!=w*d){cv.width=w*d}if(cv.height!=h*d)cv.height=h*d;","{const a=Math.round(w*d),b=Math.round(h*d);if(cv.width!=a)cv.width=a;if(cv.height!=b)cv.height=b}",1),
 ("if(cv.width!=w*d)cv.width=w*d;if(cv.height!=h*d)cv.height=h*d;","{const a=Math.round(w*d),b=Math.round(h*d);if(cv.width!=a)cv.width=a;if(cv.height!=b)cv.height=b}/*t*/",None),
 ("cv.width==innerWidth*DPR()","cv.width==Math.round(innerWidth*DPR())",None),
 ("const glowAt=(X,Y,r,c,al)=>{","const glowAt=(X,Y,r,c,al)=>{if(c[0]=='#'&&c.length==7&&window.LAGOK)return glowSpr(X,Y,r,c,al);",1),
 ("function icicle(l){","function icicle(l){if(window.ICI)return ICI(l);",1),
 ("for(const f of fx){x.strokeStyle=x.fillStyle=f.c;if(f.vx!=null)mote(f);else if","drawMotes();numCount();for(const f of fx){if(f.vx!=null)continue;x.strokeStyle=x.fillStyle=f.c;if",1),
 ("x.strokeText(f.txt,f.x,Y);x.fillText(f.txt,f.x,Y)}else{x.beginPath()","if(!drawNum(f,f.x,Y)){x.strokeText(f.txt,f.x,Y);x.fillText(f.txt,f.x,Y)}}else{x.beginPath()",1),
 ("whitePart(FGI.mob,r),0,0,r[2],r[3]","...silOf('mob',FGI.mob,r,'#fff4e0')",1),
 ("whitePart(im,r),0,0,r[2],r[3]","...silOf(n,im,r,'#fff4e0')",2),
 ("D(b3Tint(n,r,'#fff4e0'),0,0)","x.drawImage(...silOf(n,im,r,'#fff4e0'),-r[4]*s,-r[5]*s,r[2]*s,r[3]*s)",1),
 ("x.drawImage(b3Tint(n,r,'#05030a'),0,0,r[2],r[3],","x.drawImage(...silOf(n,im,r,'#05030a'),",1),
 # when a phone cannot keep up, give way sooner and a little further
 ("DCAP>1.5&&(devicePixelRatio||1)>1.5&&d<400","DCAP>1.25&&(devicePixelRatio||1)>1.25&&d<400",1),
 ("if(n>=120){if(slow>36){if(++SLOWN>=2)DCAP=DCAP>1.75?1.75:1.5}","if(n>=70){if(slow>22){if(++SLOWN>=2){DCAP=DCAP>1.6?1.6:DCAP>1.4?1.4:1.25;SLOWN=0}}",1),
 # a whole town drawn with the dearest kind of smoothing, and it showed no difference
 ("if(HTN){x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high'}","if(HTN){x.imageSmoothingEnabled=true;x.imageSmoothingQuality='low'}",1),
 ("FGD[n]=c.dark;x.imageSmoothingEnabled=true;x.imageSmoothingQuality='high';try","FGD[n]=c.dark;x.imageSmoothingEnabled=true;x.imageSmoothingQuality='low';try",1),
 # build 156: the five new ones can be asked for by name in the Test menu, and whoever is asked for is who comes
 ("const BW={hulk:11,golem:22,imp:22,ash:25,hound:25,","const BW={hulk:11,golem:22,imp:22,ash:25,hound:25,reaper:22,ember:22,widow:23,slave:26,slag:27,",1),
 ("add1(bstTurn(e,k),BW[k])","add1((window.BSTASK=1,e=>{window.BSTASK=0;return e})(bstTurn(e,k)),BW[k])",1),
 # somebody drawn in the very moment the pictures change hands: take the first one
 ("const r=L[i][sideOf(e.hd??1.57,8)],s=mobScale(k,ht)","const r=(L[i]||L[0])[sideOf(e.hd??1.57,8)],s=mobScale(k,ht)",1),
)
# this file works on the page it made last time, so its own changes come off first
for a,b,n in LAG152[::-1]:s=s.replace(b,a)
s=s.replace('x.drawImage(whitePart(FGI.mob,r),0,0,r[2],r[3],px-r[4]*s','x.drawImage(whiteOf(FGI.mob),r[0],r[1],r[2],r[3],px-r[4]*s')
# the new Act 1 maps (lr.js, lrkit.js) and the text changes they need: taken out first, put back last
import sys as _s
for _d in(R+'art-source/world','/home/claude/work'):_s.path.insert(0,_d)
from lrpatch import P as LRP
LRT=('</script></body></html>','</script>\n<script src="lrkit.js" onerror="LRNO=1"></script>\n<script src="hallkit.js" onerror="LRNO=1"></script>\n<script src="lr.js" onerror="LRBOOT()"></script></body></html>')
s=re.sub(r'\n<script>/\*FEEL\*/.*?/\*FEELEND\*/</script>','',s,flags=re.S)
s=re.sub(r'\n<script>/\*GEAR\*/.*?/\*GEAREND\*/</script>','',s,flags=re.S)
s=re.sub(r'\n<script>/\*GATE\*/.*?/\*GATEEND\*/</script>','',s,flags=re.S)
s=re.sub(r'\n<script>/\*BARB\*/.*?/\*BARBEND\*/</script>','',s,flags=re.S)
s=re.sub(r'\n(<script src="sk(bar|pal|nec|sor).js"></script>)+','',s)
s=re.sub(r'<script>/\*BMP\*/.*?/\*BMPEND\*/</script>\n','',s,flags=re.S)
for a,b in[LRT]+LRP[::-1]:s=s.replace(b,a)
# three big sheets live in sheets.js so the page itself stays small; they are put back in here while it is being worked on
XJ=R+'app/src/main/assets/sheets.js'
if os.path.exists(XJ):
    for k,v in json.loads(open(XJ).read()[8:-1]).items():s=s.replace("FGI."+k+"=new Image();","FGI."+k+"=IM('"+v+"');")
import re as _q
s=_q.sub(r'\n*/\*B(48|49|50|51|52|53|54|55|56|57|58|59|60|61|62|63|64|65|66|67|68|69|70|71|72|73|74|75|76)START\*/.*?/\*B\1END\*/\n*','\n',s,flags=_q.S)
A='\n/*B48START*/\n';Z='\n/*B48END*/\n'
if A in s:s=s[:s.index(A)]+s[s.index(Z)+len(Z):]
d=subprocess.check_output(['python3',R+'art-source/world/b48data.py']).decode();e='</script></body></html>';i=s.rindex(e)
s=s[:i].rstrip('\n')+A+d+open(R+'art-source/world/b48.js').read()+Z+s[i:]
a="WPW[OLDWP.indexOf(w)]"
if a in s:
    assert s.count(a)==1;s=s.replace(a,"[5,10,14,19,24,28,35,42,47][OLDWP.indexOf(w)]");j=R+'art-source/world/journey.js';t=open(j).read()
    if a in t:open(j,'w').write(t.replace(a,"[5,10,14,19,24,28,35,42,47][OLDWP.indexOf(w)]"))
s=s.replace("const BUILD='47 (APK 40)'","const BUILD='48 (APK 41)'");open(f,'w').write(s);print(len(s)/1e6)
A='\n/*B49START*/\n';Z='\n/*B49END*/\n';s=open(f).read()
if A in s:s=s[:s.index(A)]+s[s.index(Z)+len(Z):]
def ed(a,b,src=None):
    global s
    if b in s or(a not in s and 'LASTW=6' in s):pass
    else:assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
    if src and False:
        p=R+'art-source/world/'+src;t=open(p).read()
        if a in t:open(p,'w').write(t.replace(a,b))
ed("w>=LASTW?'The Gate of Hell'","w>=LASTW?'The Last Grave'",'journey.js')
ed("walkHome('The town is safe. For now.')","walkHome('Malgrim is dead. Father Aldous is waiting.')",'journey.js')
ed("say(wave==LASTW?'It is over. Walk out, the town is safe':'The way on is open')","say(wave==LASTW?'The digging has stopped':'The way on is open')",'journey.js')
ed("return fin()?FINAL:m==15","return fin()?TESTB||FINAL:m==15");ed("const FINAL='waker';","const FINAL='waker';let TESTB='';")
ed("add('Final boss: '+NAMES[FINAL]+'',()=>enter(76,true))","add('Act One boss: '+NAMES.sexton,()=>{TESTB='sexton';try{enter(76,true)}finally{TESTB=''}});add('The Gravewaker (saved for the last act)',()=>{TESTB='';enter(76,true)})")
ed("Math.min(1,(p.lv-5)/30)))*RESF(),p.hp-1)","Math.min(1,(p.lv-5)/30)))*RESF()*(p.gift?.ven?.5:1),p.hp-1)",'b43.js')
ed("waker:e.wph==2?['weak',.6]","sexton:['weak',.5],waker:e.wph==2?['weak',.6]",'b43.js')
import re as _r,base64
for k in('roar','iron','howl','blood','horn'):s,n=_r.subn(r"(const SHOUT=\{[^}]*?\b"+k+r":')[A-Za-z0-9+/=]*'",lambda m:m[1]+base64.b64encode(open(R+f'art-source/shouts/{k}.mp3','rb').read()).decode()+"'",s,count=1);assert n==1
s=s.replace("const BUILD='48 (APK 41)'","const BUILD='49 (APK 42)'")
d=subprocess.check_output(['python3',R+'art-source/world/b49data.py']).decode();i=s.rindex(e)
s=s[:i].rstrip('\n')+A+d+open(R+'art-source/world/b49.js').read()+Z+s[i:];open(f,'w').write(s);print(len(s)/1e6)

import base64 as _b
TW=R+'art-source/world/fig/town.webp'
s,n=_r.subn(r"\bTOWN=IM\('data:image/\w+;base64,[A-Za-z0-9+/=]+'\)",lambda m:"TOWN=IM('data:image/webp;base64,"+_b.b64encode(open(TW,'rb').read()).decode()+"')",s,count=1);assert n==1
s=s.replace("x.drawImage(TOWN,0,0,1536,1024)","x.drawImage(TOWN,0,0,TWN,1024)")
for a in("Math.max(.6,w/1536,h/1024)","w/z,1536)","vw,1536)"):s=s.replace(a,a.replace('1536','TWN'))
if 'const TWN=' not in s:s=s.replace("const TOWN=IM(","const TWN=2048,TOWN=IM(",1)
def rs(a,b,n=None):
    global s
    if b in s and a in b:return
    if a not in s:
        if b in s or'LASTW=6' in s:return
        raise Exception('missing '+a)
    assert n is None or s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
rs("[1244,652,14],[1402,703,14]","[1505,803,6]");rs("glowAt(1343,640,86,'#5ad0a0',.2+.04*Math.sin(performance.now()/900));for(let i=0;i<7;i++){","for(let i=0;i<0;i++){")
rs("x.strokeText('To the Gloomwood',1343,476);x.fillText('To the Gloomwood',1343,476)","")
rs("FL?'Floor '+FL.no:'Wave '+wave;const need","FL?'Floor '+FL.no:practice?'Test fight':zoneN(wave);const need")
rs("areaTitle(w)+', wave '+w","zoneN(w)");rs("areaTitle(wave)+', wave '+wave","zoneN(wave)");rs("ACTS[act].n+', wave '+wave","zoneN(wave)")
rs("`${areaTitle(wave)}, wave ${wave}. Your gear","`${zoneN(wave)}, in ${areaTitle(wave).replace('The ','the ')}. Your gear")
rs("'floor '+FL.no:'wave '+wave;","'floor '+FL.no:zoneN(wave).replace('The ','the ');");rs("You died on ${where}","You died ${FL?'on':'at'} ${where}")
rs("`<p>Best wave cleared: ${p.best}</p>`","`<p>Furthest place cleared: ${zoneN(p.best)}</p>`");rs("`<br>Wave ${d.best} cleared`","`<br>Cleared ${zoneN(d.best)}`")
rs("Clear 10 waves or rooms","Clear 10 places")
rs("`Travel to wave ${p.best+1}`:'Bank wave 5 to wake it'","`Travel to ${zoneN(p.best+1)}`:'Beat the first boss to wake it'")
rs("'Start at wave '+w","'Start at '+zoneN(w)");rs("<b>Continue at wave ${p.best+1}</b>","<b>Continue at ${zoneN(p.best+1)}</b>");rs("'Enter dungeon at wave 1'","'Start at the beginning'");rs("`Explore a floor at wave ${p.best+1} strength`","`Explore a floor as hard as ${zoneN(p.best+1)}`");rs("'<b>Test a wave</b>: walk any area, up to the final boss'","'<b>Test a place</b>: walk any area, up to the last boss'")
rs("shop('Test a wave','Walk the real map of that wave with your own hero.","shop('Test a place','Walk the real map of any place with your own hero.");rs("b.textContent='Wave '+w;","b.textContent=zoneN(w);");rs("""'<b style="font-size:16px">Wave '+w+'</b>""","""'<b style="font-size:16px">'+zoneN(w)+'</b>""");rs("Last wave before a new area.","Last place before a new area.");rs("h('Any other wave')","h('Anywhere else')")
rs("Practice fight. Mini bosses are at wave 5 strength, big bosses at wave 15.","Practice fight.")
s,n=_r.subn(r"'Each act is 15 waves: .*?(?='(,|\)))",lambda m:"'Mini bosses wait half way through an area, and a great boss closes it. Beat him and the way on opens.",s,count=1)
rs("areaTitle(wave+1)==areaTitle(wave)?'Onward':'To '+areaTitle(wave+1).replace('The ','the ')","'To '+(areaTitle(wave+1)==areaTitle(wave)?zoneN(wave+1):areaTitle(wave+1)).replace('The ','the ')")
rs("areaTitle(wave-1)==areaTitle(wave)?'Back':'Back to '+areaTitle(wave-1).replace('The ','the ')","'Back to '+zoneN(wave-1).replace('The ','the ')")
rs("Mini boss: ':'Boss: '","Mini boss: ':'Boss: '")
A='\n/*B50START*/\n';Z='\n/*B50END*/\n';d=subprocess.check_output(['python3',R+'art-source/world/b50data.py']).decode();i=s.rindex(e)
s=s[:i].rstrip('\n')+A+d+open(R+'art-source/world/b50.js').read()+Z+s[i:]
s=s.replace("const BUILD='49 (APK 42)'","const BUILD='50 (APK 43)'")
open(f,'w').write(s);print('b50',len(s)/1e6)
# ---- build 51
s=_r.sub(r"(wave==60\|\|)(?:wave==60\|\|)+",r"\1",s)
s=_r.sub(r"(?:\(TNOW\?LIVE\.get\(49\)\|\|makeZone\(49\):)+LIVE\.get\(1\)\|\|makeZone\(1\)\)+,6\)","(TNOW?LIVE.get(49)||makeZone(49):LIVE.get(1)||makeZone(1)),6)",s)
_q2="add('Act Two boss: '+NAMES.hroth,()=>a2Need(()=>{TESTB='hroth';try{enter(76,true)}finally{TESTB=''}}));"
while _q2+_q2 in s:s=s.replace(_q2+_q2,_q2)
rs("LASTW=48,","LASTW=60,");rs("w>=LASTW?'The Last Grave':(","w==48?'The Last Grave':(");rs("w>=43&&w<LASTW?'Hell'","w>=43&&w<48?'Hell'")
rs("Math.min(wave,47)","Math.min(wave,59)");rs("Math.min(47,wave)","Math.min(59,wave)")
rs("say(wave==LASTW?'The digging has stopped':'The way on is open')","say(wave==48?'The digging has stopped':wave==60?'The wind has stopped':'The way on is open')")
rs("if(wave<LASTW)want.push(wave+1);if(wave>1)want","if(wave<LASTW&&wave!=48)want.push(wave+1);if(wave>1&&wave!=49)want")
rs("return wave>=LASTW?walkHome('Malgrim is dead. Father Aldous is waiting.')","return wave==48?walkHome('Malgrim is dead. Father Aldous is waiting.'):wave>=LASTW?walkHome('The road is open. Stillbone is waiting.',[757,602])")
rs("sayAt(wave>=LASTW?'Home'","sayAt(wave==48||wave>=LASTW?'Home'")
rs("return wave==1?walkHome('Home again.',[1322,724])","return wave==49?walkHome('Back inside the ribs.',[1392,330]):wave==1?walkHome('Home again.',[1322,724])")
rs("wave==1?'Back to town'","wave==1||wave==49?'Back to town'")
rs("wave==76:wave==48","wave==76:wave==48||wave==60")
rs("LIVE.get(1)||makeZone(1)","(TNOW?LIVE.get(49)||makeZone(49):LIVE.get(1)||makeZone(1))")
rs("Array.from({length:48}","Array.from({length:60}");rs("[47,'Final boss']]","[47,'Malgrim'],[52,'Frozen Abbey'],[56,'White Waste'],[59,'Hroth']]")
rs("for(const w of WPW){const T=areaTitle(w)","for(const w of WPW.filter(w=>w<49||northOpen())){const T=areaTitle(w)")
rs("let g=null,last='';for(const w of WPW.filter","if(!here&&p.still){const t=E(m,'div','','t');E(t,'button','<b>'+(TNOW?'Hollowmere':'Stillbone')+'</b>','',()=>{shut();ride(TNOW?0:1)})}let g=null,last='';for(const w of WPW.filter")
rs("(e.type=='crawler'&&d<250&&d>60","(e.type=='crawler'&&!e.wolf&&d<250&&d>60");rs("e.type=='cimp'?'#ff7a30':'#8cff4a')","e.type=='cimp'?MOBN?'#8ad8ff':'#ff7a30':'#8cff4a')")
rs("e.type=='crawler'&&!e.sum?['poison'","e.type=='crawler'&&!e.wolf&&!e.sum?['poison'");rs("({brood:['poison',.6]","({mother:['broken',.5],abbot:['weak',.5],hroth:['broken',.5],brood:['poison',.6]")
rs("x.drawImage(TOWN,0,0,TWN,1024)","x.drawImage(townPic(),0,0,TWN,1024)")
rs("UI[k]||QFACE[{elder","UI[k]||QFACE[k]||QFACE[{elder")
rs("add('Act One boss: '","add('Act Two boss: '+NAMES.hroth,()=>a2Need(()=>{TESTB='hroth';try{enter(76,true)}finally{TESTB=''}}));add('Act One boss: '")
A='\n/*B51START*/\n';Z='\n/*B51END*/\n';i=s.rindex(e)
s=s[:i].rstrip('\n')+A+open(R+'art-source/world/b51.js').read()+Z+'\n/*B52START*/\n'+open(R+'art-source/world/b52.js').read()+'\n/*B52END*/\n/*B53START*/\n'+open(R+'art-source/world/b53.js').read()+'\n/*B53END*/\n/*B54START*/\n'+open(R+'art-source/world/b54.js').read()+'\n/*B54END*/\n/*B55START*/\n'+open(R+'art-source/world/b55.js').read()+'\n/*B55END*/\n/*B56START*/\n'+open(R+'art-source/world/b56.js').read()+'\n/*B56END*/\n/*B57START*/\n'+open(R+'art-source/world/b57.js').read()+'\n/*B57END*/\n/*B58START*/\n'+open(R+'art-source/world/b58.js').read()+'\n/*B58END*/\n/*B59START*/\n'+open(R+'art-source/world/b59.js').read()+'\n/*B59END*/\n/*B60START*/\n'+open(R+'art-source/world/b60.js').read()+'\n/*B60END*/\n/*B61START*/\n'+open(R+'art-source/world/b61.js').read()+'\n/*B61END*/\n/*B62START*/\n'+open(R+'art-source/world/b62.js').read()+'\n/*B62END*/\n/*B63START*/\n'+open(R+'art-source/world/b63.js').read()+'\n/*B63END*/\n/*B64START*/\n'+open(R+'art-source/world/b64.js').read()+'\n/*B64END*/\n/*B65START*/\n'+open(R+'art-source/world/b65.js').read()+'\n/*B65END*/\n/*B66START*/\n'+open(R+'art-source/world/b66.js').read()+'\n/*B66END*/\n/*B67START*/\n'+open(R+'art-source/world/b67.js').read()+'\n/*B67END*/\n/*B68START*/\n'+open(R+'art-source/world/b68.js').read()+'\n/*B68END*/\n/*B69START*/\n'+open(R+'art-source/world/b69.js').read()+'\n/*B69END*/\n/*B70START*/\n'+open(R+'art-source/world/b70.js').read()+'\n/*B70END*/\n/*B71START*/\n'+open(R+'art-source/world/b71.js').read()+'\n/*B71END*/\n/*B72START*/\n'+open(R+'art-source/world/b72.js').read()+'\n/*B72END*/\n/*B73START*/\n'+open(R+'art-source/world/b73.js').read()+'\n/*B73END*/\n/*B74START*/\n'+open(R+'art-source/world/b74.js').read()+'\n/*B74END*/\n/*B75START*/\n'+open(R+'art-source/world/b75.js').read()+'\n/*B75END*/\n/*B76START*/\n'+open(R+'art-source/world/b76.js').read()+'\n'+open(R+'art-source/world/b77.js').read()+open(R+'art-source/world/b78.js').read()+open(R+'art-source/world/b79.js').read()+open(R+'art-source/world/b80.js').read()+open(R+'art-source/world/b81.js').read()+open(R+'art-source/world/b82.js').read()+open(R+'art-source/world/b83.js').read()+open(R+'art-source/world/b84.js').read()+open(R+'art-source/world/b85.js').read()+open(R+'art-source/world/hubmeta.js').read()+open(R+'art-source/world/b86.js').read()+open(R+'art-source/world/b87.js').read()+open(R+'art-source/world/b88.js').read().replace('@STARGATE@',__import__('base64').b64encode(open(R+'art-source/rooms2/star_gate.webp','rb').read()).decode())+open(R+'art-source/world/b89.js').read()+open(R+'art-source/world/b90.js').read()+open(R+'art-source/world/b91.js').read()+open(R+'art-source/world/b92.js').read()+open(R+'art-source/world/b93.js').read()+open(R+'art-source/world/b94.js').read()+open(R+'art-source/world/boot.js').read()+'\n/*B76END*/\n'+s[i:]
s=s.replace("const BUILD='50 (APK 43)'","const BUILD='51 (APK 44)'")
s=s.replace("const BUILD='51 (APK 44)'","const BUILD='52 (APK 45)'")
def r3(a,b):
    global s
    if b in s:return
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
r3("const CROWD=w=>1.15*(","const CROWD=w=>.8625*(")
r3("const d=TI.door;if(d.width)x.drawImage(d,c-58,0,116,100);if(open&&!FL){x.fillStyle='#000';x.fillRect(c-27,34,54,62);x.strokeStyle='#ff6a1a';x.lineWidth=4;x.strokeRect(c-27,34,54,62);glowAt(c,70,80,'#ff8a3a',.7)}","wayOut(c)")
r3("function shout(k){if(!AC||muted)return;const b=shBuf(k);if(!b||!b.duration)return sfx('roar');","function shout(k){if(!AC||muted||!SHOUT[k])return;const b=shBuf(k);if(!b||!b.duration)return;")
r3("let g=null,last='';for(const w of WPW.filter(w=>w<49||northOpen())){","const AT=wpActs();if(AT.length>1){const t=E(m,'div','','ac');for(const a of AT)E(t,'button','Act '+NUM[a],wpAct==a?'on':'',()=>{wpAct=a;wpMenuAgain()})}let g=null,last='';for(const w of WPW.filter(w=>actW(w)==wpAct)){")
s=s.replace("const BUILD='52 (APK 45)'","const BUILD='53 (APK 46)'")
s=s.replace("const BUILD='53 (APK 46)'","const BUILD='54 (APK 47)'")
r3("!e.idle)&&!inTown?.45:1)","!e.idle)&&!inTown?.2:1)")
s,n=_r.subn(r"FGI\.mini\s*=\s*IM\('data:image/webp;base64,[A-Za-z0-9+/=]+'\)",lambda m:"FGI.mini=IM('data:image/webp;base64,"+_b.b64encode(open(R+'art-source/world/fig/mini.webp','rb').read()).decode()+"')",s,count=1);assert n==1
s=s.replace("const BUILD='54 (APK 47)'","const BUILD='55 (APK 48)'")
# ---- build 55: the road is a list of places in four acts, not a count from 1 to 60
RD=["boom({x:p.x,y:p.y-24},'fire',300+120*u);","if(!s.earth)fx.push("]
RD=[q[:40] for q in RD]+["for(const s of sh)if(!s.earth)fx.push("[:40]]
def r4(a,b,n=1):
    global s
    if a not in s and(b in s or a[:40] in RD):return
    assert s.count(a)==n,(s.count(a),a);s=s.replace(a,b)
_road="""/* the road, act by act. The numbers are only names for places now: what comes after what is this list. Places that are not in it were filler and are skipped */
const ACTR=[[1,2,3,5,6,7,8,10,11,12,14,15,17,18,19,48],[49,50,51,52,29,30,32,33,35,53,54,55,56,57,58,59,60],[20,21,22,23,24,25,26,27,28],[36,37,39,40,42,43,44,45,47,61]],ROAD=ACTR.flat(),ORDX={};ROAD.forEach((w,i)=>ORDX[w]=i+1);
const ORD=w=>w<1?0:ORDX[w]||(w>61?w:(ORDX[w-1]||0)+.5),NX=w=>ROAD[Math.floor(ORD(w))]||62,PV=w=>ROAD[Math.ceil(ORD(w))-2]||0,FAR=(a,b)=>ORD(b)>ORD(a)?b:a,actW=w=>1+ACTR.findIndex(a=>a.includes(ORDX[w]?w:w-1));
"""
if 'const ACTR=' not in s:r4("/* strength: place on the road, and the old wave",_road+"/* strength: place on the road, and the old wave")
else:s=s[:s.index("/* the road, act by act.")]+_road+s[s.index("/* strength: place on the road, and the old wave"):]
s=_r.sub(r"const POWER=\[.*?\];","const POWER=[[1,1],[4,5],[8,15],[11,21],[15,29],[16,31],[20,37],[25,46],[29,52],[33,58],[42,68],[52,80]];",s,count=1)
r4("const lvOf=w=>{if(w>=48)return 76+(w-48)*1.5;for(","const lvOf=w0=>{const w=ORD(w0);for(");r4("return Math.round(x0+(x1-x0)*(w-a)/(b-a))}return w};","return Math.round((x0+(x1-x0)*(w-a)/(b-a))*2)/2}return 80};")
r4("wave==76:wave==48||wave==60||wave==60,","wave==76:wave==48||wave==60||wave==61,") if "wave==48||wave==60||wave==60," in s else r4("wave==76:wave==48||wave==60,","wave==76:wave==48||wave==60||wave==61,")
r4("e.b?wave>42?1:1.6:4/3*(wave>42?1:Math.max(1,lvOf(wave+1)-lvOf(wave)));","e.b?1.6:4/3*Math.max(1,lvOf(NX(wave))-lvOf(wave));")
r4("LASTW=60,","LASTW=61,");r4("w==48?'The Last Grave':(","w==48?'The Last Grave':w==61?'The First Grave':(")
s=s.replace("zoneN(p.best+1)","zoneN(NX(p.best))").replace("enter(p.best+1)","enter(NX(p.best))").replace("enterFloor(p.best+1)","enterFloor(NX(p.best))").replace("wave=Math.max(1,p.best+1)","wave=NX(p.best)").replace("wave=p.best+1","wave=NX(p.best)")
r4("[1,...BOSSW.map(b=>b+1)].filter(w=>w<=NX(p.best)&&w<=48)","[1,...BOSSW.map(NX)].filter(w=>w<62&&ORD(w)<=ORD(p.best)+1)") if "w<=NX(p.best)&&w<=48" in s else r4("[1,...BOSSW.map(b=>b+1)].filter(w=>w<=p.best+1&&w<=48)","[1,...BOSSW.map(NX)].filter(w=>w<62&&ORD(w)<=ORD(p.best)+1)")
r4("p.best=Math.max(p.best,Math.min(wave,59))","p.best=FAR(p.best,wave==61?47:wave)");r4("p.best=Math.max(p.best,Math.min(59,wave))","p.best=FAR(p.best,wave==61?47:wave)")
r4("p.best=Math.max(p.best,bossBefore(wave))","p.best=FAR(p.best,bossBefore(wave))")
r4("bossBefore=w=>BOSSW.filter(b=>b<=w&&b<48).pop()||0","bossBefore=w=>ROAD.filter(b=>bossKind(b)&&b!=61&&ORD(b)<=ORD(w)).pop()||0")
r4("!isArena(w)&&!isArena(w+1)&&areaTitle(w)==areaTitle(w+1)","!isArena(w)&&!isArena(NX(w))&&NX(w)<62&&areaTitle(w)==areaTitle(NX(w))")
r4("RM.seamS=seamless(wave-1)","RM.seamS=seamless(PV(wave))")
r4("LIVE.get(w+1),s=LIVE.get(w-1);if(n)link(Z,n)","LIVE.get(NX(w)),s=LIVE.get(PV(w));if(n)link(Z,n)")
r4("if(Math.abs(w-wave)>1)dropZone(w)","if(w!=wave&&w!=NX(wave)&&w!=PV(wave))dropZone(w)")
r4("if(wave<LASTW&&wave!=48)want.push(wave+1);if(wave>1&&wave!=49)want.push(wave-1)","if(wave<LASTW&&wave!=48)want.push(NX(wave));if(wave>1&&wave!=49)want.push(PV(wave))")
s=s.replace("w>wave?","ORD(w)>ORD(wave)?")
r4("ready(wave+1);if(RM.seamS","ready(NX(wave));if(RM.seamS");r4("!RM.nb.s?.Z.ready)ready(wave-1)","!RM.nb.s?.Z.ready)ready(PV(wave))")
r4("wave==60?'The wind has stopped':","wave==60?'The wind has stopped':wave==61?'It is quiet':")
r4("wave>=LASTW?walkHome('The road is open. Stillbone is waiting.',[757,602]):goZone(wave+1)","wave>=LASTW?endHome():goZone(NX(wave))")
r4("p.y<90&&Math.abs(p.x-RM.w/2)<50?0:999","p.y<(wave==28&&!practice?205:90)&&Math.abs(p.x-RM.w/2)<50?0:999")
r4("p.y=d.y+(RM.grid?74:80)","p.y=d.y+(RM.grid?74:230)")
r4("d.x,(RM.grid?RM.top:90)+62)","d.x,(RM.grid?RM.top:wave==28?176:90)+62)")
r4("goZone(wave-1,'back')","goZone(PV(wave),'back')")
r4("zoneN(wave-1).replace(","zoneN(PV(wave)).replace(")
r4("(areaTitle(wave+1)==areaTitle(wave)?zoneN(wave+1):areaTitle(wave+1))","(areaTitle(NX(wave))==areaTitle(wave)?zoneN(NX(wave)):areaTitle(NX(wave)))")
r4("if(p.road!=2){","if(!(p.road>=2)){");r4("p.road=2}save()","p.road=2}if(p.road<3)roadMove();save()")
i=s.index("const zoneIx=w=>");j=s.index("const blendAt=Y=>",i);k=s.index("const u=Math.max(0,Math.min(1,1-y/H))",j)
s=s[:i]+"""const zoneIx=w=>ZONES.findIndex(z=>w>=z[0]&&w<=z[1]),mixNow=()=>{const M=MIX[zoneIx(wave)];return M?.cold&&!A2.ok?null:M};
/* 0 when you enter a land, 1 at the way out of it; runs on evenly over the line between two maps, and only counts places that are on the road */
const zrun=w=>{const z=ZONES[zoneIx(w)];return z?ROAD.filter(v=>v>=z[0]&&v<=z[1]&&bossKind(v)!=2):[]};
const turnOf=w=>{const L=zrun(w);return L.length?Math.max(0,L.filter(v=>v<w).length)/L.length:0},turnTop=w=>{const L=zrun(w);return L.length?Math.min(1,(L.filter(v=>v<w).length+1)/L.length):0};
"""+s[j:k].replace("w++;y+=H","w=NX(w);y+=H").replace("seamless(w-1)){w--;y-=H","seamless(PV(w))){w=PV(w);y-=H")+s[k:]
s=s.replace("Array.from({length:60}","Array.from({length:61}")
# the barbarian's swing: longer, and wide enough to catch who stands beside the one he aims at
s=_r.sub(r"(\nBarbarian:\{c:[^\n]*?range:)\d+",r"\g<1>96",s,count=1)
r4("else{const at={x:t.x,y:t.y-t.ht*.4};spark(at,cls=='Barbarian'?'slash':'crescent',cls=='Barbarian'?90:70)","else if(cls=='Barbarian')barbSwing(Math.atan2(t.y-p.y,t.x-p.x),t);else{const at={x:t.x,y:t.y-t.ht*.4};spark(at,cls=='Barbarian'?'slash':'crescent',cls=='Barbarian'?90:70)")
s=s.replace('C.range>200','C.range>100').replace('C.range<200','C.range<100')
r4("if(C.range>100)shoot(a,power(),{basic:1});else spark({x:p.x+Math.cos(a)*44","if(cls=='Barbarian')barbSwing(a);else if(C.range>100)shoot(a,power(),{basic:1});else spark({x:p.x+Math.cos(a)*44")
s=s.replace('C.range>200','C.range>100').replace('C.range<200','C.range<100')
r4("Two fast blows, one after the other, on up to three enemies.","Two long blows that cross in front of you, on up to five enemies.")
r4("'Reach '+(116+2*r)]","'Reach '+(150+2*r)]");r4("const q=116+2*r;sfx('swing');anim('cleave'","const q=150+2*r;sfx('swing');anim('cleave'")
i=s.index("dswing({d,a}){");j=s.index("\n",i);s=s[:i]+"""dswing({d,a}){p.castT=0;for(let k=0;k<2;k++)vLater(.03+k*.17,null,()=>{p.atkT=.34;p.swT=-1;sfx('swing');const L=inReach(p,152).sort((x1,y1)=>D(p,x1)-D(p,y1)).slice(0,5),b=L[0]?Math.atan2(L[0].y-p.y,L[0].x-p.x):a;anim('barbx',{a:b,s:k?-1:1,r:158,d:.3});for(const e of L){hit(e,d*1.5);spark({x:e.x,y:e.y-e.ht*.4},'burst',34)}})},"""+s[j:]
# ---- build 56
s=s.replace("const BUILD='55 (APK 48)'","const BUILD='56 (APK 49)'")
r4("if(id=='slam'){pose(1,.45)","if(id=='slam'){pose(4,.5)");r4("boom({x:o.x,y:o.y-20},'holy',150,0,.32);vShake(.28)","boom({x:o.x+Math.cos(a)*62,y:o.y-14+Math.sin(a)*44},'holy',70,0,.24);vShake(.3)")
s=s.replace("r:150,c:'#d8ccb0',dust:1,d:.5","r:150,c:'#ffd35a',dust:1,d:.42")
r4("anim('shock',{x:o.x,y:o.y+10,r:150,c:'#ffd35a',dust:1,d:.42});boom({x:o.x+","anim('shock',{x:o.x+Math.cos(a)*46,y:o.y+12+Math.sin(a)*34,r:112,c:'#8a7a64',dust:1,d:.5});boom({x:o.x+")
r4("for(const s of sh)if(!s.earth)fx.push(","for(const s of sh)if(!s.earth&&s.kind!='spark')fx.push(")
r4("if(id=='charge'){pose(1,.34)","if(id=='charge'){pose(4,.34)");r4("p.castT=.2;p.sk=1;p.ghosts","p.castT=.2;p.sk=4;p.ghosts")
r4("if(n=='pal'&&p.sk===1){L=F.atk;i=q<.6?2:4}","if(bashOn()){L=FG.palb.bash;i=bashIx(q)}else if(n=='pal'&&(p.sk===1||p.sk===4)){L=F.atk;i=q<.6?2:4}")
r4("const s=H*1.1/FIGPX;figure(n,L[i]","const s=H*1.1/FIGPX;figure(L===FG.palb?.bash?'palb':n,L[i]")
r4("if(on&&p.tst>0){const g=","if(on&&p.tst>0&&!SKX){const g=")
r4("anim('zap',{x:e.x+Math.random()*70-35,y:e.y-320,x2:e.x,y2:e.y-10,d:.32})","SKX?anim('sbolt',{x:p.x+Math.max(-70,Math.min(70,(e.x-p.x)*.4)),y:p.y-150,x2:e.x,y2:e.y-6,seed:Math.random()*999|0,d:.36}):anim('zap',{x:e.x+Math.random()*70-35,y:e.y-320,x2:e.x,y2:e.y-10,d:.32})")
r4("setOn=()=>!p?''","setOn=()=>!p?'':LAB?LABSET||''")
r4("gap=Math.max(.05,.5/n);p.castT=0","gap=Math.max(.12,.8/n);p.castT=0")
r4("const c=inReach(p,98).sort((x1,y1)=>D(p,x1)-D(p,y1)),e=c[0];p.atkT=.34;p.swT=-1;if(!e){anim('slash3',{x:p.x+Math.cos(a)*48,y:p.y-26+Math.sin(a)*30,a:a+(k%2?1:-1)*.9,d:.2});return}anim('slash3',{x:e.x,y:e.y-e.ht*.42,a:Math.atan2(e.y-p.y,e.x-p.x)+(k%2?1:-1)*1.1,d:.22})","const c=inReach(p,146).sort((x1,y1)=>D(p,x1)-D(p,y1)),e=c[0];if(k%2==0){p.atkT=.38;p.swT=-1}anim('barbx',{a:e?Math.atan2(e.y-p.y,e.x-p.x):a,s:k%2?1:-1,r:142,d:.32,gold:1});if(!e)return;spark({x:e.x,y:e.y-e.ht*.4},'star',34)")
s,n=_r.subn(r"FGI\.hyd\s*=\s*IM\('data:image/webp;base64,[A-Za-z0-9+/=]+'\)",lambda m:"FGI.hyd=IM('data:image/webp;base64,"+_b.b64encode(open(R+'art-source/world/fig/hyd.webp','rb').read()).decode()+"')",s,count=1);assert n==1
i=s.index('\nFG.hyd=')+8;import json as _j;_,j=_j.JSONDecoder().raw_decode(s[i:]);s=s[:i]+open(R+'art-source/world/fig/hyd.json').read()+s[i+j:]
s=s.replace("s=.98,h=150;glowAt(m.x","s=.94,h=128;glowAt(m.x");r4("s=.94,h=128;glowAt(m.x,m.y-24,64,","s=.88,h=135;glowAt(m.x,m.y-22,58,");r4("Math.floor(t/150+m.x)%F[n+'_idle'].length","Math.floor(t/170+m.x)%F[n+'_idle'].length")
for k in('fhydra','ihydra','lhydra'):s,n=_r.subn('("'+k+r'": ?)"data:image/webp;base64,[^"]+"',lambda m:m[1]+'"data:image/webp;base64,'+_b.b64encode(open(R+'art-source/world/fig/ic_'+k+'.webp','rb').read()).decode()+'"',s,count=1);assert n==1
s=s.replace("Math.cos(m.dir)*64,y:m.y-44+Math.sin(m.dir)*40","Math.cos(m.dir)*22,y:m.y-14+Math.sin(m.dir)*12");r4("o={x:m.x+Math.cos(m.dir)*22,y:m.y-14+Math.sin(m.dir)*12};vLater(.1,","o={x:m.x+Math.cos(m.dir)*58,y:m.y-40+Math.sin(m.dir)*36};vLater(.1,")
# Berserk: half a bar at least, all of it gone, and a smaller fire
r4("zerk:{n:'Berserk',cost:30,","zerk:{n:'Berserk',cost:50,");r4("The more you have, the harder it hits.'","The more you have, the harder it hits. It takes at least half a bar and leaves you with none.'")
r4("boom({x:p.x,y:p.y-24},'fire',300+120*u);for(let i=0;i<2+2*u;i++)anim('shock',{x:p.x,y:p.y+10,r:q*(.8+i*.3),c:i%2?'#ffb060':'#ff3a1a',dust:1,wait:i*.07,d:.5});for(let i=0;i<12;i++)spike(p.x+Math.cos(i*.524)*q*.6,p.y+12+Math.sin(i*.524)*q*.42,30+R()*22);vShake(.3+.4*u)","boom({x:p.x,y:p.y-14},'fire',150+60*u);anim('shock',{x:p.x,y:p.y+10,r:q*.95,c:'#8a7a64',dust:1,d:.5});for(let i=0;i<9;i++)spike(p.x+Math.cos(i*.698)*q*.62,p.y+12+Math.sin(i*.698)*q*.44,30+R()*20);vShake(.22+.2*u)")
r4("p.zerkT>0)glowAt(p.x,p.y-H*.4,H*.9,'#ff2a10',.28+","p.zerkT>0)glowAt(p.x,p.y-H*.4,H*.8,'#ff2a10',.16+")
r4("const boom=(o,pal,w,wait=0,d=.48)=>anim('boom',","const boom=(o,pal,w,wait=0,d=.48)=>zanim('boom',")
r4("anim('hexring',{x:o.x,y:o.y+8,r:q,d:.6});anim('shock',{x:o.x,y:o.y+8,r:q*1.05,c,d:.5});let n=0","curseArt(o,q,c);let n=0")
r4("t:'Two skeletons rise and fight for you until they fall.","t:'Two skeletons rise and fight for you until they fall. Fourteen of your dead can stand at once, of every kind together.")
r4("if(!s.earth&&s.kind!='spark')fx.push(","if(!s.earth&&!['spark','shard','icebolt','fire'].includes(s.kind))fx.push(")
s=s.replace("'fire',150+60*u);anim('shock'","'fire',185+60*u);anim('shock'").replace("c:'#8a7a64',dust:1,d:.5});for(let i=0;i<9;i++)spike","c:'#ff8a3a',dust:1,d:.5});for(let i=0;i<9;i++)spike")
r4("n?n+' monsters left':'All clear'","''")
s=s.replace("const BUILD='56 (APK 49)'","const BUILD='57 (APK 50)'")
s=_q.sub(r"(?:MSET\?MTH\[MSET\]\.c:)*e\.type=='cimp'\?MOBN\?'#8ad8ff'","MSET?MTH[MSET].c:e.type=='cimp'?MOBN?'#8ad8ff'",s)
s=s.replace("const BUILD='57 (APK 50)'","const BUILD='58 (APK 51)'")
s=s.replace("const BUILD='58 (APK 51)'","const BUILD='59 (APK 52)'");s=s.replace("const BUILD='59 (APK 52)'","const BUILD='60 (APK 53)'");s=s.replace("const BUILD='60 (APK 53)'","const BUILD='61 (APK 54)'");s=s.replace("const BUILD='61 (APK 54)'","const BUILD='62 (APK 55)'");s=s.replace("const BUILD='62 (APK 55)'","const BUILD='63 (APK 56)'");s=s.replace("const BUILD='63 (APK 56)'","const BUILD='64 (APK 57)'");s=s.replace("const BUILD='64 (APK 57)'","const BUILD='65 (APK 58)'");s=s.replace("const BUILD='65 (APK 58)'","const BUILD='66 (APK 59)'");s=s.replace("const BUILD='66 (APK 59)'","const BUILD='67 (APK 60)'");s=s.replace("const BUILD='67 (APK 60)'","const BUILD='68 (APK 61)'");s=s.replace("const BUILD='68 (APK 61)'","const BUILD='69 (APK 62)'");s=s.replace("const BUILD='69 (APK 62)'","const BUILD='70 (APK 63)'")
for k in('golem','imp','scorp','yeti','watcher','ram','ash','hound'):
    g=R+'art-source/world/fig/bst_'+k
    if os.path.exists(g+'.webp'):open(R+'app/src/main/assets/bst_'+k+'.js','w').write("BSTSET('"+k+"',"+json.dumps({'p':'data:image/webp;base64,'+base64.b64encode(open(g+'.webp','rb').read()).decode(),'m':json.load(open(g+'.json'))},separators=(',',':'))+')')
for k in('crys','burn','void','hell'):
    g=R+'art-source/world/fig/mob_'+k
    if os.path.exists(g+'.webp'):open(R+'app/src/main/assets/mob_'+k+'.js','w').write("MOBSET('"+k+"',"+json.dumps({'p':'data:image/webp;base64,'+base64.b64encode(open(g+'.webp','rb').read()).decode(),'m':json.load(open(g+'.json'))},separators=(',',':'))+')')
_i={k:'data:image/webp;base64,'+base64.b64encode(open(R+'art-source/world/fig/ic_'+k+'.webp','rb').read()).decode() for k in('leap','split','zerk','fist','judge','shaker','tempest','harvest','divine')}
s=s.replace('/*B58END*/',"\nObject.assign(SKIC,"+json.dumps(_i)+");SKD.leap.ic='leap';SKD.split.ic='split';SKD.zerk.ic='zerk';\n/*B58END*/",1)
s=s.replace('for(const e of en)if(e.elite){x.globalAlpha=.25+','for(const e of en)if(e.elite&&SKR())eliteMark(e);else if(e.elite){x.globalAlpha=.25+',1)
s=s.replace("src=k?labSetPic(k):skPic({Sorcerer:'chain',Barbarian:'split',Necromancer:'gaze',Paladin:'holy'}[cls])","src=k?labSetPic(k):SKIC[{Sorcerer:'tempest',Barbarian:'shaker',Necromancer:'harvest',Paladin:'divine'}[cls]]")
for a,b in(("sprOf(k),W=w*WZ*z,H=h*WZ*z;if(!im.width)return;x.globalAlpha=al;","sprOf(k),W=w*WZ*z*(im.zk||1),H=h*WZ*z*(im.zk||1);if(!im.width)return;x.globalAlpha=al;"),
 ("const W=w*WZ*o.z,H=h*WZ*o.z,T=o.y-H;let to=1;","const W=w*WZ*o.z*(im.zk||1),H=h*WZ*o.z*(im.zk||1),T=o.y-H;let to=1;"),
 ("const c=propShade(o.k);if(!c)continue;const W=c.width*WZ*o.z,H=c.height*WZ*o.z;","const c=propShade(o.k);if(!c)continue;const zk=SCN[o.k]?SCI.zk:1,W=c.width*WZ*o.z*zk,H=c.height*WZ*o.z*zk;")):
    assert (s.count(a)==1)!=(s.count(b)==1),(s.count(a),s.count(b),a);s=s.replace(a,b)
s=s.replace("const BUILD='70 (APK 63)'","const BUILD='71 (APK 64)'")
s=s.replace("const BUILD='71 (APK 64)'","const BUILD='72 (APK 65)'")
s=s.replace("const BUILD='72 (APK 65)'","const BUILD='73 (APK 66)'")
s=s.replace("const BUILD='73 (APK 66)'","const BUILD='74 (APK 67)'")
s=s.replace("const BUILD='74 (APK 67)'","const BUILD='75 (APK 68)'")
s=s.replace("const BUILD='75 (APK 68)'","const BUILD='76 (APK 69)'")
s=s.replace("const BUILD='76 (APK 69)'","const BUILD='77 (APK 70)'")
s=s.replace("const BUILD='77 (APK 70)'","const BUILD='78 (APK 71)'")
s=s.replace("const BUILD='78 (APK 71)'","const BUILD='79 (APK 72)'")
s=s.replace("const BUILD='79 (APK 72)'","const BUILD='80 (APK 73)'")
s=s.replace("const BUILD='80 (APK 73)'","const BUILD='81 (APK 74)'")
s=s.replace("const BUILD='81 (APK 74)'","const BUILD='82 (APK 75)'")
s=s.replace("const BUILD='82 (APK 75)'","const BUILD='83 (APK 76)'")
s=s.replace("const BUILD='83 (APK 76)'","const BUILD='84 (APK 77)'")
s=s.replace("const BUILD='84 (APK 77)'","const BUILD='85 (APK 78)'")
s=s.replace("const BUILD='85 (APK 78)'","const BUILD='86 (APK 79)'")
s=s.replace("const BUILD='86 (APK 79)'","const BUILD='87 (APK 80)'")
s=s.replace("const BUILD='87 (APK 80)'","const BUILD='88 (APK 81)'")
s=s.replace("const BUILD='88 (APK 81)'","const BUILD='89 (APK 82)'")
s=s.replace("const BUILD='89 (APK 82)'","const BUILD='90 (APK 83)'")
s=s.replace("const BUILD='90 (APK 83)'","const BUILD='91 (APK 84)'")
s=s.replace("const BUILD='91 (APK 84)'","const BUILD='92 (APK 85)'")
s=s.replace("const BUILD='92 (APK 85)'","const BUILD='93 (APK 85)'")
s=s.replace("const BUILD='93 (APK 85)'","const BUILD='94 (APK 86)'")
s=s.replace("const BUILD='94 (APK 86)'","const BUILD='95 (APK 87)'")
s=s.replace("const BUILD='95 (APK 87)'","const BUILD='96 (APK 88)'")
s=s.replace("const BUILD='96 (APK 88)'","const BUILD='97 (APK 89)'")
s=s.replace("const BUILD='97 (APK 89)'","const BUILD='98 (APK 90)'")
s=s.replace("const BUILD='98 (APK 90)'","const BUILD='99 (APK 91)'")
s=s.replace("const BUILD='99 (APK 91)'","const BUILD='100 (APK 92)'")
s=s.replace("const BUILD='100 (APK 92)'","const BUILD='101 (APK 93)'")
s=s.replace("const BUILD='101 (APK 93)'","const BUILD='102 (APK 94)'")
s=s.replace("const BUILD='102 (APK 94)'","const BUILD='103 (APK 95)'")
s=s.replace("const BUILD='103 (APK 95)'","const BUILD='104 (APK 96)'")
s=s.replace("const BUILD='104 (APK 96)'","const BUILD='105 (APK 97)'")
s=s.replace("const BUILD='105 (APK 97)'","const BUILD='106 (APK 98)'")
s=s.replace("const BUILD='106 (APK 98)'","const BUILD='107 (APK 99)'")
s=s.replace("const BUILD='107 (APK 99)'","const BUILD='108 (APK 100)'")
s=s.replace("const BUILD='108 (APK 100)'","const BUILD='109 (APK 101)'")
s=s.replace("const BUILD='109 (APK 101)'","const BUILD='110 (APK 102)'")
s=s.replace("const BUILD='110 (APK 102)'","const BUILD='111 (APK 103)'")
s=s.replace("const BUILD='111 (APK 103)'","const BUILD='112 (APK 104)'")
s=s.replace("const BUILD='112 (APK 104)'","const BUILD='113 (APK 105)'")
s=s.replace("const BUILD='113 (APK 105)'","const BUILD='114 (APK 106)'")
s=s.replace("const BUILD='114 (APK 106)'","const BUILD='115 (APK 107)'")
s=s.replace("const BUILD='115 (APK 107)'","const BUILD='116 (APK 108)'")
s=s.replace("const BUILD='116 (APK 108)'","const BUILD='117 (APK 109)'")
s=s.replace("const BUILD='117 (APK 109)'","const BUILD='118 (APK 110)'")
s=s.replace("const BUILD='118 (APK 110)'","const BUILD='119 (APK 111)'")
s=s.replace("const BUILD='119 (APK 111)'","const BUILD='120 (APK 112)'")
s=s.replace("const BUILD='120 (APK 112)'","const BUILD='121 (APK 113)'")
s=s.replace("const BUILD='121 (APK 113)'","const BUILD='122 (APK 114)'")
s=s.replace("const BUILD='122 (APK 114)'","const BUILD='123 (APK 115)'")
s=s.replace("const BUILD='123 (APK 115)'","const BUILD='124 (APK 116)'")
s=s.replace("const BUILD='124 (APK 116)'","const BUILD='125 (APK 117)'")
s=s.replace("const BUILD='125 (APK 117)'","const BUILD='126 (APK 119)'")
s=s.replace("const BUILD='126 (APK 119)'","const BUILD='127 (APK 120)'")
s=s.replace("const BUILD='127 (APK 120)'","const BUILD='128 (APK 121)'")
s=s.replace("const BUILD='128 (APK 121)'","const BUILD='129 (APK 122)'")
s=s.replace("const BUILD='129 (APK 122)'","const BUILD='130 (APK 123)'")
s=s.replace("const BUILD='130 (APK 123)'","const BUILD='131 (APK 124)'")
s=s.replace("const BUILD='131 (APK 124)'","const BUILD='132 (APK 125)'")
s=s.replace("const BUILD='132 (APK 125)'","const BUILD='133 (APK 126)'")
s=s.replace("const BUILD='133 (APK 126)'","const BUILD='134 (APK 127)'")
s=s.replace("const BUILD='134 (APK 127)'","const BUILD='135 (APK 128)'")
s=s.replace("const BUILD='135 (APK 128)'","const BUILD='136 (APK 129)'")
s=s.replace("const BUILD='136 (APK 129)'","const BUILD='137 (APK 130)'")
s=s.replace("const BUILD='137 (APK 130)'","const BUILD='138 (APK 131)'")
s=s.replace("const BUILD='138 (APK 131)'","const BUILD='139 (APK 132)'")
s=s.replace("const BUILD='139 (APK 132)'","const BUILD='140 (APK 133)'")
s=s.replace("const BUILD='140 (APK 133)'","const BUILD='141 (APK 134)'")
s=s.replace("const BUILD='141 (APK 134)'","const BUILD='142 (APK 135)'")
s=s.replace("const BUILD='142 (APK 135)'","const BUILD='143 (APK 136)'")
s=s.replace("const BUILD='143 (APK 136)'","const BUILD='144 (APK 137)'")
s=s.replace("const BUILD='144 (APK 137)'","const BUILD='145 (APK 138)'")
s=s.replace("const BUILD='145 (APK 138)'","const BUILD='146 (APK 139)'")
s=s.replace("const BUILD='146 (APK 139)'","const BUILD='147 (APK 140)'")
s=s.replace("const BUILD='147 (APK 140)'","const BUILD='148 (APK 141)'")
s=s.replace("const BUILD='148 (APK 141)'","const BUILD='149 (APK 142)'")
s=s.replace("const BUILD='149 (APK 142)'","const BUILD='150 (APK 143)'")
s=s.replace("const BUILD='150 (APK 143)'","const BUILD='151 (APK 144)'")
s=s.replace("const BUILD='151 (APK 144)'","const BUILD='152 (APK 145)'")
s=s.replace("const BUILD='152 (APK 145)'","const BUILD='153 (APK 146)'")
s=s.replace("const BUILD='153 (APK 146)'","const BUILD='155 (APK 148)'")
s=s.replace("const BUILD='155 (APK 148)'","const BUILD='156 (APK 149)'")
s=s.replace("const BUILD='156 (APK 149)'","const BUILD='157 (APK 150)'")
s=s.replace("const BUILD='157 (APK 150)'","const BUILD='158 (APK 151)'")
s=s.replace("const BUILD='158 (APK 151)'","const BUILD='159 (APK 152)'")
s=s.replace("p.slow>0?85:170)*(1+(DEATH","p.slow>0?85:190)*(1+(DEATH")# he runs a little faster; slowed is as it was
s=s.replace("pre=='sk'?m.ht/84:m.ht/F[pre+'_idle'][0][1][3]*({sw:1.55,gb:1.25,","al=='skel'?m.ht/84:m.ht/F[pre+'_idle'][0][1][3]*({gb:1.25,")# put back below
# where the new looks of the spells take over from the old
for a,b in(("function auraFx(A,front){","function auraFx(A,front){if(window.AURA2&&AURA2(A,front,auL,auraPic))return;"),("boom(at,'soul',58,0,.3);bones(","chips(s.x,s.y-12,8,['#efe6c8','#a59a7c','#6a6048'],.8,4);bones("),("if(b?.scream>0){const q=1-b.scream/.75","if(b?.scream>0&&window.SCRSK&&SCRSK(1-b.scream/.75));else if(b?.scream>0){const q=1-b.scream/.75"),(":m.ht/F[pre+'_idle'][0][1][3],r=",":m.ht/F[pre+'_idle'][0][1][3]*({gb:1.25,sm:1.55,hd:1.3}[pre]||1),r="),("Bone is toughest, blood heals you","Mud is toughest, blood heals you"),("if(s.kind=='spear'){x.save()","if(s.kind=='spear'){if(window.BSPEAR&&BSPEAR(X,Y,a))return true;x.save()"),("else if(b.kind=='spear'){glowAt(","else if(b.kind=='spear'&&window.BSPEAR&&BSPEAR(b.x,Y,b.a));else if(b.kind=='spear'){glowAt("),("if(m.rk)return ragged(m,A2);","if(m.rk)return ragged(m,A2);if(window.BWALL&&BWALL(m,A2))return;"),("if(a.st=='spin'){x.save();x.globalCompositeOperation='lighter';x.translate(a.x,a.y-16)","if(a.st=='spin'&&window.TORN&&TORN(a.x,a.y+20,.80,1,.95));else if(a.st=='spin'){x.save();x.globalCompositeOperation='lighter';x.translate(a.x,a.y-16)"),("x.globalAlpha=(1-k/17)*.85;x.strokeStyle=k<3?'#fff':c;x.lineWidth=13*(1-k/20)","x.globalAlpha=(1-k/17)*.5;x.strokeStyle=k<3?'#fff2dc':c;x.lineWidth=7*(1-k/20)")):
    if b not in s:
        assert s.count(a) in(1,3),(s.count(a),a);s=s.replace(a,b)
import re as _r;_W="if(!(window.TORN&&TORN(p.x,p.y+22,.92,0))){";_O="x.globalAlpha=.5;img('twist',p.x,p.y-6,170,Math.floor(performance.now()/90)%2);x.globalAlpha=1"
s=_r.sub("(?:"+_r.escape(_W)+")*"+_r.escape(_O)+"(\\}*)",lambda m:_W+_O+"}"+m[1][max(0,m[0].count(_W)):],s)
# drag to aim works with the mouse too: the skill goes where the button is let go. A wall stands where it was asked to
for a,b in(("box.addEventListener('pointerdown',e=>{if(e.pointerType=='mouse')return;const b=e.target","box.addEventListener('pointerdown',e=>{if(e.pointerType=='mouse'&&e.button)return;const b=e.target"),
 ("DRG={b,id,n:e.pointerId,","DRG={b,id,ms:e.pointerType=='mouse',n:e.pointerId,"),("stopPropagation(){},pointerType:'touch',button:0})}","stopPropagation(){},pointerType:e.pointerType,button:0})}"),
 ("function dragAt(){const g=DRG,R0=DRAGK[g.id],R1=Math.abs(R0),","function dragAt(){const g=DRG,R0=DRAGK[g.id],R1=Math.abs(R0);if(g.ms){const c=cursorAt(),a=Math.atan2(c.y-p.y,c.x-p.x),to=q=>({x:p.x+Math.cos(a)*q,y:p.y+Math.sin(a)*q,a,r:q});let r=R0<0?R1:Math.max(46,Math.min(R1,Math.hypot(c.x-p.x,c.y-p.y)));if(R0>0)while(r>40){const o=to(r);if(okAt(o.x,o.y))break;r-=12}return to(r)}const "),
 ("const b=a+1.5708,k=Math.min(1,.62),c={","const b=a+1.5708,k=AIMAT?Math.min(1,320/Math.max(1,Math.hypot(aim.x-p.x,aim.y-p.y))):.62,c={"),):
    if b not in s or a in s.replace(b,''):
        assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
_a="anim('shock',{x:o.x+Math.cos(a)*46,y:o.y+12+Math.sin(a)*34,r:112,c:'#8a7a64',dust:1,d:.5});boom({x:o.x+Math.cos(a)*62,y:o.y-14+Math.sin(a)*44},'holy',70,0,.24);vShake(.3);"
if "if(0){"+_a not in s:
    assert s.count(_a)==1;s=s.replace(_a,"if(0){"+_a+"}vShake(.3);")
# Ignar and the Gravewaker: one clear picture at a time while they move. Two on top of each other made them swim. All bosses turn quicker
for a,b,n in(("if(u>.04&&(L||i<N-1))b3Draw(n,F[L?","if(u>.04&&a=='idle'&&L)b3Draw(n,F[L?",1),("al:(o.al??1)*u})}","al:(o.al??1)*Math.min(1,Math.max(0,(u-.2)/.6))})}",1),
 ("easeTo(e,'hd',e.dir,m?4:3)","easeTo(e,'hd',e.dir,m?6:6.5)",1),("easeTo(e,'hd',e.dir,m?5:4)","easeTo(e,'hd',e.dir,m?7.5:8)",1)):
    if b not in s:
        assert s.count(a)==n,(s.count(a),a);s=s.replace(a,b)
# Holy Cleave is a full swing too, like the Barbarian's
_a="if(id=='cleave'){pose(0,.42);";_b=_a+"p.castT=0;p.atkT=.40;p.swT=-1;p.clv={a,t:0,d:.36};"
if _b not in s:
    assert s.count(_a)==1;s=s.replace(_a,_b)
# the Shardback: his own crystals fly, and he throws the ground up when he comes out of it
for a,b in(("bMark(e,e.x,e.y,78,.6,1.4,'morveth2')}if(e.under<=0){e.under=0;zpuff(2,e.x,e.y,1);chips(e.x,e.y,16,['#9fe0ff','#5a6a78','#c8a0ff'],1,8);","bMark(e,e.x,e.y,78,.6,1.4,'scorp2')}if(e.under<=0){e.under=0;if(window.UPBURST)UPBURST(e.x,e.y,92);"),
 ("hit(e){bAll('morveth0',()=>{const a=aim(e);for(let i=-2;i<3;i++)bolt({x:e.x,y:e.y-6,dmg:e.dmg},a+i*.17,","hit(e){bAll('scorp0',()=>{const a=aim(e);for(let i=-2;i<3;i++)bolt({x:e.x,y:e.y-6,dmg:e.dmg},a+i*.17,")):
    if b not in s:
        assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
# the angel is light: you see through her
s=s.replace("[['source-over',.9],['lighter',.34]]","[['source-over',.52],['lighter',.40]]")
# no thin rings round him while he shouts
_a="if(a=='cast'){x.globalAlpha=.8;x.strokeStyle=col;";_b="if(a=='cast'&&!(performance.now()<(window.NOCR||0))){x.globalAlpha=.8;x.strokeStyle=col;"
if _b not in s:
    assert s.count(_a)==1;s=s.replace(_a,_b)
# a fireball bursts into flame: no burnt crater, that is the meteor's
_a="boom(at,'fire',(s.fx?.wide?1.35:1)*(s.boom*2.1));anim('scorch',{x:s.x,y:s.y+4,r:34,hot:'#ff8a1e',d:1.2});"
_b="if(!(window.FBHIT&&FBHIT(s,(s.fx?.wide?1.35:1)*(s.boom*2.1)))){"+_a+"}"
if _b not in s:
    assert s.count(_a)==1;s=s.replace(_a,_b)
# the beginner's guide: its trail takes the place of the small arrow, and the test menu can start it again
for a,b in(("if(open){const a=Math.atan2(door.y-p.y,door.x-p.x)","if(open&&!window.GDTRAIL){const a=Math.atan2(door.y-p.y,door.x-p.x)"),("put('left',(cx+(L?i*(w+g):0)-z/2).toFixed(1)+'px');put('top',(y0+(L?0:i*(w+g))-z/2)","put('left',(cx+(L?i*(w+g):i%2*(w+g+5*u))-z/2).toFixed(1)+'px');put('top',(y0+(L?0:(i>>1)*(w+g))-z/2)"),("if(cls=='Necromancer')p.r=Math.min(100,p.r+8)","if(cls=='Necromancer')p.r=Math.min(100,p.r+4)"),("Necromancer:'Also 8 for each enemy that dies'","Necromancer:'Also 4 for each enemy that dies, and 2 for each plain hit'"),("x.globalAlpha=.42;x.drawImage(whiteOf(FGI.mob)","x.globalAlpha=.62;x.drawImage(whiteOf(FGI.mob)"),("Math.round(CROWD(lvOf(wave))*(boss?.8:1))","Math.round(CROWD(lvOf(wave))*(window.THICK?THICK(wave):1)*(boss?.8:1))"),("const worth=e=>practice","const worth=e=>e.b||!RM?.thin?worth0(e):RM.thin*worth0(e),worth0=e=>practice"),("const o=H('Shortcuts');B(o,'Open every","const o=H('Shortcuts');B(o,'The first few minutes','A brand new hero, with the tips on',()=>{if(!tmCopy())return;tmShut();GUIDE.fresh()});B(o,'Open every")):
    if b not in s:
        assert s.count(a)==1,a;s=s.replace(a,b)
# the test room: its page in the test menu, its count of every hit, and the pictures of whatever is asked for there
for a,b in(("['skill','All skills'],['hero'","['skill','All skills'],['arena','Test room'],['hero'"),("if(tmTab=='skill'){const g=H(","if(tmTab=='arena')ARNTAB(H,B,E,bd);if(tmTab=='skill'){const g=H("),("fx.push({x:e.x+R()*16-8,y:e.y-e.s,txt:Math.round(d)+(crit","window.ARNHIT&&ARNHIT(e,d,crit);fx.push({x:e.x+R()*16-8,y:e.y-e.s,txt:Math.round(d)+(crit"),("LT.push({t,f,fn})","LT.push({t,f,fn,s:window.ARNS?.()})"),("vUnder(q.f,q.fn);","vUnder(q.f,q.s?()=>ARNS(q.s,q.fn):q.fn);")):
    if b not in s:
        assert s.count(a)==1,a;s=s.replace(a,b)
s=s.replace('inTown&&!HOLD?0:wave;','inTown&&!HOLD?0:window.ARNW||wave;').replace('inTown&&!HOLD?0:wave,','inTown&&!HOLD?0:window.ARNW||wave,')
for a,b in(("if(al=='bw'){if(A2<=0)return;","if(al=='bw'){if(A2<=0)return;if(m.rk)return ragged(m,A2);"),("m.t=0;bones(m.x,m.y,4,0,.7);chips(m.x,m.y-14,8,","m.t=0;if(m.rk)throwRocks(m.x,m.y,7,null,170);else bones(m.x,m.y,4,0,.7);chips(m.x,m.y-14,m.rk?0:8,")):
    if b not in s:
        assert s.count(a)==1,a;s=s.replace(a,b)
for a,b in(("({mother:['broken',.5]","({warden:['rot',.6],silith:['snare',.6],ignar:['burn',.6],maw:['broken',.6],mother:['broken',.5]"),("g.putImageData(im,0,0);blendGround(g,1/P,(X,Y)=>W.wet(X,Y)<1.16||field(LIT,X,Y)<.5);","if(!RM.area)gloom(D8,w,h);g.putImageData(im,0,0);blendGround(g,1/P,(X,Y)=>W.wet(X,Y)<1.16||field(LIT,X,Y)<.5);"),("(w.pool?D0[0]=='poison':Math.random()<D0[1])","(w.pool?D0[0]=='poison'||D0[0]=='burn':Math.random()<D0[1])")):
    if b not in s:
        assert s.count(a)==1,a;s=s.replace(a,b)
_d="sexton:['weak',.5],"
while _d+_d in s:s=s.replace(_d+_d,_d)
_i=s.index('function* paintWoodG()');_k=s.index('g.putImageData(im,0,0)',_i)
if s[_k-26:_k]!='if(!RM.area)gloom(D8,w,h);':s=s[:_k]+'if(!RM.area)gloom(D8,w,h);'+s[_k:]
s=s.replace('B=1e8;e.hp=a+B','B=1e14;e.hp=a+B')# one-hit kills must not kill him between two of his bodies
# some edits above find their own work again on a second run; this folds the copies back into one
for u in(");else if(cls=='Barbarian')barbSwing(Math.atan2(t.y-p.y,t.x-p.x),t","'':LAB?LABSET||","':wave==61?'It is quiet","if(cls=='Barbarian')barbSwing(a);else ",". Fourteen of your dead can stand at once, of every kind together","SKX?anim('sbolt',{x:p.x+Math.max(-70,Math.min(70,(e.x-p.x)*.4)),y:p.y-150,x2:e.x,y2:e.y-6,seed:Math.random()*999|0,d:.36}):"):
    while u+u in s:s=s.replace(u+u,u)
# a dragged skill goes exactly where he dragged it
for a,b in((",a=t?Math.atan2(t.y-p.y,t.x-p.x):p.face||0,aim=t?{x:t.x,y:t.y}:{x:p.x+Math.cos(a)*170,y:p.y+Math.sin(a)*170};",",a=DRAGAT?DRAGAT.a:t?Math.atan2(t.y-p.y,t.x-p.x):p.face||0,aim=DRAGAT?{x:DRAGAT.x,y:DRAGAT.y}:t?{x:t.x,y:t.y}:{x:p.x+Math.cos(a)*170,y:p.y+Math.sin(a)*170};"),
 ("t=near(p,450),aim=t?{x:t.x,y:t.y}:from,","t=near(p,450),aim=DRAGAT?{x:DRAGAT.x,y:DRAGAT.y}:t?{x:t.x,y:t.y}:from,"),
 ("t=near(p,450),aim=t?{x:t.x,y:t.y}:{x:p.x+Math.cos(p.face||0)*150","t=near(p,450),aim=DRAGAT?{x:DRAGAT.x,y:DRAGAT.y}:t?{x:t.x,y:t.y}:{x:p.x+Math.cos(p.face||0)*150"),
 ("const t=near(p,450),a=t?Math.atan2(t.y-p.y,t.x-p.x):p.face||0,k=p.rank[i]","const t=near(p,450),a=DRAGAT?DRAGAT.a:t?Math.atan2(t.y-p.y,t.x-p.x):p.face||0,k=p.rank[i]"),
 ("jump(t?Math.min(250,D(p,t)):150)","jump(DRAGAT?DRAGAT.r:t?Math.min(250,D(p,t)):150)"),
 ("a:mouseLive()||!joy?a:Math.atan2(joy.dy,joy.dx)","a:DRAGAT||mouseLive()||!joy?a:Math.atan2(joy.dy,joy.dx)")):
    assert (s.count(a)==1)!=(s.count(b)>=1),(s.count(a),s.count(b),a);s=s.replace(a,b)
s=s.replace('let mouseLive','let mouseLive')
if 'var DRAGAT=' not in s:s=s.replace("const mouseLive=()=>","var DRAGAT=null;const mouseLive=()=>",1)
if 'window.SHEETS2=' not in s:s=s.replace("s.src='grit.js';document.head.append(s)},700);","s.src='grit.js';document.head.append(s)},700);\nwindow.SHEETS2=d=>{for(const k in d)FGI[k].src=d[k]};setTimeout(()=>{const s=document.createElement('script');s.src='sheets.js';document.head.append(s)},350);",1)
s=s.replace("if(a=='atk'&&C.range>100){const q=E(p.atkT,.4);if(q>.3","if(a=='atk'&&C.range>100&&!H2[n]){const q=E(p.atkT,.4);if(q>.3")# the staff in his hand has its own light
for a,b in(("if(L){const q=1-b.arc/.36,e=q*q*(3-2*q),r=175,s0=b.a-1.9+e*2.7;x.save();x.globalCompositeOperation='lighter';x.translate(p.x,p.y-10);x.scale(1,.66);for(let i=0;i<16;i++){const u=i/16,a=s0+(1-u)*1.1*Math.min(1,q*3)-.2,al=(1-u)*(1-q*q)*.9;x.globalAlpha=al;x.strokeStyle=i<3?'#f0fff8':i%4==0?'#a86cff':'#3affb0';x.lineWidth=(1-u)*30+3;x.beginPath();x.arc(0,0,r-u*10-14,a-.09,a+.02);x.stroke()}x.restore()}","if(L)RPARC(b);"),("i%3?'#2fe0a0':'#7a4ad0',(1-u)*.55)}","i%3?'#1fc474':'#12805a',(1-u)*.42)}")):# the Reaper's swing and mist, to go with his new body
    if b not in s:
        assert s.count(a)==1,a;s=s.replace(a,b)
s=s.replace('${gearPic(typeOf(i))}','${GEAR[typeOf(i)]}').replace('${gearPic(s)}','${GEAR[s]}')# put back below
for a,b in [("(eq(6)?.v||0)*3+mod('hp'))*(hpMul(p.eq)", "(eq(6)?.v||0)*3+(eq(9)?.v||0)*2+mod('hp'))*(hpMul(p.eq)"), ('60/(60+(eq(1)?.v||0)+Math.round((eq(7)?.v||0)*.4)+', '60/(60+(eq(1)?.v||0)+Math.round((eq(7)?.v||0)*.4)+Math.round((eq(9)?.v||0)*.8)+'), ('HISARMOR=()=>(eq(1)?.v||0)+Math.round((eq(7)?.v||0)*.4)+', 'HISARMOR=()=>(eq(1)?.v||0)+Math.round((eq(7)?.v||0)*.4)+Math.round((eq(9)?.v||0)*.8)+'), ("v(6)*3+m('hp'))", "v(6)*3+v(9)*2+m('hp'))"), ("v(1)+Math.round(v(7)*.4)+m('armor')", "v(1)+Math.round(v(7)*.4)+Math.round(v(9)*.8)+m('armor')"), ("'life','armor and move speed'][i.s]", "'life','armor and move speed','','armor and life'][i.s]"), ('s=[0,1,2,3,3,4,5,6,7][R()*9|0],it={', "s=cls=='Paladin'&&R()<.12?9:[0,1,2,3,3,4,5,6,7][R()*9|0],it={"), ("for(let i=0;i<9;i++){const c=cell(e,p.eq[i],'eq',i);", "if(cls=='Paladin')e.classList.add('shd');for(let i=0;i<(cls=='Paladin'?10:9);i++){const c=cell(e,p.eq[i],'eq',i);"), ("(k=='eq'||k=='bag')&&it.s<2)", "(k=='eq'||k=='bag')&&(it.s<2||it.s==9))"), ("'smith',()=>smith());for(const i of[0,1]){", "'smith',()=>smith());for(const i of cls=='Paladin'?[0,1,9]:[0,1]){"), ('for(let s=0;s<8;s++)el(g,\'button\',\'cell\',`<img src="${GEAR[s]}"', 'for(const s of[0,1,2,3,4,5,6,7,...cls==\'Paladin\'?[9]:[]])el(g,\'button\',\'cell\',`<img src="${GEAR[s]}"'), ('const imgOf=i=>i.ch?', 'let imgOf0,imgOf=imgOf0=i=>i.ch?')]:# shields
    if b not in s:
        assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
_x={}
for k in('hyd','sum','mini'):
    m=re.search("FGI\\."+k+"=IM\\('(data:image/webp;base64,[A-Za-z0-9+/=]+)'\\);",s);_x[k]=m[1];s=s[:m.start()]+"FGI."+k+"=new Image();"+s[m.end():]
open(XJ,'w').write('SHEETS2('+json.dumps(_x)+')')
# the four hero pictures at the fire on the select screen (from the Hero Changes chat, build 89b)
_c=open(R+'art-source/world/select.js',encoding='utf-8').read()+open(R+'art-source/world/camp/campart.js',encoding='utf-8').read();_a='/* the four heroes at the fire are their own';
if _a in s:_i=s.index(_a);s=s[:_i]+_c+s[s.index('function drawCamp(',_i):]
else:
    assert s.count('function drawCamp(')==1;s=s.replace('function drawCamp(',_c+'function drawCamp(')
for a,b in(("const q=CAMPAT[n],C=campHero(n,t);if(!C)return;const on=pick==n","const q=CAMPAT[n],NW=CAMPNEW[n].i.width>0,C=NW?1:campHero(n,t);if(!C)return;const on=pick==n"),
 ("g.save();g.translate(q.x,q.y);g.scale(ox*z,z);g.translate(-fx2[0],-fx2[1]);","if(NW)campDraw(g,n,q,on,fl,t,glow);else{g.save();g.translate(q.x,q.y);g.scale(ox*z,z);g.translate(-fx2[0],-fx2[1]);"),
 ("g.lineTo(X3,Y3+2);g.closePath();g.stroke();g.fill()}\ng.font='700 '","g.lineTo(X3,Y3+2);g.closePath();g.stroke();g.fill()}}\ng.font='700 '")):
    if b not in s:
        assert s.count(a)==1,(s.count(a),a[:50]);s=s.replace(a,b)
# the clearing is a new picture: moonlight, firelight on its own so it can flicker, and a real fire
s=s.replace("g.globalAlpha=.12;g.fillStyle=q;g.fillRect(-r,-r,r*2,r*2);g.restore()}\ncampLight","g.globalAlpha=.07;g.fillStyle=q;g.fillRect(-r,-r,r*2,r*2);g.restore()}\ncampLight")
s=re.sub(r'(const CAMPART=\{"bg": ")data:image/webp;base64,[A-Za-z0-9+/=]+"',lambda m:m[1]+open(R+'art-source/world/camp/bg.txt').read()+'"',s,count=1)
for a,b in(("glow(644,566,430,'#ff7a1e',.12+.1*fl,.36);","campLight(g,fl);"),
 ("glow(644,505,170,'#ff8a2a',.2+.16*fl);burnFire(t);g.imageSmoothingEnabled=false;g.drawImage(FIRE,644-FW*1.75,574-FH*3.5,FW*3.5,FH*3.5);g.imageSmoothingEnabled=true;\ng.drawImage(CRK,CAMPART.rx,CAMPART.ry);","campFire(g,t,fl,glow);"),
 ("const z=2+i%3;g.fillRect(X,Y,z,z)}g.globalAlpha=1;","const z=.7+i%3*.45;g.beginPath();g.arc(X,Y,z,0,7);g.fill()}g.globalAlpha=1;")):
    if b not in s:
        assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
# the bag shows the new hero pictures as well
a="requestAnimationFrame(f);const H=campHero(cls,performance.now());if(!H)return;const g=c.getContext('2d');";b="requestAnimationFrame(f);if(bagHero(c))return;const H=campHero(cls,performance.now());if(!H)return;const g=c.getContext('2d');"
if b not in s:
    assert s.count(a)==1;s=s.replace(a,b)
for a,b in(('src="${GEAR[typeOf(i)]}"','src="${gearPic(typeOf(i))}"'),('<img src="${GEAR[s]}" alt="${SL[s]}">','<img src="${gearPic(s)}" alt="${SL[s]}">')):
    if b not in s:
        assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
# names go by what a weapon is; minions stand and choose for themselves; the raised skeletons are a new body; teleport goes a fifth further; a hero draws the run
for a,b in((",nameOf=i=>i.uniq?",",nameOf0=i=>i.uniq?"),("const i=mins.indexOf(m),n=i*2.4;X=p.x+Math.cos(n)*(46+i*5);Y=p.y+Math.sin(n)*(36+i*4);stop=14}","const q=idleAt(m,dt);X=q.x;Y=q.y;stop=q.s}"),
 ("const w=D(m,q)*(q.foeA&&q.foeA!=m?1.15:1);if(w<b&&w<420)","const w=D(m,q)*(q.foeA&&q.foeA!=m?1.15:1)*tgWant(m,q);if(w<b&&w<420)"),("m.tk=.4;e=null;let b=1e9;","m.tk=.55+R()*.5;e=null;let b=1e9;"),
 ("*(far>300?1.5:1)*dt,q=Math.min(v,d-stop+1)","*(far>300?1.5:1)*(e?1:m.lz||1)*dt,q=Math.min(v,d-stop+1)"),
 ("pre=al=='skel'?'sk':al=='mage'","pre=al=='skel'?(FG.sum?.sw_idle?'sw':'sk'):al=='mage'"),("al=='skel'?m.ht/84:m.ht/F[pre+'_idle'][0][1][3]*({gb:1.25,","pre=='sk'?m.ht/84:m.ht/F[pre+'_idle'][0][1][3]*({sw:1.55,gb:1.25,"),
 ("hd:['sum','hound'],sk:['fx','rskel']}","hd:['sum','hound'],sw:['sum','rskel'],sk:['fx','rskel']}"),
 ("chips(p.x,p.y+12,2,['#a89078','#ffe08a'],.3,3);","anim('chl',{x:p.x,y:p.y+12,a:c.a,d:.7});"),
 ("x.drawImage(BLO,i*210,202","x.drawImage(deadBlood(BLO),i*210,202"),("x.drawImage(BLO,f*240,0","x.drawImage(deadBlood(BLO),f*240,0"),("const B=bloodDrop(),X=","const B=deadDrop(bloodDrop()),X="),("x.fillStyle='#4a0607';x.beginPath();x.ellipse(a.fx1","x.fillStyle=cls=='Necromancer'?'#1e120a':'#4a0607';x.beginPath();x.ellipse(a.fx1"),
 ("c=['130,16,14','86,8,9','168,30,20'][i%3]","c=(cls=='Necromancer'?['62,34,20','38,22,14','78,46,26']:['130,16,14','86,8,9','168,30,20'])[i%3]"),
 ("x.fillRect(p.x+((i*211.7)%1000)-500+260*(1-v),p.y-330+v*620,3,3)}","x.beginPath();x.arc(p.x+((i*211.7)%1000)-500+260*(1-v),p.y-330+v*620,1.5,0,7);x.fill()}"),
 ("Math.random()*.06;g.gain.value=.22;","Math.random()*.06;g.gain.value=.14;"),
 ("else if(f.rune){x.lineWidth=2;for(const r of[30,42])","else if(f.rune){for(const r of[])"),
 ("anim('shock',{x:p.x,y:p.y+12,r:200,c:'#ffb060',dust:1,d:.5});for(let k=0;k<12;k++)spike(p.x+Math.cos(k*.524)*105,p.y+12+Math.sin(k*.524)*72,30+R()*18);vShake(.35);sfx('boom')}","quakeFx()}"),
 ("anim('shock',{x:c.x,y:c.y+8,r:92,c:'#54e08a',dust:1,d:.45});anim('ossup'","/*bone*/anim('ossup'"),("anim('shock',{x:o.x,y:o.y-128,r:120,c:'#b8ffd0',d:.3});","/*dust*/"),("chips(c.x,c.y,14,['#efe6c8','#a59a7c','#54e08a'],1,6)","chips(c.x,c.y,14,['#efe6c8','#a59a7c','#6a6048'],1,6)"),
 ("g.addColorStop(0,'#54e08a00');g.addColorStop(1,'#54e08a');x.fillStyle=g;x.beginPath();x.moveTo(a.x-34,a.y+6)","g.addColorStop(0,'#cfc6a800');g.addColorStop(1,'#8f866c');x.fillStyle=g;x.beginPath();x.moveTo(a.x-34,a.y+6)"),
 ("y:Y+8*j},7-j,'#54e08a')}x.globalAlpha=1;if(!fxPic(","y:Y+8*j},7-j,'#8f866c')}x.globalAlpha=1;if(!fxPic("),
 ("if(K>0)glowAt(a.x2,a.y2,40+46*K,'#54e08a',.85*K);else glowAt(a.x,a.y-30*L,46,'#54e08a',.7*L)}","if(K>0)glowAt(a.x2,a.y2,40+46*K,'#cfc6a8',.35*K);else glowAt(a.x,a.y-30*L,46,'#cfc6a8',.25*L)}"),
 ("Math.round(Math.max(-.85,Math.min(.85,Math.atan2(Math.sin(a.a-1.5708),Math.cos(a.a-1.5708))))/6.28319*16)","Math.round((a.a-1.5708)/6.28319*16)"),
 ("const mouseLive=()=>MOUSE.down||performance.now()-MOUSE.at<2500;","const mouseLive=()=>MOUSE.down||!MOUSE.ui&&performance.now()-MOUSE.at<2500;"),
 ("if(f.vx!=null)x.fillRect(f.x-2,f.y-2,4,4);","if(f.vx!=null)mote(f);"),
 ("tpFar=()=>Math.max(207,Math.min(460,VHK*.86))","tpFar=()=>Math.max(248,Math.min(552,VHK*1.03))"),("blizz:360,fwall:330,tele:300,","blizz:360,fwall:330,tele:360,")):
    if b not in s:
        assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
if 'let nameOf=nameOf0' not in s:
    a="const score=i=>i?.ch?-1";assert s.count(a)==1;s=s.replace(a,"let nameOf=nameOf0;\n"+a)
# one camera for all: pulled back 15% in the test room, and taps and aim follow it
for a in('innerHeight','h'):s=s.replace(f'Math.max(.65,Math.min(1,{a}/520))',f'camK({a})')
if 'function camK(' not in s:
    a='const say=t=>{msg=t;msgT=2.5};';assert s.count(a)==1
    s=s.replace(a,'function camK(h){return Math.min(1,Math.max(.65,h/520))*(window.ARN?.on()?.85:1)}\n'+a)
HIS=[("if(Math.hypot(door.x-p.x,door.y-p.y)>200){x.save()","if(Math.hypot(door.x-p.x,door.y-p.y)>200&&0){x.save()"),("if(open||known(RM.exitRoom))x.fillRect","if(open&&outSeen()||known(RM.exitRoom))x.fillRect"),("const exit=(WORLD?rooms.filter(r=>r.cy==0):rooms).reduce((a,r)=>!a||r.d>a.d||","const wayOut=r=>r.d+(WORLD?(r.cx!=rooms[st].cx?1.6:0)+(r.cx!=1?.7:0)+R()*1.2:0);for(const r of rooms)r.wo=wayOut(r);const exit=(WORLD?rooms.filter(r=>r.cy==0):rooms).reduce((a,r)=>!a||(WORLD?r.wo>a.wo:r.d>a.d)||!WORLD&&"),("x.globalAlpha=1;flame(x,1505,803,6);","x.globalAlpha=1;/* the arch had a fire here */"),("const mv=(p.root>0?0:","const mv=(p.root>0||p.halt>0?0:"),("p.moving=!!(dx||dy);if(dx||dy)p.face","p.moving=!!(dx||dy)&&!(p.halt>0&&!inTown);if(dx||dy)p.face"),
 ("pits:[],n:0,last:null};sfx('portal');","pits:[],n:0,last:null};/* no whirl */"),("b.last={x:b.x,y:b.y};sfx('portal')}","b.last={x:b.x,y:b.y};snd('starbig',{v:1.25,gap:200});vShake(.45)}"),
 ("kind:'icebolt',big:12,fx:{chl:r}});sfx('cast')","kind:'icebolt',big:12,fx:{chl:r,ibn:1}});sfx('cast')"),("const blendAt=","const blendAt=Y=>RM?.wood?.open?wave==5?Math.max(0,1-Y/(15*TS))*.8:0:blendAt0(Y),blendAt0="),
 ("im=g.createImageData(w,h),D8=im.data,sd=W.sd??R()*100,YO=W.yo||0,look=","im=g.createImageData(w,h),D8=im.data,sd=W.sd??R()*100,KQ=P/3,YO=(W.yo||0),look="),
 ("n1=vn(X/19+sd,(y+YO)/15),n2=vn(X/47+9,(y+YO)/39+sd),n3=vn(X/5.3,(y+YO)/4.7+sd);\nconst fl=look","n1=vn(X*KQ/19+sd,(y*KQ+YO)/15),n2=vn(X*KQ/47+9,(y*KQ+YO)/39+sd),n3=vn(X*KQ/5.3,(y*KQ+YO)/4.7+sd);\nconst fl=look"),
 ("my=(y+YO+((X/S.w/2|0)*7)%S.h)%(S.h*2)","my=(y+Math.round(YO/KQ)+((X/S.w/2|0)*7)%S.h)%(S.h*2)"),
 ("function* paintWoodG(){yield;const W=RM.wood,P=3,","function* paintWoodG(){yield;const W=RM.wood,P=W.tiled?2:3,"),
 ("T[k]=texOf(k);","T[k]=W.tiled&&TILG[k]||texOf(k);"),
 ("if(!RM.area)gloom(D8,w,h);","if(W.tiled)gloomHis(D8,w,h);else if(!RM.area)gloom(D8,w,h);"),
 ("add=(k,X,Y,z=1)=>W.trees.push(mixProp(","add=(k,X,Y,z=1)=>W.tiled?hisProp(W,k,X,Y,z,dep):W.trees.push(mixProp("),
 ("for(const[X,Y,z]of[[632,728,26],[235,265,17],[437,250,10],[1505,803,6]])flame(x,X,Y,z);","for(const[X,Y,z]of[[628,734,24],[303,258,15],[436,274,8],[361,241,6],[711,262,6]])flame(x,X,Y,z);"),
 ("Math.max(.6,w/TWN,h/1024)","tZ(w,h)"),
 ("cam=(v,view,size)=>view>=size?size/2:Math.max(view/2,Math.min(size-view/2,v))","cam=tCam"),
 ("w/z,TWN)","w/z,tW())"),
 ("h/z,1024)","h/z,tH())"),
 ("cam(p.x,vw,TWN)","cam(p.x,vw,tW())"),
 ("cam(p.y,vh,1024)","cam(p.y,vh,tH())"),
 ("x.drawImage(townPic(),0,0,TWN,1024);townFx();folk(false);hero(86);folk(true);","townScene();"),
 ("x:757,y:602","x:908,y:722"),
 ("tpos.x-757","tpos.x-908"),
 ("tpos.y-602","tpos.y-722"),
 ("x:757,y:640","x:908,y:768"),
 ("[757,600]","[908,720]"),
 ("{x:760,y:660}","{x:912,y:792}"),
 ("p.x=760;p.y=660","p.x=912;p.y=792"),
 ("wpSign(757,546)","wpSign(908,658)"),
 ("((X-757)/215)**2+((Y-540)/165)**2","((X-908)/215)**2+((Y-652)/165)**2"),
 ("[[628,734,24],[303,258,15],[436,274,8],[361,241,6],[711,262,6]]","[[754,892,24],[371,322,15],[504,338,8],[429,305,6],[850,322,6]]"),
 ("flame(x,646,470,11,1);flame(x,853,464,11,1)","flame(x,797,582,11,1);flame(x,1004,576,11,1)"),
 ("tpos.y<310&&tpos.x>1700","tpos.y<20&&tpos.x>2000"),
 ("p.y<262&&p.x>1780)goZone(1)","p.y<40&&p.x>2000&&!TNOW)toWild()"),
 ("walkHome('Home again.',[1322,724])","homeWalk()"),
 ("townSees(1864,250,300)","townSees(2239,250,300)"),
 ("X=1740+(i*97%250)","X=2115+(i*97%250)"),
 ("p.x-1862,p.y-300)<260)sayAt('To the Gloomwood',1864,238)","p.x-2239,p.y-640)<0)sayAt('To the Gloomwood',2222,560)"),
 ("const AX=1002,AY=812;","const AX=1202,AY=974;"),
 ("captain:[1,62,1,140]","captain:[1,86,1,140]"),
 ("B3ST={captain:.11,","B3ST={captain:.086,"),
 ("Math.min(.5,(E[4]?.v||0)*.006+","Math.min(.75,(E[4]?.v||0)*.0025+"),
 ("for(let i=0;i<n;i++){const k=keys.splice(R()*keys.length|0,1)[0],[,base,per]","for(let i=0;i<n;i++){let j=R()*keys.length|0;if(keys[j]=='cdr'&&R()<.6)j=R()*keys.length|0;const k=keys.splice(j,1)[0],[,base,per]"),
 ("for(const o of W.small)if(inView(o,30)){const X=Math.round(o.x),Y=Math.round(o.y);if(o.t==0)","for(const o of W.small)if((o.t==2||!W.tiled&&o.t)&&inView(o,30)){const X=Math.round(o.x),Y=Math.round(o.y);if(o.t==0)"),
 ("if(W&&A.blade)for(","if(0&&W&&A.blade)for("),
 ("for(const o of W.bridges){const X=Math.round((o.x-o.w)/P)","for(const o of W.bridges){if(W.tiled&&SCN.t_bridge){hisBridge(g,o,P);continue}const X=Math.round((o.x-o.w)/P)"),
 ("for(const o of W.lamps)if(inView(o,120)){const X=o.x","for(const o of W.lamps)if(inView(o,120)){if(W.tiled&&SCN.t_lamp){hisLamp(o);continue}const X=o.x"),
 ("(TNOW?LIVE.get(49)||makeZone(49):LIVE.get(1)||makeZone(1))","(LIVE.get(nextOut())||makeZone(nextOut()))"),
 ("p.x>1330&&p.x<1450)goZone(49)","p.x>1330&&p.x<1450)stepOut(49)"),
 ("p.x>a-20&&p.x<b+20)goZone(w)","p.x>a-20&&p.x<b+20)stepOut(w)"),
 ("return wave==49?walkHome('Back inside the ribs.',[1392,330]):wave==1?homeWalk():goZone(","return joinW()?homeWalk():goZone("),
 ("p.y>RM.back.y-34&&Math.abs(p.x-RM.back.x)<110;if((RM.arm&&db<42||past)","p.y>(joinW()?joinOut():RM.back.y-34)&&Math.abs(p.x-RM.back.x)<(joinW()?400:110);if((RM.arm&&db<42&&!joinW()||past)"),
 ("glowAt(b.x,b.y,70,'#ffd98a',","if(!joinW())glowAt(b.x,b.y,70,'#ffd98a',"),
 ("if(near2(b,240)&&!RM.seamS)sayAt(","if(near2(b,240)&&!RM.seamS&&!joinW())sayAt("),
 ("get=(i,j)=>{if(i<0||i>=GC)return 255;if(j>=0","get=(i,j)=>{if(fogOpen(i,j))return 0;if(i<0||i>=GC)return 255;if(j>=0"),
 ("x.fillStyle=g;x.fillRect(p.x-VWK-60,p.y-VHK-160,VWK*2+120,VHK*2+320);","x.globalAlpha=VIGA;x.fillStyle=g;x.fillRect(p.x-VWK-60,p.y-VHK-160,VWK*2+120,VHK*2+320);x.globalAlpha=1;"),
 ("p.y<172&&p.x>1330&&p.x<1450)stepOut(49)","p.y<150&&p.x>1330&&p.x<1450)toWild()"),
 ("if(p.y<136&&p.x>a-20&&p.x<b+20)stepOut(w)","if(p.y<110&&p.x>a-20&&p.x<b+20)toWild()"),
 ("(p.north&&A2.ok?tpos.y<250:tpos.y<20&&","!WALKIN&&(p.north&&A2.ok?tpos.y<250:tpos.y<20&&"),
 ("if(p&&p.north>1&&tpos.y<300&&","if(p&&!WALKIN&&p.north>1&&tpos.y<300&&"),
 ("if(townSees(1392,340,120)){const u=(t/1400)%1;","if(0){const u=(t/1400)%1;"),
 # the white of a blow: only the one frame that is hit, not a second copy of the whole sheet
 ("x.drawImage(whiteOf(FGI.mob),r[0],r[1],r[2],r[3],px-r[4]*s","x.drawImage(whitePart(FGI.mob,r),0,0,r[2],r[3],px-r[4]*s"),
 # seen from the town he is not in the middle of the screen, so the shade has to reach further
 ("const k=camK(innerHeight),W=Math.ceil(innerWidth/k/TS)+8,H=Math.ceil(innerHeight/k/TS)+8,","const k=camK(innerHeight),W=Math.ceil(innerWidth/k/TS)+(GHOST?48:8),H=Math.ceil(innerHeight/k/TS)+(GHOST?24:8),"),
 ("x.fillRect(p.x-VWK-60,p.y-VHK-160,VWK*2+120,VHK*2+320);x.globalAlpha=1;for(const o of RM.props)if(o.lit","const GX=GHOST?1700:0;x.fillRect(p.x-VWK-60-GX,p.y-VHK-160-GX,VWK*2+120+GX*2,VHK*2+320+GX*2);x.globalAlpha=1;for(const o of RM.props)if(o.lit")]
for a,b in HIS[::-1]:s=s.replace(b,a)
# the open Gloomwood is painted as one piece: the same grain of ground runs on over the line between two parts
for a,b in(("const wetAt=(X,Y)=>{if(!RM)return false;","const wetAt=(X,Y)=>{if(!RM)return false;if(RM.wood?.hard?.[Math.floor(Y/TS)*GC+Math.floor(X/TS)])return false;"),
 ("im=g.createImageData(w,h),D8=im.data,sd=R()*100,look=","im=g.createImageData(w,h),D8=im.data,sd=W.sd??R()*100,YO=W.yo||0,look="),
 ("n1=vn(X/19+sd,y/15),n2=vn(X/47+9,y/39+sd),n3=vn(X/5.3,y/4.7+sd);\nconst fl=look","n1=vn(X/19+sd,(y+YO)/15),n2=vn(X/47+9,(y+YO)/39+sd),n3=vn(X/5.3,(y+YO)/4.7+sd);\nconst fl=look"),
 ("my=(y+((X/S.w/2|0)*7)%S.h)%(S.h*2)","my=(y+YO+((X/S.w/2|0)*7)%S.h)%(S.h*2)"),
 ("for(const q of[...W.trails,out]){m.beginPath();q.forEach(([X,Y],i)=>i?m.lineTo(X,Y):m.moveTo(X,Y));m.stroke()}for(const r of[RM.rooms[0]","for(const q of[...W.trails,...(W.open&&RM.seamN?[]:[out])]){m.lineWidth=(156-k*17)*(q.w||1);m.beginPath();q.forEach(([X,Y],i)=>i?m.lineTo(X,Y):m.moveTo(X,Y));m.stroke()}m.lineWidth=156-k*17;for(const r of W.open?[]:[RM.rooms[0]"),
 ("function gloom(D,w,h){const sd=wave*3.3;","function gloom(D,w,h){const sd=RM.wood?.sd??wave*3.3,YO=RM.wood?.yo||0;"),("m=vn(X/9+sd,y/7),k=.86+m*.2","m=vn(X/9+sd,(y+YO)/7),k=.86+m*.2"),
 ("for(const q of W.trails)for(let i=3;i<q.length-2;i+=4){","for(const q of W.trails)if(!q.dark)for(let i=3;i<q.length-2;i+=W.open?6:4){"),
 ("for(const s of[-1,1])W.lamps.push({x:door.x+s*78,y:RM.top+4});\nW.pads","if(!(W.open&&RM.seamN))for(const s of[-1,1])W.lamps.push({x:door.x+s*78,y:RM.top+4});\nW.pads"),
 ("const ok=(X,Y)=>stands(X,Y,16)&&W.wet(X,Y)>1.5&&","const ok=(X,Y)=>stands(X,Y,16)&&W.wet(X,Y)>1.5&&!(W.open&&(Y<190||Y>RM.h-190))&&"),
 ("W.flies=Array.from({length:70}","if(W.open)for(let k=0;k<420;k++){const X=R()*RM.w,Y=R()*RM.h;if(stands(X,Y,14)&&W.wet(X,Y)>1.3)W.small.push({x:X,y:Y,t:R()<.86?0:3,s:R()*7})}W.small.sort((a,b)=>a.y-b.y);W.flies=Array.from({length:W.open?120:70}")):
    if b not in s:
        assert s.count(a)>=1,(s.count(a),a);s=s.replace(a,b)
for a,b in HIS:assert a in s,a;s=s.replace(a,b)
s=re.sub(r"(TOWN=IM\(')data:image/webp;base64,[A-Za-z0-9+/=]+'",lambda m:m[1]+open(R+'art-source/world/tiles/town.b64').read()+"'",s,count=1)
s=s.replace("for(const f of FOLK)if(f.bg.width)x.drawImage(f.bg,f.bx,f.by);","")
for a,b in LRP+[LRT]:assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
s=s.replace('</body></html>','\n<script>/*GEAR*/\n'+open(R+'art-source/items/gear.js').read().replace('/*GROK*/',open(R+'art-source/items/grok.js').read()).replace('/*PICS*/{}',open(R+'art-source/items/pics.json').read())+'/*GEAREND*/</script></body></html>')
# the running heroes: their own pictures, no lean and no stretch
RJ,RS=open(R+'art-source/run/run.js').read().split('/*SPLIT*/')
i=s.index('/* ---- the hero runs: he leaves the ground');j=s.index('finally{x.restore()}}}',i)+len('finally{x.restore()}}}');s=s[:i]+RS.strip()+s[j:]
i=s.rindex('/* ====',0,s.index('BUILD 105: open hands'));s=s[:i]+RJ+s[i:]
q="g.drawImage(d.im,B[0],B[1],B[2],B[3],0,0,B[2],B[3])}}else{const[G,c,X,Y,t,sx,sy]=T";assert s.count(q)==1;s=s.replace(q,q.replace('d.im','R2&&k=="b"?R2.im:d.im'))
for a,b in(("function palCut(d,r,st){","function palCut(d,r,st,R2){"),("const B=d.rec[b[o]];add(","const B=R2&&!o?R2.R:d.rec[b[o]];add("),("g.drawImage(d.im,R[0],R[1],R[2],R[3],0,0,R[2],R[3]);g.restore()}","g.drawImage(R.im||d.im,R[0],R[1],R[2],R[3],0,0,R[2],R[3]);g.restore()}"),("if(b[o]>=0){const B=d.rec[b[o]];g.translate(","if(b[o]>=0){const B=R2&&!o?R2.R:d.rec[b[o]];g.translate(")):assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
# the Frozen Walker's and the Grave Wolf's blows, fetched once Act 2 is there
s=s.replace('</body></html>',"\n<script>/*FEEL*/{let n=0;const go=()=>{if(!A2.ok)return setTimeout(go,900);const q=document.createElement('script');q.src='mob_snow.js';q.onload=()=>q.remove();q.onerror=()=>{q.remove();if(n++<4)setTimeout(go,9000)};document.head.append(q)};setTimeout(go,3000)}/*FEELEND*/</script></body></html>")
s=s.replace('</body></html>','\n<script>/*FEEL*/\n'+open(R+'art-source/smooth/feel.js').read()+'/*FEELEND*/</script></body></html>')
s=s.replace('</body></html>','\n<script>/*GATE*/\n'+open(R+'art-source/smooth/pace.js').read()+open(R+'art-source/portal/portal.js').read().replace('/*GATE*/null',open(R+'art-source/portal/pics.json').read())+'/*GATEEND*/</script></body></html>')
BR=R+'art-source/skills/'
# the skill pictures are files of their own, so the page stays small enough to be shown to everyone
for n,q in(('bar','icons_bar'),('pal','icons_pal'),('nec','icons_nec'),('sor','icons_sor')):open(R+'app/src/main/assets/sk'+n+'.js','w').write('(window.SKART=window.SKART||{}).'+n+'='+open(BR+q+'.json').read()+';')
s=s.replace('</body></html>','\n<script src="skbar.js"></script><script src="skpal.js"></script><script src="sknec.js"></script><script src="sksor.js"></script></body></html>')
s=s.replace('</body></html>','\n<script>/*BARB*/\n'+open(BR+'barb.js').read().replace('/*DATA*/',open(BR+'data.js').read()+open(BR+'paldata.js').read()+open(BR+'necdata.js').read()+open(BR+'sordata.js').read()).replace('/*PAL*/',open(BR+'pal.js').read()).replace('/*NEC*/',open(BR+'nec.js').read()).replace('/*SOR*/',open(BR+'sor.js').read()).replace('/*UI*/',open(BR+'ui.js').read())+'/*BARBEND*/</script></body></html>')
s=s.replace('<script>','<script>/*BMP*/\n'+open(R+'art-source/smooth/bmp.js').read()+'/*BMPEND*/</script>\n<script>',1)
for a in("Math.abs(X-p.x)<760&&Math.abs(Y-p.y)<520","Math.abs(X-p.x)>900||Math.abs(Y-p.y)>640"):s=s.replace(a,re.sub(r"(760|900)",lambda m:"Math.max("+m[0]+",VWK+110)",re.sub(r"(520|640)",lambda m:"Math.max("+m[0]+",VHK+170)",a)))
for a,b,n in LAG152:k=s.count(a);assert k==n if n else k,(k,a);s=s.replace(a,b)
# build 157: the world is drawn smooth, unless Picture is Fast
if "x.imageSmoothingEnabled=false;hud();" in s:
    s=s.replace("x.imageSmoothingEnabled=false;hud();","x.imageSmoothingEnabled=OPT.pic!='fast';x.imageSmoothingQuality=OPT.pic=='sharp'?'medium':'low';hud();",1)
open(f,'w').write(s);print('b52',len(s)/1e6)
