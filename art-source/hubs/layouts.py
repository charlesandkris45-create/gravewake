import numpy as np
from build import noise,smooth,WARM,GOLD,BLUE,VIO,RED,W,H
ARCH=lambda a=.30,h=34:[[-.48,-.5+a*.72,h,-4],[.5-a*.72,.48,h,-4]]
def stillbone(t):
    p=t.put;n1=noise(t.pw,t.ph,150,1);n2=noise(t.pw,t.ph,40,2)
    EX=2050
    town=[(150,470),(500,430),(1100,430),(1900,430),(2230,440),(2290,700),(2280,1100),(2160,1370),(1700,1430),(1000,1440),(420,1420),(150,1250),(110,800)]
    road=[[(EX,-80),(EX,560),(1960,650),(1640,700),(1420,840),(1210,930)],[(1210,930),(1160,1100),(1180,1300),(1200,1560)],[(1210,930),(900,900),(640,930),(430,920)],[(1160,1100),(1500,1130),(1750,1140),(1960,1100)],[(900,900),(760,700),(720,620)],[(1210,930),(1130,740),(1110,630)]]
    g=t.tex('dirty_snow',.8);ins=t.poly(town);g=t.lay(g,'icy_rock',smooth(30,-70,ins+(n1-.5)*160),.8)
    mud=np.minimum.reduce([t.line([(430,900),(620,960)])-150,t.line([(1180,900),(1230,900)])-120,t.line([(1960,1080),(1800,1130)])-120,t.line([(380,1200),(520,1300)])-110]);g=t.lay(g,'frozen_mud',smooth(30,-50,mud+(n1-.5)*120+(n2-.5)*70)*.85,.7)
    d=np.minimum.reduce([t.line(q) for q in road]);g=t.lay(g,'winter_path',smooth(88,48,d+(n2-.5)*56+(n1-.5)*40)*.95,.62)
    # behind: the wood, the fence, and what is left of the beast
    for i in range(11):p('snowy_pine_group',30+i*170,300-(i%3)*34,310,i%2,solid=0)
    for x,y,w in((1838,150,250),(1850,330,230),(2262,140,270),(2275,250,280),(2290,372,290)):p('snowy_pine_group',x,y,w,solid=0)
    for x,k,f in((250,'bone_palisade_straight',0),(1420,'bone_palisade_straight',0),(1810,'bone_palisade_end',0)):p(k,x,452,330,f)
    p('bone_palisade_corner',520,455,310);p('bone_palisade_end',790,452,320,1);p('bone_palisade_straight',2270,470,300)
    p('vertebra_wall',1600,470,430);p('horned_skull_shrine',1110,585,490);p('tusk_exit_gate',EX,470,400,solid=ARCH(.36))
    p('colossal_rib_arch',235,610,360,solid=ARCH(.40));p('colossal_rib_arch',1190,1350,520,solid=ARCH(.40))
    # who works where
    p('hunter_training_lodge',745,600,420,li=(0,-60,150,.4,WARM));p('bone_smithy',400,880,460,li=(10,-90,230,.95,WARM));p('horned_healer_hut',1745,640,340,li=(0,-60,170,.7,WARM));p('trapper_market',1985,1060,390,li=(0,-60,150,.35,GOLD));p('bone_log_cabin',330,1215,380);p('rib_hide_tent',2060,1360,350)
    p('cooking_campfire',1200,900,215,li=(0,-40,260,1.05,WARM));p('blue_rune_waypoint',1440,790,205,li=(0,-60,190,.8,BLUE));p('notice_board',1500,1110,140);p('stash_chest',1745,1165,135)
    p('smith_workbench',675,900,150);p('furrier_table',1740,1040,140);p('firewood',185,930,120);p('firewood',560,1150,105);p('sled',430,1375,170,1);p('hide_drying_rack',640,1215,160);p('bow_rack',985,640,105,solid=0);p('bow_rack',965,625,105)
    p('frozen_barrel',1545,650,74);p('snow_crate',1555,700,84);p('snow_crate',2215,1080,92);p('frozen_barrel',2150,1150,76);p('pelt_bundle',1650,1180,95);p('dog_bowl',1330,960,66);p('animal_bone_pile',900,1290,120);p('animal_bone_pile',2230,640,115);p('iron_trap',800,1370,78);p('snowy_dead_pine',160,650,130);p('small_snowy_pine',2230,820,150);p('small_snowy_pine',900,1400,150);p('snowy_dead_pine',1520,1380,130)
    for x,y in((845,612),(1375,612)):p('bone_torch',x,y,62,li=(0,-130,170,.85,WARM))
    p('iron_fire_bowl',840,1130,96,li=(0,-60,190,.9,WARM));p('iron_fire_bowl',1880,600,84,li=(0,-60,150,.8,WARM));p('amber_lantern',2225,560,78,li=(-14,-55,150,.8,WARM));p('small_candles',985,690,62,li=(0,-20,90,.6,GOLD));p('large_candles',1238,690,66,li=(0,-40,110,.7,GOLD));p('blue_rune_lantern',1600,1290,76,li=(0,-70,150,.7,BLUE));p('blue_rune_lantern',250,1010,72,li=(0,-70,130,.6,BLUE))
    for k,x,y,w in(('snow_drift',1000,1020,220),('ice_fissure',1640,960,230),('frozen_puddle',1010,790,180),('frozen_dirt_scatter',560,1050,170),('hide_rug',1985,1115,170),('soft_snow_edge',1420,1300,230),('snow_drift',250,740,210),('snow_drift',1990,790,230),('ice_fissure',760,1290,170)):p(k,x,y,w,l=-1,al=.9)
    # the wood closes round it
    for i in range(7):p('snowy_pine_group',34+(i%2)*34,560+i*150,290,i%2,solid=0)
    for i in range(7):p('snowy_pine_group',2368-(i%2)*30,700+i*130,290,i%2,solid=0)
    for i in range(15):p('snowy_pine_group',20+i*172,1500+(i%2)*46,300,i%2,solid=0)
    t.lights+=[(1110,520,190,.6,WARM)]
    walk=[[(EX-62,0),(EX+62,0),(EX+62,480),(EX-62,480)],[(190,460),(2210,460),(2240,700),(2230,1150),(2160,1330),(1900,1395),(500,1395),(230,1340),(165,1200),(150,700)]]
    pic=t.bake(g,(.66,.72,.92),walk)
    F=dict(brynja=(430,950),sigge=(735,655),hask=(1890,1090),runa=(1745,695),eyvind=(1290,670),inga=(1010,905),man=(590,1330),dog=(1120,980),dog2=(840,960))
    return EX,(1440,850),dict(stash=(1745,1165),fire=(1200,900),way=(1440,790),board=(1500,1110),menu=(1640,1200),tp=(1330,1230)),F,'#6ab4ff'
