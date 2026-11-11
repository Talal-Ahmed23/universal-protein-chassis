# Data inventory v1 — P0 of the master plan, answered

**Phase:** P0 of [`protocol/masterplan-v1.md`](masterplan-v1.md)
**Date:** 2026-11-11
**Reproduce every number here:**

```bash
python -I scripts/pcsec_cost.py && python -I scripts/proteome_absolute.py && python -I scripts/p0_inventory.py
```

---

## Why this phase existed

The plan put P0 first for one reason, recorded in the plan itself:

> *"This project has already burned weeks on an input nobody checked: MATLAB
> was recorded across three documents as the central obstacle, and was never
> required. The cheapest possible insurance is to download every dataset this
> plan depends on **before** planning around it."*

And it recorded its expectation in advance, so the result could not be
flattered afterwards:

> *"two or three planned inputs will turn out not to exist in usable form. That
> is the point of doing this first."*

**That expectation was close to right. One of seven is absent, one is present
but unusable for the purpose the plan had in mind, and one turned out to be
more useful than the plan assumed.**

---

## The verdict table

`BOUND` keeps the meaning it has in [`data-sources-v1.md`](data-sources-v1.md):
the data is in this repository and has been read by a script. `ABSENT` means
checked and not available. `BOUND, DOES NOT ANSWER` is a status the plan did
not anticipate and that this phase had to invent: the file is here, it loads,
and it does not contain what the plan wanted from it.

| # | Input | Needed for | Status | Coverage, as a number |
|---|---|---|---|---|
| P0.1 | pcSecYeast per-protein secretory route | P1.2 conditional triggers | **BOUND** | 1,137 proteins routed; Kar2p 378 (33.2%), Pdi1p 151 (13.3%) |
| P0.1b | pcSecYeast per-protein proteome **cost** in mass | P3 module costs | **ABSENT** | no protein-pool reaction exists in that file under any name |
| P0.2 | Yeast absolute proteome, molecules/cell | P3 growth-law sectors | **BOUND** | 5,704 proteins, 94.0% of them with a measured spread |
| P0.3 | `kcat` coverage for yeast | P3 layer 4 | **BOUND, PROVENANCE ABSENT** | 968 of 1,148 model genes (84.3%); 4,261 values; 0 traceable to a yeast measurement from the shipped file |
| P0.4 | GECKO / ecYeast runs without MATLAB | P3 layer 4 | **BOUND** | both models solve in 0.4 s with free tools |
| P0.5 | TF binding **energies** for yeast | P4 layer 1a | **ABSENT** | ~3 of ~200 transcription factors have measured absolute affinities |
| P0.6 | tRNA modification table | 1c refinement | **BOUND** | 77 yeast tRNAs; 23 (30%) carry a modified wobble base |
| — | Ribo-seq codon dwell times | 1c validation | **BOUND** (earlier) | 58 of 61 sense codons, [`data/gardin/`](../data/gardin) |
| — | SGD per-protein physicochemical properties | **P2 candidate features** | **BOUND** (unplanned) | 6,724 ORFs with MW, pI, GRAVY, aromaticity, instability index |

**Six bound, two absent, one bound-but-silent.** Against
[`data-sources-v1.md`](data-sources-v1.md), where the count was 6 bound out of
about 17 named, this phase moves it to **11 bound**.

---

## P0.1 — pcSecYeast per-protein routes: BOUND, and the follow-up is the interesting half

Reported in full in the previous checkpoint. The model carries a
machinery-resolved secretory route for **1,137 native proteins**, and every
watched complex is a strict subset: BiP 33.2%, PDI 13.3%, Och1p 11.5%.

The honest caveat recorded at the time was that **a heterologous protein has no
entry**, and that how its route would be assigned is the real P1.2 problem.

**That caveat has now been chased, and the answer is not the convenient one.**
pcSecYeast does contain a generic protein — `dummyER`, with 47 reactions, plus
a cytosolic `dummy` with 2. So the model does have a fallback for a protein it
knows nothing about. **The fallback requires all 35 machinery complexes,
including BiP, PDI, OST and Och1p.**

> The published model's answer for an unknown protein is the same answer our
> chassis gives: it needs everything.

So:

| | |
|---|---|
| What we hoped pcSecYeast would supply | a rule for assigning a route to a foreign protein |
| What it actually supplies | 1,137 **labelled examples** of what a route looks like |

**That is a training set for P2, not a shortcut past it.** The plan's estimate
that P2 is the dominant research risk survives this check.

