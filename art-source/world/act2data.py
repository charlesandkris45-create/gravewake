# everything Act Two needs to be seen, in one file that is fetched only when somebody goes north: app/src/main/assets/act2.js
import base64,json,os
h=os.path.dirname(os.path.abspath(__file__));d=h+'/fig/';b=lambda f:'data:image/webp;base64,'+base64.b64encode(open(d+f+'.webp','rb').read()).decode();j=lambda f:json.load(open(d+f+'.json'))
P={k:b(v) for k,v in dict(north='north',norse='norse',mob2='mob2',mini2='mini2',g_hroth='g_hroth',town='stillbone',ribs='ribs',relics2='relics2',lair='lair_hroth',lairhall='lairhall_hroth').items()}
D=dict(pic=P,map=dict(north=j('north'),norse=j('norse'),mob2=j('mob2'),mini2=j('mini2'),g_hroth=j('g_hroth'),still=j('stillbone'),relics2=j('relics2')),face={k:b('face_'+k) for k in('brynja','sigge','hask','runa','eyvind','inga')})
o=h+'/../../app/src/main/assets/act2.js';open(o,'w').write('ACT2('+json.dumps(D,separators=(',',':'))+')\n');print('act2',os.path.getsize(o)/1e6)
