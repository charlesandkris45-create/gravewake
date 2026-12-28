# The sound of every skill, mixed from real recordings (all CC0: OpenGameArt, Kenney; the list is in SOURCES.txt).
#   SND=<folder with the zuujis-cc0/opengameart-* clones> python3 mix.py      -> snd.js, SOURCES.txt
import os,sys,re,subprocess,base64,json,numpy as np
from scipy.signal import butter,sosfilt
R=os.environ.get('SND','/home/claude/snd')+'/';SR=32000;here=os.path.dirname(os.path.abspath(__file__))
IX=[l.rstrip('\n').split('\t') for l in open(R+'pick.tsv')];USED=set();C={}
def find(n):
    L=[(r,f) for r,f in IX if f.endswith('/'+n)] or [(r,f) for r,f in IX if f.split('/')[-1].startswith(n+'.') or f.split('/')[-1]==n] or [(r,f) for r,f in IX if ('/'+f).find(n)>=0]
    assert L,n;return L[0]
def load(n):
    if n in C:return C[n]
    r,f=find(n);USED.add(f);b=subprocess.run(['ffmpeg','-v','quiet','-i',R+r+'/'+f,'-t','12','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    a=np.frombuffer(b,np.float32).astype(np.float64);a=a-a.mean();a/=np.abs(a).max()+1e-9;ix=np.where(np.abs(a)>.012)[0];C[n]=a[ix[0]:ix[-1]+1];return C[n]
def lay(n,at=0,g=1,r=1,lp=0,hp=0,ss=0,d=0,fi=0,fo=.12,rev=0,wob=0,even=0):
    a=load(n)
    if rev:a=a[::-1]
    a=a[int(ss*SR):]
    if r!=1:a=np.interp(np.arange(0,len(a)-1,r),np.arange(len(a)),a)
    if d:a=a[:int(d*SR)]
    a=a.copy()
    if lp:a=sosfilt(butter(3,lp,'low',fs=SR,output='sos'),a)
    if hp:a=sosfilt(butter(3,hp,'high',fs=SR,output='sos'),a)
    a/=np.abs(a).max()+1e-9
    if even:# a horn that throbs is ironed flat: its slow swell is measured and taken out
        e=np.sqrt(np.convolve(a*a,np.hanning(int(.09*SR))/int(.045*SR),'same'))+1e-4;a=a/np.maximum(e,.12*e.max());a/=np.abs(a).max()+1e-9
    if fi:k=min(len(a),int(fi*SR));a[:k]*=np.linspace(0,1,k)**1.5
    k=min(len(a),int(fo*SR));a[-k:]*=np.linspace(1,0,k)**1.5
    return int(at*SR),a*g
def mix(L,dur,room=.0,loud=.16):
    o=np.zeros(int(dur*SR))
    for q in L:
        i,a=lay(*q[0],**q[1]);a=a[:max(0,len(o)-i)];o[i:i+len(a)]+=a
    if room:# a stone vault: many small echoes that die away
        rn=np.random.default_rng(3);n=int(.9*SR);h=rn.normal(size=n)*np.exp(-np.arange(n)/SR*6.5);h=sosfilt(butter(2,[180,3800],'band',fs=SR,output='sos'),h);h/=np.sqrt((h*h).sum());N=len(o)+n;w=np.fft.irfft(np.fft.rfft(o,N)*np.fft.rfft(h,N),N)[:len(o)];o=o+w*room
    o=sosfilt(butter(2,38,'high',fs=SR,output='sos'),o)
    pk=np.abs(o).max()+1e-9;H=lambda a,f:sosfilt(butter(2,f,'high',fs=SR,output='sos'),a);o=o/pk;o=o+.7*H(np.tanh(o*3.5),650)# a phone has no bass: what is heavy must also be heard higher up
    z=H(o,250)+.8*H(o,1600);n=min(len(z),9600);e=np.convolve(z*z,np.ones(n)/9600,'same')**.5;# as loud as the ear finds it over a third of a second, sharp sounds counted for more
    o*=loud/(e.max()+1e-9)*1.55;o=np.tanh(o*1.15)/1.15# every one as loud as the next, whatever it was made from
    k=int(.10*SR);o[-k:]*=np.linspace(1,0,k);return o
def q(n,at=0,g=1,**k):return((n,at,g),k)
FS=lambda i:f'LEGIT_FIR_Fire_Staff {i}-Audio.wav'
S={
# ---- the Paladin: steel, bells and thunder
'slam':([q('qubodup-megaswosh1',0,.5),q('clang - Marker #9.wav',.12,.75,r=.8),q('bfh1_hit_02',.12,1),q('impact.9.ogg',.12,.8,r=.7),q('slam_03',.12,.8)],1.2,.25),
'zeal':([q('qubodup-megaswosh2',0,.7,r=1.35),q('80-CC0-RPG-SFX_0/metal_02.ogg',.03,.35),q('qubodupImpactMeat01',.05,.6)],.42,.05),
'charge':([q('footstep_wood_04',0,.6,r=.8),q('chainmail1.wav' if 0 else 'chain_03.ogg',0,.22,r=.7),q('footstep_wood_01',.12,.7,r=.8),q('footstep_wood_04',.24,.8,r=.8),q('qubodup-slomo1',0,.5,d=.4),q('clang - Marker #10.wav',.37,.6),q('slam_04',.37,1),q('impact.4.ogg',.37,.6)],1.15,.15),
'cleave':([q('qubodup-slomo1',0,.6,r=1.6),q('spell_fire_03.ogg',0,.7,r=.9),q(FS(1),.10,.8),q('clang - Marker #5.wav',.12,.35,r=1.4)],1.25,.15),
'judge':([q('qubodup-megaswosh1',.02,.55,r=.6),q('gong_01',.34,.7,r=.7),q('clang - Marker #7.wav',.35,.7),q('cannon_02',.35,1,r=.7),q('bfh1_rock_falling_03',.44,.35)],1.7,.45),
# a ding as it leaves the hand, then the air it pushes, round and round and further off
'hammer':([q('clang - Marker #3.wav',0,.55,r=1.3),q('gong_02',0,.25,r=1.9)]+[q('qubodup-megaswosh1',.10+i*.27,.85*(1-.085*i),r=.62+.05*(i%2),lp=2600,hp=160,fi=.10,fo=.16,d=.36) for i in range(9)],2.6,.12),
'bolt':([q('air_03',0,.45),q('sfx100v2_glass_05',.0,.35,r=.55),q('spell_fire_06.ogg',0,.5,hp=900),q('gong_02',0,.35,r=2)],.75,.3),
'holy':([q(FS(8),0,.9),q('spell_fire_04.ogg',.08,.45),q('gong_01',0,.55,r=.55),q('HolyAa',.05,.35,r=.5,lp=1500,d=1.5,fi=.2,fo=.6)],1.7,.45),
'ward':([q('gong_02',0,.7,r=.8),q('shieldhit.wav',0,.7,r=.8),q('qubodup-slomo1',0,.35),q('clang - Marker #11.wav',0,.35)],1.3,.4),
'fist':([q('thunder_01',.0,.35,ss=.0,d=.5,fi=.3),q('cannon_02',.45,1,r=.6),q('thunder_01',.44,.9,ss=.45,d=1.4,fo=.7),q('clang - Marker #10.wav',.45,.6,r=.8),q('LightningStrike',.44,.7)],1.95,.35),
'aura':([q('gong_01',0,.6,r=.62),q('HolyAa',.02,.45,r=.56,lp=1700,d=1.3,fi=.15,fo=.7),q('spell_fire_04.ogg',0,.12)],1.5,.5),
# ---- the Sorcerer: fire, ice and storm
# thrown: a sharp whoosh, then a low roar going away, like a torch swung past the ear. Landing: a heavy thump, then crackling
'fball':([q('qubodup-megaswosh1',0,.75,r=1.1),q(FS(9),0,.7),q('Flame.ogg',.06,.75,r=.8,lp=1500,d=.75,fi=.08,fo=.5),q('spell_fire_04.ogg',.1,.3,r=.8,fo=.4)],.9,.06),
'fbhit':([q('cannon_02',0,1,r=.62),q('bfh1_hit_02',0,.7,r=.75),q('bang_03',0,.5,r=.7),q('Flame.ogg',.08,.45,d=1,fi=.05,fo=.7),q('fire2' if 0 else 'spell_fire_03.ogg',.05,.4,r=.85)],1.25,.12),
'fwall':([q(FS(3),0,.9),q('spell_fire_03.ogg',.05,.6,r=.8),q('Flame.ogg',.15,.6,d=1.2,fi=.2,fo=.6)],1.5,.08),
'fhydra':([q('Beast Growl 1',.05,.75,r=.8),q('roar_05',.0,.7,r=.75),q(FS(8),0,.6),q('spell_fire_04.ogg',.2,.4)],1.35,.25),
'fnova':([q(FS(19),0,.9,d=1.4),q('bang_03',0,.8,r=.7),q('spell_fire_05.ogg',0,.55,ss=.25),q('spell_fire_03.ogg',.2,.4)],1.5,.18),
'meteor':([q('qubodup-slomo1',0,.45,r=.9,fi=.3),q(FS(14),0,.8,ss=.64,d=.75,fi=.25,fo=.08),q('Flame.ogg',0,.35,d=.7,fi=.4,fo=.05)],.78,.08),
'metehit':([q('explosion.ogg' if 0 else 'enemy_explosion.ogg',0,.9),q('cannon_02',0,1,r=.5),q('thunder_01',0,.5,ss=.55,d=1.4,fo=.8),q('bfh1_rock_falling_03',.12,.45),q('bfh1_rock_falling_01',.25,.35),q(FS(16),.03,.6)],1.9,.22),
'ibolt':([q('air_03',0,.55),q('ice.wav',0,.8),q('bfh1_glass_hit_02',.02,.35,r=.8)],.5,.12),
'icehit':([q('LedasLuzta33',0,.8,d=.6),q('bfh1_glass_breaking_02',0,.55,r=.75),q('impact.5.ogg',0,.4)],.6,.08),
'icetick':([q('LedasLuzta.ogg',0,.8,r=1.1),q('bfh1_glass_hit_01',0,.4)],.28,.0),
'farmor':([q('freeze.wav',0,.8,d=1.3),q('LedasLuzta4',.0,.7,r=.7),q('LedasLuzta5',.35,.5,r=.8)],1.4,.2),
'ihydra':([q('Beast Growl 1',.05,.6,r=.95),q('roar_05',0,.55,r=.9),q('freeze.wav',0,.8,ss=.35,d=1),q('LedasLuzta5',.05,.6)],1.3,.25),
'orb':([q('ice1.ogg',0,.75,d=2.0,fo=.6),q('freeze.wav',0,.6,r=.75,d=1.6,fo=.5),q('short wind sound',.0,.35,r=.8,d=1.8,fo=.6),q('LedasLuzta4',0,.6,r=.8)],2.1,.2),
'blizz':([q('sfx100v2_air_01',0,.55,lp=5200,fi=.3,fo=.8),q('short wind sound',0,.7,r=.75,fi=.2,fo=.8),q('freeze.wav',.1,.5,r=.8),q('bfh1_glass_falling_02',.6,.3),q('bfh1_glass_falling_04',1.2,.25)],2.5,.2),
'cbolt':([q('ElectricSpark',0,.9,ss=.2,d=.8),q('spark.wav',0,.6,d=.5)],.8,.05),
'tele':([q('LightningStrike',0,.75,r=1.15,d=.7),q('qubodup-slomo1',0,.6,r=1.9,rev=1),q('172206__fins__teleport',.05,.6,r=.9),q('spark.wav',.05,.35,d=.35)],.8,.25),
'lhydra':([q('Beast Growl 1',.05,.6,r=.9),q('roar_05',0,.55,r=.85),q('ElectricSpark',0,.8,d=1.1),q('thunder_01',0,.4,ss=.5,d=.9)],1.4,.25),
'zap':([q('ElectricSpark',0,.8,ss=.3,d=.3,r=1.2),q('groundhit.wav',0,.5)],.34,.0),
'chain':([q('LightningStrike',0,.95,r=1.1),q('ElectricSpark',.03,.7,ss=.25,d=.8),q('bang_01',0,.4,hp=300)],1.1,.12),
'tstorm':([q('thunder_01',0,1,d=2.5,fo=1.2),q('short wind sound',0,.25,d=1.8)],2.5,.2),
'strike':([q('LightningStrike',0,1),q('cannon_03',0,.6),q('thunder_01',.02,.5,ss=.6,d=1.1,fo=.7)],1.25,.15),
# ---- the Necromancer: bone, grave dirt and gas
# the bone cracks out of the ground, whistles away; the wet blow is heard where it lands
'bspear':([q('Deep Break 5.wav',0,1),q('Deep Break 9.wav',.03,.6),q('sfx100v2_air_03' if 0 else 'air_03',.08,.55,r=1.5,hp=1800),q('qubodup-megaswosh2',.08,.5,r=1.7,hp=1400)],.62,.10),
'pnova':([q('Compressed Gas Leak',0,.8,r=.7,lp=3000,d=1.5,fi=.04,fo=.8),q('fout-02',0,.4,r=.6,lp=2200),q('loop_bubbles_1',.1,.5,d=1.3,fi=.1,fo=.6),q('slime_09',0,.5,r=.7)],1.7,.2),
'bwall':([q('shake.flac',0,.55,ss=1,d=.8,fo=.4),q('BoneSplosion',0,.9,r=.9),q('Deep Break 2.wav',.08,.8),q('Deep Break 7.wav',.2,.7),q('bfh1_rock_breaking_02',.05,.4)],1.15,.18),
'orain':([q('qubodup-megaswosh1',0,.8,r=.6),q('Wet Break 7.wav',0,.8,r=.8),q('slime_03',.05,.3)],.8,.15),
'orhit':([q('BoneSplosion',0,.9,r=.8),q('impactcrunch02',0,.6),q('bones-2.ogg',.1,.6),q('cannon_02',0,.6,r=.8),q('Deep Break 3.wav',.35,.5),q('Deep Break 8.wav',.55,.4)],1.4,.2),
'cexp':([q('Wet Break 7.wav',0,.9,r=.75),q('bang_03',0,.8,r=.7),q('splash_04',.02,.7,r=.8),q('Wet Break 4.wav',.1,.6,r=.8),q('water-splash-slime-sfx/slime_09',.2,.4)],1.05,.12),
'rskel':([q('skeleton1sfx',0,.8,ss=.45,d=1.4,fo=.5),q('Earth Element Magic Spell_3',0,.6,r=.7,d=1.5),q('Deep Break 3.wav',.1,.6),q('Deep Break 9.wav',.45,.6),q('GhostMoan01.wav',0,.35,d=1.5,fi=.3,fo=.6)],1.7,.3),
'smage':([q('fout-02',0,.55,r=.7),q('skeleton2sfx',0,.7,d=1.1),q('GhostOhh.ogg',.1,.45,r=.6),q('Deep Break 4.wav',0,.5)],1.4,.35),
'golem':([q('shake.flac',0,.9,ss=.9,d=1.5,fo=.7),q('Beast Growl 4.wav',.25,.8,r=.75,d=1.4,fo=.5),q('cannon_02',0,.8,r=.5),q('bfh1_rock_falling_03',.2,.5),q('bfh1_rock_breaking_02',.0,.5)],1.8,.25),
'gstomp':([q('cannon_02',0,.9,r=.5),q('bfh1_hit_02',0,1,r=.8),q('bfh1_rock_falling_01',.05,.35)],.75,.1),
'hound':([q('dog-snarl.flac',.02,.9,r=.68),q('dog-growl.flac',.30,.8,r=.62),q('80-CC0-creature-SFX_0/howl.ogg',.45,.5,r=.6),q('GhostMoan05.wav',0,.35)],1.5,.35),
'revive':([q('fout-01',0,.5,r=.75,d=1.5,fo=.6),q('Dieing Beast.wav',.25,.7,r=.7,rev=1),q('GhostMoan01.wav',0,.5,d=1.6),q('Wet Break 4.wav',.3,.4)],1.8,.4),
'amp':([q('fout-02',0,.7,r=.7),q('Demon Growl.wav',0,.7,ss=.4,d=1.1,fo=.5),q('gong_02',0,.45,r=.6)],1.25,.4),
'weak':([q('fout-03',0,.55,r=.75,d=1.2,fo=.5),q('GhostOhh2.ogg',.05,.75,r=.55)],1.4,.45),
'gaze':([q('ghostbreath',0,.8,ss=.6,d=1.4,fi=.2,fo=.6),q('GhostOo.ogg',.1,.6,r=.6,d=1.3),q('gong_01',0,.25,r=.5)],1.6,.45),
'decrep':([q('powerdown.wav',0,.35,r=.7,ss=.3,d=1.3,lp=900),q('fout-01',0,.6,r=.5,d=1.4,fo=.6),q('GhostMoan02.wav',0,.6,ss=2,d=1.4,fi=.2)],1.6,.45),
'pact':([q('as_d_laugh.wav',.05,.8,r=.7,fo=.4),q('fout-02',0,.6,r=.6),q('Deep Break 6.wav',0,.4)],1.7,.45),
'soulhit':([q('80-CC0-RPG-SFX_0/spell_01.ogg',0,.8,r=.75),q('GhostAaah',0,.35,r=.6,d=.5)],.55,.2),
# ---- the Barbarian: weight. His own voice stays, this is what lies under it
'bcleave':([q('qubodup-megaswosh1',0,.8,r=.75),q('slam_04',.10,.9),q('bfh1_hit_02',.10,.8,r=.9),q('80-CC0-RPG-SFX_0/metal_02.ogg',.10,.25,r=.8)],.6,.06),
'leap':([q('qubodup-slomo1',0,.8,r=1.6,rev=0),q('cannon_02',.3,1,r=.55),q('bfh1_hit_02',.3,.9,r=.8),q('bfh1_rock_breaking_02',.12,.4),q('bfh1_rock_falling_03',.38,.5)],1.35,.18),
# a grunt with each swing, and an axe that cuts air
'dswing':([q('grunt_05.ogg',0,1,r=.80),q('qubodup-megaswosh1',.03,.8,r=.95),q('80-CC0-RPG-SFX_0/metal_02.ogg',.07,.22,r=.9),q('grunt_04.ogg',.27,1,r=.76),q('qubodup-megaswosh1',.30,.9,r=.80),q('slam_04',.34,.35,r=1.1)],.78,.05),
'whirl':([q('qubodup-megaswosh1',0,.9,r=.7),q('swosh_22',.05,.5,r=.7)],.5,.05),
'split':([q('cannon_02',0,1,r=.5),q('shake.flac',0,.8,ss=1,d=1.4,fo=.7),q('bfh1_rock_breaking_02',0,.7,ss=.3),q('bfh1_rock_breaking_03',.12,.6,r=.8),q('bfh1_rock_falling_03',.3,.5),q('bfh1_rock_falling_01',.5,.4)],1.6,.2),
'howl':([q('80-CC0-creature-SFX_0/howl.ogg',.1,.8,r=.5),q('growl_0.flac',0,.5,r=.7),q('short wind sound',0,.35)],1.4,.5),
'ishout':([q('clang - Marker #10.wav',.0,.8,r=.75),q('clang - Marker #8.wav',.05,.6,r=.8),q('chain_03.ogg',.02,.2,r=.6),q('bfh1_hit_02',0,.6)],1.3,.25),
'roar':([q('monster_roar.wav',0,.6,r=.8,d=1.3,fo=.5),q('shake.flac',0,.8,ss=1,d=1.2,fo=.6),q('cannon_02',0,.6,r=.5)],1.4,.25),
'bcall':([q('stomp_01',0,1,r=.8),q('stomp_01',.24,.8,r=.75),q('Wet Break 1.wav',0,.45,r=.7),q('splash_04',.05,.5,r=.7),q('stomp_01',.75,1,r=.8),q('stomp_01',.99,.8,r=.75)],1.35,.15),
'whorn':([q('theircoming3_0',0,1,d=1.9,hp=170,fi=.09,fo=.9,even=1)],2.0,.4),
'zerk':([q('Beast Growl 4.wav',0,.6,r=1.1,d=1.3,fo=.5),q('growl_0.flac',0,.7,r=.8),q('cannon_02',.11,1,r=.5),q(FS(1),.11,.6),q('stomp_01',.5,.7),q('stomp_01',.72,.6)],1.4,.2),
# ---- what everything shares
'hit1':([q('bfh1_hit_06',0,.8,r=1.05),q('impact.4.ogg',0,.5,hp=250)],.22,.0,.12),
'hit2':([q('slam_04',0,.8,r=1.35),q('bfh1_hit_02',0,.6,r=1.4)],.24,.0,.12),
'hit3':([q('sfx100v2_hit_01',0,.8,r=.95),q('impact.5.ogg',0,.5,r=.9)],.24,.0,.12),
'swing1':([q('qubodup-megaswosh2',0,1,r=1.2)],.3,.0,.10),
'swing2':([q('qubodup-megaswosh1',0,1,r=1.25)],.3,.0,.10),
'hurt':([q('qubodupImpactMeat02',0,1,r=.7),q('bfh1_hit_06',0,.6)],.3,.05,.14),
'die1':([q('Wet Break 6.wav',0,.7,r=.8),q('zombieDeath3.wav',0,.6,r=.8),q('footstep_wood_04',.2,.5,r=.7)],.6,.08,.12),
'die2':([q('Deep Break 7.wav',0,.8),q('zombieDeath4.wav',0,.5,r=.75),q('bones-2.ogg',.1,.4,ss=.3)],.6,.08,.12),
'bshit':([q('Wet Break 6.wav',0,.9,r=.9),q('bfh1_hit_02',0,.8),q('impactcrunch02',0,.5)],.42,.05),
'scythe':([q('qubodup-megaswosh1',.0,.9,r=.62),q('80-CC0-RPG-SFX_0/metal_02.ogg',.05,.25,r=.7),q('clang - Marker #3.wav',.08,.16,r=1.5),q('qubodup-megaswosh1',.27,1,r=.56),q('GhostMoan05.wav',0,.22,d=.8,fo=.4)],.95,.28),
# everything drags inward: a breath drawn backwards, then the graves shut
'gpull':([q('ghostbreath',0,.8,ss=.4,d=.55,rev=1,r=1.1,fi=.3,fo=.03),q('qubodup-slomo1',0,.7,r=1.6,rev=1,d=.5),q('GhostOhh.ogg',0,.4,r=.55,d=.6),q('cannon_02',.47,.9,r=.55),q('Deep Break 3.wav',.47,.5,r=.8)],1.15,.35),
# the sky answers: far voices, a deep bell, glass that rings the wrong way round
# Meteor Storm: the sky breaks, every star lands like a shell, and the great one comes with a boom of its own
'starcall':([q('cannon_02',0,1,r=.45),q('bang_03',0,.8,r=.5),q('enemy_explosion.ogg',.02,.7,r=.7),q('thunder_01',.05,.7,ss=.4,d=1.7,fo=1.1)],2.0,.35),
'starbig':([q('cannon_02',0,1,r=.4),q('bang_03',0,.9,r=.45),q('enemy_explosion.ogg',0,.8,r=.6),q('thunder_01',.03,.6,ss=.5,d=1.1,fo=.6),q('shake.flac',.1,.5,ss=1,d=1,fi=.5,fo=.15)],1.3,.3),
'rock1':([q('cannon_02',0,1,r=0.5),q('bang_03',0,.85,r=0.52),q('enemy_explosion.ogg',0,.75,r=0.75),q('bfh1_rock_falling_01',.06,.45,r=.8),q('thunder_01',.03,.3,ss=.55,d=.9,fo=.7)],1.2,.18),
'rock2':([q('cannon_02',0,1,r=0.43),q('bang_03',0,.85,r=0.45),q('enemy_explosion.ogg',0,.75,r=0.68),q('bfh1_rock_breaking_02',.06,.45,r=.8),q('thunder_01',.03,.3,ss=.55,d=.9,fo=.7)],1.2,.18),
'rock3':([q('cannon_02',0,1,r=0.57),q('bang_03',0,.85,r=0.59),q('enemy_explosion.ogg',0,.75,r=0.82),q('bfh1_rock_falling_03',.06,.45,r=.8),q('thunder_01',.03,.3,ss=.55,d=.9,fo=.7)],1.2,.18),
'boom':([q('bang_03',0,.9,r=.8),q('cannon_02',0,.7,r=.7),q('bfh1_rock_falling_03',.08,.25)],.85,.12),
'cast':([q('qubodup-slomo1',0,.7,r=1.7),q('fout-02',0,.3,r=.9)],.5,.15,.10),
'portal':([q('Teleport4.flac',0,.35,lp=2600,r=.7,d=2),q('short wind sound',0,.7,r=.8,d=1.8),q('gong_01',0,.3,r=.5)],2.0,.4),
}
if __name__=='__main__':
    for k,v in S.items():
        for l in v[0]:
            try:find(l[0][0])
            except AssertionError:print('MISSING',k,l[0][0])
    only=sys.argv[1:];O={};T=0;os.makedirs('/tmp/snd',exist_ok=True)
    for k,v in S.items():
        if only and k not in only:continue
        L,d,room=v[:3];o=mix(L,d,room,*v[3:]);p=f'/tmp/snd/{k}'
        subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a','64k',p+'.mp3'],input=o.astype(np.float32).tobytes(),check=True)
        b=open(p+'.mp3','rb').read();T+=len(b);O[k]=base64.b64encode(b).decode()
        Z=np.abs(np.fft.rfft(o*np.hanning(len(o))))**2;F=np.fft.rfftfreq(len(o),1/SR);w=o[int(np.argmax(np.abs(o)))-1000:][:4000];Y=np.sort(np.abs(np.fft.rfft(w*np.hanning(len(w))))**2)[::-1]
        print(f'{k:8s} {len(o)/SR:.2f}s peak {np.abs(o).max():.2f} rms {(o*o).mean()**.5:.3f} centre {(Z*F).sum()/Z.sum():5.0f} Hz  one-note {Y[:3].sum()/Y.sum()*100:3.0f}%')
    if not only:
        open(here+'/../../../app/src/main/assets/snd.js','w').write('window.SNDB='+json.dumps(O,separators=(',',':'))+';window.sndIn&&sndIn();\n')
        open(here+'/SOURCES.txt','w').write('Every sound in snd.js is mixed from these recordings. All were published as CC0 (public domain) on OpenGameArt.org.\nThe first part of each path is the name of its page there: opengameart.org/content/<name>\n\n'+'\n'.join(sorted(USED))+'\n')
        print(len(O),'sounds',T//1024,'KB')
