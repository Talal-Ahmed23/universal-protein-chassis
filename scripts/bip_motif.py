"""Route 1 first test — does a LOCAL, POSITIONAL BiP feature separate the pairs?

WHY THIS IS THE NEXT THING
--------------------------
protocol/why-it-does-not-discriminate-v1.md argued that every feature this
project computes is a whole-protein average or count, while BiP recognition is
local and positional, so averaging destroys the signal. That document named one
concrete fix and gated it on a condition: obtain the PUBLISHED numbers rather
than reconstruct them from memory.

WHAT WAS AND WAS NOT OBTAINED, 2026-12-08
-----------------------------------------
NOT OBTAINED: the BiP Score matrix itself (20 amino acids x 7 positions). It
exists only in Blond-Elguindi et al., Cell 1993;75(4):717-28,
doi:10.1016/0092-8674(93)90492-9. cell.com serves the abstract and the
reference list; the body is paywalled. Both later papers that USE the matrix
state that it was published in that one and do not reprint it:

  Knarr et al., J Biol Chem 1995;270:27589-94, doi:10.1074/jbc.270.46.27589
  Knarr et al., J Biol Chem 1999;274(42):29850-7, doi:10.1074/jbc.274.42.29850

and the 1999 paper's own MODIFIED matrix is explicitly deferred in its text:
"The details of this analysis will be presented elsewhere."

So the matrix is not available and NOTHING HERE RECONSTRUCTS IT.

OBTAINED: the motif, quoted verbatim from Knarr et al. 1999 (retrieved via the
JBC archive, which serves that paper's full text free):

    "The binding motif derived in that study could be best described as
     Hy(Trp/X)HyXHyXHy, where Hy is a large hydrophobic or aromatic acid and X
     is any amino acid. Binding normally required that a minimum of any two of
     the Hy positions be occupied."

Also obtained, same paper, as an independent check on residue weighting:

    Trp "constitutes only 2% of the 1721 amino acids in the proteins
     analyzed, [but] it constitutes 11% of the amino acids in the BiP-binding
     peptides that we have identified"

THE MOTIF IS WEAKER THAN THE MATRIX, AND THAT IS STATED NOT HIDDEN
------------------------------------------------------------------
The matrix gives a graded score per residue per position. The motif gives a
yes/no pattern. The matrix's published accuracy (about 50% of predicted sites
confirmed at scores >= 10; about 80% with the modified matrix at >= 11) DOES
NOT TRANSFER to the motif, and no accuracy figure is claimed here.

ONE DEFINITION IS MINE, NOT THE PAPER'S, AND IT IS THE WEAK POINT
-----------------------------------------------------------------
The paper says "a large hydrophobic or aromatic acid" and does not enumerate
the residues. Choosing that set is an operationalisation by this project, and a
wrong choice could manufacture or destroy a result. So THREE sets are computed
and all three are printed. If they disagree, the conclusion rests on my choice
and must be reported as such.

WHAT IS PREDICTED, BEFORE ANY RESULT IS READ
--------------------------------------------
MOD-bip supplies more BiP. For that to raise yield, BiP must be able to act on
the product, so the product must contain sites BiP can bind. The directional
claim is therefore:

    HELPED proteins carry MORE or STRONGER BiP-binding windows than
    NOT-HELPED proteins.

The specific case that settles it cheaply is pair bip-1: bovine prochymosin
(helped) against thaumatin I (not helped). If those two do not separate, the
route named in protocol/why-it-does-not-discriminate-v1.md is dead.

The opposite reading is possible and is NOT what is claimed: a protein saturated
with sticky patches might be hopeless rather than rescuable. Both directions are
printed so the result can be read against the stated expectation rather than
after the fact.

WHAT THIS SCRIPT IS NOT
-----------------------
It is not a model, it fits nothing, and it changes no frozen rule. It is the
same kind of object as scripts/secrify_features.py: a cheap check run BEFORE
building, whose job is to kill a bad idea early. The denominators are tiny and
the script prints them.

Run:  python -I scripts/bip_motif.py
"""
import os
import re
import sys
from collections import OrderedDict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FASTA_DIR = os.path.join(ROOT, "data", "uniprot")
ANSWERS = os.path.join(ROOT, "validation", "answers-v3.tsv")