def quench(t):
    p=t.put;n1=noise(t.pw,t.ph,150,3);n2=noise(t.pw,t.ph,40,4);EX=2050
    town=[(170,470),(900,420),(1900,420),(2230,430),(2290,760),(2270,1120),(2060,1360),(1500,1430),(900,1430),(330,1340),(140,1060),(120,700)]
    road=[[(EX,-80),(EX,560),(1900,680),(1650,790),(1420,960)],[(1420,960),(1200,1050),(1180,1250),(1200,1560)],[(1200,1050),(860,960),(620,930),(420,920)],[(1420,960),(1500,1130),(1750,1150),(1960,1110)],[(860,960),(760,740),(740,650)]]
    g=t.tex('packed_ash',.75);ins=t.poly(town);g=t.lay(g,'ember_rock',smooth(18,-34,ins+(n1-.5)*130+(n2-.5)*50),.8)
    m=np.minimum.reduce([t.line([(420,930),(560,960)])-150,t.line([(1950,1100),(1850,1150)])-120,t.line([(320,1230),(420,1300)])-120]);g=t.lay(g,'baked_dirt',smooth(30,-50,m+(n1-.5)*120+(n2-.5)*70)*.8,.7)
    d=np.minimum(np.minimum.reduce([t.line(q) for q in road]),np.abs(np.hypot(t.X-1130,(t.Y-700)*1.35)-330)*1.0);g=t.lay(g,'ash_cobblestone',smooth(92,54,d+(n2-.5)*50+(n1-.5)*36)*.95,.62)
    for i,k in enumerate(['basalt_cliff_straight','basalt_cliff_curve','basalt_cliff_corner','basalt_cliff_straight','basalt_cliff_corner','basalt_cliff_curve','basalt_cliff_straight','basalt_cliff_curve']):p(k,120+i*245,300-(i%2)*26,330,i%2,solid=0)
    for x,k,f,w in((290,'volcanic_wall_straight',0,340),(1470,'volcanic_wall_straight',0,330),(1760,'volcanic_wall_corner',0,320),(2270,'volcanic_wall_end',0,300),(800,'volcanic_wall_end',0,320)):p(k,x,462,w,f)
    p('ruined_city_arch',555,480,330);p('candle_memorial_wall',1130,470,480,li=(0,-70,220,.9,GOLD));p('obsidian_exit_gate',EX,475,430,solid=ARCH(.62))
    p('guard_training_house',745,640,420,li=(0,-70,150,.45,WARM));p('healer_shelter',1720,650,360,li=(0,-60,160,.6,GOLD));p('chimney_smithy',390,890,440,li=(0,-80,240,1.,WARM));p('red_salvage_market',1980,1070,410,li=(50,-70,160,.6,WARM));p('patched_burnt_house',310,1240,380,li=(70,-60,130,.5,WARM));p('survivor_tent',2050,1330,340,li=(0,-40,110,.4,WARM))
    p('sacred_blue_well',1130,850,430,solid=[[-.42,.42,150,60],[-.36,.36,185,20],[-.47,.47,120,80]],li=(20,-120,230,.9,BLUE));p('gathering_campfire',1240,1130,170,li=(0,-40,240,1.05,WARM));p('gold_waypoint',1490,860,190,li=(0,-60,190,.8,GOLD));p('notice_board',1480,1180,135);p('stash_chest',1740,1180,135)
    p('smith_workbench',665,900,150);p('potion_bench',1500,650,145);p('rock_cart',500,1330,175,1);p('burnt_barrel',165,880,78);p('salvage_crate',2210,1090,100);p('salvage_crate',2160,1150,84);p('iron_rods',220,960,110);p('water_jug',1385,835,60);p('wooden_bucket',900,880,68);p('wooden_bucket',925,915,56);p('broken_pillar',205,650,110);p('broken_pillar',2215,700,110);p('charred_beams',720,1330,120);p('ore_pile',620,820,110);p('broken_armor',985,650,105);p('cooking_pots',1370,1190,86);p('folded_cloth',1640,1190,88);p('water_jug',1575,690,58)
    p('iron_torch',985,520,62,li=(6,-130,160,.8,WARM));p('iron_torch',1300,520,62,1,li=(-6,-130,160,.8,WARM));p('iron_brazier',820,1180,92,li=(0,-70,200,.95,WARM));p('small_fire_bowl',1890,640,84,li=(0,-40,150,.8,WARM));p('iron_brazier',2225,560,80,li=(0,-60,160,.85,WARM));p('large_candles',1640,1000,62,li=(0,-40,120,.7,GOLD));p('small_candles',560,1100,66,li=(0,-20,100,.6,GOLD));p('iron_torch',1560,1330,62,li=(6,-130,170,.85,WARM));p('small_candles',985,905,60,li=(0,-20,90,.6,GOLD))
    for k,x,y,w,a in(('ash_scatter',960,1220,220,.9),('lava_fissure',1690,900,190,.95),('wet_puddle',1370,740,190,.9),('black_rubble',560,1240,150,.9),('burnt_rug',1980,1130,180,.95),('soft_cobble_edge',1000,1330,230,.8),('lava_fissure',250,1080,150,.9),('ash_scatter',1760,800,200,.8),('wet_puddle',900,960,130,.8),('black_rubble',2180,860,150,.9)):p(k,x,y,w,l=-1,al=a)
    C=['basalt_cliff_straight','basalt_cliff_curve','basalt_cliff_straight','basalt_cliff_corner']
    for i in range(6):p(C[i%4],54+(i%2)*26,640+i*170,320,i%2,solid=0)
    for i in range(6):p(C[(i+1)%4],2352-(i%2)*26,680+i*160,320,(i+1)%2,solid=0)
    for i in range(10):p(C[(i*3)%4],110+i*245,1500+(i%2)*22,330,i%2,solid=0)
    t.lights+=[(1690,900,110,.5,RED),(250,1080,90,.5,RED)]+[(x,y,150,.28,RED) for x,y in((60,500),(60,1200),(2350,900),(700,1480),(1700,1480),(2300,1450),(400,180),(1400,180))]
    walk=[[(EX-62,0),(EX+62,0),(EX+62,490),(EX-62,490)],[(200,470),(2200,470),(2220,760),(2210,1120),(2080,1330),(1900,1375),(520,1375),(250,1310),(180,1100),(165,700)]]
    t.bake(g,(.80,.70,.68),walk)
    F=dict(marga=(420,955),voss=(745,700),pim=(1880,1100),senna=(1715,710),tolly=(960,1000))
    return EX,(1490,930),dict(stash=(1740,1180),fire=(1240,1130),way=(1490,860),board=(1480,1180),tp=(1040,1260)),F,'#ffcf6a'
