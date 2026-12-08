# Why the tool does not discriminate, and the three routes out

**Date:** 2026-12-06, after `reports/09-score-v3.md` scored **0 of 6**
differential pairs.
**Status of this document:** a diagnosis and a ranked set of options.

**UPDATED 2026-12-08, SECOND REVISION — Route 1 is REFUTED, not blocked.** The
owner supplied the paywalled 1993 paper the same day. The matrix was
transcribed from its Figure 4, checked against 20 statements the paper's own
prose makes about it, registered as `PRM-bip-score-matrix` (grade C), and
implemented on mature chains. **It does not beat protein length**, which
separates both pairs perfectly and contains no biology.
[`reports/11-bip-score-obtained-and-refuted.md`](../reports/11-bip-score-obtained-and-refuted.md).

This strengthens section 1.4 below rather than weakening it: a real,
experimentally-calibrated binding-site predictor does not predict the outcome,
because "can BiP bind this?" is not the question the published data answers.

**Superseded first revision, kept for the record — Route 1 was attempted and was BLOCKED.** The matrix could
not be obtained: it exists only in the 1993 Cell paper, whose body is paywalled,
and neither later paper reprints it. The motif alone was tested instead and does
not separate the pairs: 7 verdicts for, 7 against, and it marks every protein in
the set as containing a perfect site. See
[`reports/10-bip-motif-tested-and-failed.md`](../reports/10-bip-motif-tested-and-failed.md).
**Route 1 is blocked, not refuted** — the graded matrix is untested. The
recommendation at the foot of this document is superseded by section 7 below.

The diagnosis in Part 1 is unchanged by that result and the argument in section
1.3 still stands. Nothing in Part 2 below has been built.

---

## Part 1 — the diagnosis

### 1.1 The proximate cause is trivial and not the real problem

Three of the six interventions (`MOD-bip`, `MOD-leader`, `MOD-pdi`) are
triggered by one fact: **is the product secreted?** Every protein in the
validation set is. Two more (`MOD-dosage`, `MOD-upr`) return `cannot_say` for
every protein by design. So the tool has one input and six outputs, four of
which are constant.

That is the *mechanism* of the failure. It is not the *reason*. The reason is
that **we have never found a per-protein quantity that separates the pairs**, so
there has been nothing to put in a trigger.

### 1.2 Everything we have tried has been a whole-protein average or count

| what we computed | where it failed |
|---|---|
| cysteine count, disulfide pairs | thaumatin forms **8** and was not helped; prochymosin forms **3** and was. `reports/05` |
| disulfide presence as a gate | premise false; produced a wrong rejection. `reports/08` |
| helix / coil / flexibility / volume, as means | 3 of 7 features agreed across 2 pairs, against a chance expectation of 3.5. Coil propensity — the strongest feature in a 10⁵-fragment screen — separated our groups by **0.000**. `reports/06` |
| length, net charge, fraction D+E | flipped direction between pairs |
| N-glycosylation sequon count | feeds a module gated on a therapeutic/enzyme label we assign ourselves. D-007 |

**Every one of these is a single number describing a whole protein.**

### 1.3 Why that is the wrong shape of number

Chaperone recognition is **local and positional**, not compositional.

