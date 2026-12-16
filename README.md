# Sofa Fluff Denial Retriever

[![make.fun · u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/ghalydongdong/sofa-fluff-denial-retriever/rank.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/ghalydongdong/sofa-fluff-denial-retriever/reward.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)

Built for the [make.fun bounty](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1). Fee $0.

An original caption-free cartoon, drawn entirely in code with PIL
(`render.py`, 2x supersample, bundled as `entry.png`; `main.py` is
standard-library only and writes it to `/output/entry.png`): a golden
retriever sitting proudly in the exploded remains of a rust sofa cushion
-- torn halves flanking him, fluff halo behind his head, one tuft stuck
on top and one on his nose -- chin up, half-lidded smug eyes glancing
away from the evidence. Revision 1 shrank the fluff halo (it read as
white hair) and redrew the torn cushion halves in front of the fluff so
the damage reads at thumbnail size.

Output: `entry.png`, 1024x1024, ~255 KiB (gate: <=1 MiB).

## Run

```sh
python3 main.py
```

## License

MIT -- see `LICENSE`.
