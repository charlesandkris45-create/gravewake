"""Charles's own music -> music.js, with where each loop begins and ends. python3 pack.py"""
import subprocess,base64,json,os,numpy as np
H=os.path.dirname(os.path.abspath(__file__));O={}
for n in('town','dungeon'):
    b=subprocess.run(['ffmpeg','-v','quiet','-i',f'{H}/{n}.mp3','-ac','1','-ar','44100','-f','f32le','-'],capture_output=True).stdout;a=np.frombuffer(b,np.float32);w=np.where(np.abs(a)>.004)[0];d=len(a)/44100
    r=lambda q:round(float((q*q).mean()**.5),3);print(n,'length',round(d,3),'sound from',round(w[0]/44100,3),'to',round(w[-1]/44100,3),'loud at start',r(a[w[0]:w[0]+8820]),'at end',[r(a[w[-1]-int(k*44100):w[-1]-int((k-.25)*44100)]) for k in(2,1,.5,.25)])
    O[n]=dict(d=base64.b64encode(open(f'{H}/{n}.mp3','rb').read()).decode(),a=round(w[0]/44100,4),b=round(w[-1]/44100,4))
open(H+'/../../../app/src/main/assets/music.js','w').write('window.MUSB='+json.dumps(O,separators=(',',':'))+';\n')
