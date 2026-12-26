# Changing how Gravewake looks

Every release has a file called `gravewake-art.zip`. It holds every picture in the game, sorted into folders:
heroes, monsters, bosses, allies, townsfolk, portraits, places, scenery, icons, effects, menus.

## To change a character or a picture

1. Open `gravewake-art.zip` and find the picture, for example `monsters/act1/skeleton/walk.png`.
2. Redraw it. Keep the same file name.
3. Put it in this `art` folder on GitHub, in the same place: `art/monsters/act1/skeleton/walk.png`.
4. That is all. GitHub builds a new game with it. Only put in the pictures you changed.

To go back to the old look, delete the file from this folder.

## Character sheets

- One file for each move: `idle`, `walk`, `atk` (attack), `die` and so on.
- Each **row** is one side he is seen from (most have 8 or 16, the Gravewaker has 3). Each **column** is one moment of the move.
- Every picture stands in its own box, and his feet are at the same spot in every box. Keep them there.
- Keep the whole sheet the same size, and keep the background see-through (PNG).
- There is free room round him in every box, so a bigger hat or sword is fine. He must not touch the next box.
- If your tool gives back a bigger or smaller sheet of the same shape, that is fine. It is brought to size.
- Change all the moves of a character, or he will switch looks when he starts to walk.
- `pack.json` lists the box size of every sheet, and where the feet are.

## If he looks a little off

Each character has a `settings.json`. Change it, and put it in this folder next to his pictures:

- `size`: 1 is normal, 1.2 is a fifth bigger, 0.8 is a fifth smaller
- `up`: moves him up the screen. Use a minus to move him down
- `side`: moves him to the right. Use a minus for left
- `attack`: 1 makes the attack picture come one step earlier, -1 one step later, so it lines up with the hit

You can use the settings without redrawing anything.

## If a picture is not used

The build page on GitHub says why, in the step called "Put the new art in": a wrong name, or a sheet of the wrong shape.
A picture that does not fit is left out, and the game keeps its old one.
