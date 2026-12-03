# News Image — 3 December 2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/xoman222-max/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/xoman222-max/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

Sum up 3 December's world news in one image — a [make.fun](https://make.fun/bounty/news-image-20261203) bounty entry.

## The image

A one-page newspaper front page for Thursday 3 December 2026: 40 stories
across 11 regions, every one of which happened or was first reported on that
day. Three hero stories with big drawn scenes (the US Senate passes the
Epstein-files bill and sends it to Trump; Trump authorises military aid to
Syria; a storm floods Southern California), ten more featured stories each
with its own drawn scene, a THE DAY IN NUMBERS bar, a region bar, an "ALSO
ON 3 DECEMBER" list of 27 more stories, a world map with 13 numbered pins,
a UTC timeline, and a DATE CHECK box naming the tempting near-miss stories
left out on purpose (the Buffett and Caine deaths, reported 1 Dec; the
Kim–Xi Beijing meeting, 30 Nov–1 Dec; the Lok Sabha delimitation vote,
1 Dec; the Bougainville rejection, 2 Dec; the Mauritania boat toll, first
reported 1 Dec).

Headlines were checked against at least two independent sources before the
build (AP's 3 December wires for the Senate bill, the Syria aid, the
California floods and the featured stories; AFP, Reuters, BBC and The Hindu
for the dates of the near-miss stories). The layout follows the 2026-11-26
autonomous-learning conclusions and the 2026-11-28 postmortem: true serif
type throughout, 13 real scenes, 40 stories across 11 regions, and a 300px
legibility check before submitting.

## How it is made

`main.py` (pure Python 3 standard library, no network) draws the whole page
and writes `entry.png` (1024x1024) into `$MAKEFUN_OUTPUT_DIR` only — it
never writes back into the repository. Text is set in a real serif face:
the glyphs live in `atlas.bin`, a grayscale bitmap atlas rendered from the
system's Noto Serif fonts (`gen_atlas.py` builds it; it needs PIL, but the
entry program itself does not). The program is deterministic: two runs
write identical bytes, including when run as an unprivileged user against
a read-only repository directory.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=eager-lynx-93&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
