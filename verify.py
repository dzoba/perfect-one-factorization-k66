"""Check the construction, public files, Hamilton cycles and symmetry certificate."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from check import check
from check_symmetry import prove
from verify66 import verify

ROOT = Path(__file__).resolve().parent
SHA256 = "67f5922f6044ca39b2d3f02fd5b187be0e319b6e0f0b807557c869d315bceaff"


def main():
    raw = (ROOT / "perfect.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA256:
        raise ValueError("Unexpected SHA-256 for perfect.json")
    generated = subprocess.check_output([sys.executable, "-B", str(ROOT / "construct66.py")])
    if generated.replace(b"\r\n", b"\n") != raw:
        raise ValueError("The generator does not reproduce perfect.json")
    rounds = json.loads(raw)
    with (ROOT / "rounds-1-based.csv").open(newline="") as stream:
        rows = csv.reader(stream)
        if next(rows) != ["round", "player_a", "player_b"]:
            raise ValueError("CSV header")
        actual = [tuple(map(int, r)) for r in rows]
    expected = [(r + 1, x + 1, y + 1) for r, games in enumerate(rounds) for x, y in games]
    if actual != expected:
        raise ValueError("CSV schedule differs from JSON")
    print("Generator, SHA-256 and one-based CSV agree.")
    report = check(66, rounds)
    if report["edges"] != 2145 or report["good"] != 2080 or report["bad"] != 0:
        raise ValueError("Graph traversal failed")
    print("Connected components test passed on every union.")
    print("Alternating walks:", verify(rounds))
    prove(rounds)
    for test in (rounds[:-1], rounds[:-1] + rounds[:1]):
        try:
            verify(test)
        except ValueError:
            continue
        raise ValueError("A malformed schedule passed")
    print("PASS: perfect one-factorization of K66, full group C32 x C2.")


if __name__ == "__main__":
    main()
