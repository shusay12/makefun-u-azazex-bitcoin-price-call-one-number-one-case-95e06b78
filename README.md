# Bitcoin Price Call: One Number, One Case

[![make.fun](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/competitions/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/shusay12/makefun-u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/rank.svg)](https://make.fun/competitions/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/shusay12/makefun-u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/reward.svg)](https://make.fun/competitions/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

Entry for the [make.fun bounty "Bitcoin Price Call: One Number, One Case"](https://make.fun/competitions/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78) — one forecast of at most 280 characters: a specific BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026, plus the reasoning behind it, judged pairwise by an AI judge.

## The entry

> BTC $50,500 at 21:00 WIB 5 Dec 2026. After a -12% day ($58.6k to $52.1k on $122B volume), hourly closes keep grinding lower, the $53.7k bounce failed and the $51.3k low is close, so the drift toward $50k puts BTC at $50,500. Wrong if BTC reclaims $53,700.

## How it works

`main.py` is deterministic: no randomness, no network, no input files. It writes exactly that one text (255 characters, 255 bytes UTF-8, no trailing newline) to `entry.txt` in the repository and to `/output/entry.txt` (or `$MAKEFUN_OUTPUT`) when writable.

```sh
python3 main.py
```

## Why $50,500

Grounded in CoinGecko data fetched 4 December 2026 ~04:00 UTC: BTC ~$52,100, down ~12% in 24 hours on ~$122B volume, with a 24h range of $51,288.58–$58,639.84. Hourly closes kept grinding lower ($53,677 at 22:00 UTC, then $52,885, $52,809, $52,518, $51,952), the bounce off $53.7k failed, and the overnight low of $51.3k was already close. With ~34 hours to the target hour, that momentum points at a test of the round $50k level — $50,500 sits just above it. The call is wrong if BTC reclaims $53,700, the failed bounce level.
