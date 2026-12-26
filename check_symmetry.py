"""Check the short symmetry argument for the labeled K66 certificate, Python 3."""
import json
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

def require(truth, message):
    if not truth:
        raise ValueError(message)

def edge(x, y):
    return min(x, y), max(x, y)

def measure(rounds):
    """Check every round pair by walking its cycle and measuring the chords."""
    require(len(rounds) == 65, "round count")
    colors = {}
    for r, row in enumerate(rounds):
        require(sorted(v for e in row for v in e) == list(range(66)), "not a matching")
        for x, y in row:
            require(edge(x, y) not in colors, "duplicate edge")
            colors[edge(x, y)] = r
    require(len(colors) == 2145, "edge count")
    distances = {}
    special = None
    for a, b in combinations(range(65), 2):
        adj = [[] for _ in range(66)]
        for r in (a, b):
            for x, y in rounds[r]:
                adj[x].append(y)
                adj[y].append(x)
        cycle = [0, adj[0][0]]
        for _ in range(65):
            u, v = cycle[-2:]
            x, y = adj[v]
            cycle.append(y if x == u else x)
        require(cycle[-1] == 0 and len(set(cycle[:-1])) == 66, "broken cycle")
        cycle.pop()
        chord = [colors[edge(cycle[i-1], cycle[(i+1) % 66])] for i in range(66)]
        distances[a, b] = len(set(chord))
        if (a, b) == (0, 64):
            frequency = Counter(chord)
            special = [i for i, r in enumerate(chord) if frequency[r] == 1]
    return distances, special

def prove(rounds):
    distances, marked = measure(rounds)
    least = min(distances.values())
    attaining = {pair for pair, value in distances.items() if value == least}
    require(least == 23 and attaining == {(r, 64) for r in range(32, 64)}, "minimum star")
    require(marked == [0, 1, 33, 34], "marked positions")
    print("All 2,145 edges and 2,080 cycles verified.")
    print("Exactly 32 pairs attain the minimum 23, joining round 64 to rounds 32 through 63.")
    print("Marked positions on the (0,64) cycle starting at player 0 with round 0", marked)
    sets = [frozenset(edge(x, y) for x, y in r) for r in rounds]
    actions = set()
    for shift in range(32):
        for flip in (0, 1):
            p = tuple(33*((v//33)^flip) + (32 if v%33 == 32 else (v%33 + shift)%32)
                      for v in range(66))
            require(len(set(p)) == 66, "action must be a permutation")
            actions.add(p)
            for i, row in enumerate(sets):
                b, t = divmod(i, 32)
                j = 64 if i == 64 else 32*b + (t + shift + 16*flip*b)%32
                require(frozenset(edge(p[x], p[y]) for x, y in row)==sets[j], "action on rounds")
    require(len(actions) == 64, "group size")
    print("All 64 translations with optional sheet exchange preserve the factorization.")
    print("The unique center and the marked round-0 edge bound the group by 32 x 2 = 64.")

if __name__ == "__main__":
    prove(json.loads(Path(sys.argv[1]).read_bytes()))
