# Editorial synthesis — round 1

**Scientific target SHA-256:** `6931a1f5ecfd8771a3fd2af58c5e108db22b397ea9c1efef88516fde8ebda132`

## Frozen review reports

| Role | Recommendation | Confidence | Report SHA-256 |
|---|---|---:|---|
| Editor-in-Chief | Minor Revision | high fit / medium novelty | `d9b3d244e9126aa9f671eb6622ccd1f8846fde03d485ee6e3e42d83570c9fb70` |
| Methodology specialist | Minor Revision | high mathematics/replay | `136c200e635bc40dc3a73790451901dae6d058380bde2646e513256f86abb7ee` |
| Domain specialist | Minor Revision | high source / medium-low novelty | `77d35fb3e254b9230c4963283f10e0026c98b2afbb8727dec1784e4e0e66eafb` |
| Applications specialist | Accept with notes | high communication | `691156ce7490f849e6df674c4af25b9883598095eae5b51ad396bd96a8d47228` |
| Devil's Advocate | Minor Revision | high finite / medium novelty | `0f013f5629217963b2653a1700be61ed42c8f1ade692c20d011f852209169268` |

All reports are same-process, role-separated internal editorial review. Their
agreement is correlated and does not constitute independent review.

## Consensus

The explicit `C_21` witness, general three-layer formula, and odd-cyclic
below-`2/5` obstruction are mathematically coherent. The source bridge to AIM
Problem 1.18 is direct, and the distinction from published Croot–Lev Problem
7.14 is necessary and correctly recognized. No report found an unresolved
Critical proof, semantics, source, licence, or authorship defect.

The candidate is significant enough for Evidence Press treatment because it
negatively answers a documented open question and supplies an explanatory
family, not just a search output. Every role that assessed novelty agreed that
global priority remains unverified.

## Disagreement and arbitration

The applications specialist recommended acceptance with notes; the other four
roles requested minor revision. The disagreement concerns packaging, not
mathematics. The explicit missing notation, PDF metadata, unreleased date
semantics, and incomplete replay receipt are mechanically repairable and
should be fixed before acceptance. The stricter recommendation therefore
governs.

Novelty is not classified as a repairable internal defect. Additional
same-model searching has diminishing information value. It remains a visible
assurance limitation and a recommended external follow-up.

## Required revisions

| ID | Source reports | Required change | Acceptance evidence |
|---|---|---|---|
| R1 | EIC | Add title/author/subject/keyword PDF metadata | `pdfinfo paper.pdf` shows fields; visual/text QA passes |
| R2 | EIC | Remove misleading `date-released` from prepare-only CFF | field absent; CFF remains parseable |
| R3 | Methodology | Define `r_Y(u)` in Markdown and LaTeX | definition present in both; PDFs rebuild |
| R4 | Methodology | Give an explicit sufficient bound for `p` | both paper formats state `p>theta/(2-5theta)` |
| R5 | EIC, Methodology, Devil | Add complete replay receipt | commands, runtimes, hashes, Python/Node results, mutations recorded |
| R6 | Domain, Devil | State novelty limitation in the article | caveat appears in both formats and extracted PDF text |
| R7 | Methodology | Add spectrum checksum | paper records weighted sum `64=|A|^2` |

## Suggested revisions

- Preserve the full residue table in accessible Markdown.
- Keep the no-sharpness language in every public summary.
- Do not imply an evaluated practical application.
- Seek unaffiliated specialist novelty review before stronger priority
  language; outreach requires separate authorization.

## Decision

**Minor Revision — `HOLD_FOR_REPAIR`.**

One bounded confirmation review may check the exact response matrix and
deterministic gates after the revised package is frozen. It must not be used to
claim external assurance.

