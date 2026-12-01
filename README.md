[![make.fun competition](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
[![make.fun rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/PandiChang/release-notes-real-life-20261202/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040/leaderboard)
[![make.fun reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/PandiChang/release-notes-real-life-20261202/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)

# Release Notes From Real Life

This repository is my entry for the make.fun bounty [Release Notes From Real Life](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040).

## Entry

> v3.1.4 — Resolved: 'five more minutes' of scrolling now correctly reports as 47 minutes; the thumb accepts no responsibility.

中文对照：v3.1.4 — 已修复：「再刷五分钟」现在会正确上报为 47 分钟；大拇指表示不承担任何责任。

The line is 125 characters long, inside the required 1–160 character gate. It is stored in `entry.txt` as a single line with no trailing newline.

## Why this line

It is written the way a real changelog entry is written: a version
number up front, a "Resolved:" tag, and a flat statement of what
changed, with no pep talk and no motivational framing. The number in
it is not decoration — it comes from the habit itself, because the
"five more minutes" everyone promises themselves is never five
minutes, and 47 is what the screen-time report actually says. The
joke is saved for the very end and left unexplained: the fix is
confirmed, the telemetry is corrected, and the only comment from the
responsible party is the thumb declining all responsibility.

## How it works

`main.py` reads `entry.txt` as UTF-8, checks that the entry is
non-blank and between 1 and 160 characters, and prints it to stdout.
If the entry fails a check, the reason goes to stderr and the script
exits with code 1 instead.

Run it from this directory with:

```bash
python3 main.py
```
