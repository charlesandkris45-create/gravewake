# Gravewake development log

Newest first. Every build adds an entry.

## Build 159 (APK 152), 2 January 2027: the Barbarian in the new painted body
- The Barbarian is drawn from the new sheets: five ways of standing, and walks to the south, the south-east, the east and the north-west. The other ways are those pictures turned round. North, where there is no walk, he keeps the north stand and steps with a small bob. `art-source/barb_new`, packed by `art-source/world/pack_barb_new.py`.
- A blow, a hurt and a fall use the nearest new picture, with the old lunge and flash, so he does not change back to the old drawing in a fight. The bag, the attack button, the roll and the Ancients use the new body too.
- The old Barbarian is still in the game. `BARNEW=0` puts him back. Nothing of the fight is changed: no speed, damage, health or reach.

## Build 158 (APK 151), 2 January 2027: a smoother Lantern Road, a trial Barbarian, and a cheaper crowd
- The Lantern Road is drawn smooth: grass, trees, rocks and the like, without moving a path or a wall. The town is left as it was. `art-source/world/b93.js`.
- The Barbarian is a trial of the same smooth, higher picture: every way he faces, and his walk, run and attack. The old sheets stay in the game, and in `art-source/old_art/barbarian_build157`. `BARHI=0` puts the old drawing back.
- A crowded fight costs less again. The light map is smaller, fewer lights are stamped, and the weather waits while the crowd is thick. The look of the dark and the pools of light stays.
- Nothing of the fight is changed: no speed, damage, health or reach. Picture: Fast still skips the dear drawing.

## Build 157 (APK 150), 2 January 2027: a darker, smoother look, nearer Diablo II
- The world is lit as it is drawn. The hero carries a pool of light; torches, fires, spells and dropped things throw coloured, flickering light; the rest of the room falls into shade. Soft shadows sit under whoever stands. `art-source/world/b92.js`.
- Each land has its own colour and weather: warm dust in town, green fog in the Gloomwood, cold snow in the ice, embers in Hell, ash in the abyss. Fog banks, a vignette, and a cheap bloom on the bright places.
- Sprites and ground are drawn with smoothing, so the picture is no longer chunky. Picture: Fast keeps the old cheap drawing and skips the light map, bloom and weather.
- A blow flashes; a critical blow also pales the glass gold for a moment and shakes a little harder. A hit he takes reddens the edge of the glass. A kill throws a short burst; a boss that falls shakes the ground. Critical numbers glow. Loot beams are taller, with a ring on the ground and sparks on the rare, and each drop throws its own coloured light. The fall of loot, a chest and a pickup have a fuller sound. Taking an item or gold sparks at his feet. Life and mana are orbs of liquid in a metal rim, with the numbers still shown; the life orb pulses when he is badly hurt. Skill buttons, the bag, potions, the roll, the boss bar and the map sit in warmer metal. The bag, shops, item cards and the talk box are darker stone and gold. Dust motes drift in the light he carries.
- Nothing of the fight is changed: no speed, damage, health or reach. The heroes, monsters and bosses keep the drawings they had.
- A slow phone drops bloom and the finer light map by itself, as sharpness already did. Fast still means Fast.
- Checked on a computer at phone size: town, a fight in the Gloomwood, the Captain of Bones. Frame times written beside the pictures. Not tried on a real phone.

## Build 156 (APK 149), 1 January 2027: all the monsters of Act 3, drawn anew, and five new ones
- From Grok's pictures (`art-source/bosses/act3_sheets`), cut and moved by the same `act2mobs.py` as Act 2: 16 walk, 13 attack (bosses 19, and 19 for the call), 11 for the fall, five ways drawn and the left turned round.
- Ignar, the Ashen Herald, the Lava Golem, Cinder Imp, Ashbone Knight and Cinder Hound: moves, speed, health and damage as they were. The imp, knight and hound of Act 4 wear the new look too.
- New: Chain Reaper (his hook drags you in), Ember Witch (throws coals) and Ash Widow (rushes you) in the burned city, areas 20 to 24; Forge Slave (anvil slam) and Slag Crawler (bite and fire breath) in the forge, 25 to 28. They take the place of some of the old four, so the crowds are no bigger. `art-source/world/b91.js`.
- The seven old files nobody loads any more are kept in `art-source/old_art`. Ignar's alone held about 95 MB of pictures in memory.

