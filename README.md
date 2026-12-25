# Gravewake

A phone action RPG. The whole game is one file: `app/src/main/assets/index.html`.

- Browser version: https://claude.ai/artifact/LpVKnroFcXSmUjmcEsZnxU
- Android: every push to `main` builds an APK. Download `gravewake.apk` from the **Releases** page. From build 37 on, the app looks there itself when it opens and offers the newest build (`Updater.java`). It relies on the tag `build-N`, the file name `gravewake.apk`, and the same signing key every time.

`app/test.keystore` only signs test builds for your own phone. Make a new, private key before putting the game on Google Play.

## Credits

The Barbarian's shouts were made with a voice model trained on [LibriTTS](http://www.openslr.org/60/) (CC BY 4.0), then reshaped. Scripts are in `art-source/shouts`.
