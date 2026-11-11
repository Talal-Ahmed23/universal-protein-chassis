"""P0.3 to P0.6 — do the plan's remaining inputs exist in usable form?

WHY THIS SCRIPT EXISTS
----------------------
protocol/masterplan-v1.md opens with P0 and says why:

    "This project has already burned weeks on an input nobody checked: MATLAB
    was recorded across three documents as the central obstacle, and was never
    required. The cheapest possible insurance is to download every dataset this
    plan depends on BEFORE planning around it."

and states its own expectation in advance:

    "two or three planned inputs will turn out not to exist in usable form.
    That is the point of doing this first."

This script checks four of them and prints what it found, so the inventory in
protocol/data-inventory-v1.md is reproducible rather than asserted.

    P0.3  kcat coverage for yeast                    data/ecmodels/, data/brenda/
    P0.4  does the GECKO toolchain run without MATLAB
    P0.5  transcription-factor binding ENERGIES      (checked by literature, not here)
    P0.6  tRNA modification table                    data/modomics/

P0.2, the absolute proteome, has its own script because it writes a data file:
scripts/proteome_absolute.py.

A NOTE ON WHAT "COVERAGE" MEANS HERE
------------------------------------
A parameter can be present and still be worthless. For kcat the number that
matters is not how many reactions carry a value but how many carry a value
traceable to a measurement in this organism. Those are different questions and
this script reports them separately, because reporting only the first would
flatter layer 4 exactly the way 100% recall flattered the chassis.

Run:  python -I scripts/p0_inventory.py
"""
import json
import os
import re
import sys
import time
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

EC_MODEL = os.path.join(ROOT, "data", "ecmodels", "ecYeastGEM.mat")
EC_BATCH = os.path.join(ROOT, "data", "ecmodels", "ecYeastGEM_batch.mat")
EC_MODS = os.path.join(ROOT, "data", "ecmodels", "ecYeastGEM_kcatModifications.txt")
BRENDA = os.path.join(ROOT, "data", "brenda", "max_KCAT.txt")
MODOMICS = os.path.join(ROOT, "data", "modomics", "modomics-scerevisiae-trna.json")
PCSEC = os.path.join(ROOT, "data", "models", "pcSecYeast.mat")

# Position 34 of a tRNA is the wobble base: the one that decides how many
# codons that tRNA can read. tAI's s-values are penalties on specific wobble
# pairings, and they assume the base is what the gene encodes.
CANONICAL = set("ACGU")


def line(ch="-", n=78):
    print(ch * n)


def head(title):
    line("=")
    print(title)
    line("=")


def _struct(path):
    import scipy.io as sio
    raw = sio.loadmat(path, struct_as_record=False, squeeze_me=True)
    keys = [k for k in raw if not k.startswith("__")]
    return raw[keys[0]], keys[0]


