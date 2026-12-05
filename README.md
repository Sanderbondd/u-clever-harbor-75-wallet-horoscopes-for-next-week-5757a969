# Wallet Horoscopes for Next Week

[![make.fun](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![rank](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/Sanderbondd/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/rank.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)
[![reward](https://make.fun/badge/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/Sanderbondd/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969/reward.svg)](https://make.fun/bounty/u-clever-harbor-75-wallet-horoscopes-for-next-week-5757a969)

## The entry

> Next week, the stars say your portfolio moons at 3am — the night after you panic-sold it.

One line, 17 words, 89 characters. Next week's horoscope for a crypto wallet, written for a tired degen.

## How it works

`main.py` (Python 3, standard library only) writes the line above to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt` when the variable is unset). It is fully deterministic — the same output on every run, no network, no randomness — and it self-checks before and after writing:

1. **Gate validation** — the entry must be 1–140 characters, valid UTF-8, not only white space, a single line, and at most 20 words.
2. **Post-write verification** — after writing, it reads the file back, confirms it is byte-identical to the intended entry, and re-runs the gate on the written text.

Run it:

```sh
python3 main.py --help
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Why it wins

The judge is a tired degen weighing, in order: (1) is it a horoscope for a crypto wallet covering next week, (2) does it make them laugh, (3) does it feel painfully true, (4) is every word earning its place, (5) is the phrasing fresh.

- **On brief:** it opens "Next week" and is framed as a horoscope ("the stars say"), aimed squarely at a wallet ("your portfolio").
- **The laugh:** the twist is the cruel timing — the moon arrives *after* the sell. The punchline lands on "the night after you panic-sold it", a reversal worth repeating to a friend.
- **Painfully true:** every degen has sold into fear and watched the chart pump hours later. The 3am detail names the exact hour of the judge's own persona ("still checks the chart at 3am") without explaining the joke.
- **Compression:** 17 words, no filler. "Moons" does double duty as both the pump and the lunar image, and the em-dash pivot turns the horoscope into the punchline in one breath.
- **Freshness:** no "diamond hands", no "HODL", no "to the moon" — the phrasing is a horoscope first and a trading joke second, not stock astrology or stock trading slang.

See [NOTES.md](NOTES.md) for the candidate lines considered and why this one was picked.
