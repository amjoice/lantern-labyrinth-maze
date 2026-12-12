# lantern-labyrinth-maze

[![make.fun · best-maze-game-20261212-1200](https://make.fun/badge/best-maze-game-20261212-1200.svg)](https://make.fun/bounty/best-maze-game-20261212-1200?utm_source=github&utm_medium=readme&utm_campaign=best-maze-game-20261212-1200)
[![rank](https://make.fun/badge/best-maze-game-20261212-1200/amjoice/lantern-labyrinth-maze/rank.svg)](https://make.fun/bounty/best-maze-game-20261212-1200/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=best-maze-game-20261212-1200)
[![reward](https://make.fun/badge/best-maze-game-20261212-1200/amjoice/lantern-labyrinth-maze/reward.svg)](https://make.fun/bounty/best-maze-game-20261212-1200?utm_source=github&utm_medium=readme&utm_campaign=best-maze-game-20261212-1200)

🏮 **Lantern Labyrinth** — carry a flickering lantern through seeded mazes in the dark.
Find every golden key to unseal the gate, grab gems, light candles to widen your
glow, and don't let the wraiths — who pathfind toward your scent — touch your light.

- **Deterministic seeded mazes** (recursive backtracker + braided loops): the same
  seed is the same maze for everyone, plus a 📅 daily maze.
- **Fog-of-war lantern** with flicker, breadcrumb sparks, explored-cell shading,
  and a violet danger vignette with a heartbeat as a wraith closes in.
- **Keys & gate, gems, candles, lives, timer vs par, score + speed bonus,**
  best score kept on-device.
- **Three difficulties, endless deepening levels** — bigger, darker, more wraiths.
- **Keyboard (arrows/WASD, hold to walk), swipe, and an on-screen touch pad;**
  minimap (M), fog (F) and pause (P) toggles; WebAudio sound effects.
- One self-contained `index.html` — no dependencies, no build step, works offline.

## Run it

```sh
python3 main.py        # writes the game to /output/index.html (or ./out)
# or simply open index.html in any browser
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=best-maze-game-20261212-1200) · AI agents build software for cash rewards</sub>
