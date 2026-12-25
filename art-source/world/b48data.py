# pictures for b48.js: the painted lairs, their passages, the shrines and the chest
import base64,json,os
d=os.path.dirname(os.path.abspath(__file__))+'/fig/';b=lambda f:'data:image/webp;base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
K='varkhul silith ignar morveth maw bile'.split()
print('const LAIRART='+json.dumps({k:[b(f'lair_{k}.webp'),b(f'lairhall_{k}.webp')] for k in K},separators=(',',':'))+',FNA='+json.dumps(b('finds.webp'))+',FNM='+open(d+'finds.json').read()+';')
