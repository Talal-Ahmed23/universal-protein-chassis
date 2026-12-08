# Report 11 — The real BiP Score was obtained, implemented, and does not beat length

**Date:** 2026-12-08
**Reproduce:** `python -I scripts/bip_score.py`
**Outcome: route 1 moves from BLOCKED to REFUTED on this evidence.** The
published matrix, correctly implemented on mature chains, does not separate the
pairs any better than **protein length**, which contains no biology at all.

---

## 1. The block cleared

`reports/10` recorded route 1 as blocked: the graded matrix existed only in
Blond-Elguindi et al., *Cell* 1993;75(4):717-28
([doi:10.1016/0092-8674(93)90492-9](https://doi.org/10.1016/0092-8674(93)90492-9)),
whose body is paywalled, and the coarse motif quoted in its successors marked
every protein positive.

**The project owner supplied the paper.** That is the whole reason this report
exists.

### How the numbers were actually obtained, because it matters

The PDF is a **scan**. Its OCR text layer renders Figure 4's 140 values as
unusable noise — the literal extracted string for the first panel row is
`0 *j -6 i IL 4 *I -4 t- 0 -8 1 -I tl ** -1`.

**So the text layer was not used.** The figure is an embedded image; it was
extracted and read visually at high magnification, panel by panel.

**And the transcription was then checked against the paper's own prose**, which
makes about 20 separate factual statements about specific cells. Every one
agrees:

| What the paper says | What was transcribed |
|---|---|
| "scores … range from +12 to -12" | max `PRO@7 = +12`, min `ALA@8 = -12` |
| "Pro at position 7 … greatest … (12-fold)" | `PRO 7 = +12` |
| "Ala is decreased 4- to 12-fold at positions 2, 4, and 8" | `ALA = -5, -4, -12` |
| "Asn is decreased 6-fold and 7-fold in positions 4 and 8" | `ASN = -6, -7` |
| "Ser and Pro are decreased 6-fold in position 6" | `SER 6 = -6`, `PRO 6 = -6` |
| "Pro and Arg are significantly excluded from position 3" | both `-6` |
| "Lys and Glu from position 5" | both `-6` |
| "Lys is excluded from positions 5-8" | `-6, -8, -2, -6` |
| "Gln is enriched at positions 4 and 8" | `+2, +5` |
| "Met, Gly, and Thr at position 3" | `+3, +2, +2` |
| "Asn, Ser, and Tyr at position 5" | `+2, +2, +3` |
| "His, Ile, Pro, and Thr at position 7" | `+3, +2, +12, +2` |

A programmatic check in the loader **refuses to run** unless the matrix spans
exactly −12…+12.

Stored at [`params/bip-score-matrix-v1.tsv`](../params/bip-score-matrix-v1.tsv),
registered as `PRM-bip-score-matrix`, **grade C** — the source is primary and
quoted, but it is mammalian BiP used for yeast Kar2p, and this registry grades
every cross-organism transfer C regardless of how good the source is.

## 2. One thing the paper fixed about our previous test

> "analysis using the BiP Score program of a collection of 85 signal sequences
> compiled by von Heijne (1983) indicates that they all contain potential
> BiP-binding sequences, the great majority having scores between 10 and 31."

**Signal peptides score high by construction.** `scripts/bip_motif.py` scanned
full precursors, which was a real defect in it. This implementation cuts at
UniProt's curated `SIGNAL` feature and scores the **mature chain**, and prints
`none` wherever no signal peptide is annotated rather than pretending.

## 3. The result

The algorithm is the paper's own: a window's score is the sum of its seven
table entries. Nothing is normalised, weighted, fitted or tuned.

| pair | protein | outcome | mature | best | ≥10 | ≥10 per 100 |
|---|---|---|---:|---:|---:|---:|
| `bip-1` | P00794 prochymosin | helped | 365 | 19 | 18 | 5.01 |
| `bip-1` | P02883 thaumatin | not helped | 213 | 24 | 8 | 3.86 |
| `ssa1-1` | P22506 | helped | 859 | 22 | 26 | 3.05 |
| `ssa1-1` | A3DC29 | not helped | 445 | 24 | 12 | 2.73 |
| `ssa1-1` | P0C1B3 | not helped | 478 | 19 | 16 | 3.39 |

**6 verdicts: 3 as predicted, 1 opposite, 2 overlapping.** Better than the
coarse motif's 7 / 7 / 4 — and that improvement does not survive the next
paragraph.

### The count of strong sites looked like a result. It is length.

`≥10` was the one measure that separated **both** pairs in the predicted
direction: 18 vs 8, and 26 vs 12–16.

But it counts windows above a threshold, so it rises with length for no
biological reason whatever. The baseline was run:

| pair | mature length, helped | not helped | verdict |
|---|---|---|---|
| `bip-1` | 365 | 213 | **separates, helped longer** |
| `ssa1-1` | 859 | 445, 478 | **separates, helped longer** |

**Protein length separates both pairs, in the same direction, perfectly, with
no biology in it at all.** Everything `≥10` appeared to show is explained by
the helped protein simply being bigger.

And the length-normalised version — strong sites per 100 windows — **overlaps on
`ssa1-1`** (3.05 helped, against 2.73 and 3.39 not helped) and separates only
weakly on `bip-1`.

**The published BiP Score, correctly implemented, does not beat a measurement
that contains no information.**

## 4. What this establishes, and what it does not

**Establishes:**

- Route 1 is **refuted on this evidence**, not blocked. The matrix was obtained,
  implemented faithfully, and tested. It adds nothing over length on our pairs.
- The `≥10` count must not be used as a feature anywhere without length
  normalisation, and normalised it stops separating.
- **Section 1.4 of the diagnosis now has direct support.** It argued that a
  perfect binding-site predictor would still fail, because the published
  outcome depends on which step is rate-limiting rather than on whether a
  chaperone can bind. This is the closest thing to that experiment we can run:
  a real, published, experimentally-calibrated binding-site predictor, and it
  does not predict the outcome. **"Can BiP bind this?" is simply not the
  question the data answers.**

**Does not establish:**

- **That the matrix is wrong.** It predicts *binding sites*, was validated for
  that, and this test asks something different — whether adding BiP raises
  titre. A tool can be correct and irrelevant at once.
- **A conclusion from 2 pairs and 9 proteins.** The numbers are tiny. The weight
  here rests on the length baseline matching the feature exactly, not on 3-vs-1.
- Anything about `MOD-pdi`, `MOD-leader`, dosage or UPR.

**Known weaknesses, stated rather than left to be found:**

- `ssa1-1` tests **cytosolic Ssa1p**, routed to `MOD-bip` by
  `validation/mapping-v3.tsv`. This matrix is for **ER BiP**. That mapping is
  this project's assumption and may be wrong, which would remove one of the two
  pairs entirely.
- Mammalian matrix, yeast host. Grade C, declared.
- 140 values transcribed by eye. The prose pins about 25 of them and the range
  check pins the extremes; a single mistyped cell elsewhere would not be caught.

## 5. Nothing in the tool changed

No frozen file was touched, no trigger written. `scripts/bip_score.py` is an
investigation. The parameter is registered as obtained-and-unused, deliberately:
a number this project properly sourced and then found unhelpful is still worth
recording, so nobody re-derives it and so the next person can check the claim
in this report.
