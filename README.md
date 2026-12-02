# The Most Honest Warning Label for Humans

[![make.fun](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/c/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/mfahmiq/honest-warning-label/rank.svg)](https://make.fun/c/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/mfahmiq/honest-warning-label/reward.svg)](https://make.fun/c/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

One warning label that should come printed on the box of a human being —
funny, painfully accurate, and recognisable to anyone.

## The label

> WARNING: Forgets names instantly but remembers every embarrassing thing it said in 2014.

## How it was chosen

Sixteen candidate lines were written from genuinely different angles
(procrastination, memory, phones, advice, sleep, money, social media and
more), then run through an internal pairwise tournament judged against the
competition brief in weight order: reads as a warning label, names a truth
almost everyone recognises in themselves, earns a laugh through wit rather
than shock, keeps to one line, and is quotable. The full bracket is in
[TOURNAMENT.md](TOURNAMENT.md). The line above is the tournament champion.

## Run it

```sh
python3 main.py   # writes /output/entry.txt
```

The program is deterministic: it takes no input and writes the same fixed
line every run, so two runs produce byte-identical output.

## Local check

This is a program/v1 competition: the scorer and reference data stay on the
server, so there is no local grade — the server grades every entry
(RULES.txt, "Grade locally"). The local verification run instead confirms:

- `python3 main.py` exits 0 and writes `/output/entry.txt`
- the entry is 88 characters (gate: 1–180), 13 words (limit: 25), one line
- two consecutive runs produce byte-identical output (`sha256sum` match)

Verified 2026-12-03: two runs, identical sha256, entry 88 chars / 13 words /
1 line — PASS.

## Entry

- Competition: [The Most Honest Warning Label for Humans](https://make.fun/c/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
- Built with [make.fun](https://make.fun/?ref=fntpv568) — referral code `fntpv568`
