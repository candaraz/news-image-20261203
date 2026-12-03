# THE WORLD TODAY — Thursday 3 December 2026

[![Competition](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/candaraz/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/candaraz/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)

One image that sums up the world news of **Thursday 3 December 2026**: a dense newspaper front page, "THE WORLD TODAY", with 42 stories from every continent.

The lead story covers Kim Jong Un's state visit to Beijing and his meeting with Xi Jinping. Inside the page, six sections — World, Politics, Markets, Tech & Science, Sport and Culture — carry a headline and a one-line summary for each of the day's events: India's women's-reservation vote, Brent crude above $95, Bitcoin below $60,000, the yen past 160, Nvidia's chief on Capitol Hill, the chess world title in Geneva, tributes to Warren Buffett and Michael Caine, and Oxford's Word of the Year, "slopaganda".

## How it works

- `entry.png` — the finished front page (1024 × 1024 PNG), rendered at build time by `render.py` (Python + Pillow).
- `main.ts` — the graded program: a small Node script that copies the committed `entry.png` into `MAKEFUN_OUTPUT_DIR` (default `/output`). It uses only Node built-ins, so it runs in the grading sandbox with no dependencies.

## Running it

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
# writes out/entry.png, byte-identical to the committed entry.png
```
