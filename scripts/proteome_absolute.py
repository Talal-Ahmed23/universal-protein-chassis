"""P0.2 — convert the Ho et al. 2018 unified yeast proteome into a usable table.

WHAT THIS IS FOR
----------------
protocol/masterplan-v1.md P0 asks for a yeast absolute proteome in molecules per
cell, because layer 2 (growth coupling) currently rests on a single literature
ceiling of 40% and has no measured proteome composition behind it.

Ho, Baryshnikova & Brown 2018, Cell Systems 6(2):192-205,
doi:10.1016/j.cels.2017.12.004, PMID 29361465, took 21 published quantitative
proteome studies, put them on a common absolute scale, and published a
per-protein mean and median in molecules per cell together with a coefficient
of variation across the studies that reported that protein.

THE COEFFICIENT OF VARIATION IS THE REASON THIS SOURCE WAS CHOSEN
-----------------------------------------------------------------
Every other abundance resource available for yeast gives a point value. PaxDb
gives parts per million with no spread. This table gives a measured spread per
protein, which is what params/parameters-v1.json needs in order to grade a
parameter A rather than B, and what masterplan P5 needs in order to propagate
uncertainty instead of inventing it.

WHAT THIS SCRIPT DOES NOT DO
----------------------------
It does not reconcile the 21 underlying studies, judge which is right, or
correct the known biases between tagging and mass-spectrometry methods. The
authors' own paper reports that the methods disagree systematically; the
coefficient of variation carried through here is the size of that disagreement,
not an instrument precision.

Input : data/proteome/ho2018-mmc4.xlsx   (Table S3, downloaded from Elsevier)
Output: data/processed/proteome-absolute-ho2018.tsv

Run:  python -I scripts/proteome_absolute.py
"""
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "data", "proteome", "ho2018-mmc4.xlsx")
OUT = os.path.join(ROOT, "data", "processed", "proteome-absolute-ho2018.tsv")

CITATION = ("Ho B, Baryshnikova A, Brown GW. Cell Systems 2018;6(2):192-205. "
            "doi:10.1016/j.cels.2017.12.004. PMID 29361465.")


