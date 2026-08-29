# Applications and cross-disciplinary report

**Frozen target:** `frozen-target-round1.tar.gz`  
**SHA-256:** `6931a1f5ecfd8771a3fd2af58c5e108db22b397ea9c1efef88516fde8ebda132`

## Scope, confidence, and limitations

I checked reader accessibility, the interpretation of “popular difference,”
possible misuse of the threshold result, and whether any application claim is
supported. Confidence is high for communication and misuse analysis. I am
not offering an independent mathematical proof review or external application
validation.

## Strengths

- The package defines ordered representations and gives an explicit residue
  set, so the result is accessible to readers outside the immediate subfield.
- The negative controls directly expose three likely misunderstandings:
  unordered pairs, quotient wrapping, and confusing an attained ratio with a
  strict threshold.
- The scope section correctly says the construction is a lower obstruction,
  not an operational guarantee at `2/5`.
- No unsupported cryptographic, coding-theoretic, or algorithmic application
  is claimed.

## Risks and remedies

- **Minor — ratio language.** A hurried reader may read “below `2/5`
  obstruction” as a theorem that `2/5` is the optimal positive threshold.
  Keep the non-claim in the abstract, corollary discussion, status file, and
  any release summary.
- **Suggested — finite witness table.** Preserve the complete residue
  multiplicity table in the accessible Markdown even if it is omitted from
  the compact PDF; it is the easiest manual replay for non-specialists.
- **Suggested — no practical-performance implication.** If public-facing
  copy mentions the source's “practical applications,” clarify that this
  candidate establishes a structural counterexample only and evaluates no
  downstream application.

## Recommendation

**Accept with notes** as an unrefereed candidate, conditional on the general
editorial repairs. No application-specific experiment is needed because no
application claim is made.

