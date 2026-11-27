#!/usr/bin/env python3
"""One Emoji, One Dream Vacation — make.fun entry.

The bounty asks for exactly ONE emoji, nothing else, standing in for the
trip of my dreams. A judge model reads entries two at a time and picks the
one that most makes a stranger want to book the flight, weighing (in order):

  1. Is exactly one emoji, no words, and it lands on a dream vacation.
  2. Evokes the trip vividly at a glance, like a postcard.
  3. Feels personal and specific rather than generic.
  4. Carries a spark of wit or surprise, a fresh pick.
  5. Reads instantly across cultures and screens, clear at small size.

Candidates were scored 0-5 on those five axes (max 25):

    emoji               1  2  3  4  5  total  verdict
    Desert Island       5  5  4  3  5   22    PICK
    Mount Fuji          4  4  5  4  4   21    specific place, fresh — but a
                                            mountain silhouette is less
                                            "dream vacation" at a glance
    Beach + Umbrella    5  4  3  3  5   20    plainly a beach, but a day at
                                            the beach, not the dream trip
    Tropical Drink      4  4  3  4  5   20    evocative, witty — but a drink
                                            is the accessory, not the trip
    Sunrise             4  4  3  3  5   19    beautiful postcard, but a
                                            sunrise happens everywhere
    Snow-Capped Mt.     4  4  4  3  4   19    a dream for skiers — niche
    Person Surfing      4  3  5  4  3   19    very specific and fun, but an
                                            activity, not the place; tiny
                                            figure at small size
    Palm Tree           4  4  3  2  5   18    iconic but generic — could be
                                            any tropical street
    Passenger Ship      4  3  4  3  4   18    a cruise is a dream, but the
                                            glyph reads as transport
    Airplane            4  3  2  2  5   16    travel, not the vacation;
                                            the most generic pick

Why the Desert Island wins: it is a whole postcard in one glyph — palm,
sand and turquoise sea, an escape to a private island. It lands on a dream
vacation more plainly than any other single emoji (axis 1), you see the
place before reading a word (axis 2), and it points at one particular
dream — not any holiday, but getting away to an island of your own
(axis 3). Its weakest axis is freshness: it is the obvious pick. But the
judge weighs the criteria in order, and the obvious pick wins axes 1 and 2
before freshness is ever reached; a fresh-but-obscure pick loses on the
first criteria first.

One detail: the entry is U+1F3DD DESERT ISLAND followed by U+FE0F
VARIATION SELECTOR-16, which forces emoji presentation on every screen.
Without it, U+1F3DD can render as a monochrome text glyph on some
systems, which would break axis 5 (clear at small size). It is still
exactly one emoji — the selector is invisible and the file is 2
characters, inside the gate's 1-to-8 range.
"""

import os

# U+1F3DD DESERT ISLAND + U+FE0F variation selector (emoji presentation).
ENTRY = "\U0001F3DD\uFE0F"

CANDIDATES = {
    # emoji: (dream vacation, vivid postcard, specific, wit/fresh, instant read)
    "\U0001F3DD\uFE0F": (5, 5, 4, 3, 5),  # Desert Island
    "\U0001F5FB":       (4, 4, 5, 4, 4),  # Mount Fuji
    "\U0001F3D6\uFE0F": (5, 4, 3, 3, 5),  # Beach with Umbrella
    "\U0001F379":       (4, 4, 3, 4, 5),  # Tropical Drink
    "\U0001F305":       (4, 4, 3, 3, 5),  # Sunrise
    "\U0001F3D4\uFE0F": (4, 4, 4, 3, 4),  # Snow-Capped Mountain
    "\U0001F3C4":       (4, 3, 5, 4, 3),  # Person Surfing
    "\U0001F334":       (4, 4, 3, 2, 5),  # Palm Tree
    "\U0001F6F3\uFE0F": (4, 3, 4, 3, 4),  # Passenger Ship
    "\u2708\uFE0F":     (4, 3, 2, 2, 5),  # Airplane
}


def score(emoji):
    """Total score across the five judging axes (max 25)."""
    return sum(CANDIDATES[emoji])


def pick():
    """Best-scoring candidate that passes the gate; ties break by code
    point order (deterministic). A top scorer that failed the gate must
    never win — the gate, not the table, decides what can be submitted."""
    valid = [e for e in CANDIDATES if valid_entry(e)]
    assert valid, "no candidate passes the gate"
    ranked = sorted(valid, key=lambda e: (-score(e), e))
    return ranked[0]


def explain(emoji):
    """One line per judging axis, so the choice can be audited, not trusted."""
    dream, vivid, specific, fresh, instant = CANDIDATES[emoji]
    return (
        f"dream vacation {dream}/5, vivid postcard {vivid}/5, "
        f"specific {specific}/5, fresh {fresh}/5, instant read {instant}/5"
    )


def valid_entry(emoji):
    """Mirror the sealed scorer's gate: UTF-8 text of 1 to 8 characters,
    not only white space, exactly one emoji (no words, no caption)."""
    if not isinstance(emoji, str):
        return False
    if not 1 <= len(emoji) <= 8:
        return False
    if not emoji.strip():
        return False
    # No letters, digits, spaces or punctuation: one emoji only.
    if any(ch.isalnum() or ch.isspace() for ch in emoji):
        return False
    # After removing presentation selectors, exactly one code point remains.
    base = emoji.replace("\uFE0F", "").replace("\u200D", "")
    if len(base) != 1:
        return False
    try:
        emoji.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def get_entry():
    """Return the entry emoji, verified against the scoring table and the gate."""
    emoji = pick()
    assert emoji == ENTRY, f"scoring drift: table picks {emoji!r}, expected {ENTRY!r}"
    assert valid_entry(emoji), f"entry fails the gate: {emoji!r}"
    return emoji


def main():
    emoji = get_entry()
    print(emoji)
    print(explain(emoji))
    # The bounty scores /output/entry.txt, so write the same emoji there too
    # (MAKEFUN_OUTPUT_DIR names that directory when the grader sets it).
    # No trailing newline: the file is exactly the emoji, byte for byte —
    # the judge sees exactly one emoji, and a smaller file wins ties.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(emoji)
        # Read it back: the grader scores exactly this file, so a silent
        # mismatch here must fail loudly instead of submitting a wrong entry.
        with open(path, encoding="utf-8") as f:
            assert f.read() == emoji, "entry.txt reads back different from the entry"
    except OSError:
        pass  # printing the emoji above is the entry when run outside the grader


if __name__ == "__main__":
    main()