## Build 155 (APK 148), 1 January 2027: the skill art of build 154 taken out again
- He did not like the new skill art and hydras, so the game is as it was in build 153; only the build number differs. Build 154 (commit 4da287a) still has the art and its code, if it is ever wanted.

## Build 153 (APK 146), 1 January 2027: less lag in the towns, less memory in Act 2
- Act 2, 3 and 4 towns: what stands in front of each person was cut out anew for everybody, every frame (4 to 6 new pictures a frame). Cuts are now kept (`hubCover` in `art-source/world/b90.js`). The whole town was also drawn with the dearest smoothing; now the cheap one, with no difference to see.
- Act 1's monsters, all but the skeleton, are let go of away from Act 1 and fetched again in good time (`A1REST` in `mob_act1.js`), about 75 MB. Act 2 monsters are freed at once when left behind.

## Build 152 (APK 145), 1 January 2027: less lag in crowds and boss fights
- The worst of it was a fault: when a phone could not keep up, the game lowered its sharpness to 1.75 or 1.5, which is not a whole number of dots, so the check never matched and the whole drawing surface was made anew every frame. The same happened on the title and with Picture set to Fast. Now it is rounded.
- A hit no longer makes a new picture for the white flash, nor a boss a new one for each shadow (`silOf`, one small sheet each). Sparks, glows, damage numbers and bits of ice are drawn from ready-made pictures (`art-source/world/b89.js`).
- At most 190 sparks and 26 ordinary numbers at a time (90 and 14 when the phone is struggling). Critical numbers always show.
- Sharpness gives way sooner and further when needed (2, 1.6, 1.4, 1.25).

## Build 151 (APK 144), 1 January 2027: the ice cave is the way out of the Frozen Star
- The ice cave that stood against the left wall, and led nowhere, is now the gate at the top of Morveth's room, in place of the stone one (`art-source/world/b88.js`). Ice fills its mouth until she falls. A pillar stands where it was.

## Build 150 (APK 143), 1 January 2027: all the monsters of Act 2, drawn anew
- Sixteen new monsters from Grok's pictures, cut and given movement by `art-source/bosses/act2mobs.py` (16 walk, 13 attack, 11 death frames, five ways drawn and the left turned round; bosses 19 attack and 19 call frames). One file each, `a2_*.js`, fetched a place early and let go of when far (`art-source/world/b87.js`).
- Snow: Frozen Trapper, Dead Soldier, Snow Witch, Grave Wolf, Antlered Stalker, Rime Troll. Crystal: Crystal Miner, Headless Guard, Cave Bat, Shellback Centipede, Mirror Shroud, Shardback.
- Bosses: Ashmaw, the Broodmother, the Abbot and Hroth. Their moves, speed, health and damage are as they were.
- The old drawings stay as a stand-in until a new one has loaded.
- Mended: if the art of a hall came in late, going into it stopped with an error (`NIL` in `lr.js`).

## Build 149 (APK 142), 1 January 2027: a new Morveth

- All new drawings from Grok. She glides, robe and cloak moving: 16 pictures. A blow has 21, a spell 19, her fall 16. The old art had 8, 3, 1 and 2.
- Poses are cut off the sheets, moved and blended by `art-source/bosses/morveth.py`; `boss_morveth.js` is fetched one place before her room. Until it is there she shows her old drawings.
- Her two straight back views use the same drawings as the back-right view, turned round for the left.
- Speed, damage, reach and timing are unchanged.
- The browser copy presses the last boss's sheets harder, to make room.
- Checked on a computer: eight ways, each move, a fight and her fall. Not tried on a real phone.

## Build 148 (APK 141), 31 December 2026: new rooms for Morveth and Hroth