def main():
    try:
        import openpyxl
    except ImportError:
        print("openpyxl is required: pip install openpyxl")
        return 1
    if not os.path.exists(SRC):
        print("Source table not found: %s" % SRC)
        print("It is supplementary Table S3 of the paper, file mmc4.xlsx.")
        return 1

    wb = openpyxl.load_workbook(SRC, read_only=True, data_only=True)
    ws = wb.worksheets[0]

    rows = []
    header_seen = False
    for raw in ws.iter_rows(values_only=True):
        cells = list(raw)
        if not header_seen:
            # The sheet opens with a title row and a blank row; the real header
            # is the first row whose first cell is the systematic-name label.
            if cells and str(cells[0]).strip().lower().startswith("systematic"):
                header_seen = True
            continue
        if not cells or cells[0] is None:
            continue
        orf = str(cells[0]).strip()
        if not orf:
            continue
        rows.append((orf,
                     "" if cells[1] is None else str(cells[1]).strip(),
                     "" if cells[2] is None else str(cells[2]).strip(),
                     cells[3], cells[4], cells[5]))
    wb.close()

    def num(x):
        try:
            v = float(x)
        except (TypeError, ValueError):
            return None
        return v

    kept, dropped_no_mean = [], 0
    for orf, std, qual, mean, median, cv in rows:
        m = num(mean)
        if m is None:
            dropped_no_mean += 1
            continue
        kept.append((orf, std, qual, m, num(median), num(cv)))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        f.write("# Yeast absolute proteome, molecules per cell.\n")
        f.write("# Source: %s\n" % CITATION)
        f.write("# Table S3 (mmc4.xlsx), converted by scripts/proteome_absolute.py.\n")
        f.write("# cv_percent is the coefficient of variation ACROSS the published\n")
        f.write("# studies that reported this protein, not an instrument precision.\n")
        f.write("orf\tstandard_name\tqualifier\tmean_molecules_per_cell\t"
                "median_molecules_per_cell\tcv_percent\n")
        for orf, std, qual, m, md, cv in kept:
            f.write("%s\t%s\t%s\t%.6g\t%s\t%s\n"
                    % (orf, std, qual, m,
                       "" if md is None else "%.6g" % md,
                       "" if cv is None else "%.4g" % cv))

    print("=" * 78)
    print("P0.2  YEAST ABSOLUTE PROTEOME")
    print("=" * 78)
    print("  source rows read            : %d" % len(rows))
    print("  rows with a mean abundance  : %d" % len(kept))
    print("  rows dropped (no mean)      : %d" % dropped_no_mean)
    print("  written to                  : %s" % os.path.relpath(OUT, ROOT))
    print()

    means = sorted(r[3] for r in kept)
    cvs = sorted(r[5] for r in kept if r[5] is not None)
    total = sum(means)
    print("  total protein molecules per cell (sum of means) : %.3g" % total)
    print("  abundance molecules/cell: min %.3g  median %.3g  max %.3g"
          % (means[0], means[len(means) // 2], means[-1]))
    print("  dynamic range                                   : %.3g fold"
          % (means[-1] / means[0]))
    print()
    print("  proteins with a coefficient of variation  : %d of %d (%.1f%%)"
          % (len(cvs), len(kept), 100.0 * len(cvs) / len(kept)))
    if cvs:
        print("  CV across studies, percent: median %.1f, quartiles %.1f / %.1f, max %.1f"
              % (cvs[len(cvs) // 2], cvs[len(cvs) // 4], cvs[3 * len(cvs) // 4], cvs[-1]))
        over = sum(1 for c in cvs if c > 100)
        print("  proteins whose spread across studies exceeds 100%%: %d of %d (%.1f%%)"
              % (over, len(cvs), 100.0 * over / len(cvs)))
    print()

    # The top of the distribution is what a heterologous protein competes with.
    top = sorted(kept, key=lambda r: -r[3])[:10]
    print("  the ten most abundant proteins — what a product has to displace")
    print("  %-10s %-10s %14s %8s" % ("orf", "name", "molecules/cell", "CV %"))
    print("  " + "-" * 46)
    cum = 0.0
    for orf, std, qual, m, md, cv in top:
        cum += m
        print("  %-10s %-10s %14.0f %8s"
              % (orf, std or "-", m, "-" if cv is None else "%.0f" % cv))
    print("  these ten alone are %.1f%% of all protein molecules in the cell"
          % (100.0 * cum / total))
    print()

    print("=" * 78)
    print("WHAT THIS ESTABLISHES, AND WHAT IT DOES NOT")
    print("=" * 78)
    for item in [
        "ESTABLISHED: a per-protein absolute abundance in molecules per cell for "
        "the yeast proteome, from an identified primary publication, WITH a "
        "measured spread. This is the project's first parameter source that can "
        "be graded A rather than B.",
        "ESTABLISHED: the spread is large. The median protein's abundance varies "
        "by tens of percent across published studies, and a substantial minority "
        "vary by more than 100%. Any single-study number is therefore a point "
        "estimate inside a wide interval.",
        "NOT ESTABLISHED: a mass fraction. These are molecule counts. Converting "
        "to mass needs each protein's molecular weight, and converting to a "
        "fraction of dry weight needs a total cell protein mass, which is a "
        "separate parameter this script does not supply.",
        "NOT ESTABLISHED: proteome SECTORS. masterplan P3 wants layer 2 to use "
        "measured sectors (ribosomal, metabolic, and so on) rather than a single "
        "40% ceiling. That needs a functional assignment on top of this table and "
        "is not done here.",
        "NOT ESTABLISHED: anything about a heterologous protein. This is the "
        "native proteome of an unengineered cell.",
        "CAUTION: the abundances come from cells grown in a range of conditions "
        "across 21 studies. They are not one measurement of one culture.",
    ]:
        print("  - %s" % item)
    print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
