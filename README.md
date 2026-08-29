# A three-layer obstruction for uniformly popular differences

This is an **anonymous, unrefereed Evidence Press candidate**, not a peer-reviewed
paper and not a formally verified theorem.  It gives an explicit counterexample
to the strict one-third question in AIM Problem 1.18 (V. Lev) and a general
family showing that no analogous universal conclusion can hold at any fixed
threshold below `2/5`, even in odd cyclic groups.

The smallest witness claimed here is

```text
G = Z/21Z
A = {0, 1, 2, 7, 9, 14, 15, 16}.
```

Every element of `A-A` has at least three ordered representations as a
difference of two elements of `A`; since `3 > 8/3`, the strict one-third
hypothesis holds.  Yet `A-A` has 15 elements and is neither a subgroup nor a
union of at most three cosets of a common subgroup.

## Replay

Requirements: Python 3.11 or later and Node.js 18 or later.  No third-party
packages are used.

```sh
python3 verify_counterexample.py --receipt REPLAY_RECEIPT.json
python3 -O verify_counterexample.py
node verify_counterexample.mjs
python3 test_mutations.py
```

Expected result: every command exits zero; both verifiers print `PASS`; the
mutation suite rejects all four deliberately corrupted claims.

The executed commands, runtime versions, verifier hashes, and mutation outcomes
are recorded in [REPLAY_RECEIPT.md](REPLAY_RECEIPT.md).

Read [STATUS.md](STATUS.md) and [ASSURANCE.md](ASSURANCE.md) before citing the
result.  The mathematical statement and proof are in [paper.md](paper.md).

The public source repository is
[ipitchford/odd-order-one-third-popular-differences](https://github.com/ipitchford/odd-order-one-third-popular-differences).
The archival citation target is candidate tag `v0.1.0-candidate` and version
DOI [10.5281/zenodo.22161245](https://doi.org/10.5281/zenodo.22161245);
the moving `main` branch is not the archival citation target.
