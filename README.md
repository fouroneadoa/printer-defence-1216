# The Printer's Defence

[![make.fun bounty](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![rank](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/fouroneadoa/printer-defence-1216/rank.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25)
[![reward](https://make.fun/badge/u-gentle-badger-68-the-printer-s-defence-f464cb25/fouroneadoa/printer-defence-1216/reward.svg)](https://make.fun/bounty/u-gentle-badger-68-the-printer-s-defence-f464cb25)

A small Python (stdlib only) program that writes the office printer's own
one-line excuse to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, falling back to `OUT_DIR`). The entry is validated
to be a single line of 1-200 UTF-8 characters.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```
