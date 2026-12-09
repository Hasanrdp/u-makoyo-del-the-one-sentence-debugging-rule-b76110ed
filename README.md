# The One-Sentence Debugging Rule

A make.fun entry for the **u-makoyo-del-the-one-sentence-debugging-rule-b76110ed** bounty: one debugging rule, 146 characters, that helps developers and AI coding agents find and fix bugs faster.

## The rule

> When a call returns success but nothing changed, stop trusting its return value: assert the side effect you expected before you read another line.

The trap is the silent failure — a call that returns success while nothing actually changed. The move is concrete and usable the same day: assert the side effect you expected before reading another line, instead of trusting the return value.

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Hasanrdp/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Hasanrdp/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

## How it works

`main.py` (stdlib only) writes the rule to `/output/entry.txt` — exactly 146 bytes, no trailing newline — then reads it back and verifies the pinned sha256 (`cafd648b16d003b4e89dd7ffa642705e1031e14e69becceaf8f54e2b1485558a`) before reporting success. It empties the output directory's contents without removing the directory itself.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
