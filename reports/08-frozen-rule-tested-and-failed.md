# Report 08 — the frozen PDI rule met new data and failed, and the premise was wrong

**Date:** 2026-12-06
**Rule under test:** `MOD-pdi` in `chassis/interventions-v1.json`, frozen at commit
`1f7e72b` on 2026-12-05.
**Status of the rule:** **unchanged, and now known to rest on a false premise.**

## What was pre-committed, and honoured

`validation/candidates-v2.md`, written before any new pair existed, said:

> The discipline that makes that true is that when a new pair contradicts the
> rule, the rule does not change. The result does.

A new pair contradicted it. **The rule has not been changed.** This report is
the result.

## The test

Two paywalled papers were supplied, giving the construct identities that were
the blocker. Five new rows exercise `MOD-pdi`, all added **after** the rule was
frozen and hashed, so the rule could not be adjusted to fit them.

| protein | accession | curated disulfides | frozen rule says | published outcome | verdict |
|---|---|---:|---|---|---|
| *A. oryzae* α-amylase | `P0C1B3` | 4 | `may_help` | helped | consistent |
| *A. niger* endo-1,4-xylanase B | `P55330` | 0, unknown | `cannot_say` | helped | abstained |
| *S. fibuligera* Bgl1p | `P22506` | 0, unknown | `cannot_say` | helped | abstained |
| *A. niger* phytase A | `P34752` | 5 | `may_help` | **not** helped | **false positive** |
| *C. thermocellum* CelA | `A3DC29` | 0, **known absent** | **`do_not_recommend`** | **helped** | **WRONG REJECTION** |

**1 consistent row, 1 false positive, 1 wrong rejection, 2 abstentions, out of 5.**

A wrong rejection is the worst category in this project's own scoring scheme,
defined in `validation/mapping-v2.tsv` before it ever occurred: *silence wastes
nobody's time; a confident no costs someone a result.* The rule would have told
someone not to try PDI on *C. thermocellum* CelA. PDI overexpression improved
its secretion.

**Neither new pair was discriminated.** In `pdi-4` the rule abstained on one
member and proposed for the other; in `pdi-5` all three were helped, so there is
no pair to split.

Sources, retrieved via PubMed:
Roongsawang et al., *Appl Biochem Biotechnol* 2016;178(4):710-24
[doi:10.1007/s12010-015-1904-8](https://doi.org/10.1007/s12010-015-1904-8);
Tang et al., *Biotechnol Bioeng* 2015;112(9):1872-82
[doi:10.1002/bit.25596](https://doi.org/10.1002/bit.25596).
Construct identities traced through Promdonkoy et al., *FEMS Microbiol Lett*
2009;290(1):18-24 [doi:10.1111/j.1574-6968.2008.01399.x](https://doi.org/10.1111/j.1574-6968.2008.01399.x)
and Ruanglek et al., *Enzyme Microb Technol* 2007;41(1-2):19-25.

## Why it failed, and this is the part that matters

Yesterday I wrote, in `chassis/interventions-v1.json`:

> "A disulfide isomerase cannot act on a protein that forms no disulfides. The
> direction is forced by what the enzyme does and required no data to derive."

**That is false.** Pdi1p is not only an isomerase. It has a peptide-binding,
chaperone activity that acts on substrates with no disulfide bonds at all.

Song & Wang, *Eur J Biochem* 1995;231(2):312-6
([doi:10.1111/j.1432-1033.1995.tb20702.x](https://doi.org/10.1111/j.1432-1033.1995.tb20702.x),
PMID 7635143), retrieved via PubMed, report that PDI promotes reactivation and
prevents aggregation of **rhodanese**, and state in their own abstract that
rhodanese "contains no disulfide bonds" and that the activity is therefore
"independent of its disulfide-isomerase activity."

Luz & Lennarz, *EXS* 1996;77:97-117
([doi:10.1007/978-3-0348-9088-5_7](https://doi.org/10.1007/978-3-0348-9088-5_7),
PMID 8856971) put it as settled in review: "it is now clear that PDI can
facilitate protein folding independently of its disulfide isomerase activity."

**This was established in 1995. I asserted the opposite in 2026 and called it
enzymology that required no data.**

## The failure was mine and it was the exact failure this project was built to prevent

`params/parameters-v1.json` exists because, in this project's own words, *a
number nobody can check is a number nobody should use.* `scripts/params.py`
raises on an unregistered number. The five gates in
`protocol/layer-architecture-v1.md` require a **published equation** before a
layer may be built.

**I bypassed all of it by calling my claim a mechanism rather than a
parameter.** A mechanism asserted from memory is exactly the same object as an
unsourced number: something that looks authoritative and has no provenance. The
registry has no slot for it, so nothing stopped me.

`protocol/contamination-note-v1.md` defended the rule on the grounds that it
"would read identically if written before any outcome was known." **That is
true and it is not a defence.** It would have been written identically, and it
would have been wrong identically. The contamination note worried about the
wrong hazard: the problem was never that I had seen the answers, it was that I
had not checked the mechanism.

## What survives

**One thing, and it has now survived three separate chances to fail.** The
evidence sub-rule — that an absent annotation means "none" only for a reviewed
entry with an experimental structure, and otherwise means nobody looked — caused
abstentions on `Q51723`, `P08091`, `P55330` and `P22506`. **All four were
helped.** Treating absent annotations as "forms none" would have produced four
wrong rejections instead of four abstentions.

So the part I added out of caution is the part that worked, and the part I
asserted as obvious is the part that broke.

## Consequences, recorded rather than acted on

1. **The rule stays frozen** until a deliberate re-freeze. Changing it now would
   make this an edit-until-the-score-improves loop, which is what the freeze
   exists to stop. Logged as **D-005** in `protocol/known-defects-v1.md`.
2. **`MOD-pdi` has no defensible necessary condition.** PDI can help a protein
   with no disulfides. At the next re-freeze its `do_not_recommend` branch must
   be **removed**, not weakened — which returns the layer to having **no
   intervention that can say no**, and therefore to **discrimination 0**.
   The v2 result of 1 of 2 rests entirely on a branch now known to be invalid.
3. **A scoring defect this exposed.** `scripts/score_validation.py` compares
   answer *values* across a pair, so `cannot_say` versus `may_help` registers as
   DISCRIMINATES. **An abstention is not a prediction and must not earn
   discrimination credit.** Logged as **D-006**.

## What this does not establish

- **It does not establish that disulfide content is irrelevant.** `P0C1B3` was
  consistent and the IL-1β row in v2 was consistent. The claim that collapsed is
  the *necessary condition* — that no disulfides means PDI cannot help.
- **5 rows is not a performance estimate.** One wrong rejection out of five is
  not a 20% wrong-rejection rate.
- **Two of the five rows are not *S. cerevisiae*.** `pdi-4` is in *Ogataea
  thermomethanolica*, adding a host-transfer assumption on top.
- **The rows are not yet in the frozen set.** They exist in
  `validation/candidates-v2.md`; no re-freeze or re-score has been run, so the
  official score remains recall 100%, precision 55%, discrimination 1 of 2, with
  the caveat in consequence 2 above now attached to it.
