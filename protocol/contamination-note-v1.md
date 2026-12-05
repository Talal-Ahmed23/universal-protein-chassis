# Contamination note: MOD-pdi's trigger was written by an author who had seen the answers

**Date:** 2026-12-05
**Applies to:** `chassis/interventions-v1.json`, the `MOD-pdi` trigger, and any
score produced from it.

## What happened

`validation/freeze-v1.json` exists so that predictions cannot be adjusted after
the answers are read. That protection covers the v1 predictions and it held.

It does not cover **me**. In this session I ran `scripts/secrify_features.py`,
which reads `validation/answers-v1.tsv` and prints every outcome. I then wrote
the `MOD-pdi` trigger. **I knew, at the moment of writing it, that interleukin-1
beta was the protein PDI failed on.**

## Why the trigger is still defensible

The rule is: a protein disulfide isomerase cannot help a protein that forms no
disulfide bonds. **That is enzymology.** It needed no data to derive, it has one
possible direction, and it would read identically if written before any outcome
was known.

Two further facts support that reading:

- The rule **abstains** on 2 of 17 proteins rather than guessing, including one
  (`P08091`) where guessing would have scored a hit. A rule shaped to the answers
  would not leave a free hit on the table.
- The evidence sub-rule — that an absent annotation means "none" only for a
  reviewed entry with an experimental structure — was added because it made the
  rule **abstain on `Q51723`, where a confident answer would have been wrong.**
  That correction cost accuracy on paper and was made anyway.

## Why that is not enough

**A rule being defensible is not the same as a test being clean.** I cannot
prove I would have written the evidence sub-rule without having seen that
`Q51723` was helped. The sub-rule is exactly the kind of refinement that
hindsight produces.

So the honest statement is:

> The re-score measures whether this trigger is **consistent** with the published
> outcomes. It does **not** measure whether the trigger **predicts** them.

## What would make it a real test

**Held-out differential pairs.** Pairs extracted after the rule is frozen, by
mining campaigns this project has not read. That is P1.5 in
`protocol/masterplan-v1.md`, and it is now the gating step for being able to
claim anything about this rule rather than merely to report it.

Until then, any mention of a discrimination score above 0 must carry this note
with it. A number reported without it would overstate what was done.
