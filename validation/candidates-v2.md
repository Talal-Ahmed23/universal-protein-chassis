# P1.5 candidate differential pairs — search log and status

**Started:** 2026-12-06. **Open and incomplete.**
**Target:** 8–12 differential pairs (`protocol/masterplan-v1.md` P1.5). **Have 2.**
**After this session's additions: 4, two of them with caveats that bar scoring.**

## Why this file exists separately from the validation set

Two reasons, and the second is the important one.

1. A candidate is not a row. A row needs a resolvable UniProt accession, an
   identified intervention, and a reported outcome. Several candidates below
   have an outcome and no identifiable protein.
2. **These rows will test a rule that is already frozen.** `MOD-pdi`'s trigger
   was committed at `1f7e72b` and `scripts/score_validation.py` checks its hash.
   So unlike the v2 score — see `protocol/contamination-note-v1.md` — pairs added
   *after* that commit are a real test: the rule cannot be adjusted to fit them.
   **The discipline that makes that true is that when a new pair contradicts the
   rule, the rule does not change. The result does.** Written here before any
   such pair exists.

## What the search covered

Four queries, two engines (PubMed via its MCP; a research-paper index), roughly
75 returned records with overlap, **5 papers read in detail**. This is not a
systematic review and makes no claim to completeness.

**The bottleneck is not finding differential results. It is identifying the
proteins.** Abstracts say "β-glucosidase" and "endoglucanase" without a source
organism, and a construct cannot be turned into an accession from that. Of the 5
papers read, **2 named their constructs precisely enough to use.** No accession
below is guessed; where identity is unresolved the row is held out.

---

## CONFIRMED — ready to add

### `upr-1` — HAC1 overexpression, *S. cerevisiae*

