# Report 12 — pcSecYeast feasibility audit (Task 01)

**Date:** 2026-12-22
**Repository state at audit:** branch `main`, HEAD `cb76d7d`, working tree clean,
level with `origin/main`.
**Type:** audit only. **No source code, validation data, mapping or intervention
rule was modified, and no prediction was generated.**

**Subject:** whether pcSecYeast can provide a scientifically defensible
foundation for predicting protein-specific secretory bottlenecks and
prioritising host-side interventions.

**Primary source:** Li F, Chen Y, Qi Q, Wang Y, Yuan L, Huang M, Elsemman IE,
Feizi A, Kerkhoven EJ, Nielsen J. *Improving recombinant protein production by
yeast through genome-scale modeling using proteome constraints.* Nat Commun
2022;13:2969.
[doi:10.1038/s41467-022-30689-7](https://doi.org/10.1038/s41467-022-30689-7),
PMID 35624178, PMCID PMC9142503. Full text retrieved via PubMed Central.
Model repository: `github.com/SysBioChalmers/pcSecYeast`.

---

## 0. Audit limitation, stated before any conclusion

**Python was unavailable in the session in which this audit was written.** The
`WindowsApps` entry is a stub and no interpreter was found in any standard
location. `scripts/pcsec.py` and `scripts/pcsec_cost.py` therefore **could not
be re-executed**.

Consequence: every figure attributed to those scripts in this report is **cited
from the project's own prior records, not re-verified today**. Each such number
is marked **[RECORDED, NOT RE-RUN]**. Conclusions drawn from the publication and
from reading source code are unaffected.

---

## 1. Executive verdict

**Answer to the final question: C — partially feasible.** Bottleneck estimation
may be possible; intervention-effect prediction is not currently supported.

Three findings drive that verdict, and two of them **correct beliefs this
project had already recorded as settled**:

1. **CORRECTION, ESTABLISHED.** The project recorded that pcSecYeast supplies
   "no rule for assigning a route to a foreign protein, only 1,137 labelled
   examples" (`protocol/data-inventory-v1.md`). **That is wrong.** The model has
   an explicit rule: 72 template reactions instantiated from a protein's PTM
   profile and sequence. The authors used it to add eight recombinant proteins.
   The missing input is not a rule — it is the **PTM profile**, which must be
   supplied.
2. **CORRECTION, ESTABLISHED.** The 1,137 route assignments are **not
   independent per-protein expert curation.** They are template expansions of a
   Protein-Specific Information Matrix downloaded from UniProt and SGD. This
   makes the circularity risk **worse and more specific** than the project
   recorded, not better.
3. **ESTABLISHED.** The authors' own experimental validation covers **one
   protein** (α-amylase) and roughly **6 of 14 individually tested targets**.
   They predict ~117 targets per protein with **41 shared by all eight**
   proteins tested. **No published result demonstrates that the model
   distinguishes which intervention helps protein A but not protein B** — which
   is precisely and only what HostMatch needs.

**The single most important unresolved uncertainty:** whether a pcSecYeast
bottleneck ranking *differs between two proteins in the direction their
published outcomes differ*. Nobody has tested this, the authors included. It is
testable against the existing frozen 6 differential pairs without modifying
them, and it is the recommended next milestone (§10).

---

## 2. Actual HostMatch implementation architecture

Three files touch pcSecYeast. **None of them is wired into the tool that makes
predictions.**

| File | What it does | Wired into the predictor? |
|---|---|---|
| `scripts/pcsec.py` (158 lines) | Downloads `pcSecYeast.mat`, loads it with `scipy.io.loadmat`, solves FBA with HiGHS, searches reactions by name | **No** |
| `scripts/pcsec_cost.py` (234 lines) | Parses reaction-name suffixes to derive per-protein machinery routes; reports which complexes are used by a strict subset | **No** |
| `scripts/p0_inventory.py` | Reports P0 input binding status | **No** |

**ESTABLISHED: the prediction path contains no pcSecYeast.** `scripts/chassis_resolve.py`
and `scripts/interventions.py` — the files actually named in
`validation/freeze-v3.json` — do not import any of the three. The 0-of-6
discrimination result in `reports/09-score-v3.md` was produced **without** the
model. pcSecYeast is at present an investigated resource, not a component.

### How the "1,137 route assignments" are actually obtained

`scripts/pcsec_cost.py:92-100,130-140`. They are **not read from an annotation
table**. They are derived by **string-parsing reaction identifiers** in the
`.mat` file:

```
YAL023C_Post_translation_PSTA_sec_BIP_NEFS_complex
YAL023C_misfold_ERAD_sec_Kar2p_complex
YAL023C_ERAD4A_sec_Mnl1p_Pdi1p_complex
```

The gene is matched against the model's declared gene list
(`gene_of()`, lines 92-103) and machinery is extracted with the regex
`_sec_([A-Za-z0-9_]+?)_complex` (line 135).

**This matters: HostMatch's "routes" are an inference about the model's naming
convention, not a dataset the authors published as such.** The audit brief's
restriction — *do not assume the original model and our extracted annotations
are equivalent* — is well placed. They are related by a parsing step this
project wrote and has not validated against the authors' own route tables.

**[RECORDED, NOT RE-RUN]** Derived figures, from
`protocol/data-inventory-v1.md`: 1,137 proteins with their own secretory
reactions; Kar2p/BiP 33.2%; Pdi1p 13.3%; Och1p 11.5%; every watched complex a
strict subset. **These were not re-verified today.**

---

## 3. pcSecYeast capability assessment

### A. Biological processes explicitly represented — ESTABLISHED

Twelve processes, formulated into **72 template reactions** (paper, Methods):
translation; translocation; ER N-glycosylation; disulfide bond formation; ER
O-glycosylation; GPI anchor transfer; COPII anterograde transport; COPI
retrograde transport; Golgi N-glycosylation; Golgi O-glycosylation; versatile
vesicular transport to destination; plus ERAD and misfolding.

**Explicitly excluded:** transcription. The authors justify this — transcription
correlates linearly with translation, so adding it "would drastically increase
the model complexity and lower the simulation efficiency without necessarily
improving model predictive strength" (Methods). Translation initiation,
elongation and termination are **lumped into one reaction** for the same reason.

**Consequence for HostMatch, ESTABLISHED:** the project's theory-stack layer 1c
(codon adaptiveness, `scripts/elongation.py`) models a process pcSecYeast
deliberately collapses. The two cannot be composed without deciding which
representation governs.

### B. How protein-specific properties enter — ESTABLISHED

Through the **Protein-Specific Information Matrix (PSIM)**. From the model
repository's own README, describing `ComplementaryData/Protein_Information.xlsx`:

> "the PSIM data for all proteins in S. cerevisiae, including whether the
> protein is processed by secretory pathway, the existence of the signal
> peptide, number of disulfide bond sites, N-glycosylation sites,
> O-glycosylation sites, transmembrane domains, GPI sites, protein
> localization, protein amino acid sequence and signal peptide sequence. **The
> PSIM data were collected from literature and UniProt database.**"

And from the paper, Fig. 1 legend: "The protein secretion reactions are added
for all proteins in the model that are processed in the secretory pathway
**based on their PTM profiles and amino acid sequences.**"

**The sequence enters only as composition and length.** No structural, folding,
aggregation or local-motif property is represented. A protein's route is a
function of its *annotation record*, not of its sequence in any deeper sense.

### C. Secretory machinery capacity — ESTABLISHED

As proteome allocation. Machinery complexes are proteins with their own
synthesis cost and kcat; total protein mass is capped; ER volume and ER membrane
space are converted to abundance constraints on the corresponding proteins
(Methods, CPY section). Growth, translation and secretion compete for one
proteome budget.

### D. How limitation is identified — ESTABLISHED

By the linear program itself: a constraint is limiting when it binds at the
optimum. The authors demonstrate this via parameter sensitivity analysis on ERAD
capacity, ER volume, ER membrane space, total secretory machinery capacity and
retro-translocation abundance.

### E. How overexpression targets are identified — ESTABLISHED

**Adapted FSEOF** (Flux Scanning based on Enforced Objective Function). Growth
rate is reduced in small uniform intervals across a narrow window
(**0.25–0.3 h⁻¹**, chosen to avoid metabolic-state switching); recombinant
protein production is maximised at each step; native proteins whose **simulated
abundance rises** as enforced production rises are taken as candidate targets.

Candidates are then ranked by a **priority score 1–4**: (1) Spearman
correlation of 1 with enforcement; (2) plus ≥1.2-fold abundance change; (3) plus
comparability to reference PaxDb abundance; (4) plus not being a complex subunit
and having no paralogs. Proteins scoring below 0 are **downregulation**
candidates.

**Note the structure of this method.** It identifies proteins the *optimiser
chooses to make more of*. That is a statement about the optimal solution's
composition, not a measured elasticity.

### F. Simulations performed for recombinant proteins — ESTABLISHED

**Eight** recombinant proteins. Average **117 predicted overexpression targets
each**, 80% secretory / 20% metabolic. **41 targets are shared by all eight**,
mainly sorting, ER–Golgi transport and translocation.

### G. Experimental validation — ESTABLISHED, and narrower than the abstract implies

**One protein: α-amylase.** 116 predicted targets → 18 selected for validation
(14 secretory, 4 metabolic), "most of them with high priority scores".

- Of the **ten** secretory targets individually overexpressed, **five** gave
  significant increases: SEC65, MNS1, SWA2, ERV2, ERO1, at **1.32–2.2-fold**.
- Of the **four** metabolic targets, **one**: CYS4, 2.14-fold.
- Explicit non-effects: OCH1 *P* = 0.9804, VPS1 *P* = 0.9431, GNA1 *P* = 0.6231,
  CRS1 *P* = 0.1728, USO1 *P* = 0.1723.

**So roughly 6 of 14 individually tested, hand-picked, high-priority targets
worked, on a single protein.**

*Caveat flagged rather than resolved:* the Fig. 6 legend lists *P* < 0.05 for
PCM1, IRE1 and PEP12, which the running text does not include among the
increases. A *P*-value alone does not give direction. **I could not determine
from the retrieved text whether those three rose or fell, and I have not
guessed.**

**Not validated:** the other seven recombinant proteins; any differential
prediction between proteins; any negative prediction.

### H. Omitted or simplified — ESTABLISHED

Transcription (absent). Translation initiation/elongation/termination (lumped).
Protein structure and folding kinetics (absent; misfolding enters as a *ratio
parameter*, set by the modeller, not predicted). Proteins outside the model are
represented by a **dummy ER protein** whose PTM load is the **PaxDb-weighted
mean** of secretory proteins. Regulation and signalling beyond the modelled UPR
components.

**The misfolding ratio is the sharpest limitation for our purpose.** For CPY the
authors *set* misfolding from native level up to 25-fold and *scanned* it. The
model does not predict how badly a given heterologous protein misfolds — which
is the quantity that most plausibly determines whether a chaperone helps.

### I. Inputs required to simulate a new heterologous protein — ESTABLISHED

From Methods: "We expanded pcSecYeast to represent the recombinant protein
production by adding the production and secretion reactions **using the same
template reactions** for the native secretory proteins. **The PTMs, amino acid
sequences and leader sequences were collected from the literature.**"

So, per protein: amino-acid sequence; leader/signal sequence; N-glycosylation
site count; O-glycosylation site count; disulfide bond count; GPI site;
transmembrane domains; destination compartment. Plus, to run: a growth rate, a
medium (SD-2×SCAA), and — for misfolding behaviour — a misfolding ratio.

### J. Can a target protein avoid the generic-dummy fallback? — ESTABLISHED: yes

**Yes, and this corrects the project's record.** `protocol/data-inventory-v1.md`
states that the model's answer for an unknown protein is `dummyER`, which
"requires all 35 machinery complexes", and concludes the model supplies no route
rule for a foreign protein.

`dummyER` is real — the repository ships `enzymedataDummyER.mat` as a separate
file — but **it is the fallback for proteins deliberately left out of the model,
not the mechanism for adding one.** The authors added eight recombinant proteins
*properly*, via the template reactions, exactly as for native proteins.

**[RECORDED, NOT RE-RUN]:** the "35 machinery complexes" figure and the
`dummyER` reaction counts come from this project's parsing and were not
re-verified today.

**Therefore the real gap is narrower than recorded: sequence → PTM profile.**
That is a prediction problem with existing tools (SignalP for the leader,
sequon scanning for N-glycosylation, disulfide predictors, GPI predictors),
each carrying its own error rate — and HostMatch currently uses **hydropathy
heuristics** for signal peptide and transmembrane calls (`scripts/chassis_resolve.py:65,74`),
which is the weakest link in that chain.

---

## 4. Pathway participation versus bottleneck — the four claims

The brief asks these to be separated. They are four genuinely different claims
with four different evidential bars.

| # | Claim | What establishes it | Does pcSecYeast support it? |
|---|---|---|---|
| 1 | The target protein **uses** component X | annotation + template expansion | **Yes, by construction.** This is what the route *is* |
| 2 | X is **limiting** for the target | X's constraint binds at the optimum, or the shadow price is non-zero | **In principle yes** — this is what the LP computes. **Not demonstrated per-protein in the paper** |
| 3 | **Increasing X improves secretion** | the optimum improves when X's bound is relaxed | **FSEOF is a proxy for this, not a measurement of it.** It reports proteins the optimiser *allocates more of*, which is not the same as proteins whose relaxation raises the objective |
| 4 | The improvement is **specific to this target** | the same perturbation does *not* help a comparison protein | **Not supported by any published result.** 41 of ~117 targets are shared by all eight proteins, and no differential test was run |

**Claim 1 → 2 requires** reading dual values or performing explicit constraint
relaxation, not route membership. **Route membership is not evidence of
limitation**, and the audit brief is right to forbid equating them: 33.2% of
native proteins route through Kar2p **[RECORDED]**, and nothing about that says
Kar2p limits any of them.

**Claim 2 → 3 requires** that the constraint be the *binding* one and that
relaxing it not immediately expose another. In a proteome-allocation model this
is not guaranteed: adding machinery costs proteome, so relaxation can be
self-defeating. The authors' 6-of-14 validation rate is consistent with exactly
this.

**Claim 3 → 4 is the one HostMatch actually needs, and it is the one with no
supporting evidence anywhere in the literature reviewed.** Claims 1–3 can all
hold while the tool still scores 0 of 6, because a target shared by every
protein cannot discriminate between proteins.

**Classification: claim 1 ESTABLISHED; claim 2 SUPPORTED; claim 3 SUPPORTED
(weakly, one protein, ~6/14); claim 4 UNKNOWN.**

---

## 5. Circularity and data-leakage audit

This is the audit's most consequential section and it resolves defect **D-004**
with a concrete finding rather than a design.

### The shared upstream source

| HostMatch feature | Source | pcSecYeast PSIM field | Source |
|---|---|---|---|
| `DISULFID` count (`scripts/annotations.py`) | UniProt flat file | "number of disulfide bond sites" | UniProt |
| `CARBOHYD` count (`scripts/annotations.py`) | UniProt flat file | "N-glycosylation sites", "O-glycosylation sites" | UniProt |
| N-glycosylation sequon count (`chassis_resolve.py`) | sequence motif | "N-glycosylation sites" | UniProt |
| signal peptide call (`chassis_resolve.py:65`) | hydropathy heuristic | "existence of the signal peptide" | UniProt |
| transmembrane call (`chassis_resolve.py:74`) | hydropathy heuristic | "transmembrane domains" | UniProt |
| length, composition | sequence | "protein amino acid sequence" | UniProt |

**SUPPORTED, approaching ESTABLISHED: HostMatch's feature set and pcSecYeast's
route-determining inputs are drawn from the same UniProt fields.**

Because routes are template expansions of PSIM, a protein is routed through the
disulfide-bond machinery **because UniProt annotates disulfide bonds**, and
through N-glycosylation machinery **because UniProt annotates sequons**.

**Therefore: training a sequence predictor on pcSecYeast routes, using
UniProt-derived features, would largely reproduce a deterministic
annotation-to-template mapping and would not constitute independent biological
prediction.** A high score would be close to tautological.

### The finding that makes this concrete rather than theoretical

HostMatch has **already tested** whether UniProt disulfide annotation predicts
PDI intervention outcome. It does not:

- `reports/08-frozen-rule-tested-and-failed.md`: *C. thermocellum* CelA
  (`A3DC29`, reviewed, **0 annotated disulfide bonds**, structures solved) **was
  helped by PDI overexpression**. The rule predicting otherwise produced a
  **wrong rejection** and was retracted.
- `reports/05`: thaumatin forms 8 disulfides and was **not** helped; prochymosin
  forms 3 and **was**.

**So the chain closes:** pcSecYeast's Pdi1p route is (SUPPORTED) assigned from
UniProt disulfide annotation; UniProt disulfide annotation is (ESTABLISHED, from
this project's own frozen test) **not predictive of PDI intervention outcome**.
Learning to reproduce those routes would therefore reproduce a feature already
shown to fail on the outcome we care about.

### Per-feature suitability

| Feature class | Measured / inferred / curated | Independent of outcome labels? | Suitable for |
|---|---|---|---|
| pcSecYeast route membership | **template-inferred from curation** | independent of *our literature* labels, but **not independent of our features** | mechanistic interpretation only. **Not for training** |
| PSIM PTM counts | curated (UniProt) | yes w.r.t. outcomes | features — but they are the same fields as the labels' inputs |
| kcat values (secretory) | literature-collected, incomplete | yes | parameters, grade C |
| PaxDb abundances | measured | yes | features/parameters |
| HostMatch hydropathy calls | **heuristic, computed here** | yes | features, flagged as low quality |
| Literature campaign outcomes (`validation/answers-v3.tsv`) | measured | **these are the labels** | test set only |

**Verdict: the 1,137 routes are usable as a sanity check on mechanism and
unusable as training labels for a sequence model built on UniProt features.**
That is a stronger and more specific conclusion than D-004 anticipated, and it
means the circularity guard as previously conceived is **not the right
instrument** — the problem is not that the guard is undesigned, it is that this
particular label source should not be used for this particular purpose at all.

---

## 6. Heterologous protein simulation feasibility

Assessment only. **Nothing below was implemented.**

| Step | Existing capability | Required input | Missing | Technical requirement | Assumption | Main uncertainty |
|---|---|---|---|---|---|---|
| 1. Introduce arbitrary protein | **Yes** — 72 template reactions, used for 8 proteins | sequence, leader, PTM counts, destination | nothing conceptual | **MATLAB + COBRA + RAVEN to rebuild**, or a Python reimplementation of the template expansion | the protein behaves like a native client | whether template expansion is faithful outside the authors' 8 |
| 2. Represent sequence-derived properties | Partial | PTM profile | **sequence → PTM prediction** | SignalP, DeepTMHMM, disulfide/GPI predictors | predicted PTMs ≈ curated PTMs | error propagation from predictors into routes |
| 3. Simulate processing | **Yes** | growth rate, medium | nothing | LP solve; HiGHS suffices for a built model | optimality represents the cell | — |
| 4. Identify limiting machinery | **Yes in principle** | solved model | dual values/shadow prices not currently extracted by our code | read duals or relax bounds | binding constraint = biological bottleneck | whether the binding constraint is the real one |
| 5. Simulate capacity change | **Yes** | modified bounds | nothing | LP re-solve | overexpression ≈ raised bound | overexpression also costs proteome |
| 6. Estimate effect on production | **Yes, numerically** | the above | **validation that the number means anything** | — | FSEOF/relaxation predicts titre direction | **this is the crux — see §4 claim 4** |

**A nuance the project should record carefully.** `scripts/pcsec.py` correctly
established that **MATLAB is not required to *use* the shipped model**. That
correction stands. But **adding a new protein requires the build chain**, which
is MATLAB + COBRA + RAVEN. So MATLAB is not the blocker for reading the model
and *is* a blocker for the step now contemplated — unless the template expansion
is reimplemented in Python, which is a substantial piece of work of unknown size.
**These two statements are consistent; conflating them would be an error in
either direction.**

---

## 7. Missing data and computational requirements

1. **sequence → PTM profile predictors**, with error rates. HostMatch's current
   hydropathy heuristics are not adequate.
2. **The MATLAB build chain, or a Python reimplementation** of the 72 template
   reactions.
3. **Dual-value / shadow-price extraction** — not present in `scripts/pcsec.py`,
   which returns only the primal solution (`linprog(...)`, line 76).
4. **A misfolding ratio per heterologous protein.** Currently a free parameter
   the modeller sets. **No principled source exists.** This is arguably the most
   important missing quantity for chaperone questions.
5. **kcat provenance.** `protocol/data-inventory-v1.md` records kcat coverage for
   the enzyme-constrained model at 84.3% with provenance absent from the shipped
   file. Any parameter taken from it is grade C.
6. **The authors' own route tables**, to validate this project's reaction-name
   parsing against (§2).

---

## 8. Independent validation requirements

To establish that the approach works, the minimum is:

- **Differential pairs.** Same intervention, two proteins, opposite published
  outcomes. Nothing weaker can distinguish a predictor from a constant.
- **Negative results.** Currently 20 of 31 rows are "helped"
  (`validation/answers-v3.tsv`), so always-yes scores 13/14 recall.
- **Quantitative yields** where available, not binary helped/not-helped.
- **Host and condition consistency.** 2 of 31 rows are *Ogataea
  thermomethanolica*, carrying a host-transfer assumption.
- **Train/test separation by protein *and* publication** — not by row. Rows from
  one paper share a strain, medium and assay.
- **Baselines.** At minimum: always-recommend; protein length; and the
  per-intervention base rate. `reports/11` exists because a promising feature
  lost to length.
- **Pre-registration.** Already in place (`scripts/freeze_predictions.py`).

### Is the existing 31-row set adequate?

**Adequate to *falsify*. Not adequate to *establish*.**

| Property | Status |
|---|---|
| Differential pairs | **6** — the project's own stated minimum, not a margin |
| Pairs testing BiP-type interventions | 2 (`bip-1`, `ssa1-1`) |
| Publication bias | 20 of 31 "helped" |
| Known mapping defect inside it | **D-007**, deliberately unfixed |
| Possible mis-mapped pair | `ssa1-1` routes cytosolic Ssa1p to an ER-chaperone module |
| Host consistency | 29 of 31 *S. cerevisiae* |

**It can kill a bad model in one afternoon, which is exactly its value.** It
cannot support a positive claim. A positive claim needs a held-out set this
project does not have, and building one is the P2 work the masterplan budgets at
8–16 weeks.

**No frozen mapping or label was modified by this audit.**

---

## 9. Three research directions, ranked by scientific feasibility

### Direction 1 — Test whether pcSecYeast discriminates, before building anything on it
**Feasibility: HIGH. Cost: low. Decisive either way.**

Run the existing 6 differential pairs through a pcSecYeast-derived bottleneck
ranking and ask whether the ranking differs between pair members in the
direction the published outcomes differ. This is the claim-4 test from §4 that
nobody has run.

Why it ranks first: it is cheap, it uses only existing frozen data, it tests the
assumption everything downstream depends on, and **a negative result is as
useful as a positive one** — it closes route 2 the way `reports/11` closed
route 1.

### Direction 2 — Shadow prices instead of route membership
**Feasibility: MEDIUM. Cost: medium. Addresses §4 claim 1 → 2 directly.**

Extract dual values from the LP rather than parsing reaction names, giving a
per-protein, per-constraint measure of *limitation* rather than *participation*.
This is the scientifically correct quantity and `scripts/pcsec.py` does not
currently retrieve it.

Caveat: still requires the protein to be in the model, so it inherits
Direction 3's blocker for heterologous targets, and can be run immediately only
on native proteins.

### Direction 3 — Reimplement template expansion so arbitrary proteins can be added
**Feasibility: MEDIUM-LOW. Cost: high. Unknown size.**

The enabling step for everything, and the one that converts this from a native-
protein exercise into a tool. Requires either MATLAB or a faithful Python
reimplementation of 72 template reactions, plus a PTM prediction front end.

**Ranked last deliberately: it is the largest investment and Direction 1 may
show it is not worth making.**

**Explicitly not recommended: training a model on the 1,137 routes.** §5
establishes that would substantially reproduce annotation, not biology.

---

## 10. Recommended next milestone, with acceptance criteria

**Milestone: a pre-registered discrimination test of pcSecYeast-derived
bottleneck rankings on the existing 6 differential pairs.**

Scope limited to native-protein-compatible analysis plus whatever subset of the
31 validation proteins can be placed in the model without the MATLAB build
chain. **If that subset is too small to cover 2 pairs, the milestone is instead
to report that, and Direction 3 becomes the blocker.**

**Procedure:**
1. Freeze the method before reading any outcome (`scripts/freeze_predictions.py`).
2. Declare in advance which model quantity constitutes "the bottleneck", and
   which direction counts as support.
3. Run the stated baselines: always-recommend, protein length, per-intervention
   base rate.
4. Do not modify any frozen file.

**Acceptance criteria, set before the run:**

| Criterion | Threshold |
|---|---|
| **Primary** | The ranking separates **≥ 2 of 6** differential pairs in the published direction |
| **Baseline** | It beats protein length and the base rate on the same pairs |
| **Integrity** | No frozen file changed; the scorer runs without the guard firing |
| **Coverage** | The number of pairs actually evaluable is reported as a denominator |

**Failure is informative and must be reported as such:** if the ranking fails to
beat length, route 2 closes the way route 1 did, and Direction 3 should not be
funded with further effort.

**Do not implement any of §6 before this milestone reports.**

---

## 11. Evidence classification summary

| Claim | Class |
|---|---|
| pcSecYeast represents 12 secretory processes via 72 template reactions | ESTABLISHED |
| Routes are template expansions of a UniProt/SGD-derived PSIM | ESTABLISHED |
| An arbitrary recombinant protein can be added given its PTM profile | ESTABLISHED |
| HostMatch's prediction path contains no pcSecYeast code | ESTABLISHED |
| HostMatch's "1,137 routes" are derived by this project's own reaction-name parsing | ESTABLISHED |
| The authors validated ~6 of 14 targets on one protein | ESTABLISHED |
| Route membership ≠ limitation | ESTABLISHED (by definition of the model) |
| HostMatch features and pcSecYeast route inputs share UniProt fields | SUPPORTED, near ESTABLISHED |
| Training on the 1,137 routes would be substantially circular | SUPPORTED |
| pcSecYeast can estimate a per-protein bottleneck | SUPPORTED |
| FSEOF predicts intervention effect for an arbitrary protein | HYPOTHESIS |
| pcSecYeast rankings differ between proteins in the direction outcomes differ | **UNKNOWN — the decisive question** |
| pcSecYeast predicts heterologous misfolding propensity | CONTRADICTED (it is a set parameter) |
| The project's record that no foreign-protein route rule exists | **CONTRADICTED** |
| The project's record that routes are independent per-protein curation | **CONTRADICTED** |

## 12. What this audit did not do

- **Did not re-run any script.** Python unavailable; see §0.
- **Did not read** the MATLAB template-expansion source (`ComplementaryScripts/secPart/`).
  That is what would move §5's central claim from SUPPORTED to ESTABLISHED, and
  it is the single highest-value follow-up read.
- **Did not open** Supplementary Data 6 (PSIM), 7 (recombinant protein
  information) or 8–15 (per-protein target predictions). Supplementary Data 8–15
  would allow §4 claim 4 to be assessed *directly from the authors' own
  published predictions*, by checking whether their eight proteins' target lists
  differ in ways matching known outcomes. **This is cheap and was not done.**
- **Did not validate** this project's reaction-name parsing against any
  authoritative route table.
- **Did not modify** any source file, validation row, mapping or rule, and
  generated no predictions.
