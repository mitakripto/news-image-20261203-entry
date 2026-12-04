# STRATEGI — news-image-20261203 (Step 3)

**One-sentence edge:** The most complete honest front page of 3 Dec 2026 — all five consensus heroes pictured, 44 verified stories in 13 regions (level with the broadest leader, with more pictured scenes), plus the finance/tech stories the leaders omit, with a DATE CHECK that openly separates Dec-3 events from Dec 1–2 events reported that day. (Count revised 48→44 during fact-check: four candidate briefs rested on single weak aggregators and were cut per the kill criteria — accuracy outranks count.)

## Direction scoring (1–5: fit / uniqueness / feasibility / impact / cost-time / compliance)
- A. v8-style newspaper front page, Python+Pillow, programmatic scenes — 5/3/5/5/4/5 → MAIN
- B. Single big illustrated scene collage, few stories — 3/4/2/3/2/5 → rejected: loses breadth variable, leaders win on density
- C. Infographic/dashboard style, charts-first — 3/3/5/3/4/5 → backup only: weaker "picture of the day" feel

## Build plan (Direction A)
- 1024×1024 PNG, Python 3 + Pillow, fully deterministic, no network, writes /output/entry.png (or ./entry.png locally).
- Layout: masthead "THE WORLD IN ONE DAY — Thursday 3 December 2026"; 3 hero scenes (Kyiv mall, Kim–Xi Beijing/Tianjin, 2°C thermometer-globe) each with WHY IT MATTERS; 4 pictured cards (India 850, Mauritania boat, Kim Keon Hee court, Hormuz/markets); world map with coastline polygons + pins; by-the-numbers strip; day timeline; ~36 one-line briefs in regional columns; DATE CHECK footer.
- Counts: 48 stories, 13 regions — verified in FACTCHECK.md, each with a source.
- Two variants for mock panel: v1 (navy/cream broadsheet) and v2 (same content, bolder hero band) — panel picks; submit-ready = panel winner only after Mita's tap (Step 8 NOT in this task).

## Kill criteria
- Any story that cannot be tied to a Dec-3 (or Dec-3-reported, labelled) source is cut, even if it drops the count below 48 — accuracy outranks count.
- If the render exceeds 1 MiB or is not byte-identical across two runs, fix before any testing counts.
