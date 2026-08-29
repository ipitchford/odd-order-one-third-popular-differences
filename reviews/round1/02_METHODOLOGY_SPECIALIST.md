# Methodology specialist report

**Frozen target:** `frozen-target-round1.tar.gz`  
**SHA-256:** `6931a1f5ecfd8771a3fd2af58c5e108db22b397ea9c1efef88516fde8ebda132`

## Scope, confidence, and limitations

I checked the ordered-difference semantics, the finite witness, the general
counting formula, the cyclic corollary, coset logic, executable coverage, and
mutation sensitivity. Confidence is high for the elementary mathematics and
replay logic. I did not independently reimplement the result; all artifacts
come from the same producer process.

## Proof check

- In the `C_3 x C_7` model the three layers have sizes `3,2,3`. The
  quotient-difference layers are distinct, and their multiplicities are
  `3,4,(8,7,7),4,3`. The spectrum
  `3^[6],4^[6],7^[2],8^[1]` sums to `64=|A|^2`.
- `|D|=15` rules out a subgroup of `C_21`. If `D` is a union of at most
  three cosets of a common subgroup, distinct cosets are disjoint, so
  `15=t|K|` for `t<=3`; no subgroup order of `C_21` works.
- For the general family, the outer-layer multiplicities are `h`, adjacent
  layers are `2m`, and central multiplicities are `2h+r_Y(u)`. Hence the
  minimum and the inequalities in Proposition 2 are correct.
- In Corollary 3, `C_p x C_7` is cyclic for prime `p != 7`; the ratio
  `2p/(5p+1)` tends upward to `2/5`. The subgroup-order argument is correct.

## Executable check

The Python verifier uses exact integer/Fraction comparisons and explicit
exceptions, so optimized mode does not remove the gates. The JavaScript
implementation uses a different cyclic encoding and enumerates all subgroup
coset unions. The four mutations target real semantic errors. The bounded
general-family regression is correctly labelled as a software control rather
than proof.

## Required remedies

- **Minor — undefined notation.** Define
  `r_Y(u)=|{(y,y') in Y^2:y-y'=u}|` where it first appears in both paper
  formats.
- **Minor — existential parameter.** Replace “sufficiently large” in
  Corollary 3 with the explicit sufficient inequality
  `p > theta/(2-5 theta)`, together with `p` odd prime and `p != 7`.
- **Minor — receipt completeness.** Record the alternate implementation and
  each mutation result in the replay receipt, plus runtime versions and
  verifier hashes.
- **Suggested — checksum.** State that the spectrum multiplicities total
  `|A|^2`; this gives a useful manual consistency check.

## Recommendation

**Minor Revision.** No mathematical error was found. The requested changes
make all proof notation and replay evidence self-contained.

