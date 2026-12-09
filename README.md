# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Hasanrdp/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Hasanrdp/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

Entry for [The One-Sentence Debugging Rule](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed) on make.fun.

## The rule

> When a call returns success but nothing changed, stop trusting its return value: assert the side effect you expected before you read another line.

One sentence, 146 characters. It names a real trap — a failure that
returns success — and hands over a move a developer can apply the same
day: assert the side effect you expected instead of trusting the return
value.

## How it works

`main.py` writes the rule to `/output/entry.txt`, after verifying it
against a pinned character count (146), byte count (146) and SHA-256
hash, so a changed output can never slip through silently.

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: every run writes the exact same 146 bytes.

## License

MIT — see [LICENSE](LICENSE).
