# Today's News in One Image — Monday 7 December 2026

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/samidyt/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202-makefun/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202/samidyt/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202-makefun/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202)

Entry for the [make.fun bounty "Today's News in One Image: sum up Monday 7 December 2026 in a single page"](https://make.fun/bounty/u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-55c7c202): a program that writes ONE newspaper-style front page (1024×1024 PNG, ≤ 1 MiB) summing up the world news of Monday 7 December 2026.

## The entry

"The World Today" — one page, one day. A clear lead story, then smaller stories grouped so the whole page reads in one glance, every story sourced and dated on the page, with small original illustrations supporting each story.

- **Lead — Balochistan, Pakistan:** a 2,000-kg car bomb at Barrick's Reko Diq copper-gold mine killed eight; Barrick halted all work. (Reuters / AP, 6 Dec 2026 — attack Sat 5 Dec, toll confirmed Sun 6 Dec, fallout continues Mon 7 Dec.)
- **The Gulf — U.S.–Iran war:** tankers mined in the Strait of Hormuz, a missile downed over Riyadh, UN warning on Gaza flooding, U.S. F-16 loss probed as friendly fire. (Reuters, 7 Dec 2026.)
- **Gaza:** Israel says it killed the Hamas military chief in a Gaza strike; Pope Leo urges Gaza flood relief. (Reuters / AP, 7 Dec 2026.)
- **The Gambia:** Barrow seeks a third term as the country counts the votes — 1.14 million voters, marbles into drums. (Al Jazeera / AP, 7 Dec 2026.)
- **Rome:** Le Pen meets Meloni today. (Reuters, 7 Dec 2026.)
- **Washington:** Schumer to retire in 2028. (AP, 7 Dec 2026.)
- **In brief:** Nigeria's voter-card collection opens; the U.S. begins removing sacred saguaro cacti; the Fed decides rates Wed 9 Dec; India's repo rate rose to 6% on Fri 4 Dec (labelled background).

## How it works

`main.py` (Python 3 + Pillow, stdlib only, no network, no clock, no randomness) draws the whole front page programmatically — masthead, headlines, wrapped body copy, source lines, and small flat illustrations drawn with PIL shapes — and writes it to `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`).

```sh
python3 main.py
```

The program self-checks the gate on every run: 1024×1024 PNG, ≤ 1 MiB, and asserts the layout fits the page. Output is deterministic — two runs produce byte-identical PNGs.

## Verification (local, 6 Dec 2026)

- Ran twice: both runs `GATE PASS: 1024x1024 PNG, <= 1 MiB`, 170,765 bytes, identical sha256 `e99146c52130ff13c033ef691a074b96b328a9004c47040447a494ceb6741c80`.
- Rendered image inspected visually at full size: all headlines, captions and source lines legible; no overlaps or clipped text; all six stories plus the in-brief strip fit on the page.