- The Frozen Star and The Stand are laid again out of Grok's new pieces: black ice with crystal veins, an ice throne, an old king frozen in a block and a cave mouth; snow with old blood, a bone hut, a rack of skulls, tusks, a beast's skull and a campfire that burns. `art-source/rooms2/build.py` puts them together; the old pictures are kept as `fig/old_lair*`.
- Floor shape, doors, torches, waypoint and the bosses' moves are unchanged.
- Grok's floor marking for the Frozen Star was left out, because it came out as a Star of David.
- The other 15 places of Act 2 were left alone: the new map pack holds the same art the game has, in plainer layouts.
- Checked: both fights with every kind of move, at phone size, 17 to 22 ms a frame on the computer, no errors, and the way out of both. Not tried on a real phone.

## Build 147 (APK 140) - December 31, 2026

- Malgrim's steps are quicker. He took long slow steps because he moved at 50 and covered .88 of his height in a full round. He now moves at 66 (about a third faster) with a round of .72, so his legs turn over about 60% faster. His attacks are the same.
- Tested: fought in his own room for 20 seconds (walks, seven attacks, summons, no errors). Not tried on a real phone.

## Build 146 (APK 139), 31 December 2026: Malgrim's new walk

- Malgrim walks with the full eight-way walk from ChatGPT's pack: 12 drawings blended to 16 pictures. The pack calls it an older draft and only the front and right as approved; Charles said to use it if it looked done, and it does.
- Facing right and front-right the sheet has the shovel and the lantern in the other hands than his standing, attack and bell pictures. Those two sides are the left ones turned round, so nothing swaps when he stops or strikes.
- Speed, damage and timing are unchanged.

## Build 145 (APK 138), 31 December 2026: new attacks for the bosses and the regular enemies

- From ChatGPT's boss and enemy pack: attacks with 12 drawings for each of 8 sides, where the game had 3 to 6. Blended to 21 frames. Malgrim, Varkhul, Silith, the Gravebound Hulk, Skeleton, Bone Scrapper, Red Imp, Venom Spider, Shadow Stalker, and in Act 2 the Frozen Walker and the Grave Wolf.
- New walks, 12 drawings blended to 16: Silith, Skeleton, Bone Scrapper, Red Imp, Venom Spider, Shadow Stalker.
- Kept as they were, because the new art was weaker: the Grave Warden (his swing is small and the shield jumps from side to side), the walks of Varkhul and the Hulk, the Wolf's death (he ends up lying awake). Malgrim's walk is only approved for two sides, and the rest of the Act 2 art in the pack is not finished for all sides. Nothing new came for the Captain of Bones.
- Not changed: damage, reach, speed, when a blow counts. Each new sheet is set to the size, footing and tone he already had.
- Made by `art-source/bosses/attack12.py` and `mobs12.py`; `mob_snow.js` is new and fetched once Act 2 is loaded.
- Checked: each of them fought and filmed in the game, old and new side by side for the Hulk. Not checked: a real phone.

## Build 144 (APK 137), 31 December 2026: running is a little faster

- Charles asked for a little more speed. Out in the wild all four heroes go 190 dots a second instead of 170, about 12% faster. Move speed from gear comes on top as before. A slowed hero and the pace in town (240) are unchanged. The steps follow by themselves.

## Build 143 (APK 136), 31 December 2026: the heroes run

- All four heroes have running pictures of their own, 16 directions, with a weapon and with empty hands: the corrected Barbarian and Paladin, and the Necromancer and Sorcerer of the first pack. The walk is as it was.
- He runs from 120 dots a second and walks again under 95, by how fast he really moves. The feet keep their place when the walk becomes the run, and the pictures go by the ground he covers, so a planted foot stays put and a faster hero has a quicker step.
- The old lean and stretch are gone, also the small lean when he stops.
- The sheets had one weapon painted in, and the game's light and outline. `art-source/run/build_run.py` lifts the weapon out and takes the light off again, so the weapon and shield he really wears are in his hands. Nothing of the hero is redrawn.
- Left out: in some in-between pictures the legs have melted together. Pictures 5 and 13 of the Barbarian and Paladin, and 1, 3, 5, 9, 11 and 13 of the Necromancer, are passed over. The Sorcerer uses all 16.
- Code: `art-source/run/run.js`. Pictures: `hero_*_run.js` and `hero_*_run_empty.js`, fetched only for the hero who is played.
- Checked: four heroes slowed, at half stick, normal, raised and top speed: right gait, no flicker between the two. Other weapons, no shield, bare hands, blows, spells, rolls, town, menus. As smooth as build 142. Not checked: a real phone.

