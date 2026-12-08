# The Daily Solana Research Formula

A short, repeatable loop for researching Solana every morning: pull the
numbers from named sources, score them on a fixed scale, act only above a
threshold, alert once per trigger, and review the hit rate each night so the
weights keep improving.

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/yodalef/daily-solana-research-formula-v5-20261209/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/yodalef/daily-solana-research-formula-v5-20261209/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

## How to run it

```sh
python3 main.py
```

The program checks the entry against the 600-character limit and writes it
to `entry.txt` inside the output directory (set `OUTPUT_DIR`, default
`/output`).
