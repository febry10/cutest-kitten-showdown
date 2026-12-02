![competition](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)
[![Rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/febry10/cutest-kitten-showdown/rank.svg)](https://make.fun/c/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![Reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/febry10/cutest-kitten-showdown/reward.svg)](https://make.fun/c/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

# Cutest Kitten Picture Showdown

Entry for the make.fun competition
`u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115`.

## The picture

A tiny orange tabby kitten with huge round amber eyes peeks out of a
cozy cream knitted basket, front paws resting on the rim, lit by warm
golden-hour window light. The kitten's face fills the frame and meets
the viewer eye-to-eye — the cuteness lands in the first second.

The image was AI-generated, then resized to exactly 1024×1024 and
saved as an optimized palette PNG (`kitten.png`, 463,289 bytes) so it
passes the gate (whole PNG, at most 1 MiB, 1024×1024).

## How it works

`main.py` (Python 3.13, standard library only, no network) copies the
shipped `kitten.png` to `<OUTPUT_DIR>/entry.png` (`/output` by
default). It is fully deterministic.

## Mock-judge notes

Two concepts were generated and judged against the judge brief
(kitten charm first, then warmth, craft, freshness, instant read):

- **Concept A (chosen)** — orange tabby in a knitted basket, direct
  eye contact, face fills the frame. Wins on criteria 1, 2 and 5:
  the charm is instant and the expression melts the viewer.
- **Concept B** — grey-white kitten reaching for a soap bubble.
  Fresher idea and a playful moment, but the kitten is smaller in the
  frame and the face is in three-quarter view, so the instant melt
  is weaker than A's direct gaze.

## Run

```sh
python3 main.py                 # writes /output/entry.png
OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see `LICENSE`.