## Build 142 (APK 135), 31 December 2026: the Necromancer's and the Sorcerer's skill trees

- Both have the new skill screen now, green for the Necromancer and violet for the Sorcerer, with all of Charles's pictures: 15 skills each, 8 upgrades a skill, 8 Essence or Mana upgrades and 4 pairs of skills. All four heroes use the same tree now.
- The words are in `art-source/skills/necdata.js` and `sordata.js`, what they do is in `nec.js` and `sor.js`. `icons.py` makes the pictures (`sknec.js`, `sksor.js`).
- Three skills are open at level 1, the rest open one by one up to level 24. Old saves keep the skills they had learned and get every other point back.
- The golem's bone, blood or iron is picked on its card. Summons go when their skill is taken off the buttons.
- Changed with Charles, because the game has no enemy resource, accuracy or crafting materials: Sapped makes cursed enemies attack 15% slower, Clumsy makes 15% of their blows miss, and Rich Pickings gives a 20% chance of a health orb when a cursed enemy dies (walk over it: 10% life).
- Made to fit the game: Bone Spear already goes through everyone, so "Pierce +1" is a wider spear. "Hits give more Essence" and "Mana" are up to 2 a second, since those heroes' hits gave little or none. Undying Horde is 30% more life, because the revived have no timer. Ring of Bone closes in one cast.
- Checked: all 30 skills plain, with the three powers and down both paths; pairs, kills, deaths of summons, old saves, new heroes, menus 30 of 30, the Barbarian and the Paladin again, bosses. Not checked: a real phone, and balance over a whole game.

## Build 141 (APK 134), 31 December 2026: Charles's complete skill artwork

- Every Barbarian and Paladin skill picture is new: 30 skills, 240 upgrades, the 16 Fury and Faith upgrades and the 8 pairs of skills. Each has a picture of its own now; nothing is borrowed. The round fight buttons have the new pictures too.
- The full set is in `art-source/skills/src_icons/`, all 588, with `icons.json` saying which is which. The Necromancer's and the Sorcerer's are there too, ready for their trees; they are not in the game yet.
- `icons.py` makes them ready (`icons_bar.json`, `icons_pal.json`): the square frame comes off, the whole painting stays, the sides fade out. Pictures go by place in the tree, so `data.js` and `paldata.js` no longer name them. `make.py` and `palpics.py` are only used for the wall behind.
- Tapping an upgrade shows its painting large on the card. Tree tiles are taller, the strip behind the names is lighter, greyed pictures are easier to see, and a closed path has the painted lock.
- The Paladin's plates are red with gold banners, as in the approved picture.
- Not used: the pack's separate frames and path pieces (the approved pictures have thin borders, which the screen already has) and its dodge pictures (the same painting, smaller).
- No skill, number or rule changed.
- Checked: every picture against its upgrade by name, menus 30 of 30, all the Barbarian and Paladin checks, old saves, screens at 667 and 915 wide. Not checked: a real phone.

## Build 140 (APK 133), 31 December 2026: skill pictures in files of their own

- `skbar.js` and `skpal.js` hold the skill screen's pictures, made by `assemble.py`. The page had grown to over 600 pictures inside it, which could stop other people from opening the browser copy. Nothing in the game changes.

## Build 139 (APK 132), 31 December 2026: the Paladin's skill trees

