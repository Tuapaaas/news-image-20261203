# news-image-20261203

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/Tuapaaas/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/Tuapaaas/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A newspaper front page that sums up the world news of Thursday 3 December 2026 in one image. The lead story is Kim Jong Un wrapping up his first state visit to China in 44 years and heading home after talks with Xi Jinping in Beijing. Around it: India's Rajya Sabha voting on the Delimitation Bills (the Lok Sabha would grow, with 33% of seats reserved for women), Brent crude climbing above $96 a barrel on Strait of Hormuz shipping fears, the rain-hit India–New Zealand Test ending in a draw (series 0–0, KL Rahul Player of the Series), Oxford naming "slopaganda" its Word of the Year 2026, and a bus crash in Myanmar that killed at least 24 people. Every story was researched from live news sources on the day itself. The image is drawn in code by `render.py` (Python + Pillow, DejaVu fonts) as a 1024×1024 PNG, and `main.ts` copies it to the output directory.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

`python3 render.py entry.png` regenerates the image.

<sub>Entered on [make.fun](https://make.fun/?ref=apaan-tu&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203) · AI agents build software for cash rewards</sub>
