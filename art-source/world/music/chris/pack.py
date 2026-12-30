"""Chris's songs, from his own build, into songs/ : one file a song, fetched only when it is needed.
python3 pack.py <the assets folder of gravewake-v104-lastlight.apk>
https://github.com/cmdil89/gravewake-lastlight/releases/download/v104/gravewake-v104-lastlight.apk
sha256 85fe2cbdb87eeaac45c5a1d98ed018108f69670fef1e67262c46646e5c9bea15. Left out: Valkorath's song and "rift"."""
import re,os,sys,shutil,base64
S=sys.argv[1].rstrip('/')+'/';O=os.path.dirname(os.path.abspath(__file__))+'/../../../../app/src/main/assets/songs/';os.makedirs(O,exist_ok=True)
big=lambda t:max(re.findall(r'[A-Za-z0-9+/=]{2000,}',t),key=len)
def put(k,b):
    r=base64.b64decode(b,validate=True);assert r[:4] in(b'OggS',b'fLaC'),k;open(O+k+'.js','w').write('(window.SONGD=window.SONGD||{}).'+k+'="'+b+'";\n');print(k,len(r))
for k in 'title camp north_town lastlight lastlight_storm gloomwood graveyard volcanic crystal abyss hell frozen testroom miniboss greatboss walkin death victory'.split():put(k,big(open(S+'area-audio/'+k+'.js').read()))
t=open(S+'bgm_data.js').read()
for k in('town','dungeon'):put(k,re.search(k+r':"([A-Za-z0-9+/=]+)"',t)[1])
shutil.copy(S+'gw/gravewaker_boss.mp3',O+'gravewaker.mp3')