- The same screen as the Barbarian's, in gold: 15 trees, the 8 Faith upgrades (always on) and four pairs of skills. `art-source/skills/paldata.js` (names and words), `pal.js` (what they do), `palpics.py` (cuts the art). `barb.js` holds what the heroes share.
- Pictures: his 15 skills and a few upgrades from the second pack, the rest from the first (71 of 75 upgrades and 14 shared). Look-alikes were swapped for clearer ones where there was one. Holy Cold's gold was turned to blue. The four that are missing borrow others: Walks With You, Heavy Ground, Deep Healing, Lasting Shield.
- Auras take a button. One is on at a time; press another aura's button to change. The old aura button is gone for him.
- He starts with one point and nothing equipped, and skills open by level: Aegis Slam, Blessed Hammer and Holy Light at 1, the last at 24.
- Old Paladins: every point comes back, the skills on his buttons stay, and his aura goes on an empty button if he has one.
- Made to fit the game: Charge's "knocks aside two more" is a wider charge; Might's reach is for plain swings; Retribution's reach is for its chains; Sustaining Light heals on after a change of aura; blinded enemies miss for 2 seconds; a block stops the whole hit.
- The Necromancer and the Sorcerer keep their old trees for now.
- Checked: every skill and aura with no upgrades, the powers and both paths, pairs, blocking, four Act 1 bosses, old saves, the test room, the Barbarian again, menus 30 of 30. Not checked: a real phone, balance over a full game.

## Build 138 (APK 131), 31 December 2026: the Barbarian's skills open by level

- Cleave, Howl and Bloodlust are open at level 1, Leap at 2, then one more every two levels, Berserk last at 24. A skill still costs a point to learn. `OPEN` in `art-source/skills/barb.js`.
- A closed skill is grey with a lock and its level. When one opens the game says so, and it glows on the skill screen until it is tapped.
- A skill a hero already has stays his, whatever his level. No cap on levels or on skills. At level 99 he gets 14 more points, so he can learn everything (113); still one path a tree.
- Checked: a new hero, levelling up, level 99 with every tree full, old saves, taps, drags, menus 30 of 30. Not checked: a real phone.

## Build 137 (APK 130), 31 December 2026: learn each skill, drag, and double tap

- The Barbarian's new skill screen takes drags again: a skill onto a button, or one button onto another to swap them. Tapping still works.
- Two quick taps on an upgrade learn it, in the skill trees and in Fury. One tap still opens its card.
- Skills are grey until a point is spent on them. A new hero starts with one point and nothing equipped, and picks. A learned skill goes on the first empty button.
- Barbarians from before keep the skills they used or built on, paid from their own points. Having everything takes 113 points.
- Checked: old saves of three kinds, touch and mouse drags, swapping, letting go outside, a plain tap, double taps on every upgrade of a path and in Fury, menus 30 of 30. Not checked: a real phone.

## Build 136 (APK 129), 31 December 2026: the Barbarian's new skill trees

- A new skill screen from Charles's handoff (art, layout and rules): all 15 skills on the left, one tree a skill on the right, the four buttons and the dodge along the bottom. `art-source/skills/` (`data.js` names and words, `barb.js` what they do, `ui.js` the screen, `make.py` cuts the art, `Skill_System.txt` the rules).
- Each tree: three powers, two paths (one of them), what follows, and a last power. A point a node, six at most. A tree works only while its skill is on a button. Changing path costs 10 gold a level, taking a tree back 20 a level. The trainer still takes everything back.
- The Fury tree (8, always on) and the four pairs of skills that work together. Bloodlust, Frenzy, Unstoppable and Rampage take a button now.
- All 15 skills are there from the start. Ranks are gone, so a skill's strength grows by itself with level, a rank every four levels to 10; gear still adds.
- Old Barbarians: every point comes back, the buttons stay, and an "always on" skill he had goes on an empty button.
- Cooldown nodes stop at 40% in all, but gear that already gives more keeps it. Slows on bosses stop at 20%.
- Not as written: Battle Roar's Second Wind was tied to the other path, so it heals 2% for each marked kill. Endless Fury has nothing to stop yet: no enemy slows Rage.
- 12 of the 120 upgrades came with a picture of their own. The rest borrow from the same art until they are made.
- The other three heroes keep their old trees for now.
- Checked: every active skill with no nodes, the three powers and both paths, the passives and Fury in a fight, four Act 1 bosses, an old save, buying, changing path, taking back, equipping, screens from 740 to 1912 wide, menus 30 of 30. Not checked: a real phone, balance over a full game.

## Build 135 (APK 128), 31 December 2026: the test menu knows the new items

- New tab Uniques: every mythic, every unique by place, the six small sets, a bag full of random finds, take everything off. One tap puts it on.
- The two chest buttons no longer hand out items that were cut. The settings wheel no longer covers the last tab.
- Checked: all 103 buttons pressed, the real hero comes back as he was. Not checked: a real phone.

