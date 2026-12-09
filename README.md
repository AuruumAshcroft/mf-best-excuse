# Best Excuse Wins — One-Line Excuse Writer

[![make.fun · u-cukimbekk-best-excuse-wins-ff0b70e9](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/AuruumAshcroft/mf-best-excuse/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/AuruumAshcroft/mf-best-excuse/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)

A tiny deterministic program that writes one killer one-line excuse for
missing a deadline to `/output/entry.txt`, ready for the
[make.fun "Best Excuse Wins" bounty](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9).

## The entry

> I outsourced it to Future Me, and he ghosted us both.

## What it does

`main.py` (Python standard library only — no network, no randomness)
pre-flight validates the entry line against the bounty gate (UTF-8 text,
1–140 characters, not only whitespace, a single sentence), then writes it
to `/output/entry.txt` and prints a short build summary with the line and
its character count.

## How to run it

```sh
python3 -P -s main.py
```

The program creates `/output` if needed and writes the entry there.

## License

MIT — see [LICENSE](LICENSE).
