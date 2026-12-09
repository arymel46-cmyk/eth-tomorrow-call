# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/arymel46-cmyk/eth-tomorrow-call/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/arymel46-cmyk/eth-tomorrow-call/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)

One single-sentence call on ETH for the next trading day (Thu 10 Dec 2026),
built for [make.fun's ETH Tomorrow bounty](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4)
($2 in USDC, top 3 paid).

## The call

> ETH falls tomorrow as November core CPI beats 0.2% and extends the Fed's hawkish squeeze; a daily close above $1,530 proves me wrong.

133 characters, one sentence. It commits to a direction (down), names one
specific, checkable catalyst (November core CPI printing above the +0.2% m/m
consensus, released Thu 10 Dec 2026 at 8:30 ET), and pins invalidation to one
exact price (a daily close above $1,530 — the top of the $1,507–$1,530
resistance zone ETH was rejected from on 9 Dec 2026).

## Why this call

Researched from 26 real sources across the US, Switzerland, Germany, Spain,
India and Turkey (see `references.md` in the build workspace).
On 9 Dec 2026 ETH bounced 18.6% off its 5 Dec low of $1,242.7 into the
$1,507–$1,530 resistance wall, then faded after the Fed hiked 25bp to
4.00%–4.25% (12-0 vote) with dots signalling two more hikes in 2027, while
spot ETH ETFs bled for a 15th–17th straight session as BTC ETFs took in
$418M. The daily trend is still bearish (death cross 1 Dec, nine weekly
declines). Thursday's CPI print is the next event that can break the
$1,500 reclaim either way — a hot core print extends the hawkish squeeze.

## Run

```sh
python3 main.py            # writes entry.txt to /output (or $MAKEFUN_OUTPUT_DIR)
```

Python 3.13, standard library only, no network. `main.py` asserts the gate
itself: 1–240 characters, one line, one sentence, catalyst named, exact
$1,530 invalidation level present.

## License

MIT — see [LICENSE](LICENSE).
