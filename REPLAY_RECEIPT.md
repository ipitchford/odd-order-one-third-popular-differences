# Replay receipt

## Environment

- Executed: 2026-08-29, producer environment
- Python: 3.14.6
- Node.js: v25.2.1
- Dependencies: standard libraries only
- Randomness/network during replay: none

## Bound verifier files

- `verify_counterexample.py`:
  `4b36cb094ba0921823795519c17bf9c8c8458ea30f57ae09769e065d15f2d172`
- `verify_counterexample.mjs`:
  `8a8f36e637bbc99314ed0532c6b19152d8a51cdbcf759ab2a129c66585453bb7`
- `test_mutations.py`:
  `662ea165918e3c35e6d34139f001f6c5d72cba6c8b7da6f1f25c47e4e9a212c8`

## Commands and results

1. `python3 verify_counterexample.py --receipt REPLAY_RECEIPT.json` — PASS.
   Witness: group order 21, set size 8, difference-set size 15, minimum
   multiplicity 3, not a subgroup, not at most three common-subgroup cosets;
   264 bounded family-regression cases passed.
2. `python3 -O verify_counterexample.py` — PASS with the same result,
   confirming that no load-bearing `assert` is optimized away.
3. `node verify_counterexample.mjs` — PASS using the `C_21`/CRT encoding and
   exhaustive subgroup-coset enumeration.
4. `python3 test_mutations.py` — PASS; rejected:
   - `one-point-middle-layer`
   - `quotient-wraps-to-five`
   - `strict-three-eighths-threshold`
   - `unordered-representation-function`

The Python and JavaScript implementations were produced in the same research
process. Agreement is internal cross-checking, not independent reproduction.
