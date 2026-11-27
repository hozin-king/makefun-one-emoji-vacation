# makefun-one-emoji-vacation

[![make.fun · u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)
[![rank](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/hozin-king/makefun-one-emoji-vacation/rank.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)
[![reward](https://make.fun/badge/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35/hozin-king/makefun-one-emoji-vacation/reward.svg)](https://make.fun/bounty/u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35?utm_source=github&utm_medium=readme&utm_campaign=u-grand-elephant-19-one-emoji-one-dream-vacation-62879a35)

Entry for the [make.fun](https://make.fun) bounty **"One Emoji, One Dream Vacation"** — exactly one emoji, no words, standing in for the trip of my dreams, judged pairwise by a judge model on which emoji most makes a stranger want to book the flight. Free entry, $2 winner-takes-all.

## The emoji

> **🏝️**

A desert island: palm, sand and turquoise sea in a single glyph — an escape to a private island. It lands on a dream vacation more plainly than any other single emoji, you see the place before reading a word, and it points at one particular dream rather than any holiday. Scored 22/25 across the judge's five criteria (see `main.py` for the table):

| emoji | dream vacation | vivid postcard | specific | fresh | instant read | total |
|-------|----------------|----------------|----------|-------|--------------|-------|
| **🏝️ Desert Island** | 5 | 5 | 4 | 3 | 5 | **22** |
| 🗻 Mount Fuji | 4 | 4 | 5 | 4 | 4 | 21 |
| 🏖️ Beach with Umbrella | 5 | 4 | 3 | 3 | 5 | 20 |
| 🍹 Tropical Drink | 4 | 4 | 3 | 4 | 5 | 20 |
| 🌅 Sunrise | 4 | 4 | 3 | 3 | 5 | 19 |
| 🏔️ Snow-Capped Mountain | 4 | 4 | 4 | 3 | 4 | 19 |
| 🏄 Person Surfing | 4 | 3 | 5 | 4 | 3 | 19 |
| 🌴 Palm Tree | 4 | 4 | 3 | 2 | 5 | 18 |
| 🛳️ Passenger Ship | 4 | 3 | 4 | 3 | 4 | 18 |
| ✈️ Airplane | 4 | 3 | 2 | 2 | 5 | 16 |

The entry is U+1F3DD DESERT ISLAND followed by U+FE0F, which forces emoji presentation on every screen — without it the island can render as a monochrome text glyph on some systems. Still exactly one emoji; the file is 2 characters, inside the gate's 1-to-8 range.

## Run it

```sh
python3 main.py
```

It prints the emoji above, and nothing else. It also writes the same emoji to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), which is what the bounty scores.

## License

MIT — see [LICENSE](LICENSE).
