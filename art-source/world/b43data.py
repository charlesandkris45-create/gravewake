# the pictures and sounds that go in front of b43.js: the Gravewaker's sheets, the hydras' sheet, the shouts
import base64,os
W=os.path.dirname(os.path.abspath(__file__))+'/';R=W+'../'
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
def data():
    return ('const WKI=['+','.join(f"IM('data:image/webp;base64,{b(R+f'gravewaker/p{i}.webp')}')" for i in(1,2,3))+'];\nconst SHOUT={'+','.join(f"{k}:'{b(R+f'shouts/{k}.mp3')}'" for k in('roar','iron','howl','blood','horn'))+'};\nFG.hyd='+open(W+'fig/hyd.json').read()+f";FGI.hyd=IM('data:image/webp;base64,{b(W+'fig/hyd.webp')}');\n"+f"const BTNPIC={{dodge:'data:image/webp;base64,{b(W+'fig/ic_dodge.webp')}',portal:'data:image/webp;base64,{b(W+'fig/ic_portal.webp')}'}};\n"+'const FXPIC={'+','.join(f"{k}:'data:image/webp;base64,{b(W+f'fig/fx_{k}.webp')}'" for k in('poison','broken','weak','might','web','stun','slow'))+'};\n')
