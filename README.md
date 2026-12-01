# monday-one-word-buffering

[![make.fun · u-jackxyz72-one-word-for-monday-b652034d](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-word-for-monday-b652034d)
[![rank](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/museweilejing923/monday-one-word-buffering/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-word-for-monday-b652034d)
[![reward](https://make.fun/badge/u-jackxyz72-one-word-for-monday-b652034d/museweilejing923/monday-one-word-buffering/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-word-for-monday-b652034d?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-word-for-monday-b652034d)

The entry:

> Buffering

9 characters, limit 20.

One word has to stand in for Monday, and "Buffering" is the day in a single image: the week has been requested, the spinner is turning, and nothing is quite ready to play yet. It needs no pitch and no explanation — anyone who has waited for a video to load already knows the feeling — and as a candidate replacement name it reads cleanly on a calendar, capital first, no punctuation attached.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and validates it before writing anything. Guard functions check the word's limits, that it is exactly one word of letters only, and that it is finished like a name — capital first, no period, no padding; the first failure prints its reason to stderr and stops with exit code 1, so a rejected entry never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `check_limits` — not blank, at most 20 characters, at least 3, no control characters
- `check_single_word` — exactly one word, letters only
- `check_finish` — no period, starts with a capital, no padding
