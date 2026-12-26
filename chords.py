"""Count distance-two chord colors in labeled K66 schedules.

Accepts a JSON list of rounds, Nickel's object with a 'factors' key,
or a text file with 65 lines of 33 four-digit pairs as in the Q tables.
"""
import json
from collections import Counter
from pathlib import Path
import sys

from check_symmetry import measure
from verify66 import verify


def read(path):
    text = path.read_text(encoding="utf-8-sig").strip()
    if text.startswith(("[", "{")):
        obj = json.loads(text)
        return obj["factors"] if isinstance(obj, dict) else obj
    rows = []
    for line in text.splitlines():
        words = line.split()
        if not words:
            continue
        if any(len(w) != 4 or not w.isdigit() for w in words):
            raise ValueError("Expected four-digit pairs such as 0033")
        rows.append([[int(w[:2]), int(w[2:])] for w in words])
    return rows


if __name__ == "__main__":
    for name in sys.argv[1:] or [Path(__file__).with_name("perfect.json")]:
        rounds = read(Path(name))
        verify(rounds)
        counts, _ = measure(rounds)
        histogram = Counter(counts.values())
        print(Path(name).name, "minimum", min(histogram), "maximum", max(histogram))
        print(dict(sorted(histogram.items())))
