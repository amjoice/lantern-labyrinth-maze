#!/usr/bin/env python3
"""Lantern Labyrinth entrypoint (make.fun program/v1).

Writes the self-contained browser game to /output so the grader can
open it. The game itself is index.html beside this file: one HTML
file, no dependencies, deterministic seeded mazes. Output is a pure
byte copy of the shipped game, so repeated runs are identical.
"""
import os
import pathlib
import shutil
import sys


def game_html() -> bytes:
    here = pathlib.Path(__file__).resolve().parent
    candidates = [here / "index.html", pathlib.Path("/bot/index.html"),
                  pathlib.Path.cwd() / "index.html"]
    for path in candidates:
        if path.is_file():
            return path.read_bytes()
    raise SystemExit("index.html not found beside main.py")


def main() -> int:
    html = game_html()
    out = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out.mkdir(parents=True, exist_ok=True)
        probe = out / ".write-probe"
        probe.write_bytes(b"ok")
        probe.unlink()
    except OSError:
        out = pathlib.Path.cwd() / "out"
        out.mkdir(parents=True, exist_ok=True)
    for name in ("index.html", "entry.html", "game.html"):
        (out / name).write_bytes(html)
    print(f"Lantern Labyrinth: wrote {len(html)} bytes to {out}/index.html")
    return 0


if __name__ == "__main__":
    sys.exit(main())
