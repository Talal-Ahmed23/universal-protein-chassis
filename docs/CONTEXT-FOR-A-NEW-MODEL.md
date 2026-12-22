# Context briefing — hand this to a model with no history of this project

**Accurate as of 2026-12-22, repo commit `e895b38`, working tree clean.**
If the commit above is not `git log -1`'s answer, this file is stale: read
`docs/PROJECT-STORY.md` from the top instead, which is always current.

You are joining a project in progress. Read this whole file before acting.
Nothing here is a suggestion you need to improve on — it is the state.

---

## 1. What the project is

A computational tool called **HostMatch / UCP-1**. You give it a protein
sequence; it tells you what a *Saccharomyces cerevisiae* host cell would need to
be given in order to produce that protein — which chaperone to overexpress,
which leader sequence, which pathway modification.

**It is not a cell and not a wet-lab project.** It is software that predicts
host requirements. There is no bench work and no lab.

The owner's stated long-term goal is a chassis able to produce *different types
of protein*, with capabilities described at the genomic, metabolomic and
cellular level. The destination is fixed; the route is not.

**Definition of done, all four required:** a tool proven to discriminate, a
preprint, a wet-lab-buildable spec, and machine-executable output for an
autonomous lab. The first blocks the other three. **The paper is currently
deprioritised by the owner** — do not reorder work around it.

## 2. Who you are working with — read this before you write anything

The owner directs this project and **does not read code**. Their own words:
*"I am technical enough to make decisions and not technical enough to spot a
problem you did not tell me about."* They run several projects in parallel and
lose the thread between sessions.

Rules they have set, which are not optional:

- **Plain meaning first, technical term in brackets after.** "the rules for what
  goes in each column (a *schema*)" — never the reverse.
- **Every number gets its denominator.** "13 of 14", never "93%" alone.
- **Name files as clickable paths** and say what the reader would see inside.
- **Keep "this works now" and "this is planned" in separate sentences.**
- **Say what is not done and not verified, every time, in the same breath as the
  result.** They cannot audit you; the value of your account depends entirely on
  it being honest.
- **Report dead ends and reversals as such.** A correction is still progress.
- **Banned words:** powerful, robust, comprehensive, production-grade.
- **If they push back and they are wrong, say so and why.** Agreeing is not
  helping.
- **Checkpoint without being asked** (the `explain` skill, if you have it) at
  milestones, after multi-file turns, when a decision closes off an alternative,
  before offering them a choice, or when they say they are lost. Short version
  in chat with a **rendered** diagram, full entry appended to the TOP of
  `docs/PROJECT-STORY.md`.
- **Raise blockers as decisions, never invent a substitute.** They added this
  rule on 2026-12-08 after the failure described in section 7.

## 3. Where it stands, in numbers

| Measure | Value | Meaning |
|---|---|---|
| Recall | 13 of 14 | of interventions the tool *can* express, did it name the right one. **Near-meaningless** — it proposes three for every secreted protein |
| Precision | 13 of 22 | when it proposed something, was it needed |
| **Discrimination** | **0 of 6** | **did it tell two proteins apart. The only measure that separates this tool from a constant** |

**The tool does not work yet.** It has never told two proteins apart. It briefly
scored 1 of 2, and that result was withdrawn when the rule behind it turned out
to rest on a false premise.

Scale: 69 commits, 32 dated checkpoints, 20 Python scripts (~5,800 lines),
18 protocol documents, 11 closed investigation reports, 26 registered
parameters, 31-row validation set with 6 differential pairs.

## 4. Why it fails — the central finding, do not re-derive this

**Every feature the tool computes is a whole-protein average or count. Chaperone
recognition is local and positional.**

