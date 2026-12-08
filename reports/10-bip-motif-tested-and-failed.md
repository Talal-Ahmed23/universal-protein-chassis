# Report 10 — Route 1 tested on the motif alone, and it does not separate

**Date:** 2026-12-08
**Reproduce:** `python -I scripts/bip_motif.py`
**Outcome: the local positional BiP motif does not separate the pairs. Route 1
as specified is not viable on the motif alone.**

This was the first of the three routes in
[`protocol/why-it-does-not-discriminate-v1.md`](../protocol/why-it-does-not-discriminate-v1.md),
and that document named the test that would kill it: prochymosin against
thaumatin. It ran. It failed.

---

## 1. What was obtained, and what was not

**The BiP Score matrix was NOT obtained.** It exists only in Blond-Elguindi et
al., *Cell* 1993;75(4):717-28
([doi:10.1016/0092-8674(93)90492-9](https://doi.org/10.1016/0092-8674(93)90492-9)).
cell.com serves the abstract and the reference list; the body is paywalled.
Both later papers that use the matrix cite that one and do not reprint it:

- Knarr et al., *J Biol Chem* 1995;270:27589-94, [doi:10.1074/jbc.270.46.27589](https://doi.org/10.1074/jbc.270.46.27589)
- Knarr et al., *J Biol Chem* 1999;274(42):29850-7, [doi:10.1074/jbc.274.42.29850](https://doi.org/10.1074/jbc.274.42.29850)

and the 1999 paper's own *modified* matrix is deferred in its own text: **"The
details of this analysis will be presented elsewhere."** Retrieved via PubMed
and the JBC archive, which serves both JBC papers' full text free.

**Nothing was reconstructed from memory.** That was the condition the diagnosis
document set, and it held.

**What WAS obtained** is the motif, quoted from Knarr 1999:

> "The binding motif derived in that study could be best described as
> Hy(Trp/X)HyXHyXHy, where Hy is a large hydrophobic or aromatic acid and *X* is
> any amino acid. Binding normally required that a minimum of any two of the Hy
> positions be occupied."

plus, from the same paper, that Trp "constitutes only 2% of the 1721 amino acids
in the proteins analyzed, [but] it constitutes 11% of the amino acids in the
BiP-binding peptides that we have identified".

**Also obtained, and it belongs in the record because an earlier summary of mine
was looser than the source:** the 1999 paper's confirmation rate is exact —
"Exactly half of these were confirmed to bind to BiP", 31 of 62 peptides. The
project had recorded "about half", which matches, but the precise figure and its
denominator are better.

## 2. What was computed

A sliding 7-residue window over each full UniProt chain. A window qualifies when
at least 2 of the 4 Hy positions (1, 3, 5, 7) hold an Hy residue. Three
quantities per protein: qualifying windows per 100 windows, windows with all 4
Hy positions filled, and qualifying windows with Trp in position 2.

**The paper does not enumerate "large hydrophobic or aromatic".** Choosing that
set is this project's operationalisation, so three readings were computed and
all three printed: `FILMVWY`, `FWY`, and `ACFILMVWY`.

**Predicted before the run, and written into the script before it was executed:**
helped proteins carry **more or stronger** BiP-binding windows than not-helped
proteins. MOD-bip supplies more BiP; for that to help, BiP must have something
to bind.

Two pairs in the set are routed to `MOD-bip` and carry a helped/not-helped
contrast: `bip-1` (prochymosin helped, thaumatin not) and `ssa1-1` (P22506
helped, A3DC29 and P0C1B3 not). `bip-2` is three not-helped rows and `bip-3` is
one "hurt" row, so neither can separate anything and both are reported as
non-contrasts rather than quietly dropped.

## 3. The result

2 pairs x 3 quantities x 3 Hy sets = **18 verdicts**:

| verdict | count |
|---|---:|
| separates, helped higher — **as predicted** | **7** |
| separates, helped lower — **opposite to prediction** | **7** |
| overlaps, does not separate | 4 |

**Seven for, seven against.** That is the signature of no signal, and it is the
same shape as `reports/06`, where SECRiFY's composition features agreed on 3 of
7 against a chance expectation of 3.5.

**Worse, the two pairs disagree systematically.** On density per 100 windows:

| | bip-1 | ssa1-1 |
|---|---|---|
| `FILMVWY` | helped higher | helped **lower** |
| `FWY` | helped **lower** | helped **lower** |
| `ACFILMVWY` | helped higher | helped **lower** |

`bip-1`'s direction **flips when I change my own definition of Hy**. A feature
whose sign depends on an operationalisation the paper never specified is not a
measurement.

The one quantity that pointed the same way in `bip-1` under all three sets was
Trp at position 2 (prochymosin 3, thaumatin 0). It **does not separate `ssa1-1`
at all** under any set. n = 2 pairs. Not a result.

The independent Trp-content check ran the wrong way: mean Trp 1.32% in helped
(n=2) against 1.60% in not-helped (n=6).

## 4. The structural reason it failed, which is the useful part

**The motif fires on 27–71% of every protein's windows.**

Under `FILMVWY`, between 27.1% (thaumatin) and 44.8% (P09919) of all 7-residue
windows qualify. Under `ACFILMVWY` it reaches 70.6%.

**And `best` = 4 for every single protein under the two broader sets.** Every
protein in the set contains at least one window with all four Hy positions
filled. So "does this protein contain a BiP-binding site?" answers **yes for
everything** — which is structurally the same always-true condition as "is the
product secreted", the defect this route was supposed to cure.

A predictor that fires at 40% of all positions is not a local feature. It has
collapsed back into a composition measure. **The matrix's selectivity lived in
its graded per-position weights — exactly the part that could not be obtained.**
The motif is the matrix with its discriminating power removed.

## 5. What this does and does not establish

**Does establish:**

- The motif alone does not separate the two differential pairs available to it.
- It is not selective enough to be a site predictor: it marks a third to two
  thirds of all positions, and marks every protein as containing a perfect site.
- Route 1 **as specified in the diagnosis document is not viable without the
  matrix**, and the matrix needs institutional access this project does not have.

**Does not establish:**

- **That the real BiP Score would fail.** It is a graded matrix with published
  accuracy (about 50% of predicted sites confirmed at score ≥ 10; about 80% with
  the modified matrix at ≥ 11). This test says nothing about it. The route is
  **blocked, not refuted**, and that distinction matters.
- **That local features are the wrong idea.** One weak local feature failed. The
  argument in `why-it-does-not-discriminate-v1.md` section 1.3 is untouched.
- Anything about §1.4, the rate-limiting-step problem, which applies to a
  perfect site predictor as much as to this one.

**Known weaknesses of this test, stated rather than discovered later:**

- Signal peptides were included in every sequence. The cell's BiP sees the
  mature chain.
- `ssa1-1` tests cytosolic Ssa1p, routed to `MOD-bip` by
  `validation/mapping-v3.tsv`. The motif is for ER BiP. Treating the two as one
  target is this project's assumption, the same class of transfer as using
  mammalian BiP data for yeast Kar2p.
- 2 contrasting pairs, 9 proteins. Far too few for a conclusion, which is why
  the finding above rests on the **structural** argument in section 4 rather than
  on the 7–7 split.

## 6. Nothing was changed

No frozen file was touched. No parameter was registered, because nothing here is
used by the tool. No trigger was written. `scripts/bip_motif.py` is an
investigation, in the same category as `scripts/secrify_features.py`, and the
tool's behaviour is identical before and after this report.
