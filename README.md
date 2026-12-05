# Milo says hi!

[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39.svg)](https://make.fun/c/u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/godnikas/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/rank.svg)](https://make.fun/c/u-mfnakmal-cutest-cat-photo-contest-a8f65d39)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/godnikas/u-mfnakmal-cutest-cat-photo-contest-a8f65d39/reward.svg)](https://make.fun/c/u-mfnakmal-cutest-cat-photo-contest-a8f65d39)

Entry for make.fun competition `u-mfnakmal-cutest-cat-photo-contest-a8f65d39` —
"Cutest Cat Photo Contest" ($2 pool). A single 1024×1024 illustration of an
original kitten (`entry.png`), rendered deterministically by `draw.py`
(Python 3 + Pillow, flat colours, fixed geometry, no network) and delivered
by `main.ts`.

## The picture

Milo, a fluffy ginger-and-cream kitten, sits on a warm rug in soft sunlight
holding a small pink heart between his front paws, a tiny orange butterfly
resting near his ear, with floating hearts and paw prints around him. Big
sparkling eyes, blush cheeks, whiskers, a striped curled tail — cuteness
first, then charm, picture quality, originality and warmth, per the judge
brief.

## Build

```sh
python3 draw.py        # renders entry.png (1024x1024, <= 1 MiB)
MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts   # copies + validates entry.png
```

`main.ts` copies `entry.png` to `MAKEFUN_OUTPUT_DIR` (default `/output`),
checks the PNG magic bytes, the 1024×1024 dimensions and the 1 MiB size
limit, and prints the output path and size. Running it twice into different
directories produces byte-identical outputs. The grading sandbox has no
Python or PIL, so `main.ts` does the whole job in Node with no subprocesses.
