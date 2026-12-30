"""python3 pack.py <folder of make.py>  ->  app/src/main/assets/mob_act1.js"""
import sys,json,base64,os
D=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));M={};I={}
for k in('walker','scrapper','cimp','crawler','stalker'):M.update(json.load(open(f'{D}/{k}.json')));I[k]='data:image/webp;base64,'+base64.b64encode(open(f'{D}/{k}.webp','rb').read()).decode()
t=open(H+'/mob_act1.tpl.js').read().replace('@MAP@',json.dumps(M,separators=(',',':'))).replace('@IMG@',json.dumps(I))
open(H+'/../../app/src/main/assets/mob_act1.js','w').write(t);print(len(t)/1e6)
f=D+'/hulk.webp'
if os.path.exists(f):
    t=open(H+'/bst_hulk.tpl.js').read().replace('@MAP@',open(D+'/hulk.json').read()).replace('@IMG@','data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode());open(H+'/../../app/src/main/assets/bst_hulk.js','w').write(t);print('hulk',len(t)/1e6)
