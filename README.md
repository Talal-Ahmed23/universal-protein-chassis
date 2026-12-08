# UCP-1 / HostMatch — a conditional host-requirement predictor for yeast

**Give it a protein sequence; it reports what a yeast cell would need to be
given in order to make it.** Not a cell — a tool that specifies what a cell must
provide.

**Current honest status, as of 2026-12-06: the tool does not yet work.** On 6
differential protein pairs — the same intervention applied to two proteins with
opposite published outcomes — it tells **0 of 6** apart. It is being developed in
the open, with every failed attempt kept in the record.

**Nothing here has been built in a laboratory.** Every engineered part is a
proposal carrying published precedent, not a validated construct, and every
claim rests on predicting experiments other people published.

---

## The one number that matters

| Measure | Latest (v3, 31 rows, 6 pairs) | What it means |
|---|---|---|
| Recall | 13 of 14 = 93% | of interventions the tool *can* express, did it name them. **Near-meaningless**: it proposes three interventions for every secreted protein, so naming the right one is close to guaranteed |
| Precision | 13 of 22 = 59% | when it proposed something, was it needed. Computed only on rows where authors applied a change and reported it failing |
| **Discrimination** | **0 of 6** | **did it tell two proteins apart. This is the only measure that distinguishes the tool from a constant** |

Three scored attempts, newest first: [`reports/09-score-v3.md`](reports/09-score-v3.md),
[`reports/07-retrospective-score-v2.md`](reports/07-retrospective-score-v2.md),
[`reports/05-retrospective-score.md`](reports/05-retrospective-score.md).

**v2 briefly scored 1 of 2 and that result is withdrawn** — it rested on a rule
whose stated mechanism turned out to be false. See
[`reports/08-frozen-rule-tested-and-failed.md`](reports/08-frozen-rule-tested-and-failed.md).

## Why it fails, in one paragraph

Every feature the tool computes is a **whole-protein average or count** — mean
hydropathy, cysteine count, sequon count, length. Chaperone recognition is
**local**: BiP binds a stretch of about seven residues. Averaging over a
400-residue protein destroys that signal. Three independent results point the
same way: disulfide count does not separate the pairs (thaumatin has 8 and was
not helped, prochymosin has 3 and was); composition features from a
100,000-fragment screen agreed across our pairs at exactly the chance rate; and
a 2025 study found two single-chain antibodies at 63% identity and 0.47 Å RMSD
responding to *different* interventions. **Global similarity does not predict
host requirements.** Full diagnosis in
[`protocol/why-it-does-not-discriminate-v1.md`](protocol/why-it-does-not-discriminate-v1.md).

**The first proposed fix has been tried and is closed.** The published BiP Score
matrix was obtained on 2026-12-08, transcribed from the source paper's Figure 4,
checked against 20 statements the paper's own prose makes about it, registered as
`PRM-bip-score-matrix` (grade C) and implemented on mature chains. **It does not
beat protein length**, which separates both available pairs perfectly and
contains no biology.
[`reports/11-bip-score-obtained-and-refuted.md`](reports/11-bip-score-obtained-and-refuted.md),
and the blocked stage at [`reports/10`](reports/10-bip-motif-tested-and-failed.md).

That is a stronger result than it looks: a real, experimentally-calibrated
binding-site predictor does not predict the outcome, because **"can BiP bind
this?" is not the question the published data answers.**

---

## What actually runs today

```bash
# Resolve a protein: capabilities, modules, and one verdict per intervention
python -I scripts/chassis_resolve.py --fasta data/uniprot/P01584.fasta

# Curated per-protein annotations, with a three-state evidence label
python -I scripts/annotations.py

# Provenance audit: every number the tool uses, graded A-D by where it came from
python -I scripts/params.py --audit

# Investigations: do published features separate our differential pairs?
python -I scripts/secrify_features.py       # composition features - no
python -I scripts/bip_motif.py              # coarse BiP motif - no
python -I scripts/bip_score.py              # the published BiP Score - no, it is length

# Theory-stack layer 1c: codon adaptiveness from the yeast tRNA gene pool
python -I scripts/elongation.py
python -I scripts/validate_elongation.py      # against published ribosome profiling

# Freeze predictions before reading any answer, then score them
python -I scripts/freeze_predictions.py --v3
python -I scripts/score_validation.py --v3    # refuses to run if the freeze broke

# The two published cell models, loaded in Python with no MATLAB
python -I scripts/pcsec.py
python -I scripts/p0_inventory.py
```

No dependencies beyond the Python standard library, except `scipy` for reading
the two published `.mat` models.

## What this is not

- **It does not predict titre, yield, or whether expression will succeed.**
- **It cannot tell two proteins apart.** 0 of 6 differential pairs. Three of its
  six interventions are triggered by the single fact that the product is
  secreted, which is true of every protein tested.
- **No engineered module has a measured proteome cost** — 5 of 5 unmeasured — so
  the proteome budget constraint is recorded and cannot be checked against any
  resolved configuration.
