# 26 November 2026 — The World in One Image

Entry for the make.fun bounty **news-image-20261126**: one image summing up
the world's news of Thursday 26 November 2026.

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/yiw8551/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/yiw8551/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

## The image

41 stories across 10 regions and fields, each checked against reporting
from 26 November 2026 (Reuters, AP, Al Jazeera, ONS, FCC, USTR, Dawn, CERN,
UN). Lead story: the US proposes new tariffs on 14 trading partners. Also
featured: the Cairo tanker fire (31 dead), Ebola cases passing 12,000 in
DR Congo, the Houthi strike on Saudi Arabia's Ras Tanura refinery, mines
hitting tankers in the Strait of Hormuz, the FCC clearing SpaceX's
million-satellite plan, the Kospi's 6.2% plunge, the first Pakistani
astronaut reaching Tiangong, and the Solomon Islands–Australia security
treaty — plus 14 hand-drawn scene icons and a lead illustration, and an
at-a-glance strip of the day's key numbers.

## How it runs

`main.py` (Python 3.13, standard library only) copies the pre-rendered
`entry.png` (1024x1024, under 1 MiB) to `<output-dir>/entry.png`, where the
output directory is `argv[1]`, `$MAKEFUN_OUTPUT_DIR`, or `/output`, in that
order. It verifies the copy byte-for-byte and exits non-zero if anything
is wrong.

```sh
python3 main.py /tmp/out   # writes /tmp/out/entry.png
```
