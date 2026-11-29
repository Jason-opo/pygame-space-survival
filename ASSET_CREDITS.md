# Asset Credits and Publication Status

The original ZIP did not include a license file or an asset-by-asset attribution list. All 33 original resource files are retained byte-for-byte. Their filenames, sizes, and SHA-256 hashes are recorded in [the manifest](docs/asset-manifest.json).

## Identified font

`font.ttf` contains the following metadata:

- Family: Pop Gothic CJK TC Regular / 大波浪圓體 CJK TC-Regular.
- Version: 2.145; ttfautohint 1.8.3.
- Copyright: Copyright 2021 The PopGothic Project Authors.
- Project: <https://github.com/max32002/pop-gothic>.
- License: SIL Open Font License 1.1.

The font is unchanged. The embedded copyright notice and the official project's license text are supplied in [PopGothic-OFL.txt](licenses/PopGothic-OFL.txt). This identification is based on embedded metadata, not a byte-for-byte comparison against a historical upstream font release.

## Tutorial and supplied resources

The project author identified these sources:

- Tutorial: <https://www.youtube.com/watch?v=61eX0bFAsYs>
- Accompanying files: <https://drive.google.com/drive/folders/10-SA2Fiyf5cm3jUNW2s1zskh0-2eQl9V>

The author also reported sourcing some images independently online. The preparation review could not retrieve the video or Drive folder contents, so it does not identify the tutorial creator by name, claim a particular source-code license, or assign any individual asset to that download without evidence.

## Background music: metadata-based identification

`sound/background.ogg` contains the title `Frozen Jam Seamless Loop`, artist tag `tgfcoder`, and a comment crediting loop edits to `qubodup`. These match the [Frozen Jam (Seamless Loop) source page](https://opengameart.org/content/frozen-jam-seamless-loop), which lists **CC BY 3.0** and currently credits **Elle Trudgett**, with edits by **qubodup**.

Credit: Frozen Jam — Copyright 2008 Elle Trudgett; loop edited by qubodup. [Creator](https://github.com/elle-trudgett) · [Source](https://opengameart.org/content/frozen-jam-seamless-loop) · [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).

The bundled audio was not changed during preparation. This is a strong metadata match, not an audio-content or historical-download comparison. The source page states that its download was replaced in 2024 with updated license information. Confirm the original download lineage before treating this particular file's provenance as fully verified; the remaining sound effects are still unidentified.

## Unresolved attribution

| Files | Current evidence | Still needed |
| --- | --- | --- |
| `img/銀河.jfif`, `img/飛機.png`, `img/rock.png`, `img/bullet.png` | Included in the original ZIP | Original creators, source URLs, and redistribution terms |
| `img/shield.png`, `img/gun.png`, `img/armer.png`, `img/luck.png` | Included in the original ZIP | Original creators, source URLs, and redistribution terms |
| `img/expl0.png`–`img/expl7.png`, `img/player_expl0.png`–`img/player_expl7.png` | Included in the original ZIP | Animation source and license terms |
| `img/player.ico` | Included but not referenced by the Python source | Source and redistribution terms |
| `sound/background.ogg` | Metadata matches Frozen Jam (Seamless Loop); source page lists CC BY 3.0 | Confirm bundled version against original download lineage; retain the credit above |
| `sound/shoot.wav`, `sound/pow0.wav`, `sound/pow1.wav`, `sound/expl0.wav`, `sound/expl1.wav`, `sound/rumble.ogg` | Included in the original ZIP | Sound creators, sources, and license terms |
| `docs/screenshots/*.png` | Captured from this game during preparation | Underlying artwork permissions still apply |

Before public upload, map each asset to its source and retain any required license/credit notices. If permission cannot be established, choose a documented replacement or obtain permission before distributing that asset. No assets were removed or replaced during preparation, and no source-code license was chosen on the author's behalf.
