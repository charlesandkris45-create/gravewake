import base64,json,os
d=os.path.dirname(os.path.abspath(__file__))+'/fig/';b=lambda f:'data:image/webp;base64,'+base64.b64encode(open(d+f,'rb').read()).decode()
print("FG.town1="+open(d+'town1.json').read()+";FGI.town1=IM('"+b('town1.webp')+"');const TROAD="+open(d+'town.json').read()+';')
