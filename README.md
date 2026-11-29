# Pygame Space Survival

## Project Overview

A small desktop space shooter built with Python and Pygame as a learning project based on a video tutorial. Move a spaceship, shoot incoming asteroids, collect power-ups, and spend earned coins on upgrades between score milestones.

The original single-file design and Traditional Chinese game interface are retained. This repository adds setup instructions and small fixes for resource paths, closing the game, and temporary power-up expiry. It is a learning project with documented limitations, not a production game.

## Game Features

- Horizontal movement and held-key shooting with a firing cooldown.
- Eight rotating asteroids with randomized sizes, positions, and movement.
- Collision detection, score and coin tracking, health, and three starting lives.
- Four collectible power-ups: healing, extra projectiles, maximum health, and increased drop chance.
- A milestone shop with purchasable drop-chance, projectile-count, and health upgrades.
- Explosion animations, sound effects, looping background music, and pause/resume.

## Technologies Used

- Python: validated with CPython 3.12.14 on Windows; use Python 3.12 to follow the tested setup.
- [Pygame 2.6.1](https://pypi.org/project/pygame/2.6.1/): window, sprites, keyboard/mouse input, rendering, collision checks, and audio.
- Python standard library: `random` and `os`.

The game uses a 500 × 600 window and a 60 FPS cap. Movement is measured per frame; the cap is not a performance benchmark. A desktop display and working audio device are expected. The game does not run inside a GitHub page.

## Installation

Download and extract the repository, or clone it after it has been published:

```sh
git clone https://github.com/Jason-opo/pygame-space-survival.git
cd pygame-space-survival
```

### Windows (PowerShell)

Install Python 3.12, then run these commands from the project folder:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Calling the environment's interpreter directly avoids the need to change PowerShell's execution policy.

### macOS / Linux

With Python 3.12 installed:

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

These platform instructions have not been tested on macOS or Linux.

## How to Run

Windows:

```powershell
.\.venv\Scripts\python.exe main.py
```

macOS / Linux:

```sh
.venv/bin/python main.py
```

Keep `img/`, `sound/`, and `font.ttf` beside `main.py`. Resource paths are resolved relative to the script, so launching the script from another working directory also works. The original packaged executable is not included; run the reviewed Python source.

## Game Controls

| Input | Action |
| --- | --- |
| Space (press and release on title screen) | Start a new game |
| Left / Right arrows | Move horizontally |
| Hold Space during gameplay | Shoot |
| P | Pause |
| Any key while paused | Resume |
| Click a shop item | Buy an upgrade if affordable and below its limit |
| E (press and release in the shop) | Return to gameplay |
| Window close button | Quit |

The shop opens when the total score **exceeds** the current threshold, initially 1,000. Leaving the shop creates a new player with three lives and full health, applies purchased upgrades, and clears on-screen objects. Score, remaining coins, and purchase counts are retained until a new game.

## Project Structure

```text
pygame-space-survival/
├── main.py                    # Original game, with small bug fixes
├── requirements.txt           # Pygame runtime dependency
├── .gitignore
├── README.md
├── ASSET_CREDITS.md            # Sources and unresolved asset permissions
├── font.ttf                   # Original Pop Gothic font
├── img/                       # Original images and animation frames
├── sound/                     # Original music and sound effects
├── licenses/
│   └── PopGothic-OFL.txt
├── tests/
│   └── test_powerups.py        # Temporary bonus regression tests
└── docs/
    ├── KNOWN_ISSUES.md
    ├── VALIDATION.md
    ├── asset-manifest.json     # Original asset sizes and SHA-256 hashes
    └── screenshots/
        ├── title.png
        └── gameplay.png
```

## Screenshots

Captured from the actual game during a Windows startup smoke check. The gameplay image shows the opening scene, without simulated scores or purchased upgrades.

![Title screen](docs/screenshots/title.png)

![Opening gameplay](docs/screenshots/gameplay.png)

For a fuller showcase, add a screenshot of shooting with visible projectiles and a screenshot of the shop reached during play. Confirm image redistribution rights before publishing these captures.

## Known Limitations

Temporary weapon bonuses now decay one projectile at a time after intervals longer than 4.25 seconds, stopping at the pre-pickup firepower. Pickups refresh the timer; at the 20-projectile cap they refresh it without adding another bonus. Purchased weapon upgrades are retained.

Luck pickups stack down to the original 0.3 threshold floor and refresh a shared timer. More than 3 seconds after the last pickup, the threshold returns to its pre-pickup value, including purchased upgrades. Pause/shop screens still do not freeze elapsed-time timers. See [remaining known issues](docs/KNOWN_ISSUES.md) and [validation scope and test commands](docs/VALIDATION.md).

## Acknowledgments

- This project was learned from [this Python/Pygame tutorial](https://www.youtube.com/watch?v=61eX0bFAsYs) and its [shared resource folder](https://drive.google.com/drive/folders/10-SA2Fiyf5cm3jUNW2s1zskh0-2eQl9V), as identified by the project author. The tutorial's exact contribution to each part of this version has not been independently established.
- Pygame and its contributors provide the game library; see the [Pygame documentation](https://www.pygame.org/docs/).
- `font.ttf` identifies itself as **Pop Gothic CJK TC Regular, version 2.145**, by the [Pop Gothic project](https://github.com/max32002/pop-gothic). Its copyright notice and SIL Open Font License 1.1 are included in [licenses/PopGothic-OFL.txt](licenses/PopGothic-OFL.txt).
- The background music metadata matches [Frozen Jam (Seamless Loop)](https://opengameart.org/content/frozen-jam-seamless-loop), credited to Elle Trudgett, edited by qubodup, under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). The bundled version's exact provenance still needs confirmation; details are in the asset credits.
- Some images were separately found online. Individual image and audio sources and redistribution permissions remain to be confirmed; see [ASSET_CREDITS.md](ASSET_CREDITS.md). Tutorial availability alone does not establish permission for every bundled asset.

No blanket license is assigned to the source code or bundled artwork/audio in this preparation. The font's license applies to the font only. Resolve the remaining asset permissions before making this package public.
