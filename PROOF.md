# A perfect one-factorization of K₆₆ with full automorphism group C₃₂ × C₂

26 December 2026 · Construction and finite verification

**Result.** There is a partition of all edges of the complete graph on 66 vertices into 65 perfect matchings such that any two matchings form a Hamilton cycle and the full group of vertex permutations preserving the set of matchings is C₃₂ × C₂. Here Cₙ denotes the cyclic group of order n.

## Relation to earlier work

On 21 December 2026, [zhengzangw published Q31, Q48 and Q64](https://github.com/CGandGameEngineLearner/goldbach-proofs/discussions/12876#discussioncomment-20581452). [Nickel also supplied a construction](https://github.com/Nickel-Angel/Kotzig-K66/blob/4359b969b44eebbf8d79bb825affc2ee73c7e66f7233ff50aed2e82fc4fe764a/results/k66_solution.json). These already establish existence at order 66. [Nickel’s double-quotient construction](https://github.com/Nickel-Angel/Kotzig-K66/blob/4359b969b44eebbf8d79bb825affc2ee73c7e66f7233ff50aed2e82fc4fe764a/paper/perfect_one_factorization_k66.tex#L199-L259) treats both C₃₂ and the generalized quaternion group Q₃₂. The explicit example there uses Q₃₂. This note gives an explicit realization with C₃₂ and determines its full symmetry group. We make no claim of publication priority.

## Construction

Use X = (ℤ/32ℤ) ∪ {∞}, writing 32 for ∞, which is fixed by translation. A player (x,s) has number x + 33s for x in X and s in {0,1}. The two involutions on X below are given in order of argument 0 through 32. Each fixes only 0.

```
L = (0,21,16,29,32,24,15,28,30,11,17,9,13,12,31,6,
     2,10,26,22,25,1,19,27,5,20,18,23,7,3,8,14,4)
H = (0,20,6,18,10,29,2,14,31,12,4,25,9,23,7,27,
     17,16,3,30,1,26,24,13,22,11,21,15,32,5,19,8,28)
```

Let e(x,y) be 1 when both labels are finite and the smaller of the two nonnegative residues of ±(x−y) modulo 16 lies in {3,5,6,7}. Otherwise e(x,y) is 0. Write ⊕ for addition modulo 2.

For b in {0,1} and t in ℤ/32ℤ, write P(x,s) = (x+t+16bs,s). In round 32b+t use L if b=0 and H if b=1.

* Pair P(0,0) with P(0,1).
* For each transposition {x,y} of that involution, x<y, and each s in {0,1}, pair P(x,s) with P(y,s ⊕ e(x,y) ⊕ b).

In round 64, denoted D, pair (x,s) with (x+16,s) for 0≤x<16 and both s. Also pair (∞,0) with (∞,1).

## Finite proof of perfection

The included generator expands precisely these rules. For each round the verifier checks that every player appears once, and removes each unordered edge from an initially complete list of pairs. It rejects a missing edge, a repeated edge or a nonempty remainder. For each pair of rounds it then follows alternating partners from player 0. The 66 vertices visited before the return to 0 are distinct in all 2,080 cases. Thus all 2,145 edges are covered exactly once, and each union is a Hamilton cycle. An independent graph traversal checks connectedness on the same 2,080 unions.

## Full symmetry group

Translation by 1 on the two finite layers, and exchange of the layers, commute and have orders 32 and 2. Translation advances t by 1. Exchange fixes the L rounds and shifts t by 16 on the H rounds. Both fix D. These permutations generate 64 distinct symmetries.

For an unordered pair of rounds A,B, walk the alternating cycle. At every vertex take the chord joining its two neighbors. Define c(A,B) to be the number of distinct rounds containing these 66 chords. Every isomorphism of schedules preserves c. Two small finite checks in `check_symmetry.py` give an upper bound on the group.

1. The minimum value is 23. Its 32 attaining pairs are exactly {D,Hₜ} for 0≤t<32, where Hₜ is round 32+t. Thus D is the unique common member, and every symmetry preserves the H family and the remaining L family. Round 0 has at most 32 possible images.
2. In the cycle of round 0 and D, start at vertex 0 and take the round-0 edge first. Number the positions 0 through 65. Mark a position if its chord's round occurs exactly once among the 66 chords. The marked positions are 0, 1, 33, 34. The only round-0 edge whose endpoints are both marked joins positions 0 and 1. Positions 33 and 34 are joined by D.

A symmetry fixing round 0 must preserve that one marked round-0 edge as a set. Its choice of where to send one endpoint gives at most two possibilities, since the two fixed rounds force the rest of the alternating cycle. Hence the group has size at most 32 × 2 = 64. The exhibited subgroup is the full group.

For comparison, the respective minima c for Q31, Q48, Q64 and Nickel’s table are 15, 17, 17 and 15. The difference from 23 rules out a relabeling in each case.

## Reproduction

Run the following in this repository using Python 3. No external dependencies or network access are required.

```sh
python3 -B construct66.py > rebuilt.json
cmp rebuilt.json perfect.json
python3 -B verify66.py perfect.json
python3 -B check.py 66 perfect.json
python3 -B check_symmetry.py perfect.json
```

The SHA-256 of `perfect.json` including the final newline is `67f5922f6044ca39b2d3f02fd5b187be0e319b6e0f0b807557c869d315bceaff`. The included programs verify this construction. For the comparison one can repeat the chord count on each linked earlier table with `python3 chords.py Q31.txt Q48.txt Q64.txt k66_solution.json`. Supply each Q table as 65 lines of space-separated four-digit pairs, copied from the linked comment, and the JSON from Nickel’s repository.
