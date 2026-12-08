"""The published BiP Score, implemented from the primary source, and tested.

WHAT CHANGED ON 2026-12-08
--------------------------
reports/10-bip-motif-tested-and-failed.md recorded route 1 as BLOCKED, not
refuted: the graded matrix existed only in a paywalled 1993 paper and the
coarse motif quoted in its successors was useless because it marked every
protein positive.

The project owner supplied the paper. The matrix is now in
params/bip-score-matrix-v1.tsv, transcribed from Figure 4 and cross-checked
against 20 separate statements the paper's own prose makes about it.

So this script tests the thing report 10 could not: the REAL graded score.

THE ALGORITHM IS THE PAPER'S, NOT A REINVENTION
-----------------------------------------------
From Experimental Procedures, Blond-Elguindi et al., Cell 1993;75(4):717-28,
doi:10.1016/0092-8674(93)90492-9:

    "For each seven residue sequence, the program computes a score:
     S(n) = sum s(i,p) ... where s(i,p) is a parameter related to the
     probability of finding a residue of type p ... at position i in the seven
     residue sequence beginning at position n in the polypeptide sequence."

A window's score is the sum of its seven table entries. Nothing is normalised,
weighted or tuned here. No threshold is invented: the three used below are all
published and each is printed with its source.

THE SIGNAL PEPTIDE MUST COME OFF, AND THE PAPER IS WHY
------------------------------------------------------
    "analysis using the BiP Score program of a collection of 85 signal
     sequences ... indicates that they all contain potential BiP-binding
     sequences, the great majority having scores between 10 and 31."

Signal peptides score high by construction. scripts/bip_motif.py scanned full
precursors and that was a real defect in it. This script scores the MATURE
chain, cutting at UniProt's curated SIGNAL feature, and refuses to quietly
treat a precursor as mature: every protein's output says which it used.

WHAT IS PREDICTED, BEFORE ANY RESULT IS READ
--------------------------------------------
Same direction as report 10, so the two are comparable: for MOD-bip to help,
BiP must have something to bind, so HELPED proteins should carry higher BiP
scores than NOT-HELPED ones.

The decisive cheap case is still pair bip-1, prochymosin (helped) against
thaumatin (not helped), named in protocol/why-it-does-not-discriminate-v1.md
before any of this was built.

The opposite is possible and is not what is claimed: a protein saturated with
strong sites may be hopeless rather than rescuable. Both directions are
printed.

WHAT THIS SCRIPT IS NOT
-----------------------
It is not a trigger and it changes no frozen file. It is an investigation, like
scripts/secrify_features.py and scripts/bip_motif.py. If it succeeds, the
trigger is written afterwards, deliberately, at a re-freeze - not here.

Run:  python -I scripts/bip_score.py
"""
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MATRIX = os.path.join(ROOT, "params", "bip-score-matrix-v1.tsv")
FASTA_DIR = os.path.join(ROOT, "data", "uniprot")
FEATDIR = os.path.join(ROOT, "data", "uniprot-features")
ANSWERS = os.path.join(ROOT, "validation", "answers-v3.tsv")

WINDOW = 7

# Every threshold here is published. The source is printed beside each.
THRESHOLDS = [
    (6,  "Foresti et al. 2003, doi:10.1105/tpc.013144, reports sites > 6"),
    (10, "Knarr et al. 1999, doi:10.1074/jbc.274.42.29850: ~80% of peptides "
         "scoring >= 10 bound BiP"),
]

BIP_PAIRS = ("bip-1", "bip-2", "bip-3", "ssa1-1")


def line(ch="-", n=78):
    print(ch * n)


def head(t):
    line("=")
    print(t)
    line("=")


def load_matrix():
    """Read s(i,p). Returns {aa1: [7 ints]} and fails loudly if malformed."""
    m = {}
    for ln in open(MATRIX, encoding="utf-8"):
        if ln.startswith("#") or not ln.strip():
            continue
        f = ln.rstrip("\n").split("\t")
        if f[0] == "aa3":
            continue
        if len(f) != 9:
            raise SystemExit("bip-score-matrix-v1.tsv: bad row: " + ln[:40])
        m[f[1]] = [int(x) for x in f[2:9]]
    if len(m) != 20:
        raise SystemExit("bip-score-matrix-v1.tsv: expected 20 residues, got %d"
                         % len(m))
    lo = min(min(v) for v in m.values())
    hi = max(max(v) for v in m.values())
    if (lo, hi) != (-12, 12):
        raise SystemExit("matrix range is %d..%d; the paper states -12..+12. "
                         "Transcription is wrong - stop and recheck." % (lo, hi))
    return m


