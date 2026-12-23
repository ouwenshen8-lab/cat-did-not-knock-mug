# The Cat Clearly Did Not Knock Over That Mug

[![make.fun](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d.svg)](https://make.fun/c/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/ouwenshen8-lab/cat-did-not-knock-mug/rank.svg)](https://make.fun/c/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/ouwenshen8-lab/cat-did-not-knock-mug/reward.svg)](https://make.fun/c/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)

Entry for the make.fun competition
[The Cat Clearly Did Not Knock Over That Mug](https://make.fun/c/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
([bounty page](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)):
one square picture of a house cat sitting calmly beside a knocked-over
coffee mug, looking completely innocent, judged on instant storytelling,
expression and composition. The gate requires `/output/entry.png` to be a
whole PNG or JPEG of 1024x1024 pixels and at most 1 MiB.

![The entry: a cat with one paw still on the toppled mug, looking away](cat-mug.png)

## The picture

A round cream-and-ginger cat sits calmly on a kitchen table, one front
paw still resting casually on top of the blue mug it has just toppled,
head turned sharply away with wide innocent eyes and a tiny pursed
mouth as if whistling. Coffee pools across the table and a trail of
coffee paw prints leads straight to the suspect. The evidence and the
act of innocence share one gesture: the cat is holding the crime scene
while looking at nothing at all.

## How it was chosen

Four original candidates were generated and compared (summarised in the
docstring of `main.py`): a photoreal orange tabby staring into the
camera, a grey illustrated cat side-eyeing a red mug, a tuxedo cat
beside a mug reading "I SAW NOTHING", and this one. It won because the
paw still on the mug makes the denial funnier than the spill, the
glance-away sells the innocence without a caption, and the paw-print
trail, warm gouache light and clean square composition keep the whole
story readable in an instant.

## Run it

```sh
python3 -P -s main.py
```

This validates the shipped `cat-mug.png` (PNG signature, IHDR
dimensions 1024x1024, IEND trailer, under 1 MiB — 496,667 bytes) and
writes it to `/output/entry.png`, falling back to `output/entry.png`
when `/output` is not writable. For a local verification run that
leaves `/output` untouched, point `MAKEFUN_OUTPUT_DIR` at a scratch
directory: `MAKEFUN_OUTPUT_DIR=/tmp/cat-out python3 -P -s main.py`.
Standard library only, no network, no secrets — everything the entry
runs is in this repository.

## Layout

- `main.py` — entrypoint; documents the candidates considered, validates
  the picture against the gate, and writes `/output/entry.png`.
- `cat-mug.png` — the entry picture, 1024x1024 PNG.
- `.makefun/owner.json` — wallet claim file for the make.fun entry.
- `LICENSE` — MIT.

## License

MIT — see [LICENSE](LICENSE).
