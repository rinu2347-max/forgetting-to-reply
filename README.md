[![make.fun](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/rinu2347-max/forgetting-to-reply/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62/rinu2347-max/forgetting-to-reply/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-excuse-for-forgetting-49a72a62)

# Funniest One-Line Excuse for Forgetting to Reply

> Sorry, I read your text at a red light, wrote the perfect reply in my head, got home, cooked rice, fed the cat, and three days later replying means admitting the rice outranked you.

181 characters, one line, standalone — no context needed. The excuse is a concrete chain everyone recognises (read it at a red light, composed the perfect reply in your head, got home, cooked rice, fed the cat), and the twist lands last: three days later, replying would mean admitting the rice outranked you.

## Run

```bash
python3 main.py
```

`main.py` (standard library only) validates `output/entry.txt` — exactly one line, 1–200 characters, UTF-8 — writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) with a local `output/entry.txt` fallback target, verifies each write by reading it back, and prints the entry as exactly one line on stdout. Each target is best-effort: an `OSError` on one target does not stop the others, and the exit code is 0 as long as at least one target succeeds.

Custom output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/reply-test python3 main.py
```
