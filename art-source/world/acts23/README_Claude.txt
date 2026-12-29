GRAVEWAKE — ACT II & ACT III ENVIRONMENT TILESETS
INTEGRATION NOTES FOR CLAUDE

This pack contains 18 original region-specific PNG sheets. No game code, characters, bosses, enemies or Act I files are included or changed.
Use the environment art as independently placeable terrain and sprites, not as pre-rendered maps.

LAYOUT
A: 1024 x 1024, 2 columns x 2 rows, 512 x 512 RGB tiles.
B: 1536 x 1024, 3 columns x 2 rows, 512 x 512 RGBA cells.
C: 2048 x 1536, 4 columns x 3 rows, 512 x 512 RGBA cells.
All indices below are zero-based (row, column). Crop exactly at multiples of 512. All objects have a transparent cell border.
For props, preserve the alpha silhouette, trim unused padding if desired, and use a bottom-center foot/ground anchor based on their actual alpha bounds. Use per-object world scale and collision shape, not the full 512px slot as a collision box.
Ground tiles: sample one quadrant at a time; all 24 have exact matching opposite edge pixels after feathering. Repetition was visually checked in a 2 x 2 arrangement. Small repeated details and edge blending may still be visible on patterned surfaces.
For indoor walls: trim transparent margins, normalize masonry module heights and align stone bases in your world units. The artwork is visually matched but individual wall/arch heights and edge masonry are not mathematically interchangeable; confirm wall joins, door clearances and character scale in-engine.
C atlases were generated at 1448 x 1086 and resized to 2048 x 1536 for consistent 512px grid; upscaling does not add source detail. A textures were generated at 1254 x 1254 and normalized to 1024 x 1024. B atlases use 1536 x 1024 source.
No in-game tests were performed. Dynamic light, shadows, collision, generation, and placement remain in the game.
GitHub location names and paths were inspected for context, the design brief and approved Act I images supplied the visual style. The earlier snowy collection was not a matching A/B/C sheet; it was left untouched.

ASSET INDEX

Act_II/act2_winterwood_A.png
Winterwood — northern frozen wilderness: North Road, Snapped Pines, Quiet Trapline, The Den. Dull blue-grey snow and dark spruce; battered Norse trapper carpentry, original silhouettes.
  (0, 0) clean snow
  (0, 1) trampled snow
  (1, 0) icy dirt road surface
  (1, 1) frozen stone path surface

Act_II/act2_winterwood_B.png
Winterwood — northern frozen wilderness: North Road, Snapped Pines, Quiet Trapline, The Den. Dull blue-grey snow and dark spruce; battered Norse trapper carpentry, original silhouettes.
  (0, 0) tall snowy pine
  (0, 1) snowy dead tree
  (0, 2) group of snapped pines
  (1, 0) burnt trapper cabin in snow
  (1, 1) wolf den cave mouth
  (1, 2) old stone arch with icicles

Act_II/act2_winterwood_C.png
Winterwood — northern frozen wilderness: North Road, Snapped Pines, Quiet Trapline, The Den. Dull blue-grey snow and dark spruce; battered Norse trapper carpentry, original silhouettes.
  (0, 0) small snowy pine
  (0, 1) snowy bush
  (0, 2) fallen log
  (0, 3) snowy boulder
  (1, 0) rock pile
  (1, 1) iron animal trap
  (1, 2) hanging pelts on a rack
  (1, 3) broken sled
  (2, 0) lamp post with a lit lantern
  (2, 1) campfire
  (2, 2) gnawed bones
  (2, 3) wooden grave cross

Act_II/act2_crystal_A.png
Crystal Cavern — Cold Shaft, Singing Dark, Broodmother's Hollow, The Chorus, Frozen Star. Ancient timbered mine beneath ice, deep slate-grey cave rock and restrained cold blue crystals.
  (0, 0) dark cave rock
  (0, 1) rock with frost
  (1, 0) rock with thin blue crystal veins
  (1, 1) packed mine dirt

Act_II/act2_crystal_B.png
Crystal Cavern — Cold Shaft, Singing Dark, Broodmother's Hollow, The Chorus, Frozen Star. Ancient timbered mine beneath ice, deep slate-grey cave rock and restrained cold blue crystals.
  (0, 0) straight cave wall
  (0, 1) cave wall with crystals
  (0, 2) timbered mine arch
  (1, 0) large crystal cluster
  (1, 1) frozen miner in ice
  (1, 2) mine shaft with a wooden lift

Act_II/act2_crystal_C.png
Crystal Cavern — Cold Shaft, Singing Dark, Broodmother's Hollow, The Chorus, Frozen Star. Ancient timbered mine beneath ice, deep slate-grey cave rock and restrained cold blue crystals.
  (0, 0) small crystal cluster
  (0, 1) crystal shard
  (0, 2) mine cart
  (0, 3) broken rails
  (1, 0) pickaxe and tools
  (1, 1) wooden support beam
  (1, 2) crates
  (1, 3) miner's lantern
  (2, 0) spider egg pile
  (2, 1) web
  (2, 2) skeleton of a miner
  (2, 3) stalagmites

Act_II/act2_abbey_A.png
Frozen Abbey — Abbey Doors, Frozen Choir, Scriptorium, Abbot's Table. Ancient northern monastic Gothic architecture, pale weathered stone encrusted in ice, desaturated blue cloth, cold candlelight.
  (0, 0) pale flagstone
  (0, 1) flagstone with frost
  (1, 0) cracked flagstone with ice
  (1, 1) worn blue carpet over stone