- **Signal-peptide and transmembrane calls are hydropathy heuristics**, labelled
  as such in every run. Real answers need SignalP and DeepTMHMM.
- **One of eight theory-stack layers is built and externally validated.** One is
  built and fails its own validation gate. Six are not built, and one of those
  six cannot be built — the field has no model of yeast translation initiation.
- **Seven defects are open and listed**, including one mapping error that is
  inside the current score. See
  [`protocol/known-defects-v1.md`](protocol/known-defects-v1.md).

## Corrections on the record

This project keeps its reversals rather than editing them away. The larger ones:

| Claim once made here | What replaced it |
|---|---|
| "A universal chassis that can produce any protein" | Abandoned. The literature contradicts it and so did six collected campaign results. The goal is now a *predictor of what a given protein needs* — [`protocol/achievability-and-goal-v2.md`](protocol/achievability-and-goal-v2.md) |
| "MATLAB access is the open blocker" | **False.** Both published models load and solve in Python in under a second. Recorded across three documents and never checked, for weeks |
| "No off-the-shelf secretability predictor exists for yeast" | **False.** SECRiFY (2021) screened >10⁵ fragments and reaches AUROC 0.78 |
| "A disulfide isomerase cannot help a protein with no disulfides" | **False, and known false since 1995.** PDI has a disulfide-independent chaperone activity. This one produced a confident wrong recommendation on real data |
| "MOD-glycan and MOD-sugarnt are the only modules that discriminate" | They discriminate on a therapeutic/enzyme label this project assigns from the protein's origin species, not on a property of the protein |

## How the project defends itself against itself

| Mechanism | What it enforces |
|---|---|
| [`params/parameters-v1.json`](params/parameters-v1.json) + `scripts/params.py` | every number registered with organism, source and a grade A–D. The loader **raises** on an unregistered number. Currently 26 parameters: **A 1, B 11, C 8, D 6** |
| `scripts/freeze_predictions.py` | predictions hashed and bound to a git commit before any answer is read |
| `scripts/score_validation.py` | **refuses to score** if any file naming the tool changed since the freeze. It has fired twice, correctly, against the author |
| [`validation/mapping-v3.tsv`](validation/mapping-v3.tsv) | which published action counts as which intervention, frozen before scoring, so near-misses cannot be argued into hits |
| [`protocol/known-defects-v1.md`](protocol/known-defects-v1.md) | open defects with the reason each is still open |

**The gap this does not cover**, found on 2026-12-06: the registry catches
unsourced *numbers* and has no slot for unsourced *mechanisms*. A mechanism
asserted from memory is the same object as an invented number, and nothing
stopped one from being built on.

---

## Layout

| Path | What is in it |
|---|---|
| `chassis/chassis-v1.json` | **The chassis object.** 22 capabilities, 5 engineered modules, 4 global constraints, and its own statement of what it cannot do |
| `chassis/interventions-v1.json` | The five interventions, each with its trigger and what that trigger can and cannot answer. Contains one **retracted** trigger, kept visible |
| `scripts/chassis_resolve.py` | Resolves a protein against the chassis |
| `scripts/interventions.py` | One verdict per intervention: may_help / do_not_recommend / cannot_say |
| `scripts/annotations.py` | Curated UniProt features, with a has / known-absent / **unknown** evidence label |
| `validation/` | **The retrospective test.** 31 rows, 6 differential pairs, frozen predictions, hash manifest, frozen mapping |
| `validation/candidates-v2.md` | Search log for new pairs: what was found, what was used, and what was rejected and why |
| `protocol/` | The reasoning, one document per question, each ending in what it does not know |
| `docs/PROJECT-STORY.md` | Durable record: 29 checkpoints, every decision and reversal, newest first |
| `reports/` | Closed-out investigations, including every score |
| `sim/chassis-sim.html`, `sim/chassis-3d.html` | Interactive simulation and a live 3D cell |

## External models — downloaded, loaded and queried

- [pcSecYeast](https://github.com/SysBioChalmers/pcSecYeast) —
  proteome-constrained secretory genome-scale model of *S. cerevisiae*, GPL-3.0.
  **Loads in Python via `scipy.io.loadmat`; no MATLAB required.** Supplies 1,137
  native proteins with machinery-resolved secretory routes.
- [ecYeastGEM / GECKO](https://github.com/SysBioChalmers/ecModels) —
  enzyme-constrained yeast model. kcat coverage measured at 84.3%; **provenance
  absent from the shipped file**, so layer 4 would proceed at grade C.

Neither is redistributed here. pcSecYeast is GPL-3.0, so copying its code in
would change what this repository can be licensed under.

## License

MIT — see [LICENSE](LICENSE).

## How this project is written up

Every claim carries the quote behind it. Every document ends with a section
saying what is not done and not verified. Where a later finding undercut an
earlier conclusion, both are kept and the reversal is recorded.
