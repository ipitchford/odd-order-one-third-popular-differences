# Round-1 response matrix

| Item | Author response | Changed location | Verification evidence | Resolved? |
|---|---|---|---|---|
| R1 PDF metadata | Added explicit hyperref metadata and rebuilt | `paper.tex`, `paper.pdf` | `pdfinfo` reports title, author, subject, keywords | yes |
| R2 release date | Removed release-only field from prepare-only CFF | `CITATION.cff` | field absent; syntax inspected | yes |
| R3 define `r_Y` | Added ordered-pair definition | `paper.md`, `paper.tex` | text search and extracted PDF text | yes |
| R4 explicit prime bound | Added `p>theta/(2-5theta)` and prime-existence sentence | `paper.md`, `paper.tex` | text search and proof inspection | yes |
| R5 replay receipt | Added environment, commands, hashes, both implementations, and mutations | `REPLAY_RECEIPT.md` | fresh replay passed | yes |
| R6 article novelty caveat | Added targeted-search and unverified-novelty sentence to abstract | `paper.md`, `paper.tex` | extracted PDF text | yes |
| R7 spectrum checksum | Added weighted multiplicity sum `64=|A|^2` | `paper.md`, `paper.tex` | arithmetic and extracted PDF text | yes |
