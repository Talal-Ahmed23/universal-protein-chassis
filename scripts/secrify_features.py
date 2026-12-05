"""P1.2 first test — do SECRiFY's published features separate the pairs we failed?

WHY THIS IS THE NEXT THING
--------------------------
reports/05-retrospective-score.md found the defect: MOD-secretion fires on
"is this protein secreted" and nothing else, so the chassis gave an identical
answer to all four proteins in two differential pairs and scored 0 of 2 on
discrimination.

protocol/achievability-and-goal-v2.md then found that SECRiFY (Boone et al.,
Nat Commun 2021, doi:10.1038/s41467-021-26720-y) screened >10^5 protein
fragments in S. cerevisiae and K. phaffii and reported WHICH FEATURES carry the
secretability signal. Secretable fragments have:

    lower alpha-helical propensity      (p = 2.95e-124)
    higher random-coil propensity       (p = 1.99e-127)
    higher backbone flexibility/disorder
    a bias toward SMALLER residues
    more NEGATIVELY CHARGED residues

Those are computable from sequence today. So before building anything, the
cheapest decisive question is:

    DO THESE FEATURES SEPARATE "CHAPERONE HELPED" FROM "CHAPERONE DID NOT HELP"
    ON OUR OWN VALIDATION SET?

If they do, P1.2 has its conditional trigger and it comes from published,
externally validated work rather than from a guess. If they do not, we have
learned that cheaply instead of after building on it.

THE HYPOTHESIS IS NOT THE OBVIOUS ONE, AND THAT MATTERS
-------------------------------------------------------
SECRiFY predicts SECRETABILITY. We need to predict WHETHER A CHAPERONE HELPS.
Those are different questions and the relationship between them need not be
monotonic:

    very secretable      -> gets out unaided        -> chaperone should NOT help
    moderately difficult -> stuck at a QC step      -> chaperone MIGHT help
    hopeless             -> misfolds irrecoverably  -> chaperone CANNOT help

So the prediction is an INTERMEDIATE BAND, not a direction. A monotonic test
would miss it, which is why both are reported below.

WHERE THE NUMBERS COME FROM
---------------------------
Every amino-acid scale is read at run time from AAindex (Kawashima & Kanehisa),
data/aaindex/aaindex1, by its accession code, and the script prints the scale's
own citation line. No scale is typed into this file from memory. That is
deliberate: params/parameters-v1.json exists because a number nobody can check
is a number nobody should use, and a propensity table recalled from a paper is
exactly that kind of number.

WHAT THIS SCRIPT IS NOT
-----------------------
It is not a model and it fits nothing. It computes features and reports whether
they separate 2 differential pairs and ~14 explicitly-tested outcomes. Those
denominators are far too small for a conclusion, and the script says so in its
own output rather than leaving the reader to remember it.

Run:  python -I scripts/secrify_features.py
"""
import os
import re
import sys
from collections import OrderedDict

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
AAINDEX = os.path.join(ROOT, "data", "aaindex", "aaindex1")
FASTA_DIR = os.path.join(ROOT, "data", "uniprot")
TARGETS = os.path.join(ROOT, "validation", "targets-v1.tsv")
ANSWERS = os.path.join(ROOT, "validation", "answers-v1.tsv")

AA = "ARNDCQEGHILKMFPSTWYV"

# AAindex accessions, chosen to stand for the properties SECRiFY reported.
# The direction column records what SECRiFY found about SECRETABILITY, so that
# a result can be read against a stated expectation rather than after the fact.
SCALES = OrderedDict([
    ("helix",  ("CHOP780201", "alpha-helix frequency",  "secretable = LOWER")),
    ("coil",   ("NAGK730103", "coil frequency",         "secretable = HIGHER")),
    ("flex",   ("BHAR880101", "backbone flexibility",   "secretable = HIGHER")),
    ("volume", ("KRIW790103", "side-chain volume",      "secretable = LOWER")),
])

# The two pairs the chassis called identically. Published outcome in brackets.
PAIRS = {
    "bip-1": [("P00794", "Bovine prochymosin", "helped"),
              ("P02883", "Thaumatin I", "not helped")],
    "pdi-2": [("P02768", "Human serum albumin", "helped"),
              ("P01584", "Interleukin-1 beta", "not helped")],
}


