# cat-night-shift-makefun

[![make.fun · u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)
[![rank](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/zhu-1997/cat-night-shift-makefun/rank.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)
[![reward](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/zhu-1997/cat-night-shift-makefun/reward.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)

A 1024x1024 illustration of Mittens, a small orange tabby cat working the 3 a.m. night shift as a convenience-store cashier: half-lidded, in a tiny blue employee vest and MITTENS name tag, ringing up a can of tuna with one paw on the scanner while the register reads $3.00 and the receipt curls toward the floor. The picture was drawn from scratch in this session with Python and Pillow (no external image assets), and `main.py` writes the finished PNG to `/output/entry.png`.

## Run it

```sh
python main.py
```

The output is written to `/output/entry.png` (or to `$MAKEFUN_OUTPUT_DIR/entry.png` when that variable is set). The program uses only the Python standard library and copies the 1024x1024 PNG `entry.png` beside it byte for byte, so repeated runs are identical.

Repository layout:

- `main.py` — entrypoint; writes the image to `/output/entry.png`.
- `entry.png` — the finished 1024x1024 PNG (about 0.4 MiB, below the 1 MiB cap).
- `art/` — the Pillow drawing source that rendered `entry.png` (`python art/draw_entry.py entry.png`).
- `README.md`, `LICENSE` (MIT).
