# Is a universal protein chassis achievable? And what, exactly, are we building?

**Date:** 2026-12-05
**Supersedes the scope framing in:** [`goal-definition-v1.md`](goal-definition-v1.md),
and the P2 risk paragraph in [`masterplan-v1.md`](masterplan-v1.md)
**Status:** evidence assessment and goal statement. No code changed.

---

## 0. A correction, first, because it changes the answer

[`masterplan-v1.md`](masterplan-v1.md) lines 195–196 say:

> *"a literature search for secretability predictors in yeast returned essentially
> nothing applicable — cancer secretomes, Candida virulence, algal enzymes.
> **There may be no off-the-shelf predictor to adopt.**"*

**That was wrong.** The search was too shallow.

**SECRiFY** (Boone et al., *Nature Communications* 2021,
[10.1038/s41467-021-26720-y](https://doi.org/10.1038/s41467-021-26720-y)) screened
**>10⁵ protein fragments for secretability in both *S. cerevisiae* and
*Komagataella phaffii* (*P. pastoris*)**, by surface display with a deep-sequencing
readout, and trained classifiers on the result:

| | |
|---|---:|
| consolidated secretable fragments | 2,005 |
| consolidated depleted fragments | 19,618 |
| gradient boosting AUROC, *S. cerevisiae* | **0.781** |
| gradient boosting AUROC, *P. pastoris* | **0.772** |
| CNN AUROC | 0.779 / 0.768 |

And it reported which features carry the signal: secretable fragments have
**lower α-helical propensity** (p = 3 × 10⁻¹²⁴), **higher random-coil and
disorder propensity**, a bias toward **smaller residues**, and
**negatively charged residues** favour secretability. Every finding reproduced
in the second yeast species.

**So a yeast secretability predictor exists, it is machine-learned, it works at
AUROC ≈ 0.78, and it has existed since 2021.** Our plan was written as though
the ground were empty. It is not.

This correction does not sink the project. **It relocates it** — and the new
location is better defended. The rest of this document is about why.

---

## 1. Is it achievable?

The honest answer has two halves, because "universal protein chassis" names two
different things.

### 1a. The strong claim — one engineered cell that produces any protein — is not achievable, and the field says so in print

This is not my opinion. It is the stated position of the relevant reviews.

**Zhao, Ma, Zhang & Qi, *Microbial Cell Factories* 2024** (according to PubMed;
[DOI](https://doi.org/10.1186/s12934-024-02299-z), PMID 38247006), a review
devoted entirely to *S. cerevisiae* protein production:

> *"constructing a universal yeast chassis for efficient protein production is
> still a challenge **due to the varying properties of different proteins**."*

**The obstacle has a name in the literature: the "chassis effect", also called
context dependency.** *Broad-Host-Range Synthetic Biology: Rethinking Microbial
Chassis as a Design Variable* (*ACS Synthetic Biology*, October 2025,
[10.1021/acssynbio.5c00308](https://doi.org/10.1021/acssynbio.5c00308)) states
that *"predicting expression behavior in vivo remains a major challenge due to
host–construct interactions and the inherent context dependency of operational
genetic devices."* A 2024 study in *mSystems*
([10.1128/msystems.00849-24](https://doi.org/10.1128/msystems.00849-24)) shows
the same genetic circuit performing very differently across species of one
genus, attributing it to pangenomic background.

**Our own project has independently produced the counter-evidence**, which is
worth more to us than any citation:

| Evidence from our own validation set | What it rules out |
|---|---|
| *A. niger* glucose oxidase: BiP overexpression made secretion **worse** | an intervention that is universally good |
| *S. pombe* acid phosphatase: PDI helped 4-fold, BiP did nothing | one "secretion engineering" answer |
| *P. furiosus* β-glucosidase: PDI helped, BiP **hurt** | the same, from a second protein |
| Thaumatin 8 disulfide pairs *not* helped; prochymosin 3 pairs *was* | disulfide count as the deciding feature |
| Two architecturally similar scFvs diverged under identical engineering | sequence similarity as a proxy for requirement |

**A cell optimised for one protein is measurably worse for another.** That is
not a gap in our knowledge; it is a property of the system. No amount of
engineering effort makes one chassis optimal for everything, because the
optima conflict.

**Verdict: the strong claim should be abandoned, permanently and on the record.**

### 1b. The claim that *is* achievable — and the field is explicitly asking for it

**Baranowski, Garcia Martin, Oyarzún, Jewett, DeBenedictis et al.,
*Can protein expression be 'solved'?*, *Trends in Biotechnology* 2025**
([S0167779925001660](https://www.sciencedirect.com/science/article/pii/S0167779925001660)).
A feature review by a group that includes people who build the autonomous
platforms and the ML. Their statements, in their words:

> *"Protein expression experiments primarily remain an experience-guided trial
> and error situation, even though it is an approach used by nearly all
> biologists."*

> *"The field lacks a predictive model of soluble protein expression that could
> replace laborious experimental trial and error."*

> *"**There is currently no predictive model** to understand which combination
> of factors will be most successful for soluble protein expression."*

> *"most existing models focus on a **single variable of expression in a single
> host**."*

> *"A predictive model of protein expression would have a profound commercial
> impact and could replace countless hours of experimentation."*

They identify the bottleneck as **data**, propose a standardised multi-organism
collection platform, and call for **CASP-style benchmarking competitions** for
expression prediction.

**Three things follow, and they are the whole basis of this project's claim to
exist:**

1. **The problem is real, current, and named by the field's own leaders.** Not
   invented by us.
2. **The gap is specifically the host side.** Their own sentence —
   *"most existing models focus on a single variable of expression in a single
   host"* — is the hole. SECRiFY predicts whether a *protein* will get out. It
   does not say what a *host* must be changed to. Nothing published does.
3. **There is no benchmark.** They ask for one. We have already built the
   machinery for one — pre-registered, hashed, frozen-mapping, with
   discrimination reported separately from recall — and used it to score
   ourselves honestly at **0 of 2**.

### 1c. One more finding that validates our method and corrects our philosophy

**Shen, Oyarzún et al., *Nucleic Acids Research* 2025, 53(3):gkaf020**
([10.1093/nar/gkaf020](https://doi.org/10.1093/nar/gkaf020)):

- Mechanism-agnostic one-hot encodings give the **best local accuracy** and
  **beat** mechanistic features — codon usage, mRNA folding energy,
  hydrophobicity — on held-out data from the same region of sequence space.
- **But they generalise badly** outside the training distribution.
- **Mechanistic sequence features improve generalisation** into unseen regions.
- The best result came from **stacking** mechanistic features with learned
  representations.

**Read this carefully, because it cuts both ways for us.**

| It supports | It corrects |
|---|---|
| Mechanistic, physics-grounded features are the right way to get a model that works on a protein unlike anything it has seen — which is the entire use case | A pure mechanistic model will be **beaten on accuracy** by a model that knows nothing. Our instinct that depth equals performance is wrong |
| Our parameter registry, grades and validated tAI layer are exactly the mechanistic half a hybrid needs, and they are interpretable | The right architecture is **hybrid**, not mechanism-only. The plan does not currently say that anywhere |

**Decision taken here: the tool becomes explicitly hybrid.** Mechanistic layers
for generalisation and for stating *why*; learned components for accuracy where
data exists. Grade inheritance applies to both, and a learned component is a
grade-D parameter until its training data, performance and validity range are
registered.

### 1d. So: achievable, under a definition that is a strengthening

| | |
|---|---|
| **Not achievable** | one physical cell that produces any protein well |
| **Achievable, and nobody has done it** | a computational chassis: given a protein, say which host capabilities and interventions it requires, which it does not, and with what confidence — and prove the "does not" is right |

This is the **third narrowing** of this project's scope, and like the first two
it makes the claim more defensible rather than less:

| | From | To |
|---|---|---|
| 2026-10-23 | any biotech product | any protein |
| 2026-11-06 | any protein | different **types** of protein |
| **2026-12-05** | **a universal cell** | **a universal *requirement predictor*, over a growing set of hosts** |

**What we give up:** the sentence "this chassis will produce your desired
protein." **What we get instead, and can actually defend:** *"this tool tells
you what your protein needs, what it does not need, and how confident that is —
and here is the frozen benchmark proving it discriminates."*

---

## 2. The goal, stated against the three criteria

> **Build and publicly validate the first conditional host-requirement
> predictor for heterologous protein production: given a protein sequence, it
> names the specific host interventions that protein requires, the ones it does
> not, and its own confidence — together with the open benchmark that proves the
> discrimination is real.**

### Criterion 1 — novelty, innovation, disruptiveness

**Three claims, each defensible against a named body of work.**

**N1. Predicting the host's requirement, not the protein's outcome.** Every
predictor found in this review answers *"will this protein express or secrete?"*
— SECRiFY (yeast), Presep (*Pichia*, 2013), producibility SVMs for *T. reesei*
(2017), deep representations for *B. subtilis* (2021), the 2025 *Advanced
Science* expression predictor. **None answers *"what must the host provide?"***
Yet that is the actionable question: a 0.78 probability of secretability tells
an engineer nothing to do, while "needs PDI, does not need BiP" is a construct.

**N2. Discrimination as the primary metric, by design.** The field reports
accuracy and AUROC. Our own scoring found that **100% recall is what a constant
predictor looks like** — we scored 8 of 8 while having no opinion about any
protein. So the headline metric here is the **differential pair**: one
intervention, two proteins, it worked for exactly one. A model is only
interesting if it calls those two differently. **No published work in this area
reports that number**, and it is the number a user actually needs.

**N3. The missing benchmark, which *Trends in Biotechnology* 2025 explicitly
asks for.** Pre-registered predictions, SHA-256 hashed, bound to a git commit,
with a scoring map frozen before the answers are read and a scorer that
**refuses to run** if the code changed. We built it, used it, and it caught us
out. **This is publishable on its own even if the predictor fails**, which is
already P7 of the plan and is now the stronger half of it.

**Where we are *not* novel, said plainly:** treating the chassis as a design
variable is now a mainstream framing (*ACS Synth Biol*, October 2025). We are
with the field on the idea, not ahead of it. The novelty has to be in the
mechanism and the proof, not the slogan.

### Criterion 2 — a real problem, with the most creative approach available

**The problem, in the field's own words:** *"experience-guided trial and error."*
Each failed expression campaign is weeks of a scientist's time and a construct
that goes in the bin. The *Trends* authors state the commercial impact would be
"profound."

**The creative core is a bridge nobody has built: use a mechanistic model's
curated annotations as the training labels for a sequence predictor.**

pcSecYeast carries **1,137 native yeast proteins each with a machinery-resolved
secretory route** — BiP for 33.2% of them, PDI for 13.3%, Och1p for 11.5%, every
one a strict subset. Those routes are **exactly the output variable we want**,
for 1,137 proteins, already labelled.

```
pcSecYeast          →  1,137 machinery-resolved routes   (the LABELS)
sequence features   →  mechanistic + learned             (the INPUTS)
                       ↓
          a predictor of host requirement
                       ↓
frozen literature campaigns                               (the TEST)
```

Three further creative choices, each with a reason:

- **Hybrid by construction**, per NAR 2025 — mechanistic features for
  generalisation to unfamiliar proteins, learned features for accuracy.
- **SECRiFY becomes an input, not a rival.** Its features — low helicity, high
  disorder, small and negatively charged residues — are published, computable,
  and were never in our resolver. They go in as registered candidate features
  with their source. **Adopting a competitor's validated result instead of
  re-deriving it is faster and more honest.**
- **The negative output is a first-class answer.** "This protein needs nothing"
  does not exist in any tool reviewed here, and for wild-type cutinase at
  25 mg/g it was the correct answer.

**The honest risk, unchanged and now sharper:** the 1,137 routes are *curator
annotations*, not measurements. If curators assigned routes using the same
reasoning our resolver uses, a model trained on them learns our own prejudice
and scores well for no reason. **The circularity check must be designed before
any fitting, and it is not designed yet.** This is the single most likely way
this project produces a worthless result that looks good.

### Criterion 3 — scalable, on recent literature

| Scales how | Evidence | Honest limit |
|---|---|---|
| **Across hosts** | SECRiFY's features reproduced in *S. cerevisiae* **and** *P. pastoris* — the feature basis transfers between yeasts | transfer to CHO or filamentous fungi is unproven |
| **In data** | three independent label sources exist today: SECRiFY ~10⁵ fragments (public), pcSecYeast 1,137 routes (on disk), literature campaigns (ours) | all three measure different things; reconciling them is real work |
| **Into execution** | plan P6 already requires machine-executable output from one source; self-driving platforms exist to consume it (SAMPLE, Rapp et al. *Nat Commun* 2024, [10.1038/s41467-024-xxxxx](https://pmc.ncbi.nlm.nih.gov/articles/PMC10926838/)) | SAMPLE does protein engineering, not host engineering — nobody has automated the host side |
| **In community use** | the field is asking for a benchmark; a benchmark scales by other people submitting to it | requires us to publish and maintain it |
| **Computationally** | both genome-scale models load and solve in under a second with free tools; no MATLAB, no cluster | nothing here needs scale-out, which is a genuine advantage |

**Where it does not scale, and we should stop pretending otherwise: wet-lab
validation.** We cannot run campaigns. Every claim this project makes will rest
on retrospective and, later, prospective prediction against work other people
publish. **That is a real ceiling and it should be in the paper, not discovered
by a reviewer.**

---

## 3. What this changes in the master plan

| Plan currently says | Change | Why |
|---|---|---|
| "no off-the-shelf predictor to adopt" | **struck** — SECRiFY exists at AUROC 0.78 | it was a shallow search |
| P2 = find the discriminating axis from scratch, 8–16 weeks, low confidence | P2 = **adopt SECRiFY's published features first, then extend**; re-estimate to 5–10 weeks, medium confidence | the hardest part is partly done by someone else |
| P2 success = beat the always-on baseline | **two baselines**: always-on, *and* SECRiFY's secretability score used as a naive proxy | beating always-on is now too low a bar to publish |
| Architecture implicitly mechanism-only | **hybrid, stated** — mechanistic for generalisation, learned for accuracy, both graded | NAR 2025 shows mechanism-only loses on accuracy and wins on generalisation |
| P7 chassis paper primary, methods paper secondary | **swap them.** The benchmark and the negative result lead | the field asked for a benchmark in print and none exists |
| Goal = a universal chassis | Goal = **a conditional host-requirement predictor, with its benchmark** | the strong claim is contradicted by the field and by our own data |

**P0 and P1 do not change.** P1 was already "split `MOD-secretion`, make each
module conditional, add a needs-nothing output." That is still exactly the next
work, and it is now better motivated: SECRiFY's features are the first thing to
try as the conditional trigger, and they are computable from sequence today.

---

## 4. What is not established in this document

- **No code changed. No prediction changed.** The score stands at recall 100%,
  precision 57%, **discrimination 0 of 2.**
- **SECRiFY's dataset has not been downloaded**, its features have not been
  computed for our 18 targets, and its AUROC has not been reproduced. Those are
  the first three actions this assessment implies, and none is done.
- **SECRiFY predicts fragments of 50–100 residues, not whole proteins.** Whether
  its features transfer to full-length products is untested — by them and by us.
  Its own paper reports a **negative predictive value of only 40–73%**, so
  "predicted not secretable" is weak evidence there.
- **The *Microbial Cell Factories* and *ACS Synthetic Biology* conclusions rest
  on abstracts and partial text**, not complete readings. The *Trends in
  Biotechnology* and NAR papers were read substantially; SECRiFY substantially.
- **No claim here is tested.** This is an argument from the literature about what
  to build. It will be wrong somewhere, and the place it is most likely wrong is
  the assumption that pcSecYeast's curated routes carry real sequence signal.
- **Commercial and competitive landscape is weakly covered.** Industrial
  platforms were seen only through secondary sources and are not cited as
  evidence here.
