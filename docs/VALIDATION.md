# Validation

Validated on 2026-11-29 in Windows with CPython 3.12.14 and Pygame 2.6.1.

## Environment

- Created a fresh `venv` with `include-system-site-packages = false`.
- Installed Pygame 2.6.1 from PyPI. Installed packages: `pip==25.0.1` and `pygame==2.6.1`.
- `pip check`: no broken requirements.
- `requirements.txt` contains the only third-party runtime dependency. `os` and `random` are built into Python.
- Python 3.12 is the tested target. The source uses f-strings, so its syntax requires at least Python 3.6, but older interpreters have not been validated and are not the recommended setup.

## Original preparation checks (before the power-up fixes)

An external harness exercised the source with SDL dummy video/audio, controlled input events, and controlled clocks. It loaded the actual source and assets; it did not introduce test code into the game. There were 33 passing assertions, including two assertions that reproduce known defects rather than establish correct behavior.

Checks covered resource loading from another working directory, window dimensions, horizontal movement/boundary behavior, shot cooldown, multi-projectile shooting, hiding/respawn, removal of offscreen bullets and power-ups, asteroid recycling, rectangular bullet collisions, explosion frame cleanup, score/coin calculation, each of the four pickup effects, shop purchasing and player reset, and title/gameplay/pause/shop exits. Pause/resume was also exercised.

At that stage, two assertions reproduced the weapon-decay and luck-expiry defects. Those historical results describe the pre-fix version, not the current behavior.

## Power-up fix regression checks

Six tests in `tests/test_powerups.py` pass with CPython 3.12.14 and Pygame 2.6.1. They cover single and stacked weapon expiry, continued shooting after expiry, shop firepower preservation, the 20-projectile cap, luck expiry at the exact time boundary and just after it, repeated pickups, a fresh pickup after expiry, and restoration of shop-adjusted luck even after reaching the 0.3 floor.

Weapon checks use controlled clocks. Luck checks execute the actual main loop, inject real power sprites into the collision group, and inspect the threshold after rendering. No new test dependencies are needed.

Run from the project root on Windows:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

On macOS/Linux, use `.venv/bin/python -m unittest discover -s tests -v` (those platforms remain untested). The external smoke harness was also rerun against the fixed version with the two obsolete defect-reproduction assertions removed; the remaining 31 assertions passed.

## Native desktop smoke check

- Started the actual main loop with the Windows SDL display driver and default audio backend, from outside the project directory.
- The audio mixer initialized at 44,100 Hz, signed 16-bit stereo.
- Synthetic start/quit events allowed 121 gameplay frames to render before a clean exit.
- Saved and visually inspected the title and opening-gameplay screenshots. The original Chinese text and artwork rendered.

This confirms native startup and short rendering, not a complete manual playthrough or a listening test. No measured FPS or performance improvement is claimed.

## Integrity and remaining checks

- All 33 original image/audio/font files match their original SHA-256 hashes.
- No referenced resource is missing. `img/player.ico` is retained even though the Python source does not use it.
- The source and original README contain no discovered API keys, credentials, personal contact details, or hard-coded local absolute paths. The original resource paths were relative to the current working directory.
- The original executable was not executed, reverse engineered, or included in the prepared source repository. Its contents and safety are not certified.
- No Git command was run during the original preparation. The owner subsequently initialized the repository and explicitly requested a local commit for the power-up fixes. A remote clone was not performed as part of this validation.
- macOS, Linux, other Python versions, prolonged gameplay, all upgrade caps, simultaneous-hit edge cases, physical keyboard/mouse behavior, and audible sound quality still require manual validation.
- Asset redistribution permissions other than the identified font remain unresolved.