Valkonen M, Penttilä M, Saloheimo M. *Appl Environ Microbiol* 2003;69(4):2065-72.
[doi:10.1128/AEM.69.4.2065-2072.2003](https://doi.org/10.1128/AEM.69.4.2065-2072.2003).
PMID 12676684. Retrieved via PubMed. Abstract only — PMC holds no full text for it.

| protein | accession | outcome | reported |
|---|---|---|---|
| *B. amyloliquefaciens* α-amylase | `P00692` | **helped** | "70% increase in α-amylase secretion" |
| *T. reesei* endoglucanase EGI | `P07981` | **not helped** | "had no effect on EGI secretion" |

**Why this pair is worth more than most:** it is the **first row in the set that
exercises `MOD-upr` at all.** That intervention currently returns `cannot_say`
for every protein by construction, so this pair will score as an abstention —
a declared, not a discovered, outcome.

**A second finding in the same paper, which the pair format loses.** HAC1
*deletion* reduced secretion of **both** proteins (α-amylase 70-75%, EGI
40-50%). So EGI depends on baseline UPR and gains nothing from more of it.
**"Not helped" and "does not need it" are different things, and our schema
cannot currently express the difference.**

### `glyc-1` — MNN1 deletion, *S. cerevisiae*

Tang H, Wang S, Wang J, et al. *Sci Rep* 2016;6:25654.
[doi:10.1038/srep25654](https://doi.org/10.1038/srep25654). PMID 27156860.
Retrieved via PubMed; **full text read** (PMC4860636).

| protein | accession | status | MNN1 deletion | OCH1 deletion | MNN9 deletion |
|---|---|---|---|---|---|
| *S. fibuligera* β-glucosidase Cel3A | `P22506`? | **UNCERTAIN** | **helped** +25% | helped +135% | helped +156% |
| *C. thermocellum* endoglucanase CelA | `A3DC29` | likely | **not helped** | helped +102% | helped +105% |
| *T. reesei* cellobiohydrolase Cel7A | `P62694` | **confirmed** | **not helped** | helped +144% | helped +230% |

**This would be the first glycan-pathway row in the set.** `MOD-glycan` and
`MOD-sugarnt` are the only two modules that ever discriminated, and
`reports/05-retrospective-score.md` recorded that they were **never tested.**

**How the accessions were checked, and where the check failed.** The paper
states a molecular weight and a NetNGlyc site count for each construct, so the
assignment is testable rather than assumed:

| construct | paper says | candidate accession gives | verdict |
|---|---|---|---|
| Cel7A | 4 sites, 57 kDa | `P62694`: 4 sequons, 56.4 kDa | **matches both** |
| CelA | 4 sites, 52 kDa | `A3DC29`: 6 sequons, 52.5 kDa | weight exact; motif count higher, which is expected since NetNGlyc filters motifs rather than counting them |
| Cel3A | 16 sites, 96.2 kDa | `P22506`: 14 sequons, 96.4 kDa | **does not match.** The alternative `P22507` is worse (11 sequons, 96.8 kDa) |

**`P22506` is the closer of two candidates and still disagrees with the stated
site count.** Since Cel3A is the **helped** member of `glyc-1`, the pair's
discriminating half rests on the uncertain accession. **`glyc-1` is therefore
recorded but held out of scoring** until the construct is pinned — the paper
cites an earlier plasmid (pTH-BGL) that would settle it.

---

## HELD OUT — differential result, protein not identifiable

### `ssa1-1` — Ssa1p overexpression, *S. cerevisiae*

Tang H, Bao X, Shen Y, et al. *Biotechnol Bioeng* 2015;112(9):1872-82.
[doi:10.1002/bit.25596](https://doi.org/10.1002/bit.25596). PMID 25850421.
Abstract only; no PMC record.

> "over-expressing the cytosolic chaperone Ssa1p … only enhanced the secretion of
> β-glucosidase"

Three proteins, one intervention, **one helped and two not** — the cleanest
differential structure found. **Unusable as written:** the abstract names
"β-glucosidase, endoglucanase, and α-amylase" with no source organisms.

Same laboratory as `glyc-1` and two of three names coincide, **which is a reason
to go and check, not a reason to assume.** Transferring the `glyc-1` accessions
here would be fabricating a provenance.

**Also note:** BiP and Pdi1p each improved **all three**, so this paper offers
three positive PDI/BiP rows and no PDI discrimination.

**Blocker:** full text, paywalled at the publisher.

### `pdi-4` — PDI overexpression, *Ogataea thermomethanolica*

Roongsawang N, Puseenam A, Kitikhun S, et al. *Appl Biochem Biotechnol*
2016;178(4):710-24.
[doi:10.1007/s12010-015-1904-8](https://doi.org/10.1007/s12010-015-1904-8).
PMID 26519344. Abstract only.

> "Overexpression of OtBiP, OtCNE1, and OtPDI significantly increased
> unglycosylated endoxylanase secretion … while only OtBiP overexpression
> enhanced glycosylated phytase secretion"

So PDI helped endoxylanase and **not** phytase. **This is the pair that would
test the frozen `MOD-pdi` rule**, and it is the one I most wanted from this
search.

**Unusable:** neither enzyme's source organism is given, and the host is not
*S. cerevisiae*, adding a host-transfer assumption on top.

**Blocker:** full text, paywalled.

---

## Running count

| | pairs | note |
|---|---|---|
| In the frozen v2 set | 2 | `bip-1`, `pdi-2` |
| Confirmed here, scoreable | 1 | `upr-1` |
| Confirmed here, held out | 1 | `glyc-1`, uncertain accession on the deciding member |
| Found but unusable | 2 | `ssa1-1`, `pdi-4` — both need paywalled full text |
| **Toward the 8–12 target** | **3** | |

**Non-differential rows also available from the two readable papers:** 6 positive
glycan rows (OCH1 and MNN9 deletions × 3 proteins, all helped) and 1 extra
protein, *T. reesei* Cel5A N124D (`P07982`, non-glycosylated mutant, helped by
both deletions). These do not add pairs but they do add precision denominators,
and they are the first glycan rows of any kind.

## The honest headline

**No new pair tests the `MOD-pdi` rule.** The one that would (`pdi-4`) cannot be
used without full text. So the thing yesterday's result most needs — an
uncontaminated test — **is not delivered by this session's search**, and the
obstacle is access to paywalled methods sections rather than a shortage of
published differential results.

---

## READ, AND DELIBERATELY NOT ADDED — the scFv divergence paper

Sun Y, et al. "Structural Homology Fails to Predict Secretion Efficiency in
*Pichia pastoris*: Divergent Responses of Architecturally Similar scFvs to
Multi-Parametric Genetic Engineering." *Int J Mol Sci* 2025;26(10):4922.
[doi:10.3390/ijms26104922](https://doi.org/10.3390/ijms26104922). Open access,
**full text read.**

Two scFvs, **63.16% identical, RMSD 0.47 Å** — near-identical architecture —
with a 12.35:1 basal secretion ratio and genuinely divergent responses across
21 engineered genes:

| intervention | PR961 (245 aa) | PR953 (242 aa) |
|---|---|---|
| `SEC23` overexpression, ER-to-Golgi | **1.20-fold** | relied on less |
| `SEC62` overexpression, translocation | relied on less | **1.66-fold** |
| `ERO1` overexpression, oxidative folding | relied on less | **1.81-fold** |
| `CNE1`, calnexin | both | both |
| gene copy number | 1.25-fold at 4 copies | 2.37-fold at 6 copies |
| VH-linker-VL cassette orientation | 11.18-fold | 5.09-fold |

**Why it is not being added as rows, despite being the best differential
evidence found anywhere in this search.**

1. **None of its four discriminating interventions exists in our chassis.**
   `SEC23`, `SEC62`, `ERO1` and `CNE1` are all UNMAPPED under
   `validation/mapping-v2.tsv`. Added as rows they would score as
   "unreachable" — declared misses that move no number. Adding them to the
   mapping is possible but is a v3 mapping, done before scoring, not now.
2. **`ERO1` is the tempting one and it would not discriminate.** Ero1p
   re-oxidises Pdi1p, so it is in the disulfide-folding family our one working
   trigger covers. But both proteins are scFvs and every scFv V domain carries
   a conserved intradomain disulfide, so `MOD-pdi` returns `may_help` for both.
   **A pair our rule cannot split is not a test of it.**
3. **No accession exists.** PR961 and PR953 are proprietary constructs. The
   amino acid sequences are recoverable from Supplementary Table S5 (as
   codon-optimised DNA) and one derives from PDB `7DEU`, so this is solvable —
   unlike the paywalled cases — but it is construct sequence rather than a
   database entry, and the set's provenance rules would need a new category.

**What it is worth, stated plainly:** this is the **strongest published support
for the project's central premise** — that architecture does not predict host
requirements, which is the claim `protocol/achievability-and-goal-v2.md` is
built on. It was already cited in `chassis/chassis-v1.json` as an unverified
note; it is now read rather than cited second-hand.

**It is also the clearest argument that our five interventions are too few.**
Four real, published, separately-acting interventions fall outside them. That
belongs in the P2 scope discussion, not in a row count.

---

# RESOLVED 2026-12-06 — both paywalled papers supplied by the project owner

Every "blocker" above is cleared. The identities, traced rather than assumed:

| construct | identified as | accession | how it was traced |
|---|---|---|---|
| Bgl1p / Cel3A | *S. fibuligera* β-glucosidase 1 | `P22506` | **named as "Bgl1p" in the 2015 Methods**, which is a gene-name match, not arithmetic |
| CelA | *C. thermocellum* endoglucanase A | `A3DC29` | named with source organism in the 2015 Methods |
| α-amylase (2015) | *A. oryzae* α-amylase, Taka-amylase A | `P0C1B3` | named with source organism in the 2015 Methods |
| rXylB | *A. niger* endo-1,4-xylanase B | `P55330` | 2016 Methods cite the plasmid to Ruanglek 2007, "endo-1,4-xylanase from *Aspergillus niger*" |
| rPhyA | *Aspergillus* phytase A | `P34752` | 2016 Methods cite the plasmid to Promdonkoy 2009, which describes *A. japonicus* and *A. niger* phytases, both 468 aa |

**`glyc-1`'s accession doubt is resolved and my check was the misleading one.**
I held Cel3A out because its sequon count was 14 against a stated 16. The 2015
paper names the same construct **Bgl1p**, a direct gene-name match to `P22506`.
**The discrepancy was in my motif count versus NetNGlyc's filtered prediction,
not in the accession.** A weaker check overrode a stronger one that I did not
have yet; the lesson is that a numeric near-miss is not evidence of
misidentification.

**`rPhyA` remains ambiguous between two 468-aa *Aspergillus* phytases** —
`PhyA86` (*A. japonicus*) and `PhyA170` (*A. niger*). `P34752` is the reviewed
*A. niger* entry and stands for the family. Both are fungal PhyA histidine acid
phosphatases with conserved disulfides, so the ambiguity does not change the
test outcome below, but it is not fully pinned.

## What these rows did to the frozen rule

**They broke it.** Full account in
[`reports/08-frozen-rule-tested-and-failed.md`](../reports/08-frozen-rule-tested-and-failed.md).

1 consistent, 1 false positive, 1 **wrong rejection**, 2 abstentions, on 5 rows.
The premise — that PDI cannot help a protein without disulfides — is false and
has been known false since 1995.

**Pairs now available:** `upr-1`, `glyc-1`, `ssa1-1`, `pdi-4`, plus `pdi-5` as
three same-direction rows. That is **6 pairs** counting the two already frozen,
which reaches the lower bound of the 8-12 target band's purpose: the master
plan's kill criterion was "fewer than 6 differential pairs cannot settle
discrimination." **We are now at the edge of being able to settle it — and the
first thing it settled was a failure.**