## Build 134 (APK 127), 31 December 2026: 86 uniques and 8 mythics

- Grok's list, checked against the game: 55 new one of a kind items (86 drop now) and 8 mythics. `art-source/items/grok.js`.
- 12 older ones no longer drop or come from the alchemist: Moonreaver, The Giant's Fists, The Last Ember, Helm of the Last Stand, The Red Harvest, Ghostwalkers, Heart of the Pit, The Miser's Loop, Rootbreaker Greaves, Quickhand Wraps, Widowmaker, Mail of the Drowned King. Whoever has one keeps it, and it still works.
- Mythics: red, from level 18, one worn at a time. Putting on a second sends the first to the bag.
- Half of the legendary drops that are not part of a set are one of a kind now (was three in ten).
- Changed from the list so names and rules fit: Gravedigger's Grip keeps its name (Gravecaller is a set), Corpsehand Claws, The Sexton's Signet, Blood of the Pit; The Butcher's Touch kills under 10%; Brimstone Loop works again after a visit to town.
- Checked: 36,000 items rolled, every new item's power tried, one mythic at a time, five Act 1 bosses, an old save, menus 30 of 30. Not checked: a real phone, balance over a full game.

## Build 133 (APK 126), 30 December 2026: a new town portal, and less lag

- Town portal: a gate of stone and bone (from the Skull Throne art) comes up out of the ground with grave mist turning in it, and sinks when you return. He stands before or behind it properly in all four towns, and it has a clear spot in each. `art-source/portal/`.
- Lag: the big picture sheets (Act 1 scenery, woods, halls, monsters, bosses, towns, boss rooms) are opened off the game's own thread and kept open, one at a time (`art-source/smooth/bmp.js`, `pace.js`, `lr.js`). Boss pages are opened one place early and closed again later. The Captain of Bones is on six pages now, not one sheet of 3000 by 4614. No more white copies of whole sheets for the hit flash.
- The buttons under the name plate stay put: the line under it no longer pushes them.
- The stone sign by the Skull Throne's way out is gone.
- Checked: portal in all four towns and in the field, five Act 1 bosses fought, menus 30 of 30, an old save, frame times before and after on a slowed computer. Not checked: a real phone.

## Build 132 (APK 125), 30 December 2026: more items, more on them

- 66 kinds of gear (was one per slot), each with a small bonus of its own, its own name and, outside weapons and shields, its own picture. Better kinds turn up with level.
- 14 new bonuses: bosses, wounded enemies, attack speed, chill, leaping lightning, the dead explode, no damage, damage back, life and power per kill, potions, experience, better finds, faster dodge.
- 27 new one of a kind items (43 now), 4 more legendary powers for each class (8 each), 4 small sets anyone can wear.
- Magic items are named by their bonuses, rare and legendary ones have made up names.
- Monsters drop gear a little more often (3.5% to 5%). The merchant has 5 pieces, not 3.
- Files: `art-source/items/gear.js`, `icons.py`, `pics.json`, `lrpatch.py`. Pictures are the game's own, re-metalled.
- Old items and saves are untouched.
- Tested: 6,000 rolled items, every new power on all four classes, damage given and taken, bag, shop, stats. Not tested: a real phone, balance over a full play through.

## Build 131 (APK 124), 30 December 2026: the view only draws back for Malgrim

- The Cathedral floors, the Weaver's Web and the Skull Throne have the normal close view again.
- The Last Grave starts at the normal view and draws back to 32% on the walk up to Malgrim.
- Checked at 915x412 and 1912x887 in all five places. Not checked: a real phone.

## Build 130 (APK 123), 30 December 2026: Lastlight as Charles wants it, names and numbers higher

- Lastlight: the bell forge stands in the top left corner with Nails in front of it, the house by the left edge has its door to the square, the middle is empty but for the fire, benches and everything to do with graves are gone. The stairs out are walked on, he is no longer hidden by them, and the way follows the steps.
- The boss's name and bar are at the very top of the screen. Damage numbers start above the head and stand beside each other. Messages sit higher.
- "Defeat ..." beside the place's name is gone while the boss's bar shows, and otherwise has a line of its own.
- Checked: every use point in Lastlight, the stairs up and home again by walking, two bosses, ui.js. Not checked: a real phone.

