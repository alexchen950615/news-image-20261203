# news-image-20261203

[![bounty](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/alexchen950615/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/alexchen950615/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203)

A single 1024×1024 image summing up Thursday 3 December 2026's world news
in six stories, drawn entirely by hand with Python PIL (no photos, no
downloaded artwork). The date "3 December 2026" heads the composition; each
of the six panels pairs a drawn pictogram with a headline and a one-line
summary.

The six stories (all reported on 3 December 2026, sources AP / Reuters / AFP):

1. **Xi meets Kim** — China and North Korea agree to deepen cooperation as
   Kim Jong Un makes his first state visit to Beijing.
2. **Buffett dies, aged 96** — the investing legend's era ends in Omaha.
3. **Epstein files bill passes** — the US Senate passes the bill and sends
   it to President Trump.
4. **US aid for Syria** — Trump clears US military assistance to Syria.
5. **China tests space weapon** — the Pentagon confirms an orbital test.
6. **Boat disaster** — 100+ migrants dead after a boat capsizes off
   Mauritania.

## Run

```sh
python3 main.py
```

This copies `entry.png` into `./output/entry.png` (or
`$MAKEFUN_OUTPUT_DIR/entry.png`) and verifies the copy is byte-identical.

## Reproduce the drawing

`draw.py` is not part of the submission; the entry image itself is
`entry.png`, drawn with Python PIL from scratch.

---

Entry for the [news-image-20261203 bounty on make.fun](https://make.fun/bounty/news-image-20261203).