BiP, the main chaperone, binds a stretch of about seven residues and cares about
their order — "aromatic and hydrophobic amino acids in alternating positions"
(Blond-Elguindi et al., *Cell* 1993;75(4):717-28,
[doi:10.1016/0092-8674(93)90492-9](https://doi.org/10.1016/0092-8674(93)90492-9)).
A mean over 400 residues cannot represent a seven-residue motif.

**And a deeper problem that no feature fixes.** The published outcome is *did
titre rise*, which depends on **which step was rate-limiting** for that protein,
not on whether a chaperone can act on it. Two different questions:

| Question | Needs |
|---|---|
| Can this chaperone act on this protein? | a sequence feature |
| **Is that step the bottleneck?** | **a model of the whole pathway** |

The data answers the second. The tool has been answering the first.

**Third problem:** 20 of 31 validation rows say "helped", because failures are
rarely published. A tool that always says yes scores 93% recall on this set.

Full argument: `protocol/why-it-does-not-discriminate-v1.md`.

## 5. What has already been tried and ruled out — do not repeat these

| Attempt | Outcome | Report |
|---|---|---|
| Cysteine count / disulfide pairs | Fails. Thaumatin forms 8 and was not helped; prochymosin forms 3 and was | `reports/05` |
| Disulfide presence as a gate for PDI | **Premise false.** PDI also has disulfide-independent chaperone activity (Song & Wang 1995). Produced a wrong rejection on real data. Retracted | `reports/08` |
| SECRiFY composition features (helix, coil, flexibility, volume) from a >10⁵-fragment screen | Agreed on 3 of 7 against a chance expectation of 3.5. Coil propensity separated the groups by 0.000 | `reports/06` |
| Coarse BiP binding motif `Hy(Trp/X)HyXHyXHy` | 7 verdicts for, 7 against. Marks 27–71% of every protein and finds a "perfect site" in all of them | `reports/10` |
| **The real published BiP Score matrix** (obtained from the paywalled 1993 paper, transcribed from a scanned figure, verified against 20 statements in the paper's own prose) | **Does not beat protein length**, which separates both available pairs perfectly and contains no biology | `reports/11` |

**That last row is the most informative result the project has.** A real,
experimentally-calibrated binding-site predictor does not predict the outcome —
which is direct support for the section 4 argument that the question itself is
wrong.

**A trap recorded there:** the paper reports that all 85 signal sequences tested
score 10–31 on the BiP Score. Any scan that includes a signal peptide reports a
strong site that means nothing. **Always cut the signal peptide first.**

## 6. The rules the project runs on — these are load-bearing

- **Parameter registry** (`params/parameters-v1.json`, `scripts/params.py`).
  Every number used carries organism, source and a grade A–D. The loader
  **raises** on an unregistered number. Current: **26 parameters, A 1, B 11,
  C 8, D 6**. Grade C = measured in another organism and transferred — "an
  assumption wearing a number's clothes". Grade D = no external source.
- **Pre-registered freeze** (`scripts/freeze_predictions.py`). Predictions are
  SHA-256 hashed and bound to a git commit *before* any answer is read.
  `scripts/score_validation.py` **refuses to run** if any file defining the tool
  changed since the freeze. It has fired twice against the author. **Do not work
  around it.** Fixes to frozen files are batched and land at a deliberate
  re-freeze, never one at a time.
- **Frozen mapping** (`validation/mapping-v3.tsv`) — which published action
  counts as which intervention, fixed before scoring, so near-misses cannot be
  argued into hits.
- **Defect register** (`protocol/known-defects-v1.md`) — 7 open defects, each
  with the reason it is still open. **D-007 is a pre-registered error of the
  author's that is inside the current score and was deliberately not fixed**,
  because correcting a mapping after seeing the score it produced is the exact
  behaviour the frozen mapping prevents.
- **Baselines must be beaten.** Report 11 exists because a promising feature was
  checked against protein length and lost. Run the stupid baseline every time.

## 7. The failure that shaped the project's discipline

On 2026-12-06 the assistant asserted a mechanism from memory — "a disulfide
isomerase cannot act on a protein that forms no disulfides" — and called it
enzymology requiring no data. **It is false and had been known false since
1995.** It reached real data and caused a confident wrong rejection.

The registry catches unsourced *numbers* and had no slot for unsourced
*mechanisms*. **That hole is still open and nothing in the project has been
audited for it.**

The consequence: **never fill an unsourced gap with something plausible.** A
stated blocker is recoverable; an invented number looks like progress and
survives into everything built on top of it. If you cannot source it, say so.

## 8. What to do next

**The immediate task is the circularity guard.** It is the prerequisite for the
only live route and has been named in eight checkpoints without being designed.

The three routes, current status:

| Route | Status |
|---|---|
| 1 — local positional sequence features | **Refuted.** Matrix obtained and tested; loses to length. Closed |
| 2 — predict the rate-limiting step with a pathway model | **Live, and blocked on the guard below** |
| 3 — reframe the product as ranking with explicit uncertainty | **Available now**, pre-agreed in the plan six weeks ago for exactly this situation |

**Route 2's blocker, stated precisely.** `pcSecYeast` is on disk, loads in
Python via `scipy.io.loadmat` with no MATLAB, and carries **1,137 native
proteins with curator-assigned secretory routes** (378 via Kar2p/BiP, 151 via
Pdi1p). That is the project's only large training set. **If those curators
assigned routes using the same reasoning the tool uses, training on them would
improve the score for no reason at all.** The guard against that must be
designed *before* any fitting. It is defect D-004.

**Route 3 is a narrowing of the product and the owner has been told so.** It is
their decision, not yours, and at the time of writing they have not made it.

## 9. Open items that need the owner, not you

1. **Papers reporting interventions that FAILED** — attacks the publication-bias
   problem in section 4. The owner has supplied paywalled PDFs before and it
   unblocked work the same day.
2. **SignalP / DeepTMHMM academic licence.** Signal-peptide and transmembrane
   calls are currently hydropathy heuristics, labelled as such in every run.
   Accepting licence terms is the owner's action, not yours.
3. **Whether real lab access exists.** Two of the four definitions of done assume
   it. Unknown at time of writing.
4. **No engineered module has a measured proteome cost — 5 of 5.** The budget
   constraint therefore cannot be checked against any resolved configuration.

## 10. Repository map

| Path | What is in it |
|---|---|
| `README.md` | Honest front page: states the tool does not work, in the first paragraph |
| `docs/PROJECT-STORY.md` | **The durable record.** 32 checkpoints, newest first, every decision and reversal |
| `protocol/` | The reasoning, one document per question, each ending in what it does not know |
| `protocol/why-it-does-not-discriminate-v1.md` | The central diagnosis |
| `protocol/known-defects-v1.md` | 7 open defects |
| `protocol/masterplan-v1.md` | P0–P7 plan and the pre-agreed pivot condition |
| `reports/` | 11 closed investigations, including every score |
| `chassis/` | The chassis object: 22 capabilities, 5 modules, 4 constraints |
| `validation/` | 31 rows, 6 differential pairs, frozen predictions, hash manifest, frozen mapping |
| `params/` | The registry, plus the BiP Score matrix |
| `scripts/` | 20 scripts; `chassis_resolve.py` is the tool, the rest are investigations and infrastructure |

Public repository: `github.com/Talal-Ahmed23/universal-protein-chassis`

**Commits are authored by the owner with a `Co-Authored-By: Claude` trailer.**
All 69 of them. Keep that convention.

## 11. Traps

- **Do not edit a frozen file to improve a score.** That is the one failure the
  whole apparatus exists to prevent.
- **Do not reconstruct a published number from memory.** Section 7.
- **Do not report a feature result without a baseline.** Section 6.
- **Do not treat "blocked" and "refuted" as the same word.** Blocked = could not
  test. Refuted = tested and wrong. The project tracks the difference
  deliberately, in those words.
- **Do not inflate recall.** 13 of 14 looks good and means almost nothing,
  because the tool proposes three interventions for every secreted protein.
- **`ssa1-1` may be a mis-mapped pair.** It tests cytosolic Ssa1p, routed to
  `MOD-bip`, which is an ER chaperone. If that mapping is wrong, several results
  rest on one pair rather than two. Logged, not resolved.
