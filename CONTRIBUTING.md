# Contributing

Thanks for wanting to improve the game. This document explains how to set up a
local copy and how to send a change.

By participating you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).

## What we welcome

- Gameplay bugs (ghosts clipping walls, stuck turns, wrong scores)
- Menu bugs in Home, Loadout, Shop, and Themes
- Clearer docs
- New themes, skins, trails, or upgrades that follow the existing JSON catalogs
- Small, focused refactors that make a bug fix easier to review

Please open an issue before a large rewrite. The project is intentionally a
single-player local game. Pull requests that add accounts, online leaderboards,
or a network service will be closed unless a maintainer has already asked for
that work.

## Development setup

Requirements: Python 3.10+ and pygame 2.5+.

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

The game needs a desktop session. Saves go to `~/.pacman-python/pacman.db`.
Delete that file if you need a clean profile while testing purchases.

## How to change content

| Kind | Where | Code change needed? |
| --- | --- | --- |
| Theme | `catalogs/themes.json` | No, if `background`, `wall`, `pellet`, and `door` are RGB lists |
| Skin | `catalogs/shop.json` under `skins` | No, if `name`, `description`, `cost`, and `color` are set |
| Trail | `catalogs/shop.json` under `trails` | Yes, unless it reuses `none`, `ghost`, or `sparkle` |
| Upgrade | `catalogs/upgrades.json` | Yes. `equipped_mods` in `main.py` must handle the new id |

Keep maze rows in `maze_data.py` exactly 28 characters wide and 31 rows tall.
The pen door is `-` and must stay on the columns the ghosts use to leave.

## Pull requests

1. Fork the repository and create a branch from the default branch.
2. Make the smallest change that solves the problem.
3. Run the game and actually play the path you touched (a menu, a purchase, or
   a full life).
4. Open a pull request with:
   - What changed
   - How you tested it
   - A screenshot or short clip if the change is visual

Do not commit `pacman.db`, virtual environments, or `__pycache__/`.

## Code style

- Match the surrounding Python. Do not reformat unrelated files.
- Prefer plain functions over new frameworks.
- Do not add a dependency unless pygame cannot do the job.
- Comments only where the maze or ghost rule is not obvious from the code.

## License

This project is under the Apache License 2.0. See [LICENSE](LICENSE).

By submitting a contribution you agree that your work is licensed under the
same license. You confirm that you have the right to submit it.
