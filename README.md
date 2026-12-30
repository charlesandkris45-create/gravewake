# Gravewake

A phone action RPG. The game is `app/src/main/assets/index.html`. Act Two's pictures are in `act2.js` next to it, fetched only when a hero goes north. The gates and boss blows are in `grit.js` (`art-source/gates`). `art-source/world/assemble.py` rebuilds the page from its sources.

- **Play it in the browser (always the newest build): https://claude.ai/artifact/CCQnFTFixthpq6phpmrC8e**
- **Newest Android build and all the art:** https://github.com/charlesandkris45-create/gravewake/releases/latest
- Making new art: see [art/README.md](art/README.md). Every picture in the game is in `gravewake-art.zip` on the newest release.
- Android: every push to `main` builds an APK. Download `gravewake.apk` from the **Releases** page. From build 37 on, the app looks there itself when it opens and offers the newest build (`Updater.java`). It relies on the tag `build-N`, the file name `gravewake.apk`, and the same signing key every time.

`app/test.keystore` only signs test builds for your own phone. Make a new, private key before putting the game on Google Play.

## Credits

The Barbarian's shouts are cut and layered from real recordings (`art-source/shouts/make.py`, sources in `src/`):

- War cry from [Flare: Empyrean Campaign](https://github.com/flareteam/flare-game), © Clint Bellanger and contributors, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)
- War horn by adharca and dalas, from [The Battle for Wesnoth](https://github.com/wesnoth/wesnoth), CC0

They were pitched, mixed and shortened. The finished shout files in `art-source/shouts` are shared under CC BY-SA 3.0 too.

The faces of the townspeople start from the [MakeHuman](https://github.com/makehumancommunity/makehuman) base mesh and targets, CC0, and are lit and photographed in Blender (`art-source/portraits`).
