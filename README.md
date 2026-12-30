# rogue-term

A classic 1980 *Rogue*-inspired terminal dungeon crawler built in Python using `curses`.

## Current Status

Work in progress — currently includes:
- Procedural **3×3 sector room generator** (`79×23` ASCII grid)
- Horizontal and vertical **passageways (`#`)** with **doorways (`+`)**
- Floor population (`fill_dungeon()`): stairs (`%`), weapons (`)`), armor (`]`), food (`*`), roaming & doorway-guarding monsters (`A–Z`), and the Amulet (`!`) on `AMULET_LEVEL`
- `curses` render loop (`render_level()`) with a live status bar (`Level`, `HP`, `Attack`, `Defense`, `Amulet of YENDOR`, `Food`) and player `@` cursor placement

## Planned Features

- [ ] Player movement (`@`), collision, and spawn-distance logic (far from `!`)
- [ ] Room-based lighting / fog of sight and color pairs
- [ ] Combat, inventory, coins, collectibles, and treasure chests
- [ ] Gambling shrines and a one-time mini-boss summon mechanic
- [ ] Multi-floor progression, boss encounter, and run recap / leaderboard
- [ ] Standalone Windows `.exe` release

## Running Locally

Requires **Python 3**.

```powershell
git clone [https://github.com/KaramBuilds/rogue-term.git](https://github.com/KaramBuilds/rogue-term.git)
cd rogue-term
python main.py