"""Curated per-protein annotations, read from UniProt flat files.

WHY THIS FILE EXISTS
--------------------
scripts/chassis_resolve.py has been computing disulfide pairs as
`cysteine_count // 2`. Against UniProt's curated DISULFID annotations that
heuristic is wrong for 7 of our 17 validation proteins (41%), and it is wrong in
the one place that carried a decision: interleukin-1 beta has 5 cysteines, so the
heuristic says 2 pairs, and UniProt's curators say 0 - the cysteines are free.

A protein disulfide isomerase makes and reshuffles disulfide bonds. If a protein
forms none, PDI cannot help it. That is enzymology, not a fitted rule, and it is
the first trigger this project has that can return a confident NO.

THE PART THAT STOPS THIS BEING A CHEAT
--------------------------------------
"No DISULFID annotation" does not mean "no disulfides". It can equally mean
nobody has looked. UniProt does not distinguish the two in its feature table, so
this module reads a second signal: whether the entry has any experimentally
determined 3D structure.

    annotated disulfides >= 1                     -> HAS them
    0 annotated, and PDB structures exist         -> KNOWN ABSENT
    0 annotated, and no PDB structure             -> UNKNOWN, say so

The middle case is a fact. The bottom case is ignorance, and the layer that uses
this must answer "cannot say" rather than "no". On our own set that distinction
is load-bearing: interleukin-1 beta falls in the middle (64 structures, no
disulfides) and S. pombe acid phosphatase falls at the bottom (no structures),
and getting those two confused would turn a correct refusal into a wrong answer.

SOURCE
------
UniProtKB flat files, one per accession, under data/uniprot-features/, fetched
from https://rest.uniprot.org/uniprotkb/<ACC>.txt. Recorded in
data/P0-SOURCES.md. Registered as PRM-uniprot-curated-features, grade B.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FEATDIR = os.path.join(ROOT, "data", "uniprot-features")

CITATION = ("UniProt Consortium. UniProt: the Universal Protein Knowledgebase. "
            "Nucleic Acids Res. Entries read as flat files from "
            "https://rest.uniprot.org/uniprotkb/<ACC>.txt")

# Evidence states for a yes/no/unknown structural fact.
HAS = "has"
KNOWN_ABSENT = "known_absent"
UNKNOWN = "unknown"


def path_for(acc):
    return os.path.join(FEATDIR, acc + ".txt")


def available(acc):
    p = path_for(acc)
    return os.path.exists(p) and os.path.getsize(p) > 0


def read(acc):
    """Parse one UniProt flat file. Returns None if it is not on disk.

    Every field is read from the file. Nothing here is inferred from sequence,
    and nothing is defaulted to a convenient value: a field that cannot be read
    comes back as None or UNKNOWN, never as zero.
    """
    if not available(acc):
        return None
    txt = open(path_for(acc), encoding="utf-8", errors="replace").read()

    ident = re.search(r"^ID   (\S+)\s+(Reviewed|Unreviewed);", txt, re.M)
    organism = re.search(r"^OS   (.+?)\.?\s*$", txt, re.M)
    name = re.search(r"^DE   RecName: Full=([^;{]+)", txt, re.M)

    disulfides = re.findall(r"^FT   DISULFID\s+(\S+)", txt, re.M)
    carbohyd = re.findall(r"^FT   CARBOHYD\s+(\S+)", txt, re.M)
    n_linked = len(re.findall(r"^FT                   /note=\"N-linked", txt, re.M))
    pdb = len(re.findall(r"^DR   PDB;", txt, re.M))
    has_3d = "3D-structure" in txt

    n_ss = len(disulfides)
    reviewed = (ident.group(2) == "Reviewed") if ident else False
    if n_ss > 0:
        ss_state = HAS
    elif reviewed and (pdb > 0 or has_3d):
        ss_state = KNOWN_ABSENT
    else:
        # Either nobody has solved a structure, or the entry is UNREVIEWED and
        # so was never curated for features at all. An unreviewed entry's empty
        # feature table carries no information no matter how many PDB entries it
        # links to. Q51723 (P. furiosus beta-glucosidase) is exactly this case:
        # unreviewed, 3 structures, no DISULFID lines - and PDI overexpression
        # did help it in the published campaign. Calling that "known absent"
        # would have produced a confident wrong answer.
        ss_state = UNKNOWN

    return {
        "accession": acc,
        "entry_name": ident.group(1) if ident else None,
        "reviewed": (ident.group(2) == "Reviewed") if ident else None,
        "protein_name": name.group(1).strip() if name else None,
        "organism": organism.group(1).strip() if organism else None,
        "disulfides_annotated": n_ss,
        "disulfide_state": ss_state,
        "glycosites_annotated": len(carbohyd),
        "n_linked_annotated": n_linked,
        "pdb_structures": pdb,
        "has_3d_evidence": bool(has_3d),
    }


def evidence_sentence(a):
    """One line a reader can check, stating what is known and how well."""
    if a is None:
        return "no curated annotation on disk for this accession"
    if a["disulfide_state"] == HAS:
        return ("UniProt annotates %d disulfide bond(s); entry is %s"
                % (a["disulfides_annotated"],
                   "reviewed" if a["reviewed"] else "unreviewed"))
    if a["disulfide_state"] == KNOWN_ABSENT:
        return ("reviewed entry, %d experimental 3D structure(s), and no "
                "annotated disulfide bonds, so the absence is a structural "
                "finding rather than a gap" % a["pdb_structures"])
    if not a["reviewed"]:
        return ("entry is UNREVIEWED, so its empty feature table was never "
                "curated and says nothing about disulfides (%d PDB entries "
                "notwithstanding)" % a["pdb_structures"])
    return ("reviewed entry with no annotated disulfide bonds and no "
            "experimental 3D structure, so whether it forms any is UNKNOWN, "
            "not known to be none")


def main():
    import sys
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    accs = sorted(f[:-4] for f in os.listdir(FEATDIR) if f.endswith(".txt")) \
        if os.path.isdir(FEATDIR) else []
    if not accs:
        print("No annotation files under data/uniprot-features/.")
        print("Fetch them with the command in data/P0-SOURCES.md.")
        return 1
    print("CURATED ANNOTATIONS  (%d accessions)" % len(accs))
    print(CITATION)
    print()
    print("%-9s %-5s %4s %4s %4s  %-13s %s"
          % ("acc", "revwd", "SS", "glyc", "PDB", "SS state", "protein"))
    print("-" * 94)
    counts = {HAS: 0, KNOWN_ABSENT: 0, UNKNOWN: 0}
    for acc in accs:
        a = read(acc)
        counts[a["disulfide_state"]] += 1
        print("%-9s %-5s %4d %4d %4d  %-13s %s"
              % (acc, "yes" if a["reviewed"] else "no",
                 a["disulfides_annotated"], a["glycosites_annotated"],
                 a["pdb_structures"], a["disulfide_state"],
                 (a["protein_name"] or "")[:36]))
    print()
    print("  forms disulfides            : %d" % counts[HAS])
    print("  known to form none          : %d" % counts[KNOWN_ABSENT])
    print("  UNKNOWN whether it forms any: %d" % counts[UNKNOWN])
    print()
    print("  The third group is the honest one. For those proteins no")
    print("  disulfide-based trigger may return an answer in either direction.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
