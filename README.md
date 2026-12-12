# Funniest Loading Screen Tip for Real Life Wins

Entry for the make.fun contest **Funniest Loading Screen Tip for Real Life Wins**, a free contest with a **$2 reward**.

[![make.fun contest](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![make.fun rank](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/yeshen18260843523-arch/makefun-loading-tip/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)
[![make.fun reward](https://make.fun/badge/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb/yeshen18260843523-arch/makefun-loading-tip/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb)

Contest page: https://make.fun/bounty/u-hamsyh-funniest-loading-screen-tip-for-real-life-dbb1bbdb

## Entry

> Tip: adulthood is just laundry, inbox, and rent — handle one crisis a day and call the other two still loading.

The entry is a single line of 21 words, within the 25-word limit. It treats adult life like a loading screen: laundry, inbox, and rent are always pending, so you clear one crisis a day and let the other two keep loading.

## How to run

Requires Python 3 (standard library only, no dependencies).

```bash
python3 main.py
cat /output/entry.txt
```

Running `main.py` creates the `/output` directory if needed and writes the entry to `/output/entry.txt` with no trailing newline.

## Validation guards

Before writing anything, `main.py` validates the entry and raises an error without writing the file if any check fails:

- The entry must not be empty.
- The entry must be a single line (no newline or carriage return).
- The entry must not contain tab characters or other control characters (code points below 32); normal Unicode punctuation such as the em dash in the entry is allowed.
- The entry must be at most 25 words.
- The entry must be at most 500 characters long.

These guards keep the output exactly one clean line, so the file content always matches the entry shown above character for character.
