# rebuilds app/src/main/assets/index.html from the sources in this folder. Safe to run again and again. act2data.py makes act2.js
import subprocess,re
import os
R=os.path.dirname(os.path.abspath(__file__))+'/../../';f=R+'app/src/main/assets/index.html';s=open(f).read()
import re as _q
s=_q.sub(r'\n*/\*B(48|49|50|51|52|53|54)START\*/.*?/\*B\1END\*/\n*','\n',s,flags=_q.S)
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
    if b in s or(a not in s and 'LASTW=60' in s):pass
    else:assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
    if src:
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
    if a not in s:
        if b in s or'LASTW=60' in s:return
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
rs("LASTW=48","LASTW=60");rs("w>=LASTW?'The Last Grave':(","w==48?'The Last Grave':(");rs("w>=43&&w<LASTW?'Hell'","w>=43&&w<48?'Hell'")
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
s=s[:i].rstrip('\n')+A+open(R+'art-source/world/b51.js').read()+Z+'\n/*B52START*/\n'+open(R+'art-source/world/b52.js').read()+'\n/*B52END*/\n/*B53START*/\n'+open(R+'art-source/world/b53.js').read()+'\n/*B53END*/\n/*B54START*/\n'+open(R+'art-source/world/b54.js').read()+open(R+'art-source/world/boot.js').read()+'\n/*B54END*/\n'+s[i:]
s=s.replace("const BUILD='50 (APK 43)'","const BUILD='51 (APK 44)'")
s=s.replace("const BUILD='51 (APK 44)'","const BUILD='52 (APK 45)'")
def r3(a,b):
    global s
    if b in s:return
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
r3("const CROWD=w=>1.15*(","const CROWD=w=>.8625*(")
r3("const d=TI.door;if(d.width)x.drawImage(d,c-58,0,116,100);if(open&&!FL){x.fillStyle='#000';x.fillRect(c-27,34,54,62);x.strokeStyle='#ff6a1a';x.lineWidth=4;x.strokeRect(c-27,34,54,62);glowAt(c,70,80,'#ff8a3a',.7)}","wayOut(c)")
r3("function shout(k){if(!AC||muted)return;const b=shBuf(k);if(!b||!b.duration)return sfx('roar');","function shout(k){if(!AC||muted||!SHOUT[k])return;const b=shBuf(k);if(!b||!b.duration)return;")
r3("const worth=e=>practice||FL||e.b==2||wave>42?1:e.b?1.6:Math.max(1,lvOf(wave+1)-lvOf(wave));","const worth=e=>practice||FL||e.b==2?1:e.b?wave>42?1:1.6:4/3*(wave>42?1:Math.max(1,lvOf(wave+1)-lvOf(wave)));")
r3("let g=null,last='';for(const w of WPW.filter(w=>w<49||northOpen())){","if(northOpen()){const t=E(m,'div','','ac'),L=[...m.children];for(const a of[1,2])E(t,'button','Act '+(a==1?'One':'Two'),wpAct==a?'on':'',()=>{wpAct=a;wpMenuAgain()})}let g=null,last='';for(const w of WPW.filter(w=>wpAct==2&&northOpen()?w>=49:w<49)){")
s=s.replace("const BUILD='52 (APK 45)'","const BUILD='53 (APK 46)'")
s=s.replace("const BUILD='53 (APK 46)'","const BUILD='54 (APK 47)'")
r3("!e.idle)&&!inTown?.45:1)","!e.idle)&&!inTown?.2:1)")
s,n=_r.subn(r"FGI\.mini\s*=\s*IM\('data:image/webp;base64,[A-Za-z0-9+/=]+'\)",lambda m:"FGI.mini=IM('data:image/webp;base64,"+_b.b64encode(open(R+'art-source/world/fig/mini.webp','rb').read()).decode()+"')",s,count=1);assert n==1
open(f,'w').write(s);print('b52',len(s)/1e6)
for q in("w==48?'The Last Grave':(","w<48?'Hell'","Math.min(wave,59)","wave!=48)want","wave==49?walkHome","wave==48||wave==60","(TNOW?LIVE.get(49)","length:60}","[59,'Hroth']","!e.wolf&&d<250","MOBN?'#8ad8ff'","!e.wolf&&!e.sum","mother:['broken'","townPic()","QFACE[k]||QFACE","NAMES.hroth,()=>a2Need","wpAct==2","wave==60?'The wind"):
    if q not in s:print('MISSING',q)
