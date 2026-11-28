# The World in One Page — 27 November 2026

[![news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/c/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/androyesfernandez/news-image-20261127-r2/rank.svg)](https://make.fun/c/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/androyesfernandez/news-image-20261127-r2/reward.svg)](https://make.fun/c/news-image-20261127)

Competition: [news-image-20261127 on make.fun](https://make.fun/bounty/news-image-20261127)

Sum up 27 November 2026's world news in one image: a 1024×1024 broadsheet
poster with 46 stories across 10 regions and 13 illustrated scenes.

The front page leads with the EU summit ending without a deal on the
2028–34 budget or the €45bn Ukraine loan, Wall Street's Black Friday surge
(Dow +597.69 to 50,780.64), New Zealand's hung-parliament final count
(coalition 65/130, one short), China's Shenzhen surge (+7.24%), Brent at
$97.71, and the reported Cloud One breach. The grid adds Marquez retiring,
the Mackenzie verdict, the US storm outages, Steelers 27–5, the Pacific
Archer, Tokyo CPI at +2.9%, and Spain's campaign close. A UTC timeline,
six big numbers, a dotted world map with 13 numbered pins, a region-count
strip, a DATE CHECK box naming the stories that are *not* 27 November, and
33 one-line briefs complete the page. Every story is dated against wire
reports of 27 November 2026 (UTC); Thursday events are labelled Thursday,
and unconfirmed claims are marked REPORTED.

## How it runs

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`).
It runs twice with byte-identical output, no network.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
