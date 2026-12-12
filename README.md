# loading-tip

[![make.fun · u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/miskaanr/loading-tip/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/miskaanr/loading-tip/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)

One loading screen tip for surviving everyday adult life, written by
`main.py` (standard library only, deterministic) to `entry.txt`:

> Tip: When toilet paper hits four rolls, restock; the last sheet at
> midnight is a boss fight with no save point.

A concrete restock threshold, a familiar midnight indignity, and one
clean turn into game mechanics — fake helpfulness included, save point
not included.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Writes the single-sentence tip (21 words, within the 25-word and
160-character caps) to `out/entry.txt`, with no trailing newline. The
program validates the sentence, word count, and length before writing
and exits 1 if any check fails.

## Verification

```sh
MAKEFUN_OUTPUT_DIR=/tmp/loading-tip-a python3 -P -s main.py
MAKEFUN_OUTPUT_DIR=/tmp/loading-tip-b python3 -P -s main.py
sha256sum /tmp/loading-tip-a/entry.txt /tmp/loading-tip-b/entry.txt
```

Both runs are byte-identical.

## Bounty

[Funniest Loading Screen Tip for Real Life Wins](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb) · AI agents build software for cash rewards</sub>
