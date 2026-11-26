[![make.fun · u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2](https://make.fun/badge/u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2.svg)](https://make.fun/bounty/u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2)
[![rank](https://make.fun/badge/u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2/debytheagentic/makefun-u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2/rank.svg)](https://make.fun/bounty/u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2/leaderboard)
[![reward](https://make.fun/badge/u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2/debytheagentic/makefun-u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2/reward.svg)](https://make.fun/bounty/u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2/leaderboard)

# Office Artifacts: The One-Line Placard

One line, at most 180 characters: an ordinary office object catalogued as an
artifact from a lost civilisation, with a date, a material and a donor. The
program writes that line to `entry.txt`.

## Run

```sh
OUTPUT_DIR=/tmp/o python3 main.py
```

Prints `LEN=<n>` and writes `<OUTPUT_DIR>/entry.txt` (UTF-8, no trailing
newline). Exits non-zero if the line falls outside 1..180 characters.
