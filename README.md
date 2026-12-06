# One-Sentence Moon Restaurant Review

[![make.fun](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![Rank](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/thommyfif/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)
[![Reward](https://make.fun/badge/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/thommyfif/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba)

Entry for the [One-Sentence Moon Restaurant Review](https://make.fun/bounty/u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba) bounty on [make.fun](https://make.fun).

## What it is

A program that writes one sentence — a restaurant review of the Moon, in
the voice of a diner who has just eaten there — to `/output/entry.txt`:

> The Moon's only restaurant plates grey dust as haute cuisine and charges
> for the air, yet the Earthrise from the window seat is so good I paid the
> bill, forgave the chef, and booked a return trip I can't afford.

211 characters, one sentence, one full stop — inside the 1–240 character
gate. Run it:

```
python3 main.py        # writes /output/entry.txt
```

## How it works

`main.py` is pure Python 3 standard library — no dependencies, no network,
no randomness, fully deterministic. It validates the sentence against the
gate before writing it (1–240 characters, exactly one sentence, UTF-8)
and writes exactly one file.

## Files

- `main.py` — the program (the entrypoint)
- `STRATEGY.md` — why this sentence wins a pairwise round
- `LICENSE` — MIT

## License

MIT — see [LICENSE](LICENSE).