Act_II/act2_abbey_B.png
Frozen Abbey — Abbey Doors, Frozen Choir, Scriptorium, Abbot's Table. Ancient northern monastic Gothic architecture, pale weathered stone encrusted in ice, desaturated blue cloth, cold candlelight.
  (0, 0) straight abbey wall
  (0, 1) abbey wall with a frosted stained glass window
  (0, 2) pointed abbey arch
  (1, 0) iron gate with ice
  (1, 1) frozen pillar
  (1, 2) great abbey doors

Act_II/act2_abbey_C.png
Frozen Abbey — Abbey Doors, Frozen Choir, Scriptorium, Abbot's Table. Ancient northern monastic Gothic architecture, pale weathered stone encrusted in ice, desaturated blue cloth, cold candlelight.
  (0, 0) altar with blue cloth
  (0, 1) choir bench
  (0, 2) bookshelf
  (0, 3) writing desk with scrolls
  (1, 0) long dining table
  (1, 1) abbot's chair
  (1, 2) frozen kneeling monk statue
  (1, 3) bell
  (2, 0) candle stand
  (2, 1) stone tomb
  (2, 2) torn blue banner
  (2, 3) icicle cluster

Act_II/act2_waste_A.png
White Waste — Long White, Spear Field, Bone Drift, The Stand. Empty windswept ancient battlefield, dull blue-grey snow, exposed dark rock, old weathered bones and iron.
  (0, 0) windblown snow
  (0, 1) hard cracked ice
  (1, 0) snow with black rock showing
  (1, 1) snow with old bones embedded in it

Act_II/act2_waste_B.png
White Waste — Long White, Spear Field, Bone Drift, The Stand. Empty windswept ancient battlefield, dull blue-grey snow, exposed dark rock, old weathered bones and iron.
  (0, 0) giant beast ribs
  (0, 1) giant beast skull
  (0, 2) tall ice spire
  (1, 0) black cliff rock
  (1, 1) ruined watchtower
  (1, 2) standing rune stone

Act_II/act2_waste_C.png
White Waste — Long White, Spear Field, Bone Drift, The Stand. Empty windswept ancient battlefield, dull blue-grey snow, exposed dark rock, old weathered bones and iron.
  (0, 0) spears stuck in snow
  (0, 1) broken shields
  (0, 2) frozen soldier as inert scenery
  (0, 3) torn war banner
  (1, 0) sword in ice
  (1, 1) bone pile
  (1, 2) small ice spikes
  (1, 3) snow drift
  (2, 0) black rock
  (2, 1) broken war wagon
  (2, 2) frozen horse skeleton
  (2, 3) stone cairn

Act_III/act3_ruins_A.png
Volcanic Ruins — Black Line, Cinder Street, Merchant's Ruin, Ashfall Square, Herald's Steps. Ash-buried medieval town, charred timber, black volcanic stone, restrained dim ember light.
  (0, 0) grey ash ground
  (0, 1) cracked black rock with thin glowing lines
  (1, 0) ash-covered cobblestone
  (1, 1) slow lava surface

Act_III/act3_ruins_B.png
Volcanic Ruins — Black Line, Cinder Street, Merchant's Ruin, Ashfall Square, Herald's Steps. Ash-buried medieval town, charred timber, black volcanic stone, restrained dim ember light.
  (0, 0) burnt town house
  (0, 1) broken stone wall
  (0, 2) ruined town arch
  (1, 0) wide ash-covered steps
  (1, 1) burnt dead tree
  (1, 2) black volcanic cliff

Act_III/act3_ruins_C.png
Volcanic Ruins — Black Line, Cinder Street, Merchant's Ruin, Ashfall Square, Herald's Steps. Ash-buried medieval town, charred timber, black volcanic stone, restrained dim ember light.
  (0, 0) burnt market stall
  (0, 1) broken cart
  (0, 2) charred barrels
  (0, 3) cracked well
  (1, 0) melted lamp post
  (1, 1) ash-covered statue
  (1, 2) inert people turned to ash as scenery
  (1, 3) fire pit
  (2, 0) black boulder
  (2, 1) lava rock
  (2, 2) charred bones
  (2, 3) fallen beams

Act_III/act3_forge_A.png
Buried Forge — Forge Gate, Edric's Hall, Spade Works, Burning Caldera. Vast subterranean industrial medieval forge, soot-black brick, hammered iron, restrained burnt-orange furnace light.
  (0, 0) dark stone floor
  (0, 1) iron grate floor with a faint glow
  (1, 0) soot-stained brick
  (1, 1) cooling lava rock

Act_III/act3_forge_B.png
Buried Forge — Forge Gate, Edric's Hall, Spade Works, Burning Caldera. Vast subterranean industrial medieval forge, soot-black brick, hammered iron, restrained burnt-orange furnace light.
  (0, 0) straight forge wall
  (0, 1) forge wall with a furnace opening
  (0, 2) iron forge arch
  (1, 0) great furnace
  (1, 1) iron gate
  (1, 2) square stone pillar with iron bands

Act_III/act3_forge_C.png
Buried Forge — Forge Gate, Edric's Hall, Spade Works, Burning Caldera. Vast subterranean industrial medieval forge, soot-black brick, hammered iron, restrained burnt-orange furnace light.
  (0, 0) anvil
  (0, 1) melting pot
  (0, 2) weapon rack
  (0, 3) pile of iron bars
  (1, 0) pile of shovels
  (1, 1) giant gear
  (1, 2) bellows
  (1, 3) chains with a hook
  (2, 0) coal pile
  (2, 1) workbench with tools
  (2, 2) quench barrel
  (2, 3) iron brazier
