# Report 07 — v2 score: discrimination moves, precision does not

**Date:** 2026-12-05
**Freeze commit:** `1f7e72b3ae08a9077423b9ad5a47b37b3d406115`, tree clean
**Predictions SHA-256:** `1efd165a98458d0a2abda3593a6cc4f7b01773b5d37ad57ae4c26ebc396f3dc5`
**Reproduce:** `python -I scripts/score_validation.py --v2`
**Read first:** [`protocol/contamination-note-v1.md`](../protocol/contamination-note-v1.md)

## The verdict against the acceptance criterion, which was set in advance

`protocol/masterplan-v1.md` wrote the P1 acceptance test before the work:
**discrimination above 0, with precision not falling.**

| | v1 (2026-11-06) | v2 (2026-12-05) | criterion |
|---|---|---|---|
| Recall | 8 of 8 = 100% | 6 of 6 = 100% | not part of the test |
| Precision | 8 of 14 = 57% | 6 of 11 = **55%** | **NOT MET** |
| **Discrimination** | **0 of 2** | **1 of 2** | **MET** |
| Correct rejections | not expressible | 1 | new |
| Wrong rejections | not expressible | 0 | new |
| Abstentions | not expressible | 2 | new |

**P1 is half met. Precision fell, and the criterion said it must not.**

Two things are true about that fall and both belong here:

- **The honest arithmetic.** 57% to 55% is 2.6 percentage points. The count of
  false positives went from 6 to 5. The denominators are not the same (14 and
  11), because three rows moved into categories v1 could not express, so the
  two percentages are not strictly comparable. **A changed denominator is not a
  defence — it is a reason to distrust the comparison in both directions.**
- **The fall is localised, which v1 could not show.** All 5 surviving false
  positives are `MOD-bip`. `MOD-pdi` produced **zero**. In v1 every false
  positive was `MOD-secretion` and there was no way to tell which component was
  responsible. The defect is now attributable to one named intervention with a
  trigger this project has already declared weak in writing.

## What changed in the tool

`MOD-secretion` was split into five interventions, each asked separately
([`chassis/interventions-v1.json`](../chassis/interventions-v1.json)), because
[`reports/06`](06-secrify-feature-test.md) found a counterexample ruling out
anything coarser.

| intervention | what its trigger can return | false positives |
|---|---|---|
| `MOD-pdi` | may_help / **do_not_recommend** / cannot_say | 0 |
| `MOD-bip` | may_help (every secreted product) | **5** |
| `MOD-leader` | may_help (every secreted product) | 0 |
| `MOD-dosage` | cannot_say, always | — |
| `MOD-upr` | cannot_say, always | — |

Only `MOD-pdi` can return a negative, and that is where all the discrimination
comes from. **The layer's power is in being able to say no, not in saying yes:
nothing in it returns `recommend`.**

## The row that moved the discrimination number

```
pair pdi-2   varied: MOD-pdi
    Human serum albumin        helped      pdi:proposed
    Human interleukin-1 beta   not_helped  pdi:REJECTED     -> DISCRIMINATES

pair bip-1   varied: MOD-bip
    Bovine prochymosin         helped      bip:proposed
    Thaumatin I                not_helped  bip:proposed     -> no discrimination
```

Interleukin-1 beta has 5 cysteines and **0 curated disulfide bonds** across 64
experimental structures. A disulfide isomerase has no substrate in it. The tool
now says so.

`bip-1` is untouched and the reason is specific: BiP's substrate is an exposed
hydrophobic surface, which is a property of the folded structure. Nothing this
project computes measures it. **That is the strongest argument in the project so
far for structure-based features, and it is an argument, not a result.**

## The two abstentions, which are the part I would defend hardest

| protein | why it abstained | what guessing would have done |
|---|---|---|
| `P08091` acid phosphatase | reviewed, but **no** experimental structure, so an absent disulfide annotation means nobody looked | guessed "reject" → **wrong**, PDI helped it |
| `Q51723` beta-glucosidase | entry is **unreviewed**, so its empty feature table was never curated | guessed "reject" → **wrong**, PDI helped it |

Both abstentions sit exactly where a confident answer would have been wrong.
**They cost the recall denominator 2 rows and they bought correctness.**

**Abstentions are not free and are not hidden.** A tool that abstained on every
row would show zero misses and be worth nothing, so the count is printed beside
the other numbers.

## What this score does not establish

- **It is not a clean test of the `MOD-pdi` trigger.** I had read
  `validation/answers-v1.tsv` earlier in the same session before writing that
  trigger. See [`protocol/contamination-note-v1.md`](../protocol/contamination-note-v1.md).
  **This measures consistency with the published outcomes, not prediction of
  them.** A clean test needs held-out pairs, which is P1.5 and is not done.
- **1 of 2 pairs is not a discrimination rate.** The master plan's own kill
  criterion says fewer than 6 differential pairs cannot settle discrimination.
  We have 2.
- **v1 can no longer be re-run.** Its freeze names
  `scripts/chassis_resolve.py`, which P1.3 changed, so the scorer correctly
  refuses to re-score v1. The v1 numbers stand as recorded in
  [`reports/05`](05-retrospective-score.md) and nowhere else.
- **Precision is still mostly unmeasurable.** 11 rows is every row where authors
  applied a change and reported it failing. For most proteins nobody published
  what did not work.
- **The `cysteine_count // 2` heuristic is still in the resolver's feature
  block.** Only the `MOD-pdi` trigger uses curated values. The printed feature
  table still shows the heuristic's number, which disagrees with curation for 7
  of 17 proteins. Not fixed.
- **Nothing here tests titre**, and `MOD-dosage` and `MOD-upr` were never
  exercised because they abstain by construction.

## A bug found in the freeze machinery while doing this

`scripts/freeze_predictions.py` called `git()`, which does `.stdout.strip()`,
then parsed porcelain lines as `l[3:]`. Stripping removes the leading space of
the **first** line, so that one path was recorded with its first character
missing — `cripts/chassis_resolve.py`. The dirty/clean boolean was always
correct; the recorded path name was not. In a freeze manifest that means sending
an auditor to look for a file that does not exist. Fixed to `l[2:]`.
