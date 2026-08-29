# Assurance

| Dimension | State | Basis |
|---|---|---|
| Source semantics | passed internally | AIM Problem 1.18 text checked against the AIM PDF and Lev's current problem page |
| Mathematical proof | passed internally | direct counting proof plus frozen role-separated internal review |
| Finite witness | passed internally | exact Python and JavaScript enumeration |
| Software mutation sensitivity | passed internally | four negative controls fail as intended |
| Clean replay | passed internally | 12/12 publication-baseline gates passed from a fresh extraction, in addition to the frozen 13/13 confirmation receipt |
| Novelty | partial / unresolved | targeted web, arXiv, Crossref, OpenAlex, and reference-chain search; no specialist search |
| Significance | internally assessed | settles the AIM yes/no question negatively and gives a lower obstruction below `2/5` |
| External specialist review | absent | no outreach was authorized |
| Independent reproduction | absent | both implementations were produced in the same research process |
| Journal peer review | absent | not submitted |
| Formal verification | absent | no proof assistant formalization |

Internal role-separated reviews are correlated producer-side editorial checks.
They do not upgrade any external assurance dimension.
