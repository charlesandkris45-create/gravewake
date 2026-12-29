# Malgrim • animation review
Use Malgrim_P1 through P3. Each PNG has six columns and twelve rows. Cell size 512 square. Pixel coordinates start at zero, row and column numbers at one. Place (256,476) at the ground contact point. This anchor follows the visible bounds, so adjust for spells and hovering. Use nearest-neighbor sampling. Art is packed at twice native pixel size. The source directory holds original renders, suffix 0 for main poses and 1 for alternate poses. Use frames.csv for rectangles and native detail sizes.

Suggested timing for each three-frame group in milliseconds
- Loop through frames 1,2,3,2 at 155 each for idle or 105 for movement.
- Attack or spell windup 180, release 80, recovery 160. Return to idle after release if there is no recovery.
- Transform or death 200, 240, 320. Hold the last frame. Do not loop.

## P2 • The Unbound Ossuary
Left three / right three by row
1. Rise from mist / idle
2. Hover / claw sweep
3. Wing sweep / dive
4. Orb cast / storm
5. Recoil / defeat
6. Energy gathering / Ossuary Storm. For the transition use row 5 columns 4–6 into P3 emergence. No continuous anatomical morph.

## P1 alternate angles
7–9 left three-quarter, 10–12 rear three-quarter. Each block repeats idle/travel in columns 1–3. Columns 4–6 are slash, plunge and cast respectively. On cast use column 5 for release and column 6 for low recovery. The weapon changes side in some rear poses. Review before mirroring.

## P3 alternate angles
7–9 left, 10–12 frontal variants, no true rear. Columns 1–3 rest, reach, return. Columns 4–6 show slam, repeated slam, and casting to crouch. Some frames include two gravestones at the feet and are best reserved for the grave summon. No separate directional death.

## P3 • Avatar of the Wake
1. Rise / breathe
2. Wings / slam (impact 5)
3. Claw / roar
4. Blast / recoil
5. Six consecutive death frames, buckle, crouch, fold, collapse, burn, dissolve
6. Ashes / Wake of the Damned. Use columns 4–6 as a separate soul effect overlay while Malgrim casts. End the death sequence with columns 1–3 after row 5, then clear the sprite.

## Review
Open Preview.html locally after extraction. Select P3 row 5 first group for the nine-frame death. Other selections cycle each triplet at a constant review speed. Production playback should chain death segments and hold impacts separately. Some wing tips and glow meet adjacent cells in the original renders and may appear cut or carry edge fragments. Check against source before shipping. Scale and anchor are approximate for flying poses. No game build was accessed or tested. These are animation keys, with no interpolation or guaranteed matching direction for every move.

## P2 alternate angles
7–9 left and 10–12 rear. Each block follows the same sequence.
- Hover / move
- Hand strike / dive
- Cast / collapse
Check the wing silhouette on rear dive and hand glow on side attack. Rear cast has a visible red orb.

## P1 • The Crowned Sovereign
1. Idle / travel
2. Slash / overhead strike (impact 6)
3. Plunge / cast
4. Hurt / stagger
5. Defeat / wing transformation into P2
6. Crown of the Condemned blade volley / radial burst. Chain all six.
