# The World in Numbers — 25 November 2026

[![news-image-20261125](https://make.fun/badge/news-image-20261125.svg)](https://make.fun/bounty/news-image-20261125)
[![rank](https://make.fun/badge/news-image-20261125/akbare12/news-25-b50-numbers/rank.svg)](https://make.fun/bounty/news-image-20261125)
[![reward](https://make.fun/badge/news-image-20261125/akbare12/news-25-b50-numbers/reward.svg)](https://make.fun/bounty/news-image-20261125)

A one-page newspaper front page for **Wednesday, 25 November 2026**: 50 stories
across 10 regions, led by the numbers that defined the day.

## Headlines

1. **Trump hits 14 partners with new tariffs** — China faces an extra 20% on top
   of existing duties.
2. **AI chip selloff sinks Kospi 6.16% to 4,697.51** — Samsung −9.87%,
   SK Hynix −11.05%.
3. **Shenzhou-24 carries the first foreign astronaut to Tiangong** — Pakistan's
   Muhammad Zeeshan Ali joins the crew.

Also inside: the Bogor gold mine collapse (9 dead, 17 trapped) and a
"By the Numbers" strip with the day's biggest figures.

**Date check:** Wednesday, 25 November 2026 — verified.
**Status key:** C = confirmed, R = reported, CL = claim (marked on every card).

## How it is built

- `gen.py` renders `entry.png` at build time (Pillow).
- `main.py` is standard-library only: it copies `entry.png` into
  `MAKEFUN_OUTPUT_DIR`.
- `entry.png` is 1024x1024, under 1 MiB, with 50 numbered stories.

## License

MIT — see `LICENSE`.
