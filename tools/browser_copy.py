# A browser copy may hold 256 MiB in all. The phone app keeps full quality; for the browser the running pictures are pressed
# a little harder, the ones never shown are blanked, and the one song that is a whole mp3 file is made smaller.
# use: python3 tools/browser_copy.py FOLDER   (a copy of app/src/main/assets, changed in place)
import sys,glob,json,base64,subprocess,os,cv2,numpy as np
D=sys.argv[1];SKIP={'bar':(5,13),'pal':(5,13),'nec':(1,3,5,9,11,13),'sor':()}
for f in sorted(glob.glob(D+'/hero_*_run*.js')):
    s=open(f).read();i=s.index('{');d=json.loads(s[i:-1]);im=cv2.imdecode(np.frombuffer(base64.b64decode(d['img'].split(',')[1]),np.uint8),-1)
    for k in SKIP[os.path.basename(f)[5:8]]:
        for r in d['fr'][k]:im[r[1]:r[1]+r[3],r[0]:r[0]+r[2]]=0
    b=cv2.imencode('.webp',im,[cv2.IMWRITE_WEBP_QUALITY,74])[1];d['img']='data:image/webp;base64,'+base64.b64encode(b).decode();open(f,'w').write(s[:i]+json.dumps(d,separators=(',',':'))+')')
# the bosses' and the regular enemies' sheets, a little harder too
import re
for n in('mob_act1','mob_snow','boss_sexton','boss_silith','boss_varkhul','boss_warden','boss_captain','boss_morveth','big_waker1','big_waker2','big_waker3',*[os.path.basename(x)[:-3] for x in glob.glob(D+'/a2_*.js')+glob.glob(D+'/bst_*.js')+[x for x in glob.glob(D+'/hero_*.js') if '_run' not in x]],'mob_crys','mob_burn','mob_hell','mob_void','act2','sheets','skpal','sksor','skbar','sknec'):
    f=f'{D}/{n}.js';s=open(f).read()
    def press(q):
        im=cv2.imdecode(np.frombuffer(base64.b64decode(q[1]),np.uint8),-1)
        if im is None:return q[0]
        b=base64.b64encode(cv2.imencode('.webp',im,[cv2.IMWRITE_WEBP_QUALITY,35 if n in('mob_snow','mob_crys','mob_burn') else 78 if n in('act2','sheets') or n[:2]=='sk' else 72])[1]).decode();return 'data:image/webp;base64,'+(b if len(b)<len(q[1]) else q[1])
    open(f,'w').write(re.sub(r'data:image/webp;base64,([A-Za-z0-9+/=]+)',press,s))
m=D+'/songs/gravewaker.mp3'
if os.path.getsize(m)>9e6:subprocess.run(['ffmpeg','-v','error','-y','-i',m,'-b:a','112k','/tmp/gw_small.mp3'],check=True);os.replace('/tmp/gw_small.mp3',m)
# (the old Act 2 monsters are only a stand-in now, so they are pressed hardest)
# the other songs are Ogg inside a .js file: the same sound at a lower rate
for f in glob.glob(D+'/songs/*.js'):
    s=open(f).read();q=re.search(r'"((?:T2dnUw|ZkxhQ)[A-Za-z0-9+/=]+)"',s)
    if not q:continue
    open('/tmp/so.ogg','wb').write(base64.b64decode(q[1]));subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/so.ogg','-map','0:a','-c:a','libopus','-b:a','56k','/tmp/so2.ogg'],check=True)
    b=base64.b64encode(open('/tmp/so2.ogg','rb').read()).decode()
    if len(b)<len(q[1]):open(f,'w').write(s.replace(q[1],b))
t=sum(os.path.getsize(os.path.join(a,x)) for a,_,c in os.walk(D) for x in c);print('total',t,'room left',268435456-t)