def read_fasta(acc):
    p = os.path.join(FASTA_DIR, acc + ".fasta")
    if not os.path.exists(p):
        return None
    return "".join(l.strip() for l in open(p, encoding="utf-8",
                                           errors="replace")
                   if not l.startswith(">")).upper()


def signal_end(acc):
    """Last residue of the curated signal peptide, or None if not annotated."""
    p = os.path.join(FEATDIR, acc + ".txt")
    if not os.path.exists(p):
        return None
    txt = open(p, encoding="utf-8", errors="replace").read()
    m = re.search(r"^FT   SIGNAL\s+(\d+)\.\.(\d+)", txt, re.M)
    return int(m.group(2)) if m else None


def score_all(seq, m):
    """Score every 7-residue window. Unknown residues make a window unscorable."""
    out = []
    for i in range(len(seq) - WINDOW + 1):
        w = seq[i:i + WINDOW]
        if any(c not in m for c in w):
            continue
        out.append(sum(m[c][j] for j, c in enumerate(w)))
    return out


def read_answers():
    rows, bad = [], []
    for ln in open(ANSWERS, encoding="utf-8", errors="replace"):
        if ln.startswith("#") or not ln.strip():
            continue
        f = ln.rstrip("\n").split("\t")
        if len(f) < 5:
            bad.append(ln.strip()[:60])
            continue
        rows.append((f[0], f[2], f[4]))
    if bad:
        print("!! unparseable rows, NOT counted anywhere:")
        for b in bad:
            print("   " + b)
    return rows


