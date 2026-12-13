#!/usr/bin/env python3.13
"""One-sentence product review of being human, closing stars.

Brief: single sentence, 25 words or fewer, closes with a star
rating; funniness first, then form, fresh angle, economy.
Crowded angles (no manual, subscription body, back pain at
thirty) are avoided as engines; the pool uses shipped-product
details only a disappointed customer files: maintenance done
while asleep, teeth as non-replaceable parts, a brain that
replays conversations at 3 a.m. Scored on form compliance,
product-review register, concrete detail and economy.
Winner to /output/entry.txt. Stdlib only, deterministic.
"""

import os
import re
from pathlib import Path

_POOL = [
    ("Maintenance runs only while I sleep, teeth are "
     "non-replaceable, and the brain replays awkward conversations "
     "at 3 a.m. — ★★☆☆☆", 10),
    ("Great graphics, terrible battery: eight hours of charging "
     "for sixteen hours of wanting a nap — ★★☆☆☆", 9),
    ("The knees click, the back files complaints, and the "
     "warranty expired at thirty without a single email — ★★☆☆☆", 8),
    ("Emotions arrive unlabelled, hunger and tiredness share one "
     "warning light, and support never answers — ★★☆☆☆", 9),
    ("Beautiful sunset rendering, but the nose runs in winter and "
     "the eyes leak at weddings — ★★★☆☆", 8),
    ("It learns languages, forgets why it entered the kitchen, "
     "and needs snacks to forgive people — ★★★☆☆", 9),
    ("No volume control for other people's chewing, and my own "
     "thoughts have no mute button either — ★★☆☆☆", 8),
    ("The heart ships pre-broken by strangers, yet somehow keeps "
     "offering free trials — ★★★☆☆", 8),
    ("Sneezing disables the eyes, yawning is contagious, and "
     "hiccups have no off switch — ★★☆☆☆", 7),
    ("It cries at songs, laughs at funerals, and stores every "
     "embarrassment in permanent memory — ★★☆☆☆", 8),
    ("Two legs, endless errands, and a stomach that negotiates "
     "like a tiny landlord — ★★☆☆☆", 7),
    ("Customer service is other humans, who are also running the "
     "same buggy software — ★★☆☆☆", 9),
]

CANDIDATES = [line for line, _w in _POOL]
_WIT = dict(_POOL)
_CROWDED = ("no manual", "subscription", "adulting", "coffee",
            "monday", "alarm clock", "bills")
_DETAIL = ("teeth", "brain", "knees", "battery", "nose", "eyes",
           "heart", "stomach", "hiccups", "sneezing")


def word_count(line):
    return len(re.findall(r"[A-Za-z0-9']+", line))


def score(line):
    low = line.lower()
    points = 0
    # Form: closes with stars, one sentence, within word cap.
    if re.search(r"★{1,5}☆{0,4}$", line):
        points += 20
    if word_count(line) <= 25:
        points += 12
    else:
        points -= 100
    if line.count(".") <= 1:
        points += 6
    # Product-review register.
    for word in ("maintenance", "warranty", "support", "battery",
                 "customer service", "warning light", "shipped",
                 "non-replaceable", "rendering"):
        if word in low:
            points += 4
    points += min(sum(1 for w in _DETAIL if w in low), 3) * 4
    points -= 25 * sum(1 for p in _CROWDED if p in low)
    # Economy: sharp, not padded to the cap.
    if 12 <= word_count(line) <= 20:
        points += 8
    points += _WIT.get(line, 5) * 3
    return points


def ranked():
    return sorted(CANDIDATES, key=lambda s: (-score(s), len(s), s))


def best_line():
    return ranked()[0]


def output_path():
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("output/entry.txt")


def main():
    for candidate in CANDIDATES:
        assert word_count(candidate) <= 25 and "\n" not in candidate
        assert re.search(r"★{1,5}☆{0,4}$", candidate)
    line = best_line()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
