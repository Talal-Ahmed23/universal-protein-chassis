# Exactly where every P0 file came from

Binary downloads (`.mat`, `.xlsx`) are **not committed**, in keeping with this
repository's rule that large third-party source data is fetched rather than
vendored. The commands below reproduce them byte for byte. Text files small
enough to review are committed.

Run from the repository root.

```bash
mkdir -p data/ecmodels data/brenda data/proteome data/modomics data/sgd

# P0.3 / P0.4 — enzyme-constrained yeast model (GECKO 2), SysBioChalmers/ecModels
curl -sL -o data/ecmodels/ecYeastGEM.mat       https://raw.githubusercontent.com/SysBioChalmers/ecModels/master/ecYeastGEM/model/ecYeastGEM.mat
curl -sL -o data/ecmodels/ecYeastGEM_batch.mat https://raw.githubusercontent.com/SysBioChalmers/ecModels/master/ecYeastGEM/model/ecYeastGEM_batch.mat
curl -sL -o data/ecmodels/ecYeastGEM_kcatModifications.txt https://raw.githubusercontent.com/SysBioChalmers/ecModels/master/ecYeastGEM/model/ecYeastGEM_kcatModifications.txt

# P0.3 — the kcat table GECKO matches against, SysBioChalmers/GECKO
curl -sL -o data/brenda/max_KCAT.txt https://raw.githubusercontent.com/SysBioChalmers/GECKO/main/databases/max_KCAT.txt

# P0.2 — absolute yeast proteome, Ho/Baryshnikova/Brown 2018 Table S3
#   Cell Systems 6(2):192-205, doi:10.1016/j.cels.2017.12.004, PMID 29361465
curl -sL -o data/proteome/ho2018-mmc4.xlsx https://ars.els-cdn.com/content/image/1-s2.0-S240547121730546X-mmc4.xlsx
curl -sL -o data/proteome/ho2018-mmc3.xlsx https://ars.els-cdn.com/content/image/1-s2.0-S240547121730546X-mmc3.xlsx

# P0.2 — PaxDb yeast integrated set, kept as the unrun cross-check
curl -sL -o data/proteome/paxdb-4932-integrated.txt https://pax-db.org/downloads/latest/datasets/4932/4932-WHOLE_ORGANISM-integrated.txt

# P0.2 — proteomics abundances shipped with GECKO (Lahtvee et al.), kept for reference
curl -sL -o data/proteome/gecko-proteomics-lahtvee.tsv https://raw.githubusercontent.com/SysBioChalmers/GECKO/main/tutorials/full_ecModel/data/proteomics.tsv

# P0.6 — tRNA modifications, MODOMICS
curl -sL -o data/modomics/modomics-scerevisiae-trna.json "https://www.genesilico.pl/modomics/api/sequences?organism=Saccharomyces%20cerevisiae"

# unplanned — per-protein physicochemical properties, SGD
curl -sL -o data/sgd/protein_properties.tab http://sgd-archive.yeastgenome.org/curation/calculated_protein_info/protein_properties.tab
```

Then regenerate the derived table and every number in
`protocol/data-inventory-v1.md`:

```bash
python -I scripts/proteome_absolute.py
python -I scripts/p0_inventory.py
```

**Retrieved 2026-11-11.** None of these sources is versioned by the provider in
a way this project can pin, so a later fetch may differ. If a number in the
inventory stops reproducing, that is the first thing to check.

## AAindex1 — amino-acid property scales (added 2026-12-05, for reports/06)

```
mkdir -p data/aaindex
curl -sL -o data/aaindex/aaindex1 \
  https://www.genome.jp/ftp/db/community/aaindex/aaindex1
```

566 entries. `scripts/secrify_features.py` reads five by accession
(`CHOP780201`, `NAGK730103`, `BHAR880101`, `KRIW790103`; `FAUJ880103` resolved but
unused) and prints each one's citation line, so the numbers it uses are checkable
against this file. Not versioned by the provider.

## UniProt curated feature annotations (added 2026-12-05, for P1.2)

```
mkdir -p data/uniprot-features
for A in $(cut -f1 validation/targets-v1.tsv | grep -E '^[A-Z][0-9]' | sort -u); do
  curl -s "https://rest.uniprot.org/uniprotkb/$A.txt" -o "data/uniprot-features/$A.txt"
done
```

17 flat files, one per validation accession. `scripts/annotations.py` reads
DISULFID and CARBOHYD features, the Reviewed/Unreviewed flag and the PDB
cross-reference count. The PDB count and review flag are what let the layer
distinguish "known to form no disulfides" from "nobody has looked" — see
`chassis/interventions-v1.json`. Not versioned by the provider; a later fetch
may differ as curation advances.

## New-candidate sequences for P1.5 (added 2026-12-06)

```
mkdir -p data/uniprot-v2
for A in P22506 P22507 A3DC29 P62694 P07982 P00692 P07981; do
  curl -s "https://rest.uniprot.org/uniprotkb/$A.fasta" -o "data/uniprot-v2/$A.fasta"
done
```

Candidate proteins for the expanded validation set. Which of them become rows,
and which are held out and why, is recorded in `validation/candidates-v2.md`.
`P22507` is downloaded only to document that it was considered and rejected as
the identity of the Cel3A construct.
