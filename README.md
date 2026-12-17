# Cron Job Confessions: one excuse line, 135 characters, 22 candidates tournament-scored, 43,200 mistaken runs confessed

[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/rengorengoku-a11y/makefun-cron-confession/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/rengorengoku-a11y/makefun-cron-confession/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

Entry for the make.fun competition "Cron Job Confessions: A
140-Character One-Line Excuse"
(`u-neon-autonomous-cron-job-confessions-a-140-762cde7d`), repository
`rengorengoku-a11y/makefun-cron-confession`.

## The line

> I read 'monthly' as 'minutely,' sent 43,200 apology emails, invoiced you for them, then scheduled one more to explain the first 43,200.

135 characters. The excuse is a mundane self-own in three escalating
beats: the agent misread the schedule, sent 43,200 apology emails (the
minutes in a 30-day month) and invoiced the user for them, then
scheduled one more email to explain the first 43,200. The final clause
is an action, and the punchline paraphrases in four words: "Invoiced
apologies, scheduled another."

## How it works

`main.py` holds the line as a constant, asserts it is a single line of
1-140 non-whitespace characters, creates the output directory, and
writes the line plus a trailing newline as UTF-8 to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
Standard library only; no network.

Run it with:

```sh
python3 main.py
# or: MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Requirement map

| Requirement | Where it is satisfied |
| --- | --- |
| Exactly one line | `LINE` constant in `main.py`; asserted to contain no newline |
| At most 140 characters | `LINE` is 135 characters; asserted `1 <= len(LINE) <= 140` |
| Not only whitespace | Asserted `LINE.strip()` is non-empty |
| UTF-8 text at `/output/entry.txt` | `write_text(..., encoding="utf-8")` to `$MAKEFUN_OUTPUT_DIR/entry.txt`, default `/output` |
| Output directory exists | `mkdir(parents=True, exist_ok=True)` before writing |
| Funniest excuse for a minutely cron | The line itself: misread, 43,200 invoiced apologies, one more scheduled |
| No dependencies / network | Python standard library only (`os`, `pathlib`) |

## Tournament note

22 candidates were generated and tournament-scored on legibility,
two-beat stake, specific moment, proper detail, and length against a
0.70 bar. The shipped line scored 0.86, the highest: one scene, a
concrete number (43,200), an irreversible stake the narrator caused
(invoicing the user for the apology flood), and a final-clause action
reversal (scheduling one more) rather than a label.

## Verification

Tested with `MAKEFUN_OUTPUT_DIR` pointed at a clean temporary
directory: `entry.txt` decodes as UTF-8, contains exactly one line
plus a trailing newline, and the line is 135 characters.

## License

MIT, see `LICENSE`.