Blond-Elguindi S, Cwirla SE, Dower WJ, Lipshutz RJ, Sprang SR, Sambrook JF,
Gething MJ. *Cell* 1993;75(4):717-28
([doi:10.1016/0092-8674(93)90492-9](https://doi.org/10.1016/0092-8674(93)90492-9),
PMID 7902213), retrieved via PubMed, panned phage-displayed random peptide
libraries against BiP and state in their own abstract:

> "BiP preferentially binds peptides containing a subset of aromatic and
> hydrophobic amino acids **in alternating positions**, suggesting that peptides
> bind in an extended conformation, with the side chains of alternating residues
> pointing into a cleft on the BiP molecule."

**A mean over 400 residues cannot represent "aromatic and hydrophobic residues
in alternating positions in a stretch of seven".** Two proteins can have
identical average hydrophobicity while one contains a strong BiP-binding
heptapeptide and the other contains none. Our features are blind to the thing
that does the binding, by construction.

Independent support for the same conclusion, from the opposite direction: Sun et
al. *Int J Mol Sci* 2025;26(10):4922
([doi:10.3390/ijms26104922](https://doi.org/10.3390/ijms26104922)) found two
single-chain antibodies at **63% sequence identity and 0.47 Å RMSD** — nearly
identical globally — that depended on **different** interventions. Global
similarity does not predict host requirements. Their title says it: structural
homology fails.

### 1.4 The deeper problem, which no feature fixes

**We are predicting the wrong variable.**

Published outcomes record *did the titre rise*. That depends on **which step was
rate-limiting for that protein**, not on whether a chaperone can act on it. A
protein whose bottleneck is translocation will not benefit from more BiP even if
BiP binds it beautifully. A protein already folding adequately has no folding
bottleneck to relieve.

So there are two different questions and we have been conflating them:

| question | needs |
|---|---|
| Can this chaperone act on this protein? | a sequence feature |
| **Is that step the bottleneck for this protein?** | **a model of the whole pathway** |

The second is the one the published outcomes actually answer. **A perfect
BiP-binding predictor would still fail on proteins whose limiting step is
elsewhere.** This is the strongest argument in the project for finishing the
pathway-model work rather than hunting for more features.

### 1.5 A third problem that inflates every number

**20 of the 31 rows report "helped".** Not because interventions usually work —
because failures are rarely published. A tool that always says yes scores 93%
recall on this set. The precision denominator is only the 22 rows where someone
published a change that did not work, and those rows are the project's only
partial escape from this.

---

## Part 2 — the three routes out, ranked

### Route 1 — local, positional features, starting with the published BiP Score

**Cost: days. Risk: low. Directly attacks 7 of the 9 current false positives.**

`MOD-bip` causes 7 of 9 false positives. A published predictor of BiP binding
sites exists and has been experimentally tested:

- **Origin:** Blond-Elguindi et al. 1993 (above) developed "a scoring system
  that predicts potential BiP-binding sequences in naturally occurring
  polypeptides" from phage-display panning.
- **Refinement and experimental test:** Knarr G, Modrow S, Todd A, Gething MJ,
  Buchner J. *J Biol Chem* 1999;274(42):29850-7
  ([doi:10.1074/jbc.274.42.29850](https://doi.org/10.1074/jbc.274.42.29850),
  PMID 10514465), retrieved via PubMed. They used the algorithm to predict sites
  in HIV gp160, synthesised **22 predicted heptapeptides**, and found "about half
  of them are indeed recognized by the chaperone", then used the result "to
  improve the predictive power of the BiP Score algorithm".

**Its known limitation, stated up front: roughly 50% of predicted sites were
real.** That is a site-level precision of about one in two, and it is published
rather than assumed.

**What must happen before any of this is built, and this is not optional.**
`reports/08` records that I asserted a mechanism from memory, called it
"enzymology requiring no data", and was wrong in a way that was settled science
in 1995. So:

1. **Obtain the actual scoring matrix from the primary papers.** I have the
   citations and the abstracts. **I do not have the numbers.** No matrix is to be
   reconstructed from memory.
2. **Register it as a parameter** with its organism, source and grade — it is
   derived from mammalian BiP, so transferring it to yeast Kar2p is a grade-C
   assumption and must be labelled one.
3. **Also replace means with maxima** in `scripts/chassis_resolve.py`: maximum
   windowed hydrophobicity, longest hydrophobic run, count of strong-scoring
   windows. Cheap and in the same spirit.
4. **Then test on the 6 pairs without touching the rule afterwards**, under the
   discipline `validation/candidates-v2.md` already pre-committed to.

**This could fail**, and `bip-1` is the specific case to watch: thaumatin versus
prochymosin. If their BiP scores do not differ, route 1 is dead and we will know
in days rather than months.

### Route 2 — predict the bottleneck, not the binding, using a model we already have

**Cost: weeks. Risk: medium. Addresses §1.4, which no feature can.**

`pcSecYeast` is on disk, loads in Python, and carries **1,137 native proteins
with machinery-resolved secretory routes** — 378 through Kar2p/BiP, 151 through
Pdi1p. It is a constraint-based model, so it can in principle be asked *which
step limits flux for this protein*, which is the question §1.4 says the data
actually answers.

**The blocker is not technical and it is not new.** Those 1,137 route
assignments were made by human curators. **If the curators assigned routes using
the same reasoning our tool uses, we would be training the tool on its own
assumptions and the score would improve for no reason.** That guard has been
named in every checkpoint since 2026-11-11 and **has never been designed.** It
is D-004.

**Route 2 does not start until the circularity guard exists.** Writing it is the
prerequisite, and it is a real design task, not a note.

### Route 3 — change what the tool claims, to something it can support

**Cost: days. Risk: none to the science. This was agreed in advance.**

`protocol/masterplan-v1.md` wrote the pivot before any of this happened:

> If P2 finds **no feature that beats always-on** on held-out differential pairs
> → Publish that as a negative result. Pivot the tool from *predicting*
> interventions to *ranking* them with explicit uncertainty — an honest triage
> tool, not an oracle.

**We are at that condition for every trigger the tool has.** Route 3 is not an
alternative to routes 1 and 2 — it is the honest description of the product
*until* one of them succeeds, and it is available now.

---

## Recommendation

**Route 1 first, Route 3 alongside it, Route 2 after its guard is designed.**

Route 1 is cheap, has a verified published source, targets the dominant error
class, and **fails fast and visibly** on a named test case. Route 3 costs almost
nothing and stops the tool overclaiming while route 1 is tested. Route 2 is the
scientifically deepest and is gated on a design task that has been deferred five
times.

## Part 3 — where this leaves the three routes, 2026-12-08

| Route | Status after the test |
|---|---|
| 1 — local positional features | **Refuted.** Matrix obtained 2026-12-08 and implemented; it does not beat a length baseline. Closed, not waiting on anything. |
| 2 — predict the bottleneck | Unchanged, and now the leading route by default. Still gated on designing the circularity guard (D-004), which remains undesigned. |
| 3 — rank with explicit uncertainty | Unchanged, available now, and the honest description of the product while route 2 is built. |

**The revised recommendation is route 3 immediately and route 2 next, with the
circularity guard as the first piece of work.** Route 1 is now closed.

**One thing the failure of route 1 strengthens rather than weakens.** Section 1.4
argued that a perfect binding predictor would still fail because the published
outcome depends on which step is rate-limiting. Route 1 was the cheap way to find
out whether a good local feature was enough on its own. It could not be run to
that conclusion, but the structural finding — that a loose site rule marks every
protein positive — is the same failure mode as "is it secreted", one level down.
That is evidence that the problem is the QUESTION, not the resolution of the
features.

## What this document does not establish

- **That route 1 will work.** The BiP Score is a published predictor of *binding
  sites*, not of *whether overexpressing BiP raises titre*. §1.4 applies to it as
  much as to anything else.
- **That the BiP Score matrix is obtainable.** I have verified the papers exist
  and what they claim. I have **not** obtained the matrix.
- **That local features are the only thing missing.** They are the clearest gap,
  not a proven sufficient fix.
- **Anything about the two abstaining interventions.** `MOD-dosage` and
  `MOD-upr` need a per-protein proteome cost, which is unmeasured for all 5
  modules and is a separate piece of work.
