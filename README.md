# Pac-Man

[![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![pygame](https://img.shields.io/badge/pygame-2.5%2B-1E8A3A?logo=pygame&logoColor=white)](https://www.pygame.org/)
[![License](https://img.shields.io/badge/license-Apache%202.0-D22128?logo=apache&logoColor=white)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-555555)](#requirements)

A local maze game written in Python and pygame. Eat every pellet, dodge four ghosts, spend coins on upgrades, skins, trails, and maze themes, and beat your own high score. Progress stays on this computer. There is no account system and no online leaderboard.

This is an unofficial fan project. It is not affiliated with, endorsed by, or connected to Bandai Namco or the owners of the original Pac-Man.

## Contents

- [Features](#features)
- [Requirements](#requirements)
- [Install](#install)
- [Play](#play)
- [Controls](#controls)
- [Gameplay](#gameplay)
- [Scoring](#scoring)
- [Coins](#coins)
- [Home screen](#home-screen)
- [Loadout](#loadout)
- [Shop](#shop)
- [Themes](#themes)
- [Ghosts](#ghosts)
- [Project layout](#project-layout)
- [Configuration](#configuration)
- [Save data](#save-data)
- [Adding content](#adding-content)
- [License](#license)

## Features

- One 28 by 31 maze with tunnels, a ghost pen, pellets, and power pellets
- Four ghosts with different chase targets, a short scatter phase, a frightened state, and a return-to-pen state
- Lives, score, an extra life at 10,000 points, and a local high score
- Clearing the board refills it and the run continues
- Coins earned during a run are written to disk when the run ends
- Loadout of permanent upgrades, up to three equipped at once
- Shop for body colors and trails
- Six maze themes, bought once and switchable at any time
- Mouse menus and keyboard play

## Requirements

- Python 3.10 or newer
- [pygame](https://www.pygame.org/) 2.5 or newer
- A desktop session (the game opens a window)

## Install

From the project folder:

```bash
python -m venv .venv
```

Activate the virtual environment:

```bash
# Windows
.venv\Scripts\activate

# macOS and Linux
source .venv/bin/activate
```

Then install the dependency and start the game:

```bash
pip install -r requirements.txt
python main.py
```

You can also install pygame on its own:

```bash
pip install pygame
python main.py
```

## Play

1. Start the game. The home screen shows your high score and coin balance.
2. Buy and equip anything you want in Loadout, Shop, or Themes.
3. Press **Play**.
4. After the READY pause, move and eat pellets.
5. Touching a normal ghost costs a life. Touching a blue ghost scores points and sends that ghost back to the pen.
6. When every pellet is gone, the maze refills and the run continues.
7. At zero lives the run is saved and the game-over screen returns you home.

Press **Esc** during a run to leave and bank the coins earned so far. Press **Esc** on the home screen to quit.

## Controls

| Input | Action |
| --- | --- |
| Arrow keys or WASD | Move. The next turn is queued and taken at the next tile center if that path is open. |
| Mouse | Home, Loadout, Shop, and Themes. |
| Esc | Back to home from a menu or a run. Quits from the home screen. |
| Window close | Quits. A run in progress is saved first. |

## Gameplay

Movement is tile-based. Characters only choose a new direction when they are centered on a tile, so they do not cut corners through walls. Horizontal tunnels wrap from one side of the board to the other.

| State | What happens |
| --- | --- |
| Ready | Two-second pause. Actors are in place. |
| Playing | Pac-Man and the ghosts update. Pellets are eaten on tile centers. |
| Dying | Short pause after a hit, then a life is lost or the run ends. |
| Game over | Shown for three seconds, then the home screen. |

Power pellets last 6 seconds. For the last 2 seconds a frightened ghost flashes. Those durations change if Longer Power is equipped.

Eating a ghost multiplies the base ghost score: 200, then 400, then 800, then 1600 for successive ghosts in the same power window. The chain resets on the next power pellet.

One extra life is awarded the first time the score reaches 10,000 in a run.

## Scoring

| Event | Score | Coins |
| --- | --- | --- |
| Pellet | 10 | 1 |
| Power pellet | 50 | 5 |
| First ghost in a power window | 200 | 0 |
| Second ghost | 400 | 0 |
| Third ghost | 800 | 0 |
| Fourth ghost | 1600 | 0 |

Ghost Bounty multiplies ghost points by 1.5. It does not change coin gain.

## Coins

Coins are added to the balance when a run ends: game over, Esc during play, or closing the window mid-run. Leaving with the window close button during play still saves. Coins are not written pellet-by-pellet, so a crash before the run ends can drop the coins from that run.

Spend coins in Loadout, Shop, and Themes. A purchase that you cannot afford does nothing. Owned items stay owned.

## Home screen

| Button | Result |
| --- | --- |
| Play | Starts a run with the equipped upgrades, selected skin, trail, and theme. |
| Loadout | Buy and equip permanent upgrades. |
| Shop | Buy and select skins and trails. |
| Themes | Buy and select a maze palette. |
| Quit | Closes the game. |

The footer shows the stored high score and coin balance.

## Loadout

Upgrades are permanent. Equip up to three before a run. Click an owned upgrade to fill the first empty slot. Click it again, or click its slot, to remove it. Equipping the same upgrade twice is not possible.

| Id | Name | Cost | Effect |
| --- | --- | --- | --- |
| `extra_life` | Extra Life | 50 | Start with 4 lives instead of 3. |
| `longer_power` | Longer Power | 60 | Power time is 1.5 times longer. |
| `ghost_bounty` | Ghost Bounty | 70 | Ghost points are 1.5 times higher. |
| `speed_boost` | Speed Boost | 80 | Pac-Man speed goes from 2 to 3 pixels per frame. |
| `slow_ghosts` | Slow Ghosts | 80 | Ghost speed goes from 2 to 1 pixel per frame. |
| `starting_power` | Starting Power | 100 | The run begins with ghosts already frightened. |

Costs and names live in [`catalogs/upgrades.json`](catalogs/upgrades.json). The effects are applied in `equipped_mods` in [`main.py`](main.py).

## Shop

Open **Skins** or **Trails**. Click a locked item to buy it and select it. Click an owned item to switch to it. Classic skin and No Trail are free and owned from the start.

### Skins

| Id | Name | Cost | Color |
| --- | --- | --- | --- |
| `classic` | Classic | 0 | Yellow |
| `red` | Red | 60 | Red |
| `blue` | Blue | 60 | Blue |
| `green` | Green | 60 | Green |
| `pink` | Pink | 70 | Pink |
| `gold` | Gold | 120 | Gold |

### Trails

| Id | Name | Cost | Look |
| --- | --- | --- | --- |
| `none` | No Trail | 0 | Nothing behind Pac-Man |
| `ghost` | Ghost Trail | 80 | Fading afterimage |
| `sparkle` | Sparkle Trail | 100 | Small sparkles |

Catalog: [`catalogs/shop.json`](catalogs/shop.json).

## Themes

Themes recolor the background, walls, pellets, and the pen door. Classic is free. Buying a theme owns it forever. Click an owned theme to select it. The selected theme is used the next time the maze is drawn.

| Id | Name | Cost | Description |
| --- | --- | --- | --- |
| `classic` | Classic | 0 | Blue walls on black |
| `dark` | Dark Mode | 80 | Cyan walls, yellow pellets |
| `neon` | Neon | 100 | Pink walls, mint pellets |
| `halloween` | Halloween | 90 | Orange walls, purple pellets |
| `ocean` | Ocean | 70 | Bright blue walls |
| `forest` | Forest | 70 | Green walls |

Catalog: [`catalogs/themes.json`](catalogs/themes.json). Each color is an RGB list of three integers from 0 to 255: `background`, `wall`, `pellet`, `door`.

## Ghosts

| Ghost | Color | Leaves the pen | Chase target |
| --- | --- | --- | --- |
| Blinky | Red | Already outside | Pac-Man's tile |
| Pinky | Pink | Immediately | Four tiles ahead of Pac-Man |
| Inky | Cyan | After 4 seconds | A point reflected through Blinky from two tiles ahead of Pac-Man |
| Clyde | Orange | After 8 seconds | Pac-Man, unless already within eight tiles, then the bottom-left corner |

For the first 7 seconds of a life the ghosts use scatter corners instead of chase targets. After that they chase until the life ends.

| Mode | Behavior |
| --- | --- |
| House | Waits in the pen until the release timer ends. |
| Exiting | Moves onto a door column, then up through the door. |
| Chase / scatter | Picks the legal direction that gets closest to the target. Ghosts do not reverse unless they are frightened. |
| Frightened | Random legal turns at the slower speed. |
| Eaten | Eyes only. Paths back into the pen, then resumes chase. |

The pen door blocks Pac-Man. Ghosts may pass it only while leaving or returning.

## Project layout

```text
.
├── LICENSE
├── README.md
├── requirements.txt
├── configs.json
├── main.py            # loop, maze drawing, scoring, upgrade effects
├── actors.py          # Pac-Man and the four ghosts
├── screens.py         # home, loadout, themes, shop
├── save_data.py       # SQLite coins, high score, and owned items
├── maze_data.py       # the 28×31 maze and start tiles
└── catalogs/
    ├── upgrades.json
    ├── themes.json
    └── shop.json
```

## Configuration

[`configs.json`](configs.json) is read at startup.

| Key | Default | Meaning |
| --- | --- | --- |
| `window_title` | `Pac-Man` | Window title |
| `fps` | `60` | Frame rate |
| `tile_size` | `24` | Pixel size of one maze tile. The window is 28 tiles wide. |
| `hud_height` | `56` | Height of the score bar |
| `pacman_speed` | `2` | Pixels per frame before Speed Boost |
| `ghost_speed` | `2` | Pixels per frame before Slow Ghosts |
| `starting_lives` | `3` | Lives before Extra Life |
| `pellet_score` | `10` | Points per pellet |
| `power_pellet_score` | `50` | Points per power pellet |
| `ghost_score` | `200` | Base points for the first ghost in a chain |
| `frightened_seconds` | `6` | Power duration |
| `frightened_flash_seconds` | `2` | Flash window at the end of power |
| `ready_seconds` | `2` | READY pause |
| `game_over_seconds` | `3` | Time the game-over banner stays up |
| `ghost_release_seconds` | `4` | Delay before Inky leaves. Clyde waits twice this long. |
| `extra_life_score` | `10000` | Score that grants one extra life |
| `coins_per_dot` | `1` | Coins per pellet |
| `coins_per_power` | `5` | Coins per power pellet |

`ghost_frightened_speed` and `ghost_eaten_speed` are present in the file. The actors currently derive those speeds from the ghost's base speed: frightened is half (at least 1), and eaten is double (at least 3).

Speed values need to land on tile centers. With a tile size of 24, speeds of 1, 2, or 3 are safe because movement steps one pixel at a time and only turns on center.

## Save data

The database is created at:

```text
~/.pacman-python/pacman.db
```

On Windows that is under your user profile, for example `C:\Users\you\.pacman-python\pacman.db`.

SQLite tables:

| Table | Contents |
| --- | --- |
| `stats` | `high_score` and `coins` as integers |
| `blobs` | JSON documents for `upgrades`, `themes`, and `cosmetics` |

Deleting the file resets the high score, coins, and everything you have bought. The next launch creates a new database. Classic theme, classic skin, and the empty trail are owned again automatically.

## Adding content

New upgrades, themes, skins, and trails are JSON entries. Restart the game after editing a catalog.

A theme entry:

```json
"sunset": {
  "name": "Sunset",
  "description": "Warm walls",
  "cost": 80,
  "background": [20, 8, 16],
  "wall": [255, 120, 60],
  "pellet": [255, 230, 160],
  "door": [255, 180, 220]
}
```

A new upgrade id is only a button until `equipped_mods` in [`main.py`](main.py) handles that id. Themes, skins, and trails do not need a code change if they follow the existing JSON shape.

## License

Licensed under the Apache License, Version 2.0. See [LICENSE](LICENSE).
