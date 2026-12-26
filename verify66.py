"""Verify a K66 schedule by explicit alternating walks. No symmetry required."""
import hashlib
import itertools
import json
from pathlib import Path
import sys


def verify(rounds):
    if type(rounds) is not list or len(rounds) != 65:
        raise ValueError('Expected 65 rounds')
    unused = set(itertools.combinations(range(66), 2))
    partners = []
    for i, games in enumerate(rounds):
        if type(games) is not list or len(games) != 33:
            raise ValueError(f'Expected 33 games in round {i}')
        mate = [None] * 66
        for edge in games:
            if type(edge) is not list or len(edge) != 2:
                raise ValueError(f'Expected a pair in round {i}')
            if not all(type(v) is int and 0 <= v < 66 for v in edge):
                raise ValueError(f'Bad label in round {i}')
            a, b = sorted(edge)
            if a == b or mate[a] is not None or mate[b] is not None:
                raise ValueError(f'Not a matching in round {i}')
            if (a, b) not in unused:
                raise ValueError(f'Repeated game in round {i}')
            unused.remove((a, b))
            mate[a], mate[b] = b, a
        if None in mate:
            raise ValueError(f'Missing player in round {i}')
        partners.append(mate)
    if unused:
        raise ValueError('Not all 2,145 games were played')

    paths = hashlib.sha256()
    count = 0
    for i, j in itertools.combinations(range(65), 2):
        sequence = []
        vertex = 0
        for step in range(66):
            sequence.append(vertex)
            vertex = partners[j if step % 2 else i][vertex]
        if vertex != 0 or len(set(sequence)) != 66:
            raise ValueError(f'Rounds {i} and {j} fail the single-cycle test')
        paths.update(bytes(sequence))
        count += 1
    if count != 2080:
        raise ValueError('Unexpected number of checks')
    return dict(rounds=len(rounds), games=2145, cycles_of_length_66=count,
                walks_sha256=paths.hexdigest())


if __name__ == '__main__':
    data = Path(sys.argv[1]).read_bytes()
    print(json.dumps(dict(sha256=hashlib.sha256(data).hexdigest(),
                          **verify(json.loads(data))), sort_keys=True))
