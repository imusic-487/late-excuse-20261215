# Late Excuse

A tiny Python program that writes one funny, believable one-line excuse for being late to `entry.txt`.

Entry for the make.fun bounty [The Funniest One-Line Excuse for Being Late](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9).

[![make.fun bounty](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/imusic-487/late-excuse-20261215/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/imusic-487/late-excuse-20261215/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)

## Run

```sh
python3 -P -s main.py
```

The program writes the excuse to `$MAKEFUN_OUTPUT_DIR/entry.txt`, or `/output/entry.txt` when that variable is unset, with a repo-relative fallback if the output directory is not writable.
