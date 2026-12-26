# A perfect one-factorization of K₆₆ with symmetry group C₃₂ × C₂

**Chris Dzoba · December 2026**

Arrange a tournament for 66 players in 65 rounds, with everyone playing once per round and every pair meeting exactly once. Now pick **any two rounds**. Follow a game from the first round, then a game from the second, and keep alternating. You visit all 66 players before returning to the start.

This repository gives an explicit schedule with that property. Its **full automorphism group is C₃₂ × C₂**. In particular, it has a symmetry of order 32.

![Round 4 in teal and round 39 in orange, drawn in player order on the left and as one alternating cycle on the right](diagram.svg)

The same 66 games appear in both drawings. Download [explore.html](explore.html) and open it locally to try any of the 2,080 pairs of rounds. It works offline.

## Verify the result

Run this from the repository root with Python 3.10 or later. All programs use the standard library.

```sh
python3 -B verify.py
```

This regenerates the JSON, checks the CSV, verifies all 2,145 games, and tests all 2,080 unions by both graph traversal and alternating walks. It also checks the finite steps of the [proof of the full symmetry group](PROOF.md#full-symmetry-group).

| File | Purpose |
|---|---|
| [perfect.json](perfect.json) | List of 65 rounds, each containing 33 unordered pairs. Player and round indices start at 0. |
| [rounds-1-based.csv](rounds-1-based.csv) | The same schedule with player and round numbers starting at 1. |
| [construct66.py](construct66.py) | Generates the schedule from two involutions on 33 labels and four distances. |
| [verify66.py](verify66.py) and [check.py](check.py) | Independent alternating-walk and connected-component checks. |
| [check_symmetry.py](check_symmetry.py) | Tests the 64 exhibited symmetries and checks a matching upper bound. |
| [chords.py](chords.py) | Computes a relabeling invariant for this and other schedules. |

The SHA-256 of `perfect.json`, including its final newline, is `67f5922f6044ca39b2d3f02fd5b187be0e319b6e0f0b807557c869d315bceaff`.

## How this example differs

Given a pair of rounds, look at the 66 chords that join players two steps apart on their alternating cycle. Count the distinct rounds in which those players meet. Renaming the players or permuting the rounds preserves the count. Its **minimum** over all pairs therefore distinguishes schedules when their minima differ.

| Schedule | Minimum | Maximum |
|---|---:|---:|
| This construction | 23 | 46 |
| Q31 | 15 | 45 |
| Q48 | 17 | 45 |
| Q64 | 17 | 45 |
| Nickel’s table | 15 | 45 |

The local schedule is nonisomorphic to each of these examples. The [proof and reproduction instructions](PROOF.md) explain how to repeat the comparison using the original tables. No uniqueness or priority claim is intended.

## Earlier constructions and credit

The existence question for K₆₆ already had public answers on 21 December 2026. [zhengzangw published Q31, Q48 and Q64](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/12876#discussioncomment-20581452). [Nickel’s repository](https://github.com/Nickel-Angel/Kotzig-K66) gives a [quaternion-based example](https://github.com/Nickel-Angel/Kotzig-K66/blob/4359b969b44eebbf8d79bb825affc2ee73c7e66f7233ff50aed2e82fc4fe764a/results/k66_solution.json). [Nickel’s paper](https://github.com/Nickel-Angel/Kotzig-K66/blob/4359b969b44eebbf8d79bb825affc2ee73c7e66f7233ff50aed2e82fc4fe764a/paper/perfect_one_factorization_k66.tex#L199-L259) already treats both the cyclic and quaternion alternatives for the group of order 32 in the construction.

Chris Dzoba directed this computational project using OpenAI Codex agents for construction, programming and verification. We obtained this schedule independently on December 25 Eastern time and located the earlier tables during a subsequent literature and repository review. The result concerns order 66 only.