**It does, however, improve P2's starting position materially.** The plan
budgeted 8–16 weeks of literature mining to reach 200 intervention-outcome
rows. There are 1,137 curator-assigned routes already on disk. They are
annotations rather than measurements, so they cannot replace the literature
test set — but as the set on which to *find* the discriminating axis, with the
frozen literature set held back to test it, they are a far better start than
200 rows.

### P0.1b — the cost half is absent, and that trips a kill criterion

No protein-pool reaction exists in `pcSecYeast.mat`. Searched for `pool`,
`prot_`, and `protein` across reaction IDs, metabolite IDs and metabolite
names: zero hits for the first two, and the `protein`-named metabolites are all
ordinary metabolic species such as `lipoylprotein [mitochondrion]`.

The plan's kill criterion was written in advance:

> *"Module costs **cannot be extracted** from pcSecYeast → the proteome
> constraint stays untestable. Say so in the chassis object and drop the budget
> claim rather than keep a decorative one."*

**It is not quite that bad, because P0.4 found the budget somewhere else** —
see below. But the per-module secretory cost specifically, which is what every
`cost_status: "not measured"` field in the chassis object is waiting for, is
not available from this file.

---

## P0.2 — Absolute proteome: BOUND, and it is the project's first grade-A-eligible source

**Source:** Ho B, Baryshnikova A, Brown GW, *Cell Systems* 2018;6(2):192–205,
[10.1016/j.cels.2017.12.004](https://doi.org/10.1016/j.cels.2017.12.004),
PMID 29361465. Supplementary Table S3.

**In the repo:** [`data/processed/proteome-absolute-ho2018.tsv`](../data/processed/proteome-absolute-ho2018.tsv),
written by [`scripts/proteome_absolute.py`](../scripts/proteome_absolute.py).
Opening it you would see one row per yeast ORF with its mean and median
abundance in molecules per cell and a coefficient of variation.

| | |
|---|---:|
| proteins with a mean abundance | **5,704** |
| total protein molecules per cell | **6.61 × 10⁷** |
| abundance range, lowest to highest | **4.7 × 10⁵ fold** |
| proteins with a measured spread | **5,360 of 5,704 (94.0%)** |
| median spread across published studies | **64%** |
| proteins whose spread exceeds 100% | **969 of 5,360 (18.1%)** |

**Why this source and not PaxDb.** PaxDb's yeast set is also bound
([`data/proteome/paxdb-4932-integrated.txt`](../data/proteome), 6,354 proteins)
and has slightly better coverage, but it reports parts per million with **no
spread**. The registry's grade A requires "measured in *S. cerevisiae*, primary
publication identified, uncertainty or spread stated." Ho et al. is the only
yeast abundance source found that satisfies the third clause.

**The caveat, stated with the result:** the coefficient of variation is the
disagreement *between 21 published studies*, not an instrument precision. The
authors' own paper reports that tagging and mass-spectrometry methods disagree
systematically. A median spread of 64% means the yeast proteome is less
precisely known than a single published table suggests.

**What it does not give:** mass fractions (these are molecule counts), and
proteome *sectors*, which is what P3 actually needs for layer 2. Sector
assignment is additional work on top of this table and is not done.

**One number worth keeping in view:** the ten most abundant proteins are
**22.6% of all protein molecules in the cell**. A heterologous product aiming at
a large proteome share is competing against that, not against empty space.

---

## P0.3 — `kcat` coverage: high, and the provenance is not in the file

**Source:** `ecYeastGEM`, from the SysBioChalmers `ecModels` repository, in
[`data/ecmodels/`](../data/ecmodels). GECKO 2 format.

| | |
|---|---:|
| enzymes carrying a `kcat` constraint | **968** |
| enzyme–reaction `kcat` values | **4,261** |
| coverage of the model's 1,148 genes | **84.3%** |
| median `kcat` | **33.7 /s** |

**The kill criterion was `kcat` coverage below ~50% → keep layer 4 qualitative.
Coverage is 84.3%, so layer 4 is not killed on that test.** The median of
33.7/s also sits where the measured enzyme-turnover median sits, which is a
genuine sanity check.

**But the plan asked the wrong question, and P0 is where that gets found.**
Coverage is not evidence. Three things the file itself says:

1. **Provenance is absent.** Only **85 of 8,143** reactions (1.0%) carry an EC
   code in the shipped file. Nothing records which organism or publication each
   `kcat` came from. Under this project's registry every one of the 4,261
   values is therefore **grade C at best** — a constant from a published model
   whose applicability to yeast has not been checked.

2. **The reference table GECKO matches against is mostly other organisms.**
   [`data/brenda/max_KCAT.txt`](../data/brenda) holds 3,019 EC codes, of which
   **182 (6.0%)** have a *S. cerevisiae* entry. Cross-species matching is
   GECKO's documented design, not a defect — but it means a yeast ecModel is
   largely built from non-yeast enzymology.

3. **Five values were altered by hand to make the model fit growth data**, and
   the model ships the log:
   [`ecYeastGEM_kcatModifications.txt`](../data/ecmodels). Source organisms:
   *Bos taurus*, *E. coli* ×2, *Salmonella*, *S. aureus*. **None from yeast.**
   One, P48445, was raised from **1.23 to 450,000 — a 366,000-fold change.**
   Those five are fitted parameters, which this project grades **D**.

4. **Two values exceed 10⁶ /s**, faster than any measured enzyme.

**Consequence for the plan:** layer 4 survives, but it cannot claim a measured
basis. It will carry grade C throughout, and by grade inheritance so will
anything composed from it.

---

## P0.4 — GECKO without MATLAB: BOUND, and it found the budget the chassis was missing

**Both models load with `scipy.io.loadmat` and solve with HiGHS through
`scipy.optimize.linprog`, in 0.4 seconds. No MATLAB, no RAVEN, no COBRA.**

| model | size | predicted growth |
|---|---|---:|
| `ecYeastGEM.mat` | 4,179 × 8,143 | 0.0880 /h |
| `ecYeastGEM_batch.mat` | 4,180 × 8,144 | **0.3768 /h** |

Measured maximum growth of *S. cerevisiae* on glucose is about 0.40 /h, so the
batch model lands in the right place. **That is a sanity check and not a
validation** — the model was calibrated against growth data, so agreeing with
growth data is expected.

### The find inside this check

`ecYeastGEM_batch.mat` contains a metabolite called `prot_pool` and a reaction
`prot_pool_exchange` with an upper bound of **0.10372 g enzyme per gram dry
weight**.

**That is a proteome budget, implemented and solvable, which is the thing the
chassis has been asserting with a single literature number.** And it is a
*different quantity* from what the chassis holds:

| | `PRM-phimax-scer` | `prot_pool_exchange` |
|---|---|---|
| value | 0.40 | 0.10372 |
| units | fraction of **total cell protein** | g enzyme / **g dry weight** |
| what it bounds | heterologous protein before growth stops | all metabolic enzyme mass |
| grade | B (quote recorded, paper not identified) | B (named model, derived from measured parameters) |

**These are not comparable and must not be conflated.** The chassis's 40%
ceiling is about how much foreign protein a cell tolerates; `prot_pool` is
about how much of the cell is metabolic enzyme. Registering both, with the
units written out, is the guard against a future turn treating one as the
other.

**What this unblocks:** P3's layer-4 work, and a route to testing the proteome
constraint that does not depend on the pcSecYeast cost extraction that P0.1b
found absent.

---

## P0.5 — TF binding energies: ABSENT, as predicted

The plan wrote this row as **"expected to fail. PWMs are frequency models, not
energies"** — and the project's own troubleshooting rule says a conclusion that
blocks work gets checked against the primary sources rather than assumed. It
was checked.

**What exists for yeast transcription factors:**

| resource | what it holds | is it an energy? |
|---|---|---|
| YeTFaSCo | position frequency / weight matrices, near-complete coverage | **no** |
| ScerTF | benchmarked PWMs | **no** |
| YEASTRACT | documented regulator–target associations | **no** |
| Protein-binding microarrays | relative binding scores | **no** — relative, unitless |
| k-MITOMI (Geertz, Shore & Maerkl, *PNAS* 2012, [10.1073/pnas.1206011109](https://doi.org/10.1073/pnas.1206011109)) | **absolute association and dissociation constants** | **yes** — for **Tye7p, Yox1p and Tbf1p** |

**Three of roughly two hundred yeast transcription factors.**

A position weight matrix can be converted to a pseudo-energy by taking
logarithms of base frequencies, and that conversion is common in the
literature. **It is not a measurement.** It assumes the observed sequence
frequencies reflect binding energies at equilibrium under selection, which is a
model, with no measured constant in it. Under the five gates in
[`layer-architecture-v1.md`](layer-architecture-v1.md) such a layer would fail
gate 2 (registered parameters) and gate 3 (declared unit).

**Decision, recorded:** layer 1a is not built. It joins layer 1b as a declared
gap rather than being built on converted PWMs. **This is the second permanent
hole in the stack, and both are at the genomic level the owner asked for depth
at.** Saying so is better than shipping a transcription layer whose energies
were invented by taking a logarithm.

---

## P0.6 — tRNA modifications: BOUND, and it found a defect in our own validated layer

**Source:** MODOMICS, `genesilico.pl/modomics`, in
[`data/modomics/modomics-scerevisiae-trna.json`](../data/modomics).
**77 yeast cytoplasmic tRNAs with a recorded anticodon, 41 distinct.**

Position 34 of a tRNA is the wobble base — the one that decides how many codons
that tRNA can read.

| wobble base at position 34 | count |
|---|---:|
| unmodified A, C, G or U | 54 of 77 |
| **a modified base** | **23 of 77 (30%)** |
| of which plain inosine (I) | 3 |
| recorded as unmodified A | 7 |

### Why this is a problem for `scripts/elongation.py`

Our tAI layer — the **one layer in the stack with external validation**,
ρ = −0.62 against measured per-codon decoding speed — applies the inosine
penalties s(I:C), s(I:A) and s(I:U) **wherever the tRNA gene encodes A at
position 34.** That is the standard tAI assumption and it is what dos Reis et
al. did.

**MODOMICS records 7 yeast tRNAs with plain A at position 34 and only 3 with
inosine.** So the assumption is not uniformly true in this table.

**This is a candidate explanation for the layer's known failure.** The layer
orders codons well and gets magnitudes badly wrong — predicted spread 27,000×
against a measured 2.7×. Treating every A34 as inosine inflates the number of
codons a tRNA is credited with reading, which is exactly the kind of error that
would distort magnitudes while leaving the ordering roughly intact.

**Not done, and not assumed:** nothing in `elongation.py` has been changed.
Whether using the recorded bases improves agreement with the Gardin ribo-seq
data is a **test**, and the test has not been run. It is now the most specific
open improvement in the whole stack, which is why it is written down here
rather than left as an intention.

---

## Unplanned find: a feature table for P2

[`data/sgd/protein_properties.tab`](../data/sgd) — **6,724 yeast ORFs** with
molecular weight, isoelectric point, GRAVY hydropathy, aromaticity,
instability index, aliphatic index, codon adaptation index and full amino-acid
composition, from SGD.

**Two of the candidate discriminating features the plan named for P2 —
isoelectric point and hydrophobicity — are in this file already, computed by a
curated source rather than by our own grade-D heuristics.** That is directly
relevant to replacing the six grade-D thresholds in `chassis_resolve.py`.

It was not on the plan's P0 list. It was picked up while fetching something
else, and it is recorded here so it is not re-discovered later.

---

## What this phase changes in the plan

| Plan said | P0 found | Change |
|---|---|---|
| extract per-protein secretory cost from pcSecYeast (P3) | no protein pool in that file | **the cost route moves to `ecYeastGEM_batch`'s `prot_pool`**, which is a different and narrower quantity; per-module secretory cost stays unmeasured |
| `kcat` coverage might be below 50% and kill layer 4 | 84.3% coverage | layer 4 proceeds, **carrying grade C permanently**; the risk was provenance, not coverage |
| build layer 1a if binding energies exist | 3 of ~200 TFs | **layer 1a is not built.** Second declared permanent gap |
| P2 needs 200+ literature rows before an axis can be sought | 1,137 curator-assigned routes already on disk | **P2 can start on model-derived labels** with the literature set held back as the test |
| tRNA modification data as an optional 1c refinement | 30% of wobble bases are modified | **promoted from optional to the most specific open fix in the stack** |

---

## What is not done, and not verified

- **No parameter in the chassis has changed yet.** This phase downloaded,
  loaded, counted and registered. The resolver, the chassis object and the
  validation score are all exactly as they were.
- **The absolute proteome is not converted to sectors**, which is what layer 2
  actually needs. The table is bound; the use of it is not built.
- **`prot_pool` has not been connected to anything.** It solves. No layer reads
  it.
- **The tAI wobble assumption has not been retested.** The defect is identified,
  not fixed, and whether fixing it helps is unknown.
- **PaxDb is bound but unused**, kept only as the cross-check on Ho et al. that
  has not been run.
- **No full-text reading was done for P0.5.** The verdict rests on abstracts,
  database documentation and one primary paper. If a yeast binding-energy
  compendium exists and is poorly indexed, this phase would have missed it.
- **The 1,137 pcSecYeast routes are curator annotations**, not measurements. If
  the curators assigned routes by the same reasoning our chassis uses, training
  on them would teach the tool its own prejudice. **That has to be checked
  before P2 trusts them**, and the check is not designed yet.
