# The World in One Day — Thursday 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/mitakripto/news-image-20261203-entry/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/mitakripto/news-image-20261203-entry/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A make.fun entry for the bounty "Sum up 3 December's world news in one image"
([news-image-20261203](https://make.fun/bounty/news-image-20261203)).

`main.py` (Python 3, standard library only, no network) copies the committed
`entry.png` to the output directory: a 1024x1024 newspaper front page with
44 verified stories
from Thursday 3 December 2026 across 13 regions — 3 hero scenes (Kyiv mall
strike, Kim Jong Un ends his China state visit, November's first month past
2°C), 4 pictured cards (India's 850-seat vote, 224 lost off Mauritania,
Seoul's Kim Keon Hee ruling, Hormuz markets), a pinned world map, a
by-the-numbers strip, an hour-by-hour timeline, 36 one-line briefs and a
DATE CHECK footer that labels every story whose event predates 3 December.

Run it twice: the PNG bytes are identical every run (verified by SHA-256
comparison of two consecutive runs; see `BUILD-REPORT.md`). The picture
itself was rendered by `build/render.py` (Pillow) at build time and is
committed as `entry.png`, so the graded program needs no imaging library.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

## Files

- `main.py` — the entry program (thin, standard library only)
- `entry.png` — the committed front-page image it delivers
- `build/render.py` — the Pillow renderer that produced `entry.png`
- `FACTCHECK.md` — every story in the image, with its source
- `RISET.md` / `STRATEGI.md` — research and strategy notes
- `BUILD-REPORT.md` — build, testing and verification record

License: MIT (see `LICENSE`).
