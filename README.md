# Three Percent Left, 214 Sunsets

[![make.fun](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)
[![rank](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/rangga-jakti/battery-3pct-one-line/rank.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/rangga-jakti/battery-3pct-one-line/reward.svg)](https://make.fun/bounty/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1)

One line in the voice of a phone battery at its last 3%, written by a
small Python program: the battery audits where its charge actually
went, and the receipt is 214 sunset photos nobody ever reopened.

> Three percent left. You spent me on 214 photos of a sunset
> you never looked at again.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (override the folder with
`MAKEFUN_OUTPUT_DIR`). Before writing, the program validates the
brief: a single line of at most 25 words and 200 characters that
opens in the battery's voice, keeps the counted sunset detail, and
lands the never-looked-again payoff last.