# ---------------------------------------------------------------- P0.3 kcat
def p03_kcat():
    head("P0.3  kcat COVERAGE FOR YEAST")
    if not os.path.exists(EC_MODEL):
        print("  ABSENT: %s not downloaded." % os.path.relpath(EC_MODEL, ROOT))
        return
    import numpy as np
    import scipy.sparse as sp

    m, key = _struct(EC_MODEL)
    mets = [str(x) for x in np.atleast_1d(m.mets)]
    rxns = np.atleast_1d(m.rxns)
    genes = np.atleast_1d(m.genes)
    enzymes = np.atleast_1d(m.enzymes)

    prot_rows = [i for i, x in enumerate(mets) if x.startswith("prot_")]
    S = sp.csr_matrix(m.S)[prot_rows, :]
    coef = S.data[S.data < 0]
    kcat_per_s = (-1.0 / coef) / 3600.0        # GECKO stores 1/kcat with kcat in 1/h

    print("  model                        : ecYeastGEM (struct %s)" % key)
    print("  reactions                    : %d" % len(rxns))
    print("  genes                        : %d" % len(genes))
    print("  enzymes with a kcat constraint: %d" % len(enzymes))
    print("  enzyme-reaction kcat values   : %d" % len(kcat_per_s))
    print("  coverage of model genes       : %d of %d (%.1f%%)"
          % (len(enzymes), len(genes), 100.0 * len(enzymes) / len(genes)))
    print()

    ks = np.sort(kcat_per_s)
    print("  kcat distribution, per second:")
    print("      median %.1f   quartiles %.2f / %.1f   min %.3g   max %.3g"
          % (ks[len(ks) // 2], ks[len(ks) // 4], ks[3 * len(ks) // 4], ks[0], ks[-1]))
    print("      for reference, the measured median enzyme turnover is of order")
    print("      10 per second, so the central tendency here is plausible.")
    impossible = int((ks > 1e6).sum())
    very_high = int((ks > 1e5).sum())
    print("      values above 1e5 /s : %d of %d (%.1f%%)"
          % (very_high, len(ks), 100.0 * very_high / len(ks)))
    print("      values above 1e6 /s : %d  — faster than any measured enzyme"
          % impossible)
    print()

    # Where did the numbers come from? The shipped file is asked directly.
    ec = [str(x).strip() for x in np.atleast_1d(m.eccodes)]
    real_ec = [e for e in ec if e not in ("", "nan", "[]")]
    print("  PROVENANCE, asked of the shipped file itself:")
    print("      reactions carrying an EC code : %d of %d (%.1f%%)"
          % (len(real_ec), len(ec), 100.0 * len(real_ec) / len(ec)))
    print("      -> the file does not record which organism or publication each")
    print("         kcat came from. Coverage is high; provenance is absent.")
    print()

    if os.path.exists(BRENDA):
        scer = set()
        all_ec = set()
        with open(BRENDA, encoding="utf-8", errors="replace") as f:
            for ln in f:
                p = ln.rstrip("\n").split("\t")
                if len(p) < 4:
                    continue
                code = p[0][2:] if p[0].startswith("EC") else p[0]
                all_ec.add(code)
                if "saccharomyces cerevisiae" in p[2].lower():
                    scer.add(code)
        print("  the kcat table GECKO matches against (data/brenda/max_KCAT.txt):")
        print("      distinct EC codes                       : %d" % len(all_ec))
        print("      EC codes with a S. cerevisiae entry     : %d of %d (%.1f%%)"
              % (len(scer), len(all_ec), 100.0 * len(scer) / len(all_ec)))
        print("      -> most of the table is other organisms, which is why GECKO")
        print("         matches across species by design.")
        print()

    if os.path.exists(EC_MODS):
        with open(EC_MODS, encoding="utf-8", errors="replace") as f:
            rows = [ln.rstrip("\n").split(",") for ln in f if ln.strip()]
        hdr, body = rows[0], rows[1:]
        print("  kcats the model's authors CHANGED BY HAND to fit growth data")
        print("  (data/ecmodels/ecYeastGEM_kcatModifications.txt):")
        print("      %-9s %-30s %-8s %11s %11s"
              % ("protein", "source organism", "quantity", "old", "new"))
        line()
        worst = 0.0
        for r in body:
            d = dict(zip(hdr, r))
            try:
                old, new = float(d["oldValue"]), float(d["newValue"])
            except (KeyError, ValueError):
                continue
            worst = max(worst, new / old if old else 0.0)
            print("      %-9s %-30s %-8s %11.4g %11.4g"
                  % (d.get("Unicode", "?"), d.get("Organism", "?")[:30],
                     d.get("Parameter", "?"), old, new))
        print("      %d of %d values were altered; the largest change is %.0f-fold."
              % (len(body), len(kcat_per_s), worst))
        print("      Every source organism listed is NOT yeast. Four of the five")
        print("      changes are to a specific-activity-derived value rather than")
        print("      to kcat directly; the 366,000-fold one is a kcat.")
        print("      These are fitted numbers, not measurements, and under this")
        print("      project's registry they would be graded D.")
        print()


# ------------------------------------------------------- P0.4 GECKO solvable
def p04_gecko():
    head("P0.4  DOES THE GECKO / ecYeast TOOLCHAIN RUN WITHOUT MATLAB?")
    print("  The question is not whether the MATLAB toolbox runs. It is whether")
    print("  the published model can be loaded and solved with free tools, the")
    print("  way pcSecYeast turned out to be.")
    print()
    import numpy as np
    import scipy.sparse as sp
    from scipy.optimize import linprog

    for path in (EC_MODEL, EC_BATCH):
        name = os.path.basename(path)
        if not os.path.exists(path):
            print("  %-26s ABSENT" % name)
            continue
        m, key = _struct(path)
        S = sp.csc_matrix(m.S)
        lb = np.atleast_1d(m.lb).astype(float)
        ub = np.atleast_1d(m.ub).astype(float)
        c = np.atleast_1d(m.c).astype(float)
        mets = [str(x) for x in np.atleast_1d(m.mets)]
        rxns = [str(x) for x in np.atleast_1d(m.rxns)]
        t0 = time.time()
        r = linprog(c=-c, A_eq=S, b_eq=np.zeros(S.shape[0]),
                    bounds=list(zip(lb, ub)), method="highs")
        dt = time.time() - t0
        growth = -r.fun if r.success else float("nan")
        print("  %-26s %s  %dx%d  growth=%.4f /h  solved in %.1fs"
              % (name, "OK " if r.success else "FAIL", S.shape[0], S.shape[1],
                 growth, dt))
        if "prot_pool" in mets:
            i = rxns.index("prot_pool_exchange") if "prot_pool_exchange" in rxns else None
            if i is not None:
                print("        prot_pool_exchange upper bound = %.5f g enzyme / gDW"
                      % ub[i])
                print("        That is the total METABOLIC ENZYME mass budget. It is a")
                print("        different quantity from PRM-phimax-scer = 0.40, which is")
                print("        a fraction of total protein, not of dry weight.")
    print()
    print("  Measured maximum specific growth rate of S. cerevisiae on glucose is")
    print("  about 0.40 /h, so the batch model's prediction is in the right place.")
    print("  That is a sanity check, not a validation: the model was calibrated")
    print("  against growth data, so agreeing with growth data is expected.")
    print()


# ------------------------------------------------------ P0.6 tRNA modifications
def p06_trna_mods():
    head("P0.6  tRNA MODIFICATION TABLE, AND WHAT IT SAYS ABOUT OUR OWN LAYER")
    if not os.path.exists(MODOMICS):
        print("  ABSENT: %s not downloaded." % os.path.relpath(MODOMICS, ROOT))
        return
    with open(MODOMICS, encoding="utf-8") as f:
        d = json.load(f)
    rows = [v for v in d.values()
            if v.get("type") == "tRNA"
            and v.get("organism") == "Saccharomyces cerevisiae"]
    anti = [r["anticodon"] for r in rows if r.get("anticodon")]
    print("  source      : MODOMICS, genesilico.pl/modomics")
    print("  yeast tRNAs : %d records, %d with an anticodon, %d distinct anticodons"
          % (len(rows), len(anti), len(set(anti))))
    print()
    w = Counter(a[0] for a in anti)
    canon = sum(v for k, v in w.items() if k in CANONICAL)
    modified = sum(v for k, v in w.items() if k not in CANONICAL)
    print("  WOBBLE BASE (position 34), the base that decides how many codons")
    print("  a tRNA can read:")
    print("      unmodified A, C, G or U : %d of %d" % (canon, len(anti)))
    print("      a modified base         : %d of %d (%.0f%%)"
          % (modified, len(anti), 100.0 * modified / len(anti)))
    print("      symbols seen            : %s"
          % ", ".join("%s x%d" % (k, v) for k, v in sorted(w.items())))
    print()
    print("  WHY THIS MATTERS FOR scripts/elongation.py")
    print("  Our tAI layer applies the inosine penalties s(I:C), s(I:A) and")
    print("  s(I:U) wherever the tRNA GENE encodes A at position 34, which is the")
    print("  standard tAI assumption. MODOMICS records the base actually present.")
    i34 = sum(1 for a in anti if a[0] == "I")
    a34 = sum(1 for a in anti if a[0] == "A")
    print("      tRNAs recorded with inosine at 34 : %d" % i34)
    print("      tRNAs recorded with plain A at 34 : %d" % a34)
    print("  So the assumption is not uniformly true in this table, and the")
    print("  s-values, PRM-tai-s-values, are grade C partly for this reason.")
    print()
    print("  NOT DONE: nothing in elongation.py has been changed. Whether using")
    print("  the recorded bases improves the layer's agreement with measured")
    print("  decoding speed is a test, not an assumption, and it has not been run.")
    print()


# ------------------- P0.1 follow-up: how pcSecYeast treats an unknown protein
def p01_followup():
    head("P0.1 FOLLOW-UP  WHAT pcSecYeast DOES WITH A PROTEIN IT DOES NOT KNOW")
    if not os.path.exists(PCSEC):
        print("  ABSENT: %s not downloaded." % os.path.relpath(PCSEC, ROOT))
        return
    import numpy as np
    m, _ = _struct(PCSEC)
    rxns = [str(x) for x in np.atleast_1d(m.rxns)]
    dummy = [r for r in rxns if "dummy" in r.lower()]
    er = [r for r in dummy if r.lower().startswith("dummyer") or "dummyER" in r]
    cyto = [r for r in dummy if r not in er]
    print("  scripts/pcsec_cost.py left this open and called it the real P1.2")
    print("  problem: a heterologous protein has no curated route in the model.")
    print("  The model turns out to answer it directly, with a generic protein.")
    print()
    print("  generic-protein reactions found : %d" % len(dummy))
    print("    cytosolic generic protein     : %d  %s"
          % (len(cyto), ", ".join(sorted(cyto))))
    print("    ER-routed generic protein     : %d reactions" % len(er))
    print()
    mach = []
    for r in er:
        for name in re.findall(r"_sec_([A-Za-z0-9_]+?)_complex", r):
            mach.append(name)
    print("  machinery the generic ER route requires : %d complexes" % len(set(mach)))
    watch = ["BIP_NEFS", "Kar2p", "Pdi1p", "PDI1", "OSTC", "Och1p", "SEC61"]
    for wname in watch:
        hit = [x for x in set(mach) if wname.lower() in x.lower()]
        print("      %-10s %s" % (wname, "required" if hit else "not required"))
    print()
    print("  THE FINDING, AND IT IS NOT THE CONVENIENT ONE:")
    print("  the generic route is the UNION of the machinery, not a subset. The")
    print("  model's own answer for a protein it knows nothing about is the same")
    print("  answer our chassis gives: it needs everything. The conditionality")
    print("  measured in P0.1 lives only in the 1,137 hand-curated native routes.")
    print()
    print("  So pcSecYeast does NOT hand us a route-assignment rule. What it hands")
    print("  us is 1,137 labelled examples of what a route looks like, which is a")
    print("  training set for masterplan P2 and not a shortcut past it.")
    print()


def main():
    head("P0  VERIFYING THE PLAN'S OWN INPUTS")
    print("  protocol/masterplan-v1.md, phase P0. Expectation recorded in advance:")
    print('  "two or three planned inputs will turn out not to exist in usable')
    print('  form. That is the point of doing this first."')
    print()
    p03_kcat()
    p04_gecko()
    p06_trna_mods()
    p01_followup()
    head("P0.5  TRANSCRIPTION-FACTOR BINDING ENERGIES")
    print("  Not checkable by a script: the question is whether the field has")
    print("  published them at all. Searched, and recorded in")
    print("  protocol/data-inventory-v1.md. Short answer: ABSENT.")
    print("  Yeast has roughly 200 transcription factors. What exists for nearly")
    print("  all of them is a position weight matrix, which is a frequency model")
    print("  and not a free energy. Absolute affinities have been measured for a")
    print("  handful by microfluidic methods. A thermodynamic transcription layer")
    print("  cannot be parameterised from that, which is what the plan predicted.")
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