def main():
    m = load_matrix()
    head("THE PUBLISHED BiP SCORE, RUN ON THE VALIDATION SET")
    print("Matrix: params/bip-score-matrix-v1.tsv, 20 residues x 7 positions,")
    print("from Figure 4 of Blond-Elguindi et al., Cell 1993;75(4):717-28,")
    print("doi:10.1016/0092-8674(93)90492-9. Range check -12..+12 PASSED.")
    print()
    print("Score of a window = sum of its 7 table entries. The paper's own")
    print("formula. Nothing is tuned, normalised or fitted in this script.")
    print()
    print("Reference distributions from the paper itself:")
    print("  114 BiP-BINDING peptides     scored -10 to +38 (8 of 114 below 0)")
    print("  114 NON-binding peptides     scored -22 to  +9 (majority <= 0)")

    rows = read_answers()
    data = {}
    for acc, _, _ in rows:
        if acc in data:
            continue
        s = read_fasta(acc)
        if not s:
            continue
        cut = signal_end(acc)
        mature = s[cut:] if cut else s
        sc = score_all(mature, m)
        data[acc] = dict(
            full_len=len(s), cut=cut, mature_len=len(mature),
            best=max(sc) if sc else None,
            n6=sum(1 for x in sc if x > 6),
            n10=sum(1 for x in sc if x >= 10),
            per100_10=(100.0 * sum(1 for x in sc if x >= 10) / len(sc))
            if sc else 0.0,
            mean=(sum(sc) / len(sc)) if sc else None,
        )

    # ------------------------------------------------------------ the pairs
    head("THE PAIRS")
    print("'sig' is the curated UniProt SIGNAL end that was cut off.")
    print("'none' means NO signal peptide is annotated and the FULL chain was")
    print("scored - which the paper warns inflates scores. Flagged, not hidden.")
    print()
    verdicts = []
    for pair in BIP_PAIRS:
        members = [(a, o) for a, p, o in rows if p == pair]
        if not members:
            continue
        print("pair " + pair)
        print("  %-9s %-11s %6s %5s %6s %6s %7s %8s" %
              ("acc", "outcome", "mature", "sig", "best", ">6", ">=10",
               ">=10/100"))
        for acc, outcome in members:
            d = data.get(acc)
            if not d:
                continue
            print("  %-9s %-11s %6d %5s %6d %6d %7d %8.2f" %
                  (acc, outcome, d["mature_len"],
                   str(d["cut"]) if d["cut"] else "none",
                   d["best"], d["n6"], d["n10"], d["per100_10"]))
        helped = [data[a] for a, o in members if o == "helped" and a in data]
        nots = [data[a] for a, o in members if o == "not_helped" and a in data]
        if helped and nots:
            for key in ("best", "n10", "per100_10"):
                hmin, hmax = min(x[key] for x in helped), max(x[key] for x in helped)
                nmin, nmax = min(x[key] for x in nots), max(x[key] for x in nots)
                if hmin > nmax:
                    v = "SEPARATES, helped HIGHER (as predicted)"
                elif hmax < nmin:
                    v = "SEPARATES, helped LOWER (opposite to prediction)"
                else:
                    v = "overlaps - does not separate"
                verdicts.append(v)
                print("    %-10s helped[%.2f..%.2f] not[%.2f..%.2f]  %s" %
                      (key, hmin, hmax, nmin, nmax, v))
        else:
            print("    not a differential pair for this test "
                  "(no helped/not_helped contrast)")
        print()

    head("TALLY")
    asp = sum(1 for v in verdicts if "as predicted" in v)
    opp = sum(1 for v in verdicts if "opposite" in v)
    ovl = sum(1 for v in verdicts if "overlaps" in v)
    print("  separates, as predicted : %d" % asp)
    print("  separates, opposite     : %d" % opp)
    print("  overlaps                : %d" % ovl)
    print("  total verdicts          : %d" % len(verdicts))
    print()
    print("For comparison, scripts/bip_motif.py scored 7 / 7 / 4 on the coarse")
    print("motif. A near-even split here means the graded matrix adds nothing")
    print("on this set either.")

    # ------------------------------------------------------- whole-set view
    # ------------------------------------------------------- THE BASELINE
    head("THE BASELINE THAT MUST BE BEATEN - MATURE LENGTH ALONE")
    print("n10 counts windows above a threshold, so it rises with length for")
    print("no biological reason. Before claiming n10 carries signal, the same")
    print("test is run on mature length, which contains no biology at all.")
    print()
    for pair in BIP_PAIRS:
        members = [(a, o) for a, p_, o in rows if p_ == pair]
        helped = [data[a]["mature_len"] for a, o in members
                  if o == "helped" and a in data]
        nots = [data[a]["mature_len"] for a, o in members
                if o == "not_helped" and a in data]
        if not (helped and nots):
            continue
        if min(helped) > max(nots):
            v = "SEPARATES, helped LONGER"
        elif max(helped) < min(nots):
            v = "SEPARATES, helped SHORTER"
        else:
            v = "overlaps"
        print("  %-9s length helped%s not%s  ->  %s"
              % (pair, sorted(helped), sorted(nots), v))
    print()
    print("  If length separates the same pairs in the same direction, then")
    print("  n10 has not been shown to carry anything length does not.")

    head("EVERY PROTEIN IN THE SET, for context")
    print("  %-9s %6s %5s %6s %7s %8s" %
          ("acc", "mature", "sig", "best", ">=10", ">=10/100"))
    for acc in sorted(data):
        d = data[acc]
        print("  %-9s %6d %5s %6d %7d %8.2f" %
              (acc, d["mature_len"], str(d["cut"]) if d["cut"] else "none",
               d["best"], d["n10"], d["per100_10"]))

    head("WHAT THIS RUN CANNOT ESTABLISH")
    print("- The matrix is from bovine/mouse BiP. Yeast Kar2p is an assumed")
    print("  transfer, grade C.")
    print("- ssa1-1 tests CYTOSOLIC Ssa1p, routed to MOD-bip by")
    print("  validation/mapping-v3.tsv. This matrix is for ER BiP. That")
    print("  mapping is this project's assumption and may simply be wrong.")
    print("- 2 contrasting pairs. Far too few to conclude either way.")
    print("- Whether BiP CAN bind is not whether adding BiP RAISES YIELD. That")
    print("  depends on the rate-limiting step. See")
    print("  protocol/why-it-does-not-discriminate-v1.md section 1.4.")
    print("- 140 values were transcribed by eye; the paper's prose pins about")
    print("  25 of them. A single mistyped cell would not be caught by the")
    print("  range check alone.")
    print("- No frozen rule was read, written or changed by this script.")


if __name__ == "__main__":
    main()
