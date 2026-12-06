# Report 09 — v3 score: discrimination 0 of 6, as predicted in advance

**Date:** 2026-12-06
**Freeze commit:** `f4bda103844e7b7e4cdb09977e2e30f16f36c93e`, tree clean
**Predictions SHA-256:** `ac592e6b95b8fb78964b054e100c5824856b12eb43f627583c7a2c796c9ce9c4`
**Reproduce:** `python -I scripts/score_validation.py --v3`

## The numbers

| | v1 (18 rows, 2 pairs) | v2 (18 rows, 2 pairs) | **v3 (31 rows, 6 pairs)** |
|---|---|---|---|
| Recall | 8 of 8 = 100% | 6 of 6 = 100% | **13 of 14 = 93%** |
| Precision | 8 of 14 = 57% | 6 of 11 = 55% | **13 of 22 = 59%** |
| **Discrimination** | **0 of 2** | 1 of 2 | **0 of 6** |
| Correct rejections | n/a | 1 | **0** |
| Wrong rejections | n/a | 0 | **0** |
| Abstentions | n/a | 2 | 2 |

**Discrimination is 0 of 6.** `chassis/interventions-v1.json` predicted this
outcome in writing, before the score was run, when the false premise was
retracted: *"discrimination returns toward 0 and the re-score is expected to
show that."* It did.

**v2's 1 of 2 is withdrawn.** It rested entirely on a branch now known to be
false. The honest reading of the three scores is that **this tool has never
discriminated**, and the one time it appeared to, it did so for a reason that
was wrong.

## What the 6 pairs show, one line each

| pair | intervention | result |
|---|---|---|
| `bip-1` | BiP | identical call for both — no discrimination |
| `pdi-2` | PDI | identical call for both |
| `pdi-4` | PDI | identical call for both |
| `ssa1-1` | Ssa1p → `MOD-bip` | identical call for all three |
| `upr-1` | HAC1 → `MOD-upr` | **abstained on both halves** |
| `glyc-1` | MNN1 deletion → `MOD-glycan` | **tool never raised the intervention at all** |

Four pairs get an identical answer for every member. One is abstained by
construction — `MOD-upr` returns `cannot_say` for every protein, which was
declared in advance, so this is a known non-answer rather than a discovery. One
is silent for a reason that is my error, below.

## A substantive error of mine that this score contains

**`glyc-1` is mapped to the wrong thing, and I declared the mapping before
scoring, which made it a pre-registered mistake rather than no mistake.**

`MOD-glycan`'s goal in `chassis/chassis-v1.json` is *"replace high-mannose yeast
N-glycans with human-like structures"*, and capability `B4` fires only when the
product is classed **therapeutic** — because the purpose is avoiding
immunogenicity in humans.

The `glyc-1` evidence is nothing of the kind. Tang et al. 2016
([doi:10.1038/srep25654](https://doi.org/10.1038/srep25654)) deleted a
mannosyltransferase in three **industrial enzymes** and found improved
**secretion yield**, stating explicitly that specific activity did not improve
and that the effect was UPR-independent.

**Same class of genetic change, entirely different objective.** Mapping it to
`MOD-glycan` conflated glycan *humanisation for immunogenicity* with glycan
*truncation for yield*. Under the chassis as written, `glyc-1` should have been
declared UNMAPPED.

**Which way the error pushes:** had it been UNMAPPED, its helped member would
have scored as "unreachable" rather than a miss, and recall would read **13 of
13 = 100%** instead of 93%. **So my error made the tool look worse, not
better.** That is luck, not virtue — it could as easily have gone the other way.

Logged as **D-007**. Not fixed here: fixing a mapping after seeing the score it
produced is exactly the behaviour `validation/mapping-v2.tsv` was written to
prevent.

## Precision: 9 false positives, and where they come from

| intervention | false positives |
|---|---|
| `MOD-bip` | **7** |
| `MOD-pdi` | **2** |

`MOD-bip`'s trigger is "the product is secreted", true of every row.
`MOD-pdi`'s trigger is now the same thing, since its negative branch was
retracted today. **Two interventions with one shared, always-true condition
produce every false positive in the set.**

Precision rose from 55% to 59% while the tool got *weaker*. That is not an
improvement: the denominator changed from 11 to 22 as 11 new scoreable rows
arrived, most of them positives. **Precision across versions is not comparable
and should not be read as a trend.**

## A change I made to the scorer after seeing the output

`scripts/score_validation.py` is deliberately not in the frozen file list — the
marker is not the tool — but editing it after reading a score is still a hazard,
so it is declared.

The first run labelled `glyc-1` "NOT COUNTED — the tool abstained", conflating
two different things: `cannot_say` (declining to answer) and an empty prediction
(never raising the intervention). The helped member of `glyc-1` scores a plain
**miss**, so calling it an abstention flattered the tool. They are now reported
separately.

**The change made the scorer stricter, not laxer, and the headline number was 0
of 6 both before and after it.**

## What this does not establish

- **It does not establish that the tool cannot be made to discriminate**, only
  that it does not, on 6 pairs, with every trigger it currently has.
- **Recall of 93% remains close to meaningless.** `MOD-bip`, `MOD-leader` and
  `MOD-pdi` are proposed for every secreted product, so naming the right one is
  guaranteed whenever the answer is one of them.
- **2 of the 31 rows are not *S. cerevisiae*** (`pdi-4`, in *Ogataea
  thermomethanolica*), carrying a host-transfer assumption.
- **`MOD-dosage` and `MOD-upr` were never testable.** Both return `cannot_say`
  for every protein by design, which is honest and means `upr-1` — the first
  pair ever to exercise the UPR — could not be answered.
- **No module has a measured proteome cost.** Unchanged, 5 of 5.
