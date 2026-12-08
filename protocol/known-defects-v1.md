# Known defects, open and dated

Defects found and **not yet fixed**, each with the reason it is still open. A
defect recorded here is not an excuse; it is a commitment that the next person to
read this file will find out about it from us rather than from the code.

**Why defects wait.** `scripts/chassis_resolve.py`, `scripts/interventions.py`,
`scripts/annotations.py`, `chassis/chassis-v1.json`,
`chassis/interventions-v1.json` and `validation/mapping-v2.tsv` are named in
`validation/freeze-v2.json`. Editing any of them voids the v2 freeze and
`scripts/score_validation.py` will refuse to score — which is what already
happened to v1. **Editing the tool and re-scoring until the number improves is
exactly the failure the freeze exists to prevent.** So fixes to frozen files are
batched and land with the next deliberate re-freeze, not one at a time.

---

## D-001 — the cysteine heuristic is still displayed, and still fires one trigger

**Found:** 2026-12-05, while building `MOD-pdi`.
**Files:** `scripts/chassis_resolve.py` lines 88, 108-109, 208-209.
**Status:** OPEN. Fix is batched for the v3 re-freeze.

`features()` computes `"cysteine_pairs": cys // 2`. Against UniProt's curated
DISULFID annotations that is wrong for **7 of 17** validation proteins (41%):

| protein | cys | heuristic says | curators say |
|---|---:|---:|---:|
| P00974 bovine trypsin inhibitor | 8 | 4 | 3 |
| P01584 interleukin-1 beta | 5 | 2 | **0** |
| P04837 follitropin beta | 17 | 8 | 6 |
| P05019 IGF-1 | 11 | 5 | 3 |
| P08091 acid phosphatase | 9 | 4 | 0 (uncurated) |
| P08362 measles hemagglutinin | 13 | 6 | 7 |
| P11021 human BiP | 2 | 1 | **0** |

**Two separate problems, and the second is not cosmetic.**

1. The printed feature table shows the heuristic's number, so the tool displays a
   wrong disulfide count for 7 of 17 proteins. `scripts/annotations.py` has the
   curated value and is not consulted here.
2. **Capability `B2` fires on `cysteine_pairs >= 1`**, so it activates for
   interleukin-1 beta and human BiP, which form none. B2 is a *native* capability,
   so this does not change which engineered modules are emitted and did not
   affect the v2 score — but it is a capability asserted on a false premise.

**Fix when unfrozen:** take the curated count where
`disulfide_state == has`, keep the heuristic only where the state is `unknown`,
and label it as the heuristic in that case. Never print a single number that
could be either.

---

## D-002 — `MOD-bip` has no trigger, and causes every surviving false positive

**Found:** 2026-12-05, in the v2 score.
**Files:** `chassis/interventions-v1.json`, `scripts/interventions.py`.
**Status:** OPEN, and **not fixable by effort alone.**

All 5 false positives in `reports/07-retrospective-score-v2.md` are `MOD-bip`.
Its trigger is "the product is secreted", which is true of every row.

Kar2p/BiP binds **exposed hydrophobic surface on a partly folded chain**. That is
a property of three-dimensional structure. **Nothing this project computes
measures it.** The mean-hydropathy windows in `chassis_resolve.py` measure
composition, not exposure, and a buried hydrophobic core and an exposed patch look
identical to them.

**This is the single clearest argument in the project for bringing in predicted
structure** (AlphaFold DB has entries for most of these proteins). That is a new
capability rather than a tweak, and **any trigger built from it on the current 17
rows would be contaminated the same way `MOD-pdi` is** — see
`protocol/contamination-note-v1.md`. It therefore waits on P1.5.

---

## D-003 — v1 and v2 scores cannot both be re-run

**Found:** 2026-12-05.
**Status:** NOT A BUG. Recorded so nobody treats it as one.

`validation/freeze-v1.json` names `scripts/chassis_resolve.py`, which P1.3
changed, so `scripts/score_validation.py` correctly refuses to re-score v1. The
v1 numbers survive only in `reports/05-retrospective-score.md`.

The same will become true of v2 the moment any frozen file changes. **That is the
freeze working.** The cost is that historical scores live in reports rather than
in reproducible runs, and that cost is accepted deliberately.

---

## D-004 — the circularity check on pcSecYeast's annotations is still not designed

**Found:** named in `protocol/masterplan-v1.md` P2.3, restated in every checkpoint
since 2026-11-11.
**Status:** OPEN. **No design exists.**

pcSecYeast supplies 1,137 native yeast proteins each with a curator-assigned
secretory route — 378 through Kar2p, 151 through Pdi1p. Those labels are the
project's only large training set.

**If the curators assigned routes using the same reasoning our tool uses, we
would be training the tool on its own assumptions and the score would improve for
no reason at all.** This remains the most likely route by which this project
produces something that looks good and is worth nothing.

It must be designed **before** any fitting, not after.

---

## D-005 — `MOD-pdi`'s necessary condition is FALSE, and the rule is still live

**Found:** 2026-12-06, by testing the frozen rule on 5 new rows. See
`reports/08-frozen-rule-tested-and-failed.md`.
**Files:** `chassis/interventions-v1.json`, `scripts/interventions.py`.
**Status:** OPEN. **The rule remains in force and is known to be wrong.**