def line(ch="-", n=78):
    print(ch * n)


def head(t):
    line("=")
    print(t)
    line("=")


def load_scales():
    """Read the named AAindex entries, returning values and their citations."""
    if not os.path.exists(AAINDEX):
        return None, None
    txt = open(AAINDEX, encoding="utf-8", errors="replace").read()
    wanted = {acc: name for name, (acc, _, _) in SCALES.items()
              for acc in [SCALES[name][0]]}
    vals, cites = {}, {}
    for block in txt.split("\n//\n"):
        m = re.search(r"^H (\S+)", block, re.M)
        if not m or m.group(1) not in wanted:
            continue
        acc = m.group(1)
        desc = re.search(r"^D (.+)$", block, re.M)
        ref = re.search(r"^R (.+)$", block, re.M)
        author = re.search(r"^A (.+)$", block, re.M)
        title = re.search(r"^T (.+)$", block, re.M)
        journal = re.search(r"^J (.+)$", block, re.M)
        # The I block holds two header lines of amino-acid pairs then the values.
        ib = re.search(r"^I\s+(.+?)\n(.*?)(?=\n[A-Z] |\Z)", block, re.M | re.S)
        if not ib:
            continue
        order = re.findall(r"([A-Z])/([A-Z])", ib.group(1))
        nums = ib.group(2).split()
        if len(order) != 10 or len(nums) < 20:
            continue
        v = {}
        ok = True
        for i, (a, b) in enumerate(order):
            for aa, raw in ((a, nums[i]), (b, nums[i + 10])):
                try:
                    v[aa] = float(raw)
                except ValueError:
                    ok = False
        if not ok or len(v) != 20:
            continue
        vals[wanted[acc]] = v
        cites[wanted[acc]] = {
            "accession": acc,
            "description": desc.group(1).strip() if desc else "",
            "authors": author.group(1).strip() if author else "",
            "title": title.group(1).strip() if title else "",
            "journal": journal.group(1).strip() if journal else "",
            "pmid": ref.group(1).strip() if ref else "",
        }
    return vals, cites


def read_fasta(acc):
    p = os.path.join(FASTA_DIR, acc + ".fasta")
    if not os.path.exists(p):
        return None
    seq = "".join(l.strip() for l in open(p, encoding="utf-8")
                  if not l.startswith(">"))
    return "".join(c for c in seq.upper() if c in AA)


def features(seq, scales):
    """SECRiFY-direction features, all plain sequence composition."""
    n = len(seq)
    f = {"length": float(n)}
    for name, v in scales.items():
        f[name] = sum(v[c] for c in seq) / n
    f["frac_neg"] = sum(seq.count(c) for c in "DE") / n
    f["net_charge"] = (sum(seq.count(c) for c in "KR") + 0.1 * seq.count("H")
                       - sum(seq.count(c) for c in "DE"))
    f["frac_cys"] = seq.count("C") / n
    return f


def read_tested_outcomes():
    """Rows where authors applied a modification and reported the result."""
    rows, skipped = [], []
    if not os.path.exists(ANSWERS):
        return rows
    for ln in open(ANSWERS, encoding="utf-8"):
        if ln.startswith("#") or not ln.strip():
            continue
        p = ln.rstrip("\n").split("\t")
        if len(p) < 5:
            continue
        acc, campaign, action, outcome = p[0], p[2], p[3], p[4].strip().lower()
        if outcome in ("helped", "not_helped", "hurt"):
            rows.append((acc, campaign, action, outcome))
        else:
            skipped.append((acc, outcome))
    # Loud, not silent. An earlier version of this script matched "not helped"
    # with a space while the file says "not_helped", and quietly dropped all 5
    # negative rows - leaving a comparison of 11 helped against 1 hurt that
    # looked like a result. Any row this function does not classify is printed.
    if skipped:
        print("  ROWS NOT CLASSIFIED BY OUTCOME (check the vocabulary):")
        for acc, outcome in skipped:
            print("      %s  outcome=%r" % (acc, outcome))
    return rows


