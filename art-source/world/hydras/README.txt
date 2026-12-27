NEW HYDRAS - fire, ice, lightning (approved by Charles)

FOR THE GAME (drop-in, no code change needed)
  "For the game/hyd.webp" and "hyd.json" replace art-source/world/fig/hyd.webp and hyd.json.
  Same keys and shape as before: hf / hi / hl, _idle 6 frames, _atk 2 frames (draw back, strike), 8 sides, [x,y,w,h,ax,ay].
  Same size on screen as the old hydras. The built sheets.js "hyd" picture and FG.hyd in index.html must be changed together.
  Do NOT rerun the old skillfx/hydra.py + pack_hydra.py: that would bring the old hydras back.
  Tested in a copy of build 89b: all three rise, idle and attack with no page errors.

SMOOTHER SHEETS (optional, for later)
  Each hydra folder: idle 12 frames, attack 4 frames (2 drawing back, strike, recover). Columns = frames, rows = 8 sides
  (row 0 faces front, 2 right, 4 away, 6 left). They are double size (use the cell_HD numbers). The layout file gives cell size, ground point and timing.
  These take much more memory than the drop-in sheet; do not load them whole on a phone.

STILL OLD: the hydra skill buttons and the small status icons.
