# Gravewake

A phone action RPG. The whole game is one file: `app/src/main/assets/index.html`.

- Browser version: https://claude.ai/artifact/LpVKnroFcXSmUjmcEsZnxU
- Android: every push to `main` builds an APK. Download `gravewake.apk` from the **Releases** page. From build 37 on, the app looks there itself when it opens and offers the newest build (`Updater.java`). It relies on the tag `build-N`, the file name `gravewake.apk`, and the same signing key every time.

`app/test.keystore` only signs test builds for your own phone. Make a new, private key before putting the game on Google Play.

## Credits

The Barbarian's shouts are cut and layered from real recordings (`art-source/shouts/make.py`, sources in `src/`):

- War cry from [Flare: Empyrean Campaign](https://github.com/flareteam/flare-game), © Clint Bellanger and contributors, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)
- Men's voices from [0 A.D.](https://github.com/0ad/0ad), © Wildfire Games, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)
- War horn by adharca and dalas, from [The Battle for Wesnoth](https://github.com/wesnoth/wesnoth), CC0

They were pitched, mixed and shortened. The finished shout files in `art-source/shouts` are shared under CC BY-SA 3.0 too.