def main():
    head("P1.2 FIRST TEST  SECRiFY'S FEATURES ON THE PAIRS WE FAILED")
    scales, cites = load_scales()
    if not scales:
        print("  AAindex not found at %s" % os.path.relpath(AAINDEX, ROOT))
        print("  Fetch: curl -sL -o data/aaindex/aaindex1 \\")
        print("    https://www.genome.jp/ftp/db/community/aaindex/aaindex1")
        return 1
    missing = [n for n in SCALES if n not in scales]
    if missing:
        print("  Could not parse these scales from AAindex: %s" % ", ".join(missing))
        return 1

    print("  Scales, read from AAindex at run time and not typed into this file:")
    for name in SCALES:
        c = cites[name]
        print("    %-7s %s  %s" % (name, c["accession"], c["description"]))
        print("            %s" % c["authors"][:70])
    print()

    # ---------------------------------------------------------- the two pairs
    head("THE TWO DIFFERENTIAL PAIRS")
    print("  One modification, two proteins, it worked for exactly one. The")
    print("  chassis gave all four an identical answer. Any usable trigger must")
    print("  take different values within at least one pair.")
    print()
    cols = ["helix", "coil", "flex", "volume", "frac_neg", "net_charge", "length"]
    pair_feats = {}
    for pid, members in PAIRS.items():
        print("  %s" % pid)
        print("    %-24s %-11s %s" % ("protein", "outcome",
                                      " ".join("%9s" % c[:9] for c in cols)))
        line()
        for acc, name, outcome in members:
            seq = read_fasta(acc)
            if seq is None:
                print("    %-24s  SEQUENCE MISSING (%s)" % (name, acc))
                continue
            f = features(seq, scales)
            pair_feats[(pid, outcome)] = f
            print("    %-24s %-11s %s"
                  % (name[:24], outcome,
                     " ".join("%9.3f" % f[c] for c in cols)))
        print()

    # Direction agreement: does the helped member sit the same side in both?
    head("DOES ANY FEATURE POINT THE SAME WAY IN BOTH PAIRS?")
    print("  A feature is only a candidate trigger if the protein that was")
    print("  HELPED sits on the same side of it in both pairs. A feature that")
    print("  flips direction between pairs separates nothing.")
    print()
    print("  %-11s %11s %11s   %s" % ("feature", "bip-1 diff", "pdi-2 diff", "verdict"))
    line()
    consistent = []
    for c in cols:
        try:
            d1 = pair_feats[("bip-1", "helped")][c] - pair_feats[("bip-1", "not helped")][c]
            d2 = pair_feats[("pdi-2", "helped")][c] - pair_feats[("pdi-2", "not helped")][c]
        except KeyError:
            continue
        same = (d1 > 0) == (d2 > 0)
        if same:
            consistent.append((c, d1, d2))
        print("  %-11s %11.3f %11.3f   %s"
              % (c, d1, d2, "same direction" if same else "FLIPS"))
    print()
    print("  features pointing the same way in both pairs: %d of %d"
          % (len(consistent), len(cols)))
    for c, d1, d2 in consistent:
        print("      %-11s helped member is %s in both"
              % (c, "higher" if d1 > 0 else "lower"))
    print()
    print("  CAUTION, AND IT IS NOT A FORMALITY: with 2 pairs, a feature has a")
    print("  1 in 2 chance of agreeing by luck alone. Expect about half of these")
    print("  7 features to agree even if none of them means anything. Agreement")
    print("  here is a REASON TO TEST, not evidence.")
    print()

    # --------------------------------------------- all explicitly tested rows
    rows = read_tested_outcomes()
    helped = [r for r in rows if r[3] == "helped"]
    failed = [r for r in rows if r[3] in ("not_helped", "hurt")]
    head("ALL ROWS WHERE A MODIFICATION WAS APPLIED AND THE RESULT REPORTED")
    print("  helped: %d    did not help or hurt: %d    total: %d"
          % (len(helped), len(failed), len(rows)))
    print()
    if rows:
        print("  %-24s %-11s %-9s %s"
              % ("protein", "outcome", "campaign", " ".join("%9s" % c[:9] for c in cols)))
        line()
        groups = {"helped": [], "failed": []}
        seen = set()
        for acc, campaign, action, outcome in sorted(rows, key=lambda r: r[3]):
            seq = read_fasta(acc)
            if seq is None:
                continue
            f = features(seq, scales)
            key = "helped" if outcome == "helped" else "failed"
            if (acc, key) not in seen:
                groups[key].append(f)
                seen.add((acc, key))
            print("  %-24s %-11s %-9s %s"
                  % (acc, outcome, campaign[:9],
                     " ".join("%9.3f" % f[c] for c in cols)))
        print()
        print("  group means over DISTINCT proteins (helped n=%d, failed n=%d)"
              % (len(groups["helped"]), len(groups["failed"])))
        print("  %-11s %11s %11s %11s" % ("feature", "helped", "failed", "difference"))
        line()
        for c in cols:
            if not groups["helped"] or not groups["failed"]:
                continue
            a = sum(f[c] for f in groups["helped"]) / len(groups["helped"])
            b = sum(f[c] for f in groups["failed"]) / len(groups["failed"])
            print("  %-11s %11.3f %11.3f %11.3f" % (c, a, b, a - b))
        print()
        print("  No p-values are reported. With single-digit group sizes and")
        print("  proteins appearing in more than one campaign, a p-value here")
        print("  would be more misleading than no number at all.")
    print()

    # ------------------------------------------------- the decisive counterexample
    both = {}
    for acc, campaign, action, outcome in rows:
        key = "helped" if outcome == "helped" else "failed"
        both.setdefault(acc, {}).setdefault(key, []).append(campaign)
    contra = {a: v for a, v in both.items() if len(v) == 2}
    head("THE COUNTEREXAMPLE THAT CONSTRAINS THE WHOLE APPROACH")
    if not contra:
        print("  No protein in this set appears with both outcomes.")
    for acc, v in contra.items():
        print("  %s  helped in %s   did NOT help in %s"
              % (acc, ",".join(v["helped"]), ",".join(v["failed"])))
        print()
        print("  Identical sequence. Identical features, to every decimal place")
        print("  printed above. Opposite outcomes.")
        print()
        print("  This is a PROOF BY COUNTEREXAMPLE, not a trend, and it needs")
        print("  only this one row: a predictor whose input is the protein")
        print("  sequence alone CANNOT reproduce both of these rows. No feature")
        print("  set fixes it, including SECRiFY's, because the two rows differ")
        print("  in the INTERVENTION, not in the protein.")
        print()
        print("  So the thing to predict is not P(helped | protein). It is")
        print("  P(helped | protein, intervention). That changes the shape of")
        print("  what P1.2 and P2 have to build, and it was cheap to find out.")
        print()

    head("WHAT THIS ESTABLISHES, AND WHAT IT DOES NOT")
    for item in [
        "ESTABLISHED: SECRiFY's features are computable for every protein in "
        "our validation set from sequence alone, with every scale traceable to "
        "an AAindex accession and its primary citation.",
        "NOT ESTABLISHED: that any of them predicts whether a chaperone helps. "
        "Two pairs cannot establish that, and roughly half of any feature set "
        "will agree across two pairs by chance.",
        "NOT TESTED: the non-monotonic hypothesis in this file's header - that "
        "chaperones help an INTERMEDIATE band of difficulty, not one extreme. "
        "Testing it needs far more rows than 18, and is the real P2 question.",
        "NOT DONE: SECRiFY's own classifier has not been obtained or rerun. "
        "These are our features computed in the directions their paper reports, "
        "which is not the same as their model's score.",
        "CAUTION: SECRiFY screened 50-100 residue FRAGMENTS without their native "
        "signal peptides. These are whole proteins, signal peptides included. "
        "Whether the features carry across that difference is untested by them "
        "and by us.",
        "UNCHANGED: the chassis still scores recall 100%, precision 57%, "
        "discrimination 0 of 2. Nothing in this script has been wired into it.",
    ]:
        print("  - %s" % item)
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
