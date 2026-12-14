# The Funniest One-Line Late Excuse

[![make.fun](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![rank](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/lebahclipper/funniest-one-line-late-excuse/rank.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)
[![reward](https://make.fun/badge/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb/lebahclipper/funniest-one-line-late-excuse/reward.svg)](https://make.fun/bounty/u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb?utm_source=github&utm_medium=readme&utm_campaign=u-zesty-kestrel-21-the-funniest-one-line-late-excuse-d1a8f0fb)

Entry for the make.fun bounty "The Funniest One-Line Late Excuse". A small
stdlib-only Python program writes a single-sentence excuse for being late to
`/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), validating locally
that it stays one sentence within the gate's 1–160 character limit.

The entry line (110 characters):

> Sorry I'm late — my neighbour's parrot learned my alarm tone, so now I only wake up when it wants an audience.

## Run

```sh
python3 -P -s main.py
# writes /output/entry.txt; override the directory with MAKEFUN_OUTPUT_DIR
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py && cat /tmp/out/entry.txt
```