WINDOW = 7                 # Knarr 1999: "a moving window of seven residues"
HY_POS = (0, 2, 4, 6)      # the four Hy slots of Hy(Trp/X)HyXHyXHy, 0-indexed
TRP_POS = 1                # the (Trp/X) slot
MIN_HY = 2                 # "a minimum of any two of the Hy positions"

# The paper says "large hydrophobic or aromatic" and stops there. These three
# readings of that phrase are all plausible. None of them is the paper's.
HY_SETS = OrderedDict([
    ("aromatic+aliphatic", set("WFYLIVM")),
    ("aromatic only",      set("WFY")),
    ("wide hydrophobic",   set("WFYLIVMAC")),
])

# Which pairs test an intervention routed to MOD-bip, per validation/mapping-v3.tsv.
BIP_PAIRS = ("bip-1", "bip-2", "bip-3", "ssa1-1")


def line(ch="-", n=78):
    print(ch * n)


def head(t):
    line("=")
    print(t)
    line("=")


def read_fasta(acc):
    p = os.path.join(FASTA_DIR, acc + ".fasta")
    if not os.path.exists(p):
        return None
    seq = []
    for ln in open(p, encoding="utf-8", errors="replace"):
        if not ln.startswith(">"):
            seq.append(ln.strip())
    return "".join(seq).upper()


def read_answers():
    """Return [(acc, pair, outcome)] and loudly report anything unclassifiable."""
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
        print("!! rows this script could not parse, NOT counted anywhere:")
        for b in bad:
            print("   " + b)
    return rows


def scan(seq, hy):
    """Count motif-qualifying 7-residue windows. Returns a dict of counts."""
    n_ok = n_full = n_trp = 0
    best = 0
    if not seq or len(seq) < WINDOW:
        return dict(windows=0, qualifying=0, full4=0, trp2=0, best=0, per100=0.0)
    total = len(seq) - WINDOW + 1
    for i in range(total):
        w = seq[i:i + WINDOW]
        k = sum(1 for p in HY_POS if w[p] in hy)
        if k > best:
            best = k
        if k >= MIN_HY:
            n_ok += 1
            if k == 4:
                n_full += 1
            if w[TRP_POS] == "W":
                n_trp += 1
    return dict(windows=total, qualifying=n_ok, full4=n_full, trp2=n_trp,
                best=best, per100=100.0 * n_ok / total)


