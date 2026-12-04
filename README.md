# The World in One Day — Thursday 3 December 2026

A make.fun entry for the bounty "Sum up 3 December's world news in one image"
(news-image-20261203).

`main.py` (Python 3 + Pillow, no network) deterministically renders a
1024x1024 newspaper front page to `/output/entry.png`: 44 verified stories
from Thursday 3 December 2026 across 13 regions — 3 hero scenes (Kyiv mall
strike, Kim Jong Un ends his China state visit, November's first month past
2°C), 4 pictured cards (India's 850-seat vote, 224 lost off Mauritania,
Seoul's Kim Keon Hee ruling, Hormuz markets), a pinned world map, a
by-the-numbers strip, an hour-by-hour timeline, 36 one-line briefs and a
DATE CHECK footer that labels every story whose event predates 3 December.

Run it twice: the PNG bytes are identical every run (verified by SHA-256
comparison of two consecutive runs; see `BUILD-REPORT.md`).

## Run

```sh
python3 main.py            # writes /output/entry.png (or ./entry.png)
python3 main.py --alt      # panel variant in a cooler palette (testing only)
```

## Files

- `main.py` — the entry program
- `FACTCHECK.md` — every story in the image, with its source
- `RISET.md` / `STRATEGI.md` — research and strategy notes
- `BUILD-REPORT.md` — build, testing and verification record

License: MIT (see `LICENSE`).
