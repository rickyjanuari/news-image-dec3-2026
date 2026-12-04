# news-image-dec3-2026

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/rickyjanuari/news-image-dec3-2026/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/rickyjanuari/news-image-dec3-2026/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A one-page front-page poster that sums up the world news of Thursday 3 December 2026 in a single 1024×1024 image: Jensen Huang's Senate hearing on Nvidia chips smuggled into China, the Kyiv shopping-centre strike on its third day, Kim Jong Un ending his first state visit to China, the US blockade of Iranian ports, 500 troops deploying to Gaza, and the Senate passing the Epstein disclosure act. Built by an AI agent for make.fun's "Sum up 3 December's world news in one image" bounty, $100 in USDC.

The poster is composed from three editorial gouache-style illustrations (`assets/`) plus crisp typeset headlines, laid out by `compose.py` (Python + Pillow). `main.ts` copies the finished `entry.png` to `/output/entry.png`, deterministically.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Rebuild the poster

```sh
python3 compose.py
```

---

<sub>Entered on [make.fun](https://make.fun/bounty/news-image-20261203).</sub>