def lastlight(t):
    p=t.put;n1=noise(t.pw,t.ph,150,5);n2=noise(t.pw,t.ph,34,6);EX=2140
    isle=[(190,500),(260,330),(700,290),(1130,270),(1700,290),(2060,330),(2230,470),(2260,820),(2230,1130),(2060,1290),(1700,1370),(1200,1410),(700,1370),(330,1270),(170,1050),(140,760)]
    road=[[(1960,560),(1760,740),(1480,840),(1200,960)],[(1200,960),(1180,1150),(1190,1400)],[(1200,960),(860,960),(620,930),(430,930)],[(1200,960),(1480,1130),(1750,1150),(1950,1110)],[(860,960),(760,740),(740,660)],[(1200,960),(1150,760),(1120,640)]]
    d0=t.poly(isle)+(n1-.5)*46+(n2-.5)*26
    g=t.tex('chapel_flagstone',.75);g=t.lay(g,'fractured_flagstone',smooth(170,40,d0+(n1-.5)*150),.75);g=t.lay(g,'rocky_chapel_debris',smooth(58,14,d0+(n2-.5)*44),.7)
    d=np.minimum.reduce([t.line(q) for q in road]);g=t.lay(g,'cobble_path',smooth(92,52,d+(n2-.5)*50+(n1-.5)*36)*.95*smooth(10,60,d0),.62)
    lane=np.maximum(0,34-(np.abs(t.X-2140)-34)+(n2-.5)*26)*(t.Y<345);d0=np.maximum(d0,np.where(lane>0,lane,-99)*(t.Y<345)+np.where(t.Y<345,0,-1e4));g=t.lay(g,'cobble_path',smooth(0,6,lane),.62)
    # off the edge there is nothing: a chipped rim that catches a little light, then dark with a far violet breath in it
    void=np.zeros_like(g);void[:]=(7,5,13);neb=noise(t.pw,t.ph,420,7);void+=np.clip(neb-.5,0,1)[...,None]*np.array((70,34,110),np.float32)
    r=np.random.default_rng(9)
    for _ in range(420):x,y=int(r.random()*(t.pw-26)),int(r.random()*t.ph);void[y:y+2,x:x+2]=(90+r.random()*90,)*2+(170,)
    e=smooth(-1.5,1.5,d0);g=g*(1-.62*smooth(34,0,d0)[...,None]);rim=np.exp(-((d0-3)/2.6)**2)[...,None];g=g+rim*np.array((66,54,84),np.float32);g=void*(1-e[...,None])+g*e[...,None]
    # the broken ground hangs under the edge
    C=['floating_cliff_straight','floating_cliff_corner','floating_cliff_straight']
    hang=[(200,1230,300,0),(330,1390,320,0),(560,1455,330,1),(800,1475,320,0),(1040,1500,330,1),(1290,1500,330,0),(1530,1480,330,1),(1770,1450,320,0),(1990,1395,310,1),(2170,1290,300,1),(2275,1080,280,1),(150,1010,280,0),(120,760,270,1),(2262,830,215,0)]
    for i,(x,y,w,f) in enumerate(hang):p(C[i%3],x,y+22,w,f,l=-2)
    for i,(x,y,w,f) in enumerate(((70,470,150,0),(2330,540,130,1),(60,1330,150,1),(2320,1340,140,0),(420,170,120,1),(1430,130,110,0),(60,980,110,0))):p('floating_rock_cluster',x,y,w,f,solid=0)
    for x,k,f,w,y in((330,'chapel_wall_straight',0,320,440),(620,'chapel_wall_corner',0,320,455),(1445,'chapel_wall_corner',1,320,455),(1680,'chapel_wall_straight',0,320,430)):p(k,x,y,w,f,li=(0,-60,150,.55,GOLD))
    p('chapel_wall_end',850,470,220,0,li=(0,-200,130,.6,VIO));p('chapel_wall_end',1290,470,220,1,li=(0,-200,130,.6,VIO));p('hanging_chain',935,440,80,solid=0)
    p('holy_fire_bell_tower',1080,560,440,li=(0,-400,300,1.0,WARM));p('shattered_stained_glass_wall',470,520,380,li=(0,-110,180,.6,VIO))
    p('abyss_exit_stairs',2060,520,440,solid=[[-.5,-.36,170,-4],[.05,.5,118,-6],[-.5,-.12,300,175]],li=(40,-220,230,.8,VIO))
    p('knight_training_shelter',760,650,420,li=(0,-50,170,.6,GOLD));p('healer_chapel',1690,650,380,li=(20,-90,190,.75,GOLD));p('bell_smithy',400,900,440,li=(0,-90,240,1.,WARM));p('violet_relic_shop',1960,1080,390,li=(20,-90,180,.7,VIO));p('ruined_chapel_dwelling',330,1240,360,li=(0,-60,140,.6,WARM));p('patched_chapel_shelter',2070,1330,290,li=(40,-70,140,.6,WARM));p('saint_tomb_shrine',1130,1320,300,li=(0,-60,170,.7,GOLD))
    p('gathering_campfire',1200,960,240,li=(0,-30,250,1.05,WARM),solid=[[-.46,.46,66,2]]);p('violet_waypoint',1480,850,200,li=(0,-40,200,.9,VIO));p('notice_board',1500,1180,140,li=(0,-20,90,.5,GOLD));p('stash_chest',1740,1170,130)
    p('smith_workbench',670,910,145);p('healer_workbench',1480,660,140);p('chapel_pew',930,930,165);p('chapel_pew',985,1075,165,1);p('chapel_pew',800,1260,160);p('sarcophagus',590,1290,180);p('cracked_headstone',900,760,86);p('stone_cross',985,740,78);p('cracked_headstone',1310,730,80,1);p('stone_cross',1395,740,72);p('cracked_headstone',700,1130,80);p('stone_cross',1650,1310,80);p('cracked_headstone',1760,1320,84);p('broken_saint',1330,1310,120);p('stained_glass_rubble',960,1330,110);p('stained_glass_rubble',2180,700,110);p('crate',2190,1090,92);p('barrel',2140,1140,78);p('barrel',200,900,76);p('bone_pile',1590,1250,86);p('purple_cloth_roll',1785,1050,84);p('brass_lantern',900,1110,66,li=(0,-40,150,.8,GOLD));p('bone_pile',250,680,86)
    p('candle_stand',1280,610,60,li=(0,-100,120,.7,GOLD));p('candle_stand',900,610,60,li=(0,-100,120,.7,GOLD));p('small_candles',1000,770,64,li=(0,-20,90,.6,GOLD));p('small_candles',560,1000,64,li=(0,-20,100,.6,GOLD));p('holy_brazier',830,1090,84,li=(0,-90,190,.9,WARM));p('violet_lantern',1660,900,66,li=(0,-100,150,.75,VIO));p('iron_torch',1880,620,56,li=(0,-110,160,.8,WARM));p('hanging_lantern',2215,930,100,li=(-20,-60,140,.7,GOLD));p('violet_lantern',220,1080,62,li=(0,-100,130,.7,VIO));p('small_candles',1235,1330,66,li=(0,-20,100,.6,GOLD));p('candle_stand',1610,1130,56,li=(0,-100,110,.6,GOLD))
    for k,x,y,w,a in(('broken_stone',1000,1160,210,.9),('floor_cracks',1650,1010,230,.9),('puddle',1330,870,180,.9),('rubble_scatter',540,1180,160,.9),('torn_violet_rug',1960,1140,170,.95),('soft_path_edge',1420,1310,210,.8),('floor_cracks',760,840,200,.9),('puddle',1840,800,140,.8),('rubble_scatter',2170,560,140,.9),('broken_stone',270,560,180,.8)):p(k,x,y,w,l=-1,al=a)
    walk=[[(1905,560),(1880,500),(1990,455),(2085,330),(2085,0),(2195,0),(2195,300),(2100,430),(2060,520),(2030,600)],[(230,520),(1900,480),(2080,560),(2200,620),(2210,1080),(2050,1240),(1700,1320),(1200,1355),(720,1325),(370,1240),(215,1040),(190,760)]]
    t.bake(g,(.70,.64,.84),walk,hole=e)
    F=dict(ysolde=(1100,625),nails=(430,960),oswin=(760,710),penny=(1870,1120),lull=(1690,715))
    return EX,(1480,920),dict(stash=(1740,1170),fire=(1200,960),way=(1480,850),board=(1500,1180),tp=(1050,1230)),F,'#b07aff'
def make(n,t,A):
    ex,st,S,F,wc=(stillbone,quench,lastlight)[n-1](t)
    fr=t.reach(st)
    pts={'start':st,'exit':(ex,20)}
    # where he stands to use each thing: the nearest free step in front of it
    U={}
    for k,(x,y) in S.items():U[k]=(x,y+(60 if k in('way',) else 34 if k!='tp' else 0))
    for k,v in U.items():assert t.near(*v)<48,(n,k,t.near(*v));pts[k]=v
    for k,v in F.items():assert t.near(v[0],v[1]+24)<44,(n,k,t.near(v[0],v[1]+24));pts[k]=v
    assert fr(ex,20),'way out';t.debug('/tmp/hub%d.jpg'%n,pts);t.pic.resize((1600,1000)).save('/tmp/hub%d_p.jpg'%n,quality=90)
    print(n,t.out(A+'hub%d.js'%n,dict(ex=ex,start=st,s=S,f=F,wc=wc))/1e6,'MB, free',int(t.g.sum()))