def main():
    head("ROUTE 1 TEST - A LOCAL POSITIONAL BiP MOTIF, NOT A WHOLE-PROTEIN MEAN")
    print("Motif: Hy(Trp/X)HyXHyXHy, >= 2 of 4 Hy positions occupied.")
    print("Source: Knarr et al., J Biol Chem 1999;274(42):29850-7,")
    print("        doi:10.1074/jbc.274.42.29850, quoting Blond-Elguindi et al.,")
    print("        Cell 1993;75(4):717-28, doi:10.1016/0092-8674(93)90492-9.")
    print()
    print("THE MATRIX ITSELF WAS NOT OBTAINED. This is the motif only, which is")
    print("weaker. No accuracy figure from either paper applies to it.")
    print()
    print("Sequences are FULL UniProt chains, signal peptide INCLUDED. A real")
    print("implementation should score the mature chain; this does not, and that")
    print("is a known difference from what the cell sees.")

    rows = read_answers()
    seqs = {}
    for acc, _, _ in rows:
        if acc not in seqs:
            seqs[acc] = read_fasta(acc)
    missing = [a for a, s in seqs.items() if not s]
    if missing:
        print("\n!! no sequence on disk, excluded: " + ", ".join(sorted(missing)))

    # ---------------------------------------------------------------- pairs
    for hyname, hy in HY_SETS.items():
        head("Hy = " + hyname + "  (" + "".join(sorted(hy)) + ")")
        print("THIS SET IS THIS PROJECT'S CHOICE, NOT THE PAPER'S.")
        print()
        for pair in BIP_PAIRS:
            members = [(a, o) for a, p, o in rows if p == pair]
            if not members:
                continue
            print("pair " + pair)
            print("  %-10s %-12s %8s %8s %7s %7s %7s" %
                  ("acc", "outcome", "len", "qual/100", "full4", "trp@2", "best"))
            for acc, outcome in members:
                s = seqs.get(acc)
                if not s:
                    continue
                r = scan(s, hy)
                print("  %-10s %-12s %8d %8.1f %7d %7d %7d" %
                      (acc, outcome, len(s), r["per100"], r["full4"],
                       r["trp2"], r["best"]))
            # does this pair separate, and in which direction?
            helped = [scan(seqs[a], hy) for a, o in members
                      if o == "helped" and seqs.get(a)]
            nots = [scan(seqs[a], hy) for a, o in members
                    if o == "not_helped" and seqs.get(a)]
            if helped and nots:
                for key in ("per100", "full4", "trp2"):
                    hmin = min(x[key] for x in helped)
                    hmax = max(x[key] for x in helped)
                    nmin = min(x[key] for x in nots)
                    nmax = max(x[key] for x in nots)
                    if hmin > nmax:
                        verd = "SEPARATES, helped HIGHER (as predicted)"
                    elif hmax < nmin:
                        verd = "SEPARATES, helped LOWER (opposite to prediction)"
                    else:
                        verd = "overlaps - does not separate"
                    print("    %-9s helped[%.1f..%.1f] not[%.1f..%.1f]  %s" %
                          (key, hmin, hmax, nmin, nmax, verd))
            else:
                print("    not a differential pair for this test "
                      "(no helped/not_helped contrast present)")
            print()

    # ------------------------------------------------- Trp enrichment check
    head("INDEPENDENT CHECK - Trp fraction")
    print("Knarr 1999: Trp is 2% of residues in the proteins they analysed but")
    print("11% of residues in confirmed BiP-binding peptides. If Trp content")
    print("carried the signal on our set, helped proteins would be Trp-rich.")
    print()
    print("  %-10s %-12s %8s %8s" % ("acc", "outcome", "len", "Trp %"))
    grp = {"helped": [], "not_helped": []}
    seen = set()
    for acc, pair, outcome in rows:
        if pair not in BIP_PAIRS or acc in seen:
            continue
        seen.add(acc)
        s = seqs.get(acc)
        if not s:
            continue
        frac = 100.0 * s.count("W") / len(s)
        print("  %-10s %-12s %8d %8.2f" % (acc, outcome, len(s), frac))
        if outcome in grp:
            grp[outcome].append(frac)
    if grp["helped"] and grp["not_helped"]:
        h = sum(grp["helped"]) / len(grp["helped"])
        n = sum(grp["not_helped"]) / len(grp["not_helped"])
        print()
        print("  mean Trp%%: helped %.2f (n=%d), not helped %.2f (n=%d)"
              % (h, len(grp["helped"]), n, len(grp["not_helped"])))
        print("  NOTE: means over single digits of proteins. Not a result.")

    # ----------------------------------------------------------- the limits
    head("WHAT THIS RUN CANNOT ESTABLISH")
    print("- The matrix was not obtained, so this is the motif only.")
    print("- 'Large hydrophobic or aromatic' was operationalised by this")
    print("  project three ways. If the three disagree, the answer is mine and")
    print("  not the literature's.")
    print("- Signal peptides are included in every sequence scored.")
    print("- ssa1-1 tests cytosolic Ssa1p, routed to MOD-bip by")
    print("  validation/mapping-v3.tsv. The motif is for ER BiP. Treating them")
    print("  as one target is an assumption this project made, logged as the")
    print("  same class of transfer as using mammalian BiP data for yeast.")
    print("- Even a perfect BiP-site predictor need not predict whether adding")
    print("  BiP RAISES YIELD, which depends on which step is rate-limiting.")
    print("  See protocol/why-it-does-not-discriminate-v1.md section 1.4.")
    print("- No frozen rule was read, written or changed by this script.")


if __name__ == "__main__":
    main()
