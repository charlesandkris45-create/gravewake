# pictures for b49.js: the gravedigger priest and his room, the story things, the faces
import base64,json,os
d=os.path.dirname(os.path.abspath(__file__))+'/fig/';b=lambda f:'data:image/webp;base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
print("FG.g_sexton="+open(d+'g_sexton.json').read()+";FGI.g_sexton=IM('"+b('g_sexton.webp')+"');LAIRIM.sexton=['"+b('lair_sexton.webp')+"','"+b('lairhall_sexton.webp')+"'].map(IM);const RELM="+open(d+'relics.json').read()+",RELI=IM('"+b('relics.webp')+"'),QFACE="+json.dumps({k:b(f'face_{k}.webp') for k in('elder','guard','elsbeth','wren','odo','joss','tobin','sexton','alch')},separators=(',',':'))+';')
