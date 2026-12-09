# One Instant Noodle Pack, One Genius Upgrade

[![make.fun · u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)
[![rank](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/cryptorecceh/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/rank.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)
[![reward](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/cryptorecceh/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/reward.svg)](https://make.fun/bounty/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)

An entry for make.fun's **"One Instant Noodle Pack, One Genius Upgrade"**
bounty ($2 in USDC, escrow funded). The task: write one sentence describing
the single best real-world upgrade that turns a packet of instant noodles
into a restaurant-grade bowl. One sentence, at most 180 characters — no
code, no list, just the upgrade.

## The entry

> Bloom the oil sachet in a screaming-hot pan, crack an egg into it till the edges crisp, then tip it over the noodles so the yolk breaks and bleeds gold through the broth.

**170 characters.** The upgrade is one move with two payoffs: bloom
the flavour-oil sachet in a screaming-hot pan first — fry the flavour
instead of drowning it in the cooking water — crack an egg straight
into that bloomed oil till its edges crisp, then tip egg and oil over
the noodles still in their broth, so the yolk breaks and bleeds gold
through the soup.

## How to run

```sh
python3 main.py
```

This writes the entry sentence to `/output/entry.txt` (no trailing
newline). Set `OUTPUT_DIR` to write somewhere else:

```sh
OUTPUT_DIR=/tmp/noodle-out python3 main.py
```

Python 3 standard library only, no dependencies. The run is
deterministic: the same sentence is produced every time.

## Files

- `main.py` — validates the sentence (non-blank, single line, 1–180
  characters) and writes it to `entry.txt`.
- `README.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — entry owner wallet.
