"""Evaluate each intervention separately for one protein.

This is P1.1 to P1.4 of protocol/masterplan-v1.md in one module.

WHAT CHANGED, AND WHY
---------------------
The chassis used to answer "what does this protein need" and emit MOD-secretion
for 18 of 18 targets. reports/06-secrify-feature-test.md found a counterexample
that rules that shape out: acid phosphatase P08091 is in the answers twice with
opposite outcomes - PDI helped it, BiP did not - with one sequence and one set of
features. A function of the protein alone returns one value and cannot reproduce
both rows.

So the question asked here is not "what does this protein need" but, once per
intervention, "does THIS change help THIS protein". Four answers are possible:

    recommend         conditions hold AND evidence says it helps proteins like
                      this. NOTHING RETURNS THIS YET.
    may_help          necessary conditions hold. NOT a positive prediction -
                      only the absence of a negative one.
    do_not_recommend  a necessary condition is known false.
    cannot_say        the data needed does not exist for this protein.

READ THIS BEFORE BELIEVING ANY SCORE FROM IT
--------------------------------------------
protocol/contamination-note-v1.md records that the MOD-pdi trigger was written
by an author who had already read validation/answers-v1.tsv in the same session.
The rule is mechanistic and abstains twice where guessing would have paid, but
the re-score measures CONSISTENCY with the published outcomes, not PREDICTION of
them. A clean test needs held-out pairs that do not exist yet.
"""
import json
import os

import annotations

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SPEC = os.path.join(ROOT, "chassis", "interventions-v1.json")

RECOMMEND = "recommend"
MAY_HELP = "may_help"
DO_NOT = "do_not_recommend"
CANNOT_SAY = "cannot_say"

ORDER = [DO_NOT, MAY_HELP, CANNOT_SAY, RECOMMEND]


def load():
    with open(SPEC, encoding="utf-8") as fh:
        return json.load(fh)


def evaluate(accession, secreted, spec=None):
    """Return one verdict per intervention: (id, answer, reason).

    `accession` may be None - every trigger that needs curated annotation then
    returns cannot_say, which is the correct answer and not a failure.
    """
    spec = spec or load()
    ann = annotations.read(accession) if accession else None
    out = []

    for iv in spec["interventions"]:
        iid = iv["id"]

        if iid == "MOD-pdi":
            # 2026-12-06: the do_not_recommend branch that stood here was
            # REMOVED, not weakened. It rejected PDI for any protein known to
            # form no disulfide bonds, on the stated grounds that "a disulfide
            # isomerase cannot act on a protein that forms no disulfides."
            #
            # That premise is false. Pdi1p also has a peptide-binding chaperone
            # activity independent of its isomerase activity, demonstrated on
            # rhodanese - which has no disulfide bonds - by Song & Wang, Eur J
            # Biochem 1995;231(2):312-6, doi:10.1111/j.1432-1033.1995.tb20702.x,
            # and treated as settled by Luz & Lennarz, EXS 1996;77:97-117.
            #
            # It produced a WRONG REJECTION on real data: C. thermocellum CelA
            # (A3DC29) has no annotated disulfides and PDI overexpression
            # improved its secretion. See reports/08.
            #
            # A weakened version of a false premise is still false, so the
            # negative branch is gone entirely. The disulfide annotation is
            # still read and still reported - it is a real measured property -
            # but it no longer gates anything.
            if not secreted:
                out.append((iid, DO_NOT,
                            "product is not secreted, so it does not traverse the "
                            "ER lumen where Pdi1p acts"))
            else:
                ctx = (annotations.evidence_sentence(ann) if ann else
                       "no curated annotation on disk for this accession")
                out.append((iid, MAY_HELP,
                            "product is secreted. PDI acts both as a disulfide "
                            "isomerase and as a disulfide-independent chaperone, so "
                            "no necessary condition narrower than secretion is known "
                            "[WEAK TRIGGER]. Disulfide context, reported but NOT "
                            "used as a gate: " + ctx))

        elif iid in ("MOD-bip", "MOD-leader"):
            if secreted:
                out.append((iid, MAY_HELP,
                            "product is secreted, and no necessary condition narrower "
                            "than that is known for this intervention [WEAK TRIGGER]"))
            else:
                out.append((iid, DO_NOT,
                            "product is not secreted, so it does not traverse the ER "
                            "lumen or use a secretion leader"))

        elif iid in ("MOD-dosage", "MOD-upr"):
            out.append((iid, CANNOT_SAY,
                        iv["trigger"].get("why_cannot_say")
                        or iv["trigger"].get("why_cannot_say_rather_than_may_help", "")))

        else:
            out.append((iid, CANNOT_SAY, "no trigger defined for this intervention"))

    return out


def report(accession, secreted, spec=None):
    """Print the intervention block. Returns the verdict list."""
    spec = spec or load()
    verdicts = evaluate(accession, secreted, spec)
    byid = {iv["id"]: iv for iv in spec["interventions"]}

    print("\nINTERVENTIONS, ASKED ONE AT A TIME")
    print("-" * 72)
    if accession:
        print("  accession for curated annotation: %s" % accession)
    else:
        print("  no accession given, so every annotation-based trigger abstains")

    groups = {k: [] for k in ORDER}
    for iid, ans, why in verdicts:
        groups[ans].append((iid, why))

    labels = {
        RECOMMEND: "RECOMMEND",
        MAY_HELP: "NOT RULED OUT (may_help - this is a shortlist, not a prediction)",
        DO_NOT: "DO NOT RECOMMEND (a necessary condition is known false)",
        CANNOT_SAY: "CANNOT SAY (the data to decide does not exist)",
    }
    for key in ORDER:
        if not groups[key]:
            continue
        print("\n  %s" % labels[key])
        for iid, why in groups[key]:
            print("    %-12s %s" % (iid, byid[iid]["intervention"]))
            for line in _wrap(why, 64):
                print("                 %s" % line)

    n_pos = len(groups[RECOMMEND]) + len(groups[MAY_HELP])
    print()
    if n_pos == 0:
        print("  NEEDS NOTHING FROM THIS LAYER: no intervention here is both")
        print("  applicable and not ruled out. Before today the tool could not")
        print("  produce this answer at all.")
    else:
        print("  %d of %d interventions not ruled out; %d ruled out; %d unevaluable."
              % (n_pos, len(verdicts), len(groups[DO_NOT]), len(groups[CANNOT_SAY])))
        print("  NOT A RANKING. Nothing here returns 'recommend', so this layer")
        print("  narrows the list and does not choose from it.")
    return verdicts


def _wrap(text, width):
    words, line, out = (text or "").split(), "", []
    for w in words:
        if len(line) + len(w) + 1 > width:
            out.append(line)
            line = w
        else:
            line = (line + " " + w).strip()
    if line:
        out.append(line)
    return out or [""]
