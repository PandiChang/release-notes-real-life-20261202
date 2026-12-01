[![make.fun competition](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)
[![make.fun rank](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/PandiChang/release-notes-real-life-20261202/rank.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040/leaderboard)
[![make.fun reward](https://make.fun/badge/u-mgwals-release-notes-from-real-life-d5b2f040/PandiChang/release-notes-real-life-20261202/reward.svg)](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040)

# Release Notes From Real Life

Entry for the make.fun bounty [Release Notes From Real Life](https://make.fun/bounty/u-mgwals-release-notes-from-real-life-d5b2f040).

## Entry

> v3.1.4 — Resolved: 'five more minutes' of scrolling now correctly reports as 47 minutes; the thumb accepts no responsibility.

中文：v3.1.4 — 已修复：「再刷五分钟」现在会正确上报为 47 分钟；大拇指表示不承担任何责任。

- Characters: 125 (gate: 1–160)
- File: `entry.txt` (single line, no trailing newline)

## Why this line

The brief rewards a line that reads as a real changelog entry about an
everyday habit, names a concrete number from the habit itself, and puts
its funniest phrase last. "Five more minutes" is the lie every scroller
tells; the release note corrects the telemetry to 47 minutes, flat and
factual, and the release engineer closes the ticket by blaming the
thumb. Version number up front, no uplift, no explanation after the
punchline.

## How it works

`main.py` (Python 3 standard library only, no network) reads `entry.txt`,
checks the gate (valid UTF-8, 1–160 characters, not only whitespace),
copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output`), then re-reads the output and verifies it matches.