## Build 129 (APK 122), 30 December 2026: the waypoint screen

- The town he stands in no longer goes missing from the list of towns. All of them keep their places and his own says "You are here". Checked in all four towns at phone size, travelling from each to the next.

## Build 128 (APK 121), 30 December 2026: smoother walking, bosses, the Hulk and Act 1's minions

- `art-source/smooth/feel.js` (added after the last script by assemble.py) and small changes in `lrpatch.py`: full speed after a short thumb push, soft starts, stops and turns, the hero no longer trembles, even frame times, weight in the bosses' speed and turning, moves melt into each other.
- Frames, the rule for every boss, mini boss and minion: standing 8, walking 16, each attack 19 to 21, casting 21, dying 11 to 16. Done: Malgrim, Grave Warden, Silith, Varkhul, the Gravebound Hulk, and the Skeleton, Bone Scrapper, Red Imp, Venom Spider and Shadow Stalker. Still to do: the other bosses, mini bosses, the minions of Acts 2 to 4, and the Necromancer's own.
- `smooth/make.py` makes the in-between pictures and throws away those where a weapon fades, doubles or is gone (the nearest drawing is shown instead). `split.py` cuts the four great sheets into pages of at most 2048 by 2048, one or two for each move. `pack.py` writes mob_act1.js and bst_hulk.js.
- Not changed: art, damage, health, reach, hit areas, top speeds, when a hit lands.
- Checked: thumb push of 20 dots 85 -> 159 steps a second, hero tremble 0.97 -> 0 dots, biggest jerk of a boss 47 -> 8; every boss above in a fight with his own choice of moves; ui.js 30 of 30; gates 6, 7, 48. Not checked: a real phone.

## Build 127 (APK 120), 30 December 2026: three towns, two boss rooms and two hero screens from ChatGPT's pieces

- Stillbone, Quenchwell and Lastlight are built from the separate pieces (release art-1): 2400 by 1500 steps, exit at the top right. `art-source/hubs/layouts.py` says what stands where; `python3 art-source/hubs/build.py <opened zips>` bakes `hub1..3.js` and writes the walk map, use points and depth outlines into `art-source/world/hubmeta.js`.
- Each has smith, trainer, trader, healer, stash, waypoint, fire, quest board and the road out. He goes behind what stands nearer (`hubCover`). The old people, talks, shops and quests are unchanged; the quest board is new in these three.
- The Weaver's Web (19) and the Skull Throne (10) have a real floor of their own (`RM.scn`), standing pieces drawn in depth, and a way on that is shut with silk or iron until the boss is dead. `art-source/hubs/rooms.py` makes them and the two hero screens. The bosses fight as before.
- The old pictures of the three towns are kept in `art-source/world/towns/old/`.
- Checked: ui.js 30 of 30; gates 6-19-7-10-48, 49, 20, 36, 9; walking out of each town and home; every use point reached on foot; saves made in build 126. Zone 18's gate check fails the same way in build 126.
- Not checked: a real phone.

## Build 126 (APK 119), 30 December 2026: Chris's music

- A song for every place and every kind of boss. The old town, dungeon and boss tunes are gone, so two songs never play at once.
- Songs are in `app/src/main/assets/songs/`, one file each, fetched only when needed. At most about 75 MB of sound is open at a time.
- The player and the rules for what plays where are at the end of `art-source/world/b86.js` (`SONGS`). `SONGS.state()` tells what is playing.
- Boss music still starts only near the boss (`BOSSNEAR`). The Gravewaker's walk-in song also plays by the way out of the last part of Hell (zone 47), because his own room is small.
- The Weaver's Web plays the Cathedral song, since it lies between the two Cathedral floors.
- The Gravewaker's song is long, so it is played straight off the file, with a second one started under its end.
- Songs come from Chris's build v104 (`art-source/world/music/chris/pack.py`). Left out: Valkorath's song and "rift".
- Tested: every place and boss, fades, loops, Music, Overall, Sound on and off, background, from file and over http. Not tested: a real phone, iPhone browsers.
- Known: the walking test of zone 14 sometimes does not get through its gate. Build 125 does the same.

