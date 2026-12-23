[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/thanhvu261090/makefun-u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/thanhvu261090/makefun-u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83)

# Exact Change

A one-line, first-person elevator excuse for stopping between floors,
written for the make.fun bounty
`u-zbgdsb-the-funniest-one-line-excuse-your-elevator-bca57d83`.

> Sorry, I stopped between floors 4 and 5 because someone pressed both buttons, then sighed like I was the one who owed them $3.75 in exact change.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/elev-out python3 -P -s main.py
```

This writes the single line (at most 160 characters, no title or
surrounding quotes) to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default output directory: `/output`) and prints it to stdout.
Only the Python standard library (`os`) is used, so no
installation step is needed.

## License

MIT — see [LICENSE](LICENSE).
