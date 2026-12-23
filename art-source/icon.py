from PIL import Image,ImageDraw
import numpy as np,os
H=os.path.dirname(os.path.abspath(__file__)); im=Image.open(H+'/title.png').convert('RGB'); R=H+'/../app/src/main/res/'
V=378; cx=689; y0=216; F=int(V*1.5); X0=cx-F//2; Y0=y0-(F-V)//2
a=np.array(im.crop((X0,Y0,X0+F,Y0+F))).astype(np.float32); yy,xx=np.mgrid[:F,:F]; gx=xx+X0; gy=yy+Y0
r=np.hypot(gx-690,gy-163); sky=np.array([16,28,46],np.float32)+(np.clip((gy-20)/250,0,1)[...,None])*np.array([32,46,56],np.float32)
moon=np.array([222,246,248],np.float32)-np.clip(r/122,0,1)[...,None]**3*np.array([50,34,26],np.float32); halo=np.clip(1-(r-122)/150,0,1)[...,None]**2
c=np.where((r<122)[...,None],moon,sky*(1-halo*.55)+np.array([110,150,176],np.float32)*halo*.55); t=np.clip((244-gy)/14,0,1)[...,None]; t[(np.abs(gx-689)<19)&(gy>229)]=0; a=a*(1-t)+c*t
b=np.array(Image.fromarray(a.clip(0,255).astype(np.uint8)).resize((432,432),Image.LANCZOS)).astype(np.float32); y,x=np.mgrid[:432,:432]; s=432/F; sx,sy=(689-X0)*s,(455-Y0)*s
near=np.exp(-(np.maximum(np.abs(x-sx)-30,0)/34)**2)[...,None]; b*=.66+.38*near
b+=np.exp(-((x-sx)/44)**2-((y-sy)/96)**2)[...,None]*np.array([14,104,58]); b*=1-.6*np.clip((np.hypot(x-216,y-216)-118)/130,0,1)[...,None]; b=(b-128)*1.12+138
o=Image.fromarray(b.clip(0,255).astype(np.uint8)); o.save(R+'drawable-nodpi/icon_bg.png'); Image.new('RGBA',(432,432),(0,0,0,0)).save(R+'drawable-nodpi/icon_fg.png')
v=o.crop((72,72,360,360)); m=Image.new('L',(1152,1152),0); ImageDraw.Draw(m).rounded_rectangle((0,0,1151,1151),230,fill=255); q=v.convert('RGBA').resize((288,288)); q.putalpha(m.resize((288,288),Image.LANCZOS)); q.resize(Image.open(R+'drawable/icon.png').size,Image.LANCZOS).save(R+'drawable/icon.png')
P=Image.new('RGB',(1000,340),(120,130,140))
for (z,rr),X in zip(((288,144),(288,70),(120,60),(56,28)),(20,330,650,800)):
    k=v.resize((z,z),Image.LANCZOS); m=Image.new('L',(z*4,z*4),0); ImageDraw.Draw(m).rounded_rectangle((0,0,z*4-1,z*4-1),rr*4,fill=255); P.paste(k,(X,26),m.resize((z,z),Image.LANCZOS))
P.save('/tmp/hs/icon_prev.png')
