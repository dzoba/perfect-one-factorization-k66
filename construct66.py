"""Generate a perfect one-factorization of K66. No search or extra packages."""
import json

# Each tuple is a mate list on Z/32 plus label 32. Zero is the missing point.
L = (0, 21, 16, 29, 32, 24, 15, 28, 30, 11, 17, 9, 13, 12, 31, 6,
     2, 10, 26, 22, 25, 1, 19, 27, 5, 20, 18, 23, 7, 3, 8, 14, 4)
H = (0, 20, 6, 18, 10, 29, 2, 14, 31, 12, 4, 25, 9, 23, 7, 27,
     17, 16, 3, 30, 1, 26, 24, 13, 22, 11, 21, 15, 32, 5, 19, 8, 28)


def construct():
    rounds = []
    for family, mates in enumerate((L, H)):
        for shift in range(32):
            def player(x, sheet):
                z = 32 if x == 32 else (x + shift + 16 * family * sheet) % 32
                return z + 33 * sheet

            games = [[player(0, 0), player(0, 1)]]
            for x, y in enumerate(mates):
                if x >= y:
                    continue
                distance = min((x - y) % 16, (y - x) % 16)
                sign = int(y != 32 and distance in (3, 5, 6, 7))
                for s in (0, 1):
                    games.append(sorted([player(x, s), player(y, s ^ sign ^ family)]))
            rounds.append(sorted(games))
    rounds.append(sorted([[x + 33*s, x + 16 + 33*s]
                          for s in (0, 1) for x in range(16)] + [[32, 65]]))
    return rounds


if __name__ == '__main__':
    print(json.dumps(construct(), separators=(',', ':')))
