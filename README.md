# ETH Tomorrow: Sharpest Price Call Wins

[![Competition](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/wisnugeraha/eth-tomorrow-price-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/wisnugeraha/eth-tomorrow-price-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

A make.fun entry: the single sharpest call on ETH for the next trading day.

## The call

> Short ETH tomorrow: the Fed's expected 25bp hike and hawkish dot plot will keep risk assets under pressure. Call dead if ETH trades above $1,480.

**Character count: 145** (limit: 240)

- **Direction:** Short
- **Catalyst:** The Fed's December decision — a 25bp hike (~95% priced in) plus a hawkish dot plot
- **Invalidation:** ETH trading above $1,480

## Basis

Grounded in the live ETH price of **$1,430.76** (CoinGecko, 2026-12-09 ~00:07 UTC). The invalidation level of $1,480 sits ~3.4% above that reference price: a break of $1,480 would mean the hawkish-Fed pressure thesis has failed.

## Run

```sh
python3 main.py
```

Writes the call to `/output/entry.txt` (falls back to a local `entry.txt`).
