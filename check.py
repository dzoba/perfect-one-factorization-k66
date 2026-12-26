"""Independent labeled graph checker. Exit 0 only for perfect factorizations."""
import argparse
import hashlib
import itertools
import json
from collections import Counter
from pathlib import Path


def ensure(predicate, msg):
    if not predicate:
        raise ValueError(msg)


def check(n, schedule):
    ensure(type(n) is int and n >= 4 and n % 2 == 0, 'bad order')
    ensure(type(schedule) is list and len(schedule) == n - 1, 'wrong round count')
    target = set(itertools.combinations(range(n), 2))
    vertices = set(range(n))
    seen = set()
    for i, rnd in enumerate(schedule):
        ensure(type(rnd) is list and len(rnd) == n // 2, f'round {i} wrong size')
        used = set()
        for edge in rnd:
            ensure(type(edge) is list and len(edge) == 2 and
                   all(type(x) is int for x in edge), 'invalid edge')
            u, v = edge
            ensure(u != v and u not in used and v not in used, f'round {i} not matching')
            used.update(edge)
            e = tuple(sorted(edge))
            ensure(e not in seen, f'round {i} repeats edge {e}')
            seen.add(e)
        ensure(used == vertices, 'player labels incorrect')
    ensure(seen == target, 'incomplete edge coverage')
    hist = Counter()
    examples = {}
    for i, j in itertools.combinations(range(n-1), 2):
        adj = [[] for _ in range(n)]
        for u, v in schedule[i] + schedule[j]:
            adj[u].append(v)
            adj[v].append(u)
        # Every vertex has degree two, so each connected component is a cycle.
        unvisited = vertices.copy()
        sizes = []
        while unvisited:
            start = unvisited.pop()
            stack = [start]
            size = 0
            while stack:
                size += 1
                for y in adj[stack.pop()]:
                    if y in unvisited:
                        unvisited.remove(y)
                        stack.append(y)
            sizes.append(size)
        sizes = tuple(sorted(sizes, reverse=True))
        hist[sizes] += 1
        examples.setdefault(sizes, [i,j])
    worst = min(hist, key=lambda s: (-len(s), s))
    return dict(order=n, edges=len(seen), pairs=sum(hist.values()), good=hist[(n,)],
                bad=sum(hist.values())-hist[(n,)],
                excess=sum((len(k)-1)*v for k,v in hist.items()),
                shortest=min(k[-1] for k in hist), worst=worst, worst_pair=examples[worst],
                histogram={'+'.join(map(str, k)): v for k, v in sorted(hist.items())})


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('order', type=int)
    ap.add_argument('path', type=Path)
    args = ap.parse_args()
    data = args.path.read_bytes()
    report = check(args.order, json.loads(data))
    report['sha256'] = hashlib.sha256(data).hexdigest()
    print(json.dumps(report, sort_keys=True))
    raise SystemExit(int(report['bad'] != 0))
