#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout (<=120 chars).

Candidates are scored by a deterministic heuristic mirroring the judge
brief: first it must work as an excuse for eating the last Christmas
cookie, then funny, original, short and well timed, family-friendly,
with the twist saved for the final words.
"""
import os

LIMIT = 120

CANDIDATES = [
    # Revision: the fireplace puts the scene in the room; the orders
    # alibi still lands last, inside the 120-char cap.
    "I ate the last Christmas cookie by the fireplace because Santa's note said 'leave no evidence' - just following orders.",
    "The last cookie looked lonely, so I gave it a warm home and a glass of milk to remember it by.",
    "I did not eat the last cookie; I rescued it from going stale, heroically, with my mouth.",
    "Grandma said share the cookies, so I shared the last one between me and my left hand.",
    "That cookie had my name on it. Well, it had 'for Santa' on it, but we have the same initials in spirit.",
    "I ate the last cookie to save the reindeer from the sugar crash. You are welcome, Blitzen.",
]

# It must be an excuse for the last Christmas cookie specifically.
EXCUSE = ("last christmas cookie", "last cookie", "that cookie")
# A culprit or authority to hide behind makes an excuse an excuse.
ALIBI = ("santa's note", "following orders", "grandma said", "rescued it",
         "looked lonely", "for santa")
# Picturable Christmas props.
PROPS = ("santa", "glass of milk", "grandma", "stale", "left hand")
# Twist in the closing beat.
CLOSERS = ("following orders.", "remember it by.", "with my mouth.",
           "my left hand.", "in spirit.")
# Stock cookie jokes.
STOCK = ("caught red-handed", "cookie monster", "crumbs don't lie",
         "that's the way the cookie crumbles")


def score(line):
    """Deterministic heuristic; higher is the stronger cookie excuse."""
    text = line.lower()
    points = 0
    if any(w in text for w in EXCUSE):
        points += 4
    if "christmas" in text or "santa" in text:
        points += 2
    # A believable chain of blame, stated deadpan.
    points += 2 * min(2, sum(1 for w in ALIBI if w in text))
    # Written orders from Santa are the strongest alibi: documented,
    # seasonal, and impossible to argue with.
    if "santa's note" in text and "following orders" in text:
        points += 3
    points += min(2, sum(1 for w in PROPS if w in text))
    if any(text.endswith(c) for c in CLOSERS):
        points += 4
    # Short and well timed: under the cap with room to breathe.
    n = len(line)
    if 85 <= n <= 115:
        points += 2
    elif n < 60:
        points -= 1
    points -= 4 * sum(1 for s in STOCK if s in text)
    return points


def choose():
    valid = [c for c in CANDIDATES if 1 <= len(c) <= LIMIT and c.strip()]
    return max(valid, key=lambda c: (score(c), -len(c)))


def main():
    line = choose()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(line)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