The trigger rests on the claim that "a disulfide isomerase cannot act on a
protein that forms no disulfides," which I recorded as needing no data. Pdi1p
also has a peptide-binding chaperone activity that acts on substrates with **no
disulfide bonds** — Song & Wang, *Eur J Biochem* 1995;231(2):312-6,
[doi:10.1111/j.1432-1033.1995.tb20702.x](https://doi.org/10.1111/j.1432-1033.1995.tb20702.x),
demonstrated it on rhodanese, which has none.

**It produced a WRONG REJECTION on real data:** *C. thermocellum* CelA
(`A3DC29`, reviewed, 0 annotated disulfides, structures solved) was helped by
PDI overexpression, and the rule says `do_not_recommend`.

**Why it is not fixed today.** Editing it voids `freeze-v2.json` and turns this
into an edit-until-the-score-improves loop. `validation/candidates-v2.md`
pre-committed to the opposite discipline: when a new pair contradicts the rule,
the rule does not change, the result does.

**Fix at the next re-freeze: remove the `do_not_recommend` branch, do not weaken
it.** Consequence to state at the same time: that leaves **no intervention able
to return a negative**, so discrimination returns to **0 of 2**. The v2 score of
1 of 2 rests on this branch.

---

## D-006 — the scorer credits discrimination for an abstention

**Found:** 2026-12-06, while testing `pdi-4`.
**File:** `scripts/score_validation.py`, the discrimination block.
**Status:** OPEN. Did not affect the v2 score; would affect the next one.

Discrimination compares answer *values* between a pair's members, so
`cannot_say` against `may_help` counts as DISCRIMINATES. **An abstention is not
a prediction and must not earn credit for telling two proteins apart.**

In `pdi-4` the rule abstains on the xylanase and proposes for the phytase, which
the current code would score as a success. It is not one.

**Fix:** a pair discriminates only if both members carry an actual prediction
(`may_help`/`recommend`/`do_not_recommend`) and those predictions differ. Pairs
with an abstaining member are reported in a separate, named count.

---

## D-007 — `glyc-1` is mapped to an intervention with a different purpose

**Found:** 2026-12-06, in the v3 score. See `reports/09-score-v3.md`.
**Files:** `validation/mapping-v3.tsv`, `chassis/chassis-v1.json` (`MOD-glycan`).
**Status:** OPEN. **Not fixed here, deliberately** — editing a mapping after
seeing the score it produced is the behaviour the frozen mapping exists to stop.

`MOD-glycan` exists to *replace high-mannose yeast glycans with human-like
structures*, and capability `B4` therefore fires only for products classed
**therapeutic**, because the purpose is human immunogenicity.

The `glyc-1` evidence is glycan **truncation for secretion yield** in three
**industrial enzymes** (Tang et al. 2016,
[doi:10.1038/srep25654](https://doi.org/10.1038/srep25654), which states the
gain was yield and not specific activity, and was UPR-independent).

Same class of genetic change, different objective. Under the chassis as written
`glyc-1` should be UNMAPPED.

**Direction of the error: it made the tool look WORSE.** Correctly unmapped, the
helped member scores "unreachable" rather than a miss and recall reads 13 of 13
= 100% instead of 93%. That is luck, not care.

**Fix at v4:** a separate intervention for glycan truncation aimed at yield,
distinct from humanisation aimed at immunogenicity. Also worth noting that
`MOD-glycan` and `MOD-sugarnt` were the two modules `reports/05` called "the
only two that currently discriminate" — **they discriminate on a
therapeutic/enzyme label this project assigns from the protein's origin species,
not on any property of the protein.** That claim needs restating wherever it
appears.

---

## D-002 update, 2026-12-08 — the proposed fix for `MOD-bip` is blocked

**Files:** unchanged. **Status:** still OPEN, and the route named as its fix is
now known to be blocked rather than merely unbuilt.

D-002 said `MOD-bip` has no trigger and that the clearest argument was to bring
in a measure of local structure. `reports/10-bip-motif-tested-and-failed.md`
tested the cheapest version of that:

- The published **BiP Score matrix could not be obtained.** It exists only in
  Blond-Elguindi et al., *Cell* 1993;75(4):717-28, whose body is paywalled;
  neither JBC paper that uses it reprints it, and the 1999 modified matrix is
  deferred in its own text.
- The **motif** quoted in Knarr 1999 was tested in its place. It does not
  separate the two available pairs (7 verdicts for the prediction, 7 against,
  4 no separation), and its direction on `bip-1` **flips with this project's own
  choice of which residues count as "large hydrophobic or aromatic"** — a set
  the paper never enumerates.
- **It marks every protein in the set as containing a perfect site**, and fires
  on 27-71% of all 7-residue windows. That is structurally the same always-true
  condition as "the product is secreted".

**What this changes:** nothing in the tool, and nothing about D-002 itself.
`MOD-bip` still has no trigger and still causes 7 of 9 false positives. What has
changed is that the fix D-002 pointed at **is not available**, so D-002 should
not be read as a defect awaiting effort. It awaits either access to one 1993
paper or a different approach entirely.

**Not logged as a new defect**, because no new wrong behaviour was introduced:
the motif was never wired into any trigger.


---

## D-002 second update, 2026-12-08 — the fix was obtained and does not work

The owner supplied the 1993 paper the same day the block was recorded. The
matrix is now `params/bip-score-matrix-v1.tsv`, registered as
`PRM-bip-score-matrix`, grade C, and implemented in `scripts/bip_score.py` on
mature chains.

**It does not separate the pairs beyond what protein length already does.**
`reports/11-bip-score-obtained-and-refuted.md`.

**D-002 remains OPEN and now has no proposed fix.** `MOD-bip` still has no
trigger and still causes 7 of 9 false positives. What has changed is that the
route repeatedly named as its cure has been tried properly and closed, so
nobody should spend further effort on a sequence-level BiP feature without a
new reason to.

**One useful by-product.** The paper reports that all 85 signal sequences it
tested score 10-31, so any scan of a precursor reports a strong site that means
nothing. `scripts/bip_motif.py` scanned precursors. Any future site-scanning
work in this project must cut the signal peptide first.