## Build 125 (APK 117), 29 December 2026: the view draws back in the Cathedral

- Close view again everywhere else. The Cathedral floors are 15% farther back, 26% near the way to a boss and in the Weaver's Web and Skull Throne.
- The Last Grave draws back from 15% to 32% on the walk up, starting well before the stairs.
- The Camera setting still works on top of it. 100 is the normal view.
- Files: `art-source/world/b85.js`, `b86.js`, `lrpatch.py`.
- Tested at 915x412 and 1912x887 in six Act One areas: no errors, smooth change. Not tested on a real phone.

## Build 124 (APK 116), 29 December 2026: the Gravewaker, drawn

Branch `gravewaker-three-phases`, made from build 123. The build before it is kept on branch `build-123-safe` and as release `build-115`.

### Who this is
The kit is titled "Malgrim the Gravewaker". In the game those are two people: Malgrim is the gravedigger priest at the end of Act One, and the Gravewaker is the last boss (zone 61, The First Grave). The three bodies in the kit (Crowned Sovereign, Unbound Ossuary, Avatar of the Wake) are the Gravewaker's, so the art went to him. Names and story were not changed.

### Files
- Added: `art-source/world/b86.js` (moves, specials, transitions, death, camera), `art-source/gravewaker/three_phases/` (the kit as it came), `art-source/gravewaker/tools/` (cutting and packing), this log.
- Replaced: `app/src/main/assets/big_waker1.js`, `big_waker2.js`, `big_waker3.js`.
- Moved, not deleted: the old three went to `art-source/gravewaker/recordings_b74/`.
- Changed: `art-source/world/lrpatch.py`, `assemble.py`, `index.html` (built from the sources).

### Artwork
- 216 of 216 pictures looked at. The packed sheets clip some blades and wing tips and carry scraps of the next picture, so every figure was cut again from the original renders by what it is joined to.
- All pictures brought to one body size and one standing point, then doubled in size with cleaned edges.
- In-between pictures made for every move (RIFE v4.6), from her drawings only.
- Corrected: a second sword in P1 rows 8 and 11 column 4; gravestones fixed to his feet in the P3 rear pictures; the P3 rear slam that shows his face (replaced by the rear crouch).
- Front, side and rear for standing, moving and most attacks. Side and rear pictures are mirrored for the other direction.

### Gameplay
- Six moves a phase in place of four. New: overhead strike, claw attacks (P2, P3), wing sweep.
- Crown of the Condemned (P1): ten blades hang round the player, each shows its line for half a second, then flies.
- Ossuary Storm (P2): three turning arms of skulls with room between them, then a marked blast and a ring of fire with three gaps.
- Wake of the Damned (P3): three waves of marked graves, then a ring of fire over the arena. Its three safe lanes are shown 1.2 seconds ahead.
- He is knocked off balance at set points of his health and stops for about a second.
- Changes between phases last 3.8 and 3.2 seconds. He cannot be hurt during them. The view leans toward him during the changes, the fight and the death.
- Health, damage per hit and rewards are what they were.

### Tests
- Every move of every phase, both changes and the death, at 900x520 and 915x412: no errors.
- One 62 second fight in the story and one in the practice room, with the boss choosing his own moves: all three phases, no errors, about 58 frames a second in a desktop test browser.
- Saving works; nothing in the save changed.
- Not tested: a real phone, and difficulty with a real player.

### Known issues
- Dust from the ground cracks covers him for a moment after a slam.
- A few in-between pictures blur where two drawings are far apart.

### Artwork still needed
1. P1 side and rear: hurt, stagger, Crown of the Condemned. He turns to the front for these now.
2. P1 side and rear: a plunge of its own. It shares the overhead strike now.
3. P2 side and rear: wing sweep, hurt, Ossuary Storm. He turns to the front now.
4. P3 true rear: slam impact without the face, and standing and moving without gravestones.
5. P3 side and rear: roar, hurt, death.
6. P1 rows 8 and 11 column 4 with one sword.

### Next
- Rooms for the Weaver's Web and the Skull Throne when their art arrives.
