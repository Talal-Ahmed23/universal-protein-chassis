# HostMatch — project story

The durable record. Newest checkpoint at the top. Each entry is written to be
readable without the conversation it came from.

## Checkpoints

1. **2026-12-08 — Your PDF unblocked it in an hour, and the answer is no**
1. **2026-12-08 — The cheap fix was tried, failed, and told us something better than if it had worked**
1. **2026-12-06 — Why it cannot tell proteins apart: we have been measuring the wrong shape of thing**
1. **2026-12-06 — The exam was re-sat on three times the evidence, and the tool scored zero**
1. **2026-12-06 — The two papers you sent broke yesterday's result**
1. **2026-12-05 — The tool says no for the first time, and half the test passes**
1. **2026-12-05 — One protein, two answers: the measurement we cannot take**
1. **2026-12-05 — What I am proposing, in plain language**
1. **2026-12-05 — Asked whether this is achievable at all. Answer: not as stated, yes as redefined**
1. **2026-11-11 — P0 of the plan: six inputs bound, two absent, and two of our own layers caught out**
1. **2026-11-06 — The goal restated by the owner, and one distinction preserved**
1. **2026-11-06 — The chassis's judgement is scored, and it fails the test it was given**
1. **2026-11-06 — The validation set is frozen, and the freeze found the problem**
1. **2026-11-05 — The chassis consumes the layer, and a known error is finally out**
1. **2026-11-04 — The elongation layer is tested against real cells, and it half fails**
1. **2026-11-03 — The layers get a method, and the method indicts our own code**
1. **2026-11-03 — Everything so far, in plain language**
1. **2026-10-28 — The goal is set, and the test that would falsify it is feasible**
1. **2026-10-24 — MATLAB was never the obstacle**
1. **2026-10-24 — Physics added, and it overturned one of our own conclusions**
1. **2026-10-24 — The whole project in plain language**
1. **2026-10-24 — The chassis becomes an object, and the first code runs**
1. **2026-10-23 — It is a tool, and the data layer it needs already exists**
1. **2026-10-23 — The idea sharpened: proteins, and a design layer that reads data**
1. **2026-10-21 — A candidate named: the rules choose yeast**
1. **2026-10-20 — Control solved, and a number keeps appearing**
1. **2026-10-20 — The budget question, answered: switchable or nothing**
1. **2026-10-20 — Conflicts found: the minimal-cell route is wrong**
1. **2026-10-20 — The checklist exists: 37 capabilities**
1. **2026-10-20 — The target is a universal chassis**
1. **2026-10-20 — How we got here, and what HostMatch is**
1. **2026-10-17 — The big database does not have what we needed**

---

# 2026-12-08 — Your PDF unblocked it in an hour, and the answer is no

## 1. Where we are

You sent the paper, the blocked route ran properly, and it failed against the
dumbest possible comparison: **protein length.**

## 2. What this project is for

Bring us a protein, we say what a cell must be given to make it. The only
measure that counts is whether the answer differs for different proteins.

## 3. Why this step

This morning route 1 was *blocked* — we could not test it, which is the worst
state for a question to be in, because you cannot plan around it. Your PDF
turned it into a question we could answer. **That is the whole value of what
you did: not that it worked, but that it stopped being unknown.**

## 4. What we actually did

**Read the table out of the paper by eye, because the file would not give it up.**
The PDF is a photograph of a printed page. The computer-readable text layer
renders the 140 numbers as garbage — the first row literally comes out as
`0 *j -6 i IL 4 *I -4`. So I pulled the figure out as an image, magnified it,
and read the numbers panel by panel.

**Then I checked my own reading against the paper's prose**, because a
transcription nobody checks is the same risk as a number recalled from memory.
The paper makes about twenty separate statements in its text about specific
entries — "proline at position 7 shows the greatest enhancement, 12-fold",
"alanine is reduced 4- to 12-fold at positions 2, 4 and 8". **Every one of them
matches what I read.** The loading code also refuses to start unless the table
spans exactly the range the paper states.

**And the paper caught a real mistake in Saturday's work.** It reports that all
85 signal sequences it tested score highly — so scanning the *full* protein,
including the little address tag at its front, guarantees a strong false hit.
Saturday's test scanned the full protein. This one cuts the tag off first.

## 5. How it works — why it failed

**The one promising number turned out to be a disguised ruler.**

The score finds sticky patches. Counting how many strong patches a protein has
looked genuinely promising: the helped protein had more in *both* pairs — 18
against 8, and 26 against 12.

Then I checked the obvious confound. **A longer protein has more of everything.**
And in both pairs the helped protein is simply bigger: 365 residues against
213, and 859 against 445.

So I ran the comparison that matters: **does plain length separate the pairs?**

It does. Perfectly. Both pairs, same direction, and length contains no biology
whatsoever. When you correct the score for length, the separation disappears.

**A real, published, experimentally-tested predictor of where BiP sticks does no
better than asking how big the protein is.**

## 6. The diagram

```mermaid
flowchart TD
    PDF[Your PDF] --> T[140 numbers read<br/>by eye from the figure]
    T --> V[Checked against 20 claims<br/>the paper makes. All match]
    V --> S[Count strong sticky patches]
    S --> L{Does plain length<br/>do the same job?}
    L -->|yes, both pairs,<br/>perfectly| DEAD[Route 1 REFUTED<br/>not blocked]
    DEAD --> W[Which strengthens<br/>the deeper problem]
    style L fill:#2563eb,stroke:#1e40af,color:#ffffff
    style DEAD fill:#b91c1c,stroke:#7f1d1d,color:#ffffff
    style W fill:#2563eb,stroke:#1e40af,color:#ffffff
```

**The blue diamond is the check that killed it** — the one I could have skipped
and reported a success instead.

## 7. What you have now

- [`params/bip-score-matrix-v1.tsv`](../params/bip-score-matrix-v1.tsv) — the
  table, with its source, the twenty checks, and the signal-tag warning written
  into the file. Registered as the project's 26th tracked number, graded C
  because it was measured in mammals and we are using it for yeast.
- [`scripts/bip_score.py`](../scripts/bip_score.py) — the scorer, runnable.
- [`reports/11-bip-score-obtained-and-refuted.md`](../reports/11-bip-score-obtained-and-refuted.md)
  — the result, including the length baseline that sank it.

**Nothing in the tool changed.** No rule, no trigger. Its behaviour is identical
to this morning's.

## 8. Decisions made, and why

| Decision | What we gave up | Why |
|---|---|---|
| Read the numbers by eye rather than trust the text layer | an hour | The automatic extraction produced garbage. Using it would have fed noise into the tool and called it a published parameter |
| Checked my transcription against the paper's own prose | time | A number I transcribed and nobody verified is the same hazard as one I remembered. Twenty independent checks is the closest thing to a second reader I have |
| **Ran the length baseline** | a reportable success | Without it I would have told you the count of sticky patches separates both pairs — true, and meaningless. **This is the single most important thing I did today** |
| Called it refuted, not blocked | the option of revisiting | We had the real thing and tested it faithfully. Leaving it "maybe" would be dishonest in the other direction |
| Registered the number even though it is useless to us | tidiness | It was properly obtained. Recording it stops anyone, including me, re-deriving it in three weeks |

## 9. Jargon decoder

| Term | Plain meaning |
|---|---|
| **BiP Score** | the 1993 table scoring how strongly BiP sticks to each 7-residue stretch. Now ours, verified, and not useful here |
| **baseline** | the stupidest possible comparison a result must beat. Here: protein length. It won |
| **confound** | something that explains your result for a boring reason. Longer proteins have more of everything |
| **signal peptide** | the address tag at the front of a secreted protein, cut off by the cell. Scores high by default, so scanning it is meaningless |
| **grade C** | measured in a different organism and assumed to carry over to yeast. An assumption wearing a number's clothes |
| **refuted vs blocked** | refuted = tested and wrong. Blocked = could not test. Your PDF moved this from the second to the first |

## 10. What is next, and what could go wrong

**The failure points somewhere specific, and this is the real finding.** We now
have a genuinely good predictor of *where BiP sticks*, and it does not predict
*whether adding BiP helps*. Those were always two different questions and I had
argued so on Saturday — this is the closest thing to a direct test of that
argument, and it came out the way the argument said it would.

**"Can the helper grab this protein?" is not the question the published results
answer. "Is that step the traffic jam?" is.** And that needs a model of the
whole pathway, not a better feature. Which is route 2.

**Next:** the circularity guard. It is route 2's prerequisite, it is mine, and it
has now been named in eight checkpoints without being designed.

**What could go wrong:**

- **Two pairs, nine proteins.** The weight of today's conclusion rests on the
  length baseline matching the feature exactly, not on the 3-to-1 split. On
  numbers this small I would not defend the split alone.
- **One of the two pairs may not belong.** The `ssa1-1` pair tests a helper that
  works in a different compartment from the one this table describes. We mapped
  them together. If that mapping is wrong, today's test effectively had one pair.
- **I transcribed 140 numbers by eye.** The prose pins about 25 and the range
  check pins the extremes. A single mistyped entry elsewhere would survive.
- **Route 2 may be the one that cannot be rescued**, because its training labels
  were written by people who may have reasoned the way our tool does.

---

# 2026-12-08 — The cheap fix was tried, failed, and told us something better than if it had worked

## 1. Where we are

The first of the three routes is tested and closed. It failed — and the way it
failed is more informative than a success would have been.

## 2. What this project is for

Bring us a protein, we say what a cell must be given to make it. The only
measure that counts is whether the answer differs for different proteins.

## 3. Why this step

Saturday's diagnosis said we measure averages while the cell reads short
stretches, and named one cheap fix: a published 1993 scoring scheme for the
grabber protein BiP. **It also named the test that would kill it in days rather
than weeks** — two specific proteins, prochymosin against thaumatin. Running
that first was the whole point of ranking it cheapest.

## 4. What we actually did

Two things, and the first one matters more than the result.

**I went to get the published numbers and did not find them.** The scoring
table exists in exactly one place: a 1993 paper in *Cell*. The journal gives
away the summary and the bibliography; the body is behind a paywall. The two
later papers that *use* the table both cite 1993 and do not reprint it, and the
1999 one says of its own improved version, in its own words: "The details of
this analysis will be presented elsewhere."

**I did not write my own version of the table.** Saturday's document set that as
a condition, after the mistake the day before where I asserted a mechanism from
memory and was wrong. The condition held.

**What I could get was the pattern itself**, quoted in the 1999 paper: a
seven-long stretch where the 1st, 3rd, 5th and 7th positions should be oily, and
at least two of those four must be. That is a real published rule and it is
local and positional — the right *shape* of thing, just without the fine grading
the table would have supplied. So I tested that.

## 5. How it works — why it failed, and why that is useful

**The pattern turned out to be a net with holes so wide that everything swims
through.**

Asked to find grabbing sites, it marks **between a quarter and two thirds of
every position in every protein**. And in every protein in our set it finds at
least one *perfect* site — all four positions oily.

So the question "does this protein contain a site BiP can grab?" comes back
**yes, for everything**. Which is structurally the same thing as the defect we
were trying to cure: the tool's one real question is "is this protein meant to
leave the cell?", and the answer is always yes.

The straight scorecard is a coin flip. Across the two pairs available, three
ways of measuring, and three defensible readings of the word "oily": **7
verdicts went the way I predicted, 7 went the opposite way, 4 showed no
difference.** And on prochymosin-versus-thaumatin the direction **flips
depending on which residues I decide count as oily** — a choice the paper never
makes for us. A measurement whose sign depends on my own judgement call is not a
measurement.

**But I want to be precise about what is dead.** The *table* has graded weights
per residue per position, and published accuracy — about half of its predicted
sites were real, rising to about 80% with the improved version. **None of that
was tested here.** The selectivity we needed lived in the grading, which is
exactly the part I could not obtain. The pattern is that table with its
discriminating power stripped out.

**Route 1 is blocked, not refuted.** It revives the day someone can hand us one
1993 PDF.

## 6. The diagram

```mermaid
flowchart TD
    D[Saturday's diagnosis:<br/>we measure averages,<br/>cell reads stretches] --> R1[Route 1: get the<br/>1993 scoring table]
    R1 --> M{Could we<br/>obtain it?}
    M -->|no, paywalled| P[Test the quoted<br/>pattern instead]
    P --> F[Marks a quarter to two thirds<br/>of every protein.<br/>Every protein scores a perfect site]
    F --> SAME[Same always-true answer<br/>as 'is it secreted']
    SAME --> B[Route 1 BLOCKED<br/>not refuted]
    B --> N[Route 3 now,<br/>Route 2 next]
    style M fill:#2563eb,stroke:#1e40af,color:#ffffff
    style SAME fill:#b91c1c,stroke:#7f1d1d,color:#ffffff
    style N fill:#2563eb,stroke:#1e40af,color:#ffffff
```

**The red box is the finding**: the new feature collapsed into the same
always-true shape as the old one. The blue boxes are the decision point and
where we go next.

## 7. What you have now

**Working today:**

- [`scripts/bip_motif.py`](../scripts/bip_motif.py) — the test, runnable. Its
  opening comment records what was obtained, what was not, and which definition
  in it is mine rather than the literature's.
- [`reports/10-bip-motif-tested-and-failed.md`](../reports/10-bip-motif-tested-and-failed.md)
  — the result with every denominator, including the three-way table showing the
  answer flipping with my own choice.

**Changed, so neither document reads as if this were still untried:**
Saturday's diagnosis now carries the result at the top and a new section on
where the three routes stand; the defect register records that the fix it
pointed at is unavailable rather than merely unbuilt; the front page says so too.

**Nothing in the tool changed.** No rule, no trigger, no frozen file. Its
behaviour is identical before and after today.

## 8. Decisions made, and why

| Decision | What we gave up | Why |
|---|---|---|
| Ran the cheapest route first | Weeks on the deeper one | It was designed to fail fast on a named test case. It did, in one session |
| **Refused to write my own version of the table** | A working feature today | Friday's wrong mechanism came from exactly that. The honest blocker is better than a plausible invention |
| Tested the weaker pattern rather than stopping at the paywall | A clean "blocked" verdict | It was free, it was quoted, and it was the right shape. Worth one session to find out |
| Computed three readings of "oily" and printed all three | A single tidy number | The paper does not define the word. One number would have hidden that the answer depends on my choice |
| Called route 1 **blocked**, not refuted | A decisive-sounding conclusion | The graded table is genuinely untested. Writing it off would be the same overreach in the other direction |
| Route 3 now, route 2 next | Waiting for a breakthrough | Route 3 was pre-agreed six weeks ago for exactly this situation and costs almost nothing |

## 9. Jargon decoder

| Term | Plain meaning |
|---|---|
| **BiP / the grabber** | the cell's main helper for half-folded protein. Source of 7 of our 9 wrong answers |
| **BiP Score table** | the 1993 graded scoring scheme. **Not obtained.** Only in one paywalled paper |
| **the motif / the pattern** | the coarse yes/no rule quoted in the 1999 follow-up. What we tested. Much weaker |
| **blocked vs refuted** | blocked = we could not test it. Refuted = we tested it and it is wrong. Route 1 is blocked |
| **differential pair** | two proteins, same treatment, opposite published results. Only 2 of our 6 pairs test BiP |
| **circularity guard** | the check that stops us training the tool on labels built from the tool's own assumptions. Named since 11 November, still not designed. Route 2 cannot start without it |

## 10. What is next, and what could go wrong

**Next, and it is a change of character rather than another attempt at a
feature:** route 3 — stop the tool claiming to predict, and have it rank options
with stated uncertainty. That was written into the plan six weeks ago as the
honest response to exactly this situation. Then route 2, whose first piece of
work is the circularity guard.

**What could go wrong, honestly:**

- **Route 2 may be blocked too, and for a worse reason.** Its training labels
  were written by human curators. If they reasoned the way our tool does, any
  improvement is an illusion. That guard has now been named in seven checkpoints
  and designed in none. If I keep deferring it, that is the single most likely
  way this project produces something that looks good and is worth nothing.
- **Route 3 is honest but it is a smaller product.** A tool that ranks options
  with uncertainty is useful; it is not the thing we set out to build. You should
  know that is what accepting it means.
- **The rate-limiting-step problem is untouched** and applies to every route. If
  a protein's traffic jam is somewhere other than folding, no folding-helper
  predictor can be right about it.
- **If you have institutional journal access**, one 1993 PDF revives route 1
  immediately. That is the cheapest possible unblock and it is outside my reach,
  not outside yours.

---

# 2026-12-06 — Why it cannot tell proteins apart: we have been measuring the wrong shape of thing

## 1. Where we are

I now know why the tool fails, it is not a bug, and there are three ways
forward — one cheap, one deep, one honest.

## 2. What this project is for

Bring us a protein, we say what a cell must be given to make it. The only
measure that counts is whether the answer differs for different proteins. Right
now it does not: 0 of 6 pairs.

## 3. Why this step

This morning's zero told us the tool fails. It did not tell us **why**, and
without that the only options are guessing at new features or giving up. You
asked the right question. Skipping it would mean spending weeks on whichever
idea came to hand next.

## 4. What we actually did

Two things. I wrote the diagnosis down as a document with its sources checked,
and I rewrote the project's front page so that anyone arriving at it learns the
tool does not work from the first paragraph rather than from the fine print.

**The old front page was wrong in three ways I had let stand.** It still
described "a yeast chassis for producing any protein" — a goal we abandoned a
week ago. It said there was no validation against published outcomes, when
there are now three scored attempts. And it listed MATLAB access as the open
blocker, which was **refuted six weeks ago** and never corrected.

## 5. How it works — the diagnosis

**We have been describing people by their average height and then wondering why
we cannot tell who can reach the top shelf.**

Every number this tool computes about a protein is an **average or a total over
the whole thing**: average oiliness, total cysteine count, total number of sugar
attachment sites. Those are summary statistics of hundreds of building blocks.

But the cell's helper proteins do not read summaries. The main one we have been
betting on, BiP, grabs a stretch of about **seven** building blocks at a time,
and it is picky about their **order** — it wants oily ones in alternating
positions, like every other seat in a row. That is not my inference; it is the
sentence in the 1993 paper that first measured it.

**Two proteins can have identical averages while one contains a perfect
seven-long grabbing site and the other contains none.** Our numbers cannot see
the difference. They were never capable of it.

Three results we already had all say this, and I had not joined them up:

| What we found | What it was telling us |
|---|---|
| Cysteine count fails (thaumatin has 8 and was not helped; prochymosin has 3 and was) | a total does not predict |
| The 100,000-fragment screen's composition features matched our pairs 3 times out of 7, against a coin-flip expectation of 3.5 | averages carry no signal here |
| Two antibodies at 63% identical and almost superimposable in shape needed **different** help | even whole-shape similarity does not predict |

**And there is a deeper problem underneath that one.** The published results say
*did the yield go up*. That depends on which step was the **traffic jam** for
that particular protein. A protein stuck at the door does not benefit from more
folding help even if the folding helper would grab it happily. So "can this
helper act on this protein?" and "is that step the jam?" are two different
questions, and we have been answering the first while being scored on the
second.

## 6. The diagram

```mermaid
flowchart TD
    P[Your protein<br/>400 building blocks] --> AVG[What we measure:<br/>averages and totals]
    P --> LOC[What the cell reads:<br/>7-long stretches,<br/>order matters]
    AVG --> BLIND[Two different proteins<br/>look identical]
    LOC --> SEE[Two different proteins<br/>look different]
    BLIND --> ZERO[0 of 6 told apart]
    SEE --> R1[Route 1: measure<br/>stretches, not averages]
    ZERO --> R2[Route 2: find the<br/>traffic jam, not the helper]
    ZERO --> R3[Route 3: rank with<br/>honest uncertainty]
    style AVG fill:#b91c1c,stroke:#7f1d1d,color:#ffffff
    style ZERO fill:#b91c1c,stroke:#7f1d1d,color:#ffffff
    style R1 fill:#2563eb,stroke:#1e40af,color:#ffffff
```

**The two red boxes are the failure**: we measure the thing on the left, the
cell reads the thing on the right. The blue box is what I propose next.

## 7. What you have now

**Working today:** nothing new runs. This turn produced understanding and two
documents, not code. I want that stated plainly rather than buried.

- [`protocol/why-it-does-not-discriminate-v1.md`](../protocol/why-it-does-not-discriminate-v1.md)
  — the diagnosis and the three routes, each with its cost, its risk and what
  would prove it wrong. Open it to see the quoted 1993 sentence the whole
  argument rests on.
- [`README.md`](../README.md) — the front page, rewritten. The first thing it
  now says is that the tool does not work, followed by the three numbers and a
  table of every claim this project has had to retract.
- **Pushed to GitHub.** 16 commits that had been sitting on this machine are now
  public, so the record is where you can see it rather than only here.

## 8. Decisions made, and why

| Decision | What we gave up | Why |
|---|---|---|
| Diagnose before building anything | A day of visible progress | Three features were tried and all failed the same way. A fourth guess was not worth the week |
| Route 1 first: measure short stretches, using a published scoring scheme | Starting with the deeper pathway work | It is days not weeks, it attacks 7 of the 9 wrong answers, and it fails visibly on a named test case |
| **Obtain the published scoring numbers rather than reconstruct them** | Speed — I could write something plausible today | This morning I asserted a mechanism from memory and it was wrong, on real data. I have the papers' citations. I do **not** have their numbers, and I have written that into the plan as a blocker |
| Route 2 stays blocked until the circularity guard is designed | The scientifically deepest route, for now | Its training labels were written by human curators. If they reasoned the way our tool does, the score improves for no reason. Named five times, never designed |
| Rewrote the front page rather than adding a note | A tidy history | A front page that describes an abandoned goal is worse than no front page |

## 9. Jargon decoder

| Term | Plain meaning |
|---|---|
| **BiP** | the cell's main grabber for half-folded protein. Our biggest source of wrong answers: 7 of 9 |
| **BiP Score** | a published scheme, from 1993 and refined in 1999, that scans a sequence for stretches BiP would grab. **About half the stretches it predicted were real** — that is its own authors' number, not a complaint |
| **local vs global feature** | a number about a short stretch, versus a number about the whole protein. We have only ever computed the second kind |
| **rate-limiting step** | the traffic jam. Which step is slowest decides whether any given help makes a difference |
| **publication bias** | 20 of our 31 rows are successes, because failures rarely get published. Saying yes to everything scores 93% on this set |
| **circularity** | training a tool on labels that were made using the tool's own assumptions. Looks like success, means nothing |

## 10. What is next, and what could go wrong

**Next:** get the actual BiP Score numbers out of the two papers, register them
with their grade (they were measured on **mammalian** BiP, so using them for
yeast is an assumption and will be labelled one), compute stretch-level scores,
and re-test on the same 6 pairs without touching the rule afterwards.

**What could go wrong, honestly:**

- **Route 1 may simply fail**, and the place to watch is thaumatin against
  prochymosin. If their scores do not differ, this route is dead and we will
  know in days.
- **Even a perfect BiP predictor may not help**, because of the traffic-jam
  problem in section 5. I rate this the most likely way route 1 disappoints.
- **I may not be able to get the matrix.** Both papers are from before free
  access was normal. If I cannot, route 1 does not start — I will not substitute
  my own numbers.
- **We have exactly 6 pairs**, which was the project's own minimum, not a
  comfortable margin.
- **The unsourced-mechanism hole is still open.** Nothing in this project has
  been audited for the class of error that broke this morning.

---

# 2026-12-06 — The exam was re-sat on three times the evidence, and the tool scored zero

## 1. Where we are

The tool was tested on six protein pairs instead of two, with the broken rule
removed, and it told **none** of them apart.

## 2. What this project is for

Bring us your protein, we tell you what a cell must be given to make it. The
only measure that matters is whether the answers differ for different proteins.

## 3. Why this step

Two things had to happen before anything else could: the rule proved false this
morning had to come out, and the new evidence your papers unlocked had to go in.
Both are done, and the exam was re-sat.

**The pass mark was written down six weeks ago: tell at least one pair apart,
and don't get worse elsewhere.**

## 4. What we actually did

| | before | now |
|---|---|---|
| Proteins tested | 18 | **31** |
| Protein pairs | 2 | **6** |
| Pairs told apart | 0 (and briefly 1, now withdrawn) | **0 of 6** |

**P1 has failed its acceptance criterion outright.** Not partly, as yesterday.
Zero of six.

**Yesterday's "1 of 2" is formally withdrawn.** It rested entirely on the rule
that turned out to be false. The honest reading of all three attempts is that
**this tool has never told two proteins apart**, and the one time it looked like
it had, the reason was wrong.

I want to be clear this was **predicted and recorded before the test ran.** When
I removed the broken rule this morning I wrote into the project's own files that
discrimination would fall back toward zero. It did. That is the machinery working
— but it is still a zero.

## 5. How it works — why the answer is always the same

**The shoe-fitter now has six fittings to recommend and only one question to ask.**

Of the six things the tool can suggest:

- **Three of them** are triggered by the same single fact: *is the protein meant
  to leave the cell?* Every protein we test is. So those three fire every time,
  for everything.
- **Two of them** honestly answer "I don't know" for every protein, because we
  have no basis to judge them. One of those two is the UPR, and **your HAC1
  paper gave us the first pair that could ever have tested it** — and the tool
  had to decline.
- **One of them** stayed completely silent, for a reason that is my mistake.

So the tool is a shop assistant who asks "are you buying shoes?", says yes to
everything when you are, and shrugs otherwise. **Every single one of its nine
wrong recommendations comes from two fittings sharing that one always-true
question.**

## 6. The diagram

```mermaid
flowchart TD
    P[Your protein] --> Q{Is it meant to<br/>leave the cell?}
    Q -->|yes, always| A[Suggest PDI]
    Q -->|yes, always| B[Suggest BiP]
    Q -->|yes, always| C[Suggest new leader]
    P --> D[Gene dosage:<br/>I don't know]
    P --> E[UPR:<br/>I don't know]
    P --> F[Glycan: silent<br/>my mapping error]
    A --> X[6 pairs tested]
    B --> X
    C --> X
    D --> X
    E --> X
    F --> X
    X --> Z[0 of 6 told apart]
    style Q fill:#b91c1c,stroke:#7f1d1d,color:#ffffff
    style Z fill:#b91c1c,stroke:#7f1d1d,color:#ffffff
    style X fill:#2563eb,stroke:#1e40af,color:#ffffff
```

**The red question at the top is the whole problem** — it is the only thing the
tool actually asks, and the answer is always yes. The blue box is the one thing
that genuinely improved today: the exam is now three times larger.

## 7. What you have now

**Working today:**

- The exam itself, now **31 proteins and 6 pairs**, sealed and fingerprinted:
  [`validation/targets-v3.tsv`](../validation/targets-v3.tsv) and its answers.
  Every new protein identity was read from a paper's Methods section, not guessed
  from an abstract.
- [`reports/09-score-v3.md`](../reports/09-score-v3.md) — the result with every
  denominator and every error of mine named.
- [`protocol/known-defects-v1.md`](../protocol/known-defects-v1.md) — seven open
  defects.

**Two things I rebuilt rather than inherited.** A previous session had left a
draft of the expanded exam on disk. I did not use it: it **left out the three
rows containing this morning's decisive failure**, and it labelled three
different genetic changes as one action when only one of them had actually
discriminated — which is the precise mistake that made the original tool useless.
Rebuilt from scratch so I can vouch for every row.

## 8. A mistake of mine inside today's result

I mapped your glycan paper's evidence to the wrong part of the tool.

Our glycan module exists to make yeast sugar-coating look human, so that a
**medicine** doesn't trigger an immune reaction. The paper you have is about
trimming sugar-coating to get **more enzyme out of the cell** — same genetic
change, completely different purpose. I connected them, and I did it *before*
scoring, which makes it a pre-registered mistake rather than no mistake.

**Which way it pushed matters: it made the tool look worse.** Scored correctly,
recall would read 100% instead of 93%. **That is luck, not care**, and it could
as easily have gone the other way.

I have not corrected it, because fixing a mapping after seeing the score it
produced is exactly the behaviour the sealed mapping exists to prevent. It is
queued for the next round.

**It also undercuts something I told you weeks ago.** I said the glycan modules
were the only two that discriminate. They discriminate on a *medicine-or-enzyme
label we assign ourselves from where the protein came from* — not on anything
about the protein. That claim was weaker than it sounded.

## 9. Decisions made, and why

| Decision | What we gave up | Why |
|---|---|---|
| Removed the broken rule rather than softening it | The tool's only ability to say no | A weakened false premise is still false |
| Stated the expected zero before running the test | A chance of a pleasant surprise | A prediction made afterwards is not a prediction |
| Rebuilt the exam instead of using the draft found on disk | A day's reuse | The draft omitted the decisive rows and repeated the project's signature error. An exam I cannot vouch for is worse than no exam |
| Named the new set v3, not v2 | Tidy numbering | The v2 score ran on 18 rows. Calling this v2 would imply it had been tested on 31 |
| Left my own mapping error in place | A cleaner number | Correcting it after seeing its effect is tuning, not science |
| Made the marker stricter after seeing the output, and declared it | Looking impartial | It had been calling a plain miss an "abstention", which flattered the tool. The headline was zero before and after |

## 10. Jargon decoder

| Term | Plain meaning |
|---|---|
| **differential pair** | two proteins, same treatment, opposite results. The only real test. **Now 6, was 2** |
| **recall** | when there was a right answer, did the tool say it. 13 of 14 — and nearly meaningless, because it says everything |
| **precision** | when it recommends something, was it needed. 13 of 22. Rose while the tool got weaker, because the denominator doubled |
| **discrimination** | can it tell two proteins apart. **0 of 6** |
| **abstention** | the tool saying it doesn't know. Not scored as right or wrong, but counted in the open |
| **UPR** | the cell's own emergency response to badly folded protein. Your HAC1 paper is the first evidence we have about it; the tool had to decline to answer |
| **sealed / fingerprinted** | predictions hashed before answers are read; the marker refuses to run if the tool changed in between |
| **mapping** | the rulebook saying which published action counts as which of our suggestions. Fixed in advance so near-misses can't be argued into hits |

## 11. What is next, and what could go wrong

**The plan's own rule now applies.** It was written six weeks ago: if nothing
beats "recommend it to everyone", that is a real result, and the tool pivots from
*predicting* what a protein needs to *ranking* options with honest uncertainty —
a triage aid, not an oracle. **We are at that point for every trigger we have.**

**The one concrete lead left, and it is a real one.** Seven of the nine wrong
recommendations are BiP. BiP grabs **sticky patches on the surface of a
half-folded protein** — a property of the protein's three-dimensional shape.
Nothing this project computes measures shape. Predicted 3D structures exist and
are free for most of these proteins. **That is the next piece of work**, and it
is a new capability rather than an adjustment.

**What could go wrong, honestly:**

- **Shape may not be the answer either.** It is the best remaining hypothesis,
  not a plan with a known outcome. This morning should make us both wary of
  confident mechanisms.
- **We have exactly 6 pairs.** The project's own threshold for settling this
  question was 6. We are at the minimum, not comfortably past it.
- **Nothing in this project has been audited for the kind of error that broke
  this morning** — a mechanism asserted from memory. The register catches
  unsourced numbers and has no slot for unsourced claims. That hole is still
  open.
- **The circularity trap remains unguarded** after five weeks of being named.

---


# 2026-12-06 — The two papers you sent broke yesterday's result

## 1. Where we are

The rule I built yesterday was tested on data it had never seen, and it failed —
because the reason I gave for it was wrong, and had been known to be wrong since
1995.

## 2. What this project is for

Bring us your protein, we tell you what a cell must be given to make it. The
value is entirely in the answers being right for different proteins. Yesterday
one answer looked right. Today we know why it was not.

## 3. Why this step

You sent two paywalled papers. They contained the names of five proteins, which
let me test yesterday's rule against five published experiments it had never
seen. **The rule was already sealed in the project's history, so I could not
quietly adjust it to fit.** That is the whole point: it had one chance to be
right.

## 4. What we actually did

**The rule said: the enzyme called PDI cannot help a protein that has no
chemical clasps to fasten, so don't bother adding it.**

Five new experiments:

| protein | rule said | what actually happened | verdict |
|---|---|---|---|
| a fungal amylase | might help | helped | fine |
| a fungal xylanase | don't know | helped | abstained |
| a yeast β-glucosidase | don't know | helped | abstained |
| a fungal phytase | might help | **did not help** | wrong, wasted effort |
| a bacterial cellulase | **don't add it** | **it helped** | **worst kind of wrong** |

**That bottom row is the one that matters.** The rule told you confidently not
to try something, and trying it worked. In our own scoring scheme — written down
*before* this ever happened — that is defined as worse than saying nothing,
because silence wastes nobody's time while a confident no costs someone a
result.

## 5. How it works — why it failed

**The analogy, and where I broke it.**

Yesterday I said: *a tool that makes shoelaces cannot help a customer whose
shoes have no laces.* Clean, obvious, needs no data.

**The enzyme is not only a lace-fastener.** It turns out PDI does two jobs. One
is fastening those chemical clasps. The other is simply **holding a half-folded
protein steady so it doesn't clump** — and that job works perfectly well on
proteins with no clasps at all.

So the shop assistant I dismissed as "only sells laces" also helps customers
carry their bags. **My reason for the refusal was wrong, not merely unlucky.**

**And this was settled science before I was wrong about it.** A 1995 paper
demonstrated PDI rescuing a protein called rhodanese, which has no clasps
whatsoever, and said so in its own abstract. A 1996 review calls it established.
**I asserted the opposite in 2026 and told you it required no data to check.**

### The part you should be hardest on me about

This project has a whole apparatus to stop exactly this. There is a register of
every number we use, and code that **refuses to run** if a number isn't in it.
There is a five-point checklist that demands a published equation before any
piece of reasoning gets built.

**I walked straight past all of it by calling my claim a mechanism instead of a
number.** A mechanism I remembered is the same dangerous object as a number I
made up — it looks authoritative and has no source — but the register has no
slot for that kind of thing, so nothing stopped me.

Yesterday I wrote you a note warning that the rule might be contaminated because
I'd seen the answers first. **That note worried about the wrong danger.** It even
argued the rule "would have read identically if written blind" — which is true,
and is no defence at all. It would have been written identically and been wrong
identically. The real problem was never what I had seen. It was what I had not
checked.

## 6. The diagram

```mermaid
flowchart TD
    R[Yesterday's rule:<br/>no clasps, don't add PDI] --> T[5 new experiments<br/>the rule had never seen]
    T --> A[1 consistent]
    T --> B[2 abstained<br/>no data to judge]
    T --> C[1 wasted effort]
    T --> D[1 CONFIDENT NO<br/>that was wrong]
    D --> W[Why: PDI does a<br/>second job we ignored]
    W --> P[Known since 1995.<br/>I did not look it up]
    B --> S[The cautious part<br/>I added anyway]
    S --> K[All 4 abstentions were<br/>proteins it DID help.<br/>Caution saved us 4 times]
    style D fill:#b91c1c,stroke:#7f1d1d,color:#ffffff
    style P fill:#b91c1c,stroke:#7f1d1d,color:#ffffff
    style K fill:#2563eb,stroke:#1e40af,color:#ffffff
```

**Red is the failure and its cause. Blue is the one thing that worked** — and it
worked because I added it out of caution, not because I understood something.

## 7. What you have now

**The honest ledger:**

- [`reports/08-frozen-rule-tested-and-failed.md`](../reports/08-frozen-rule-tested-and-failed.md)
  — the full account, every protein named, every source linked.
- [`protocol/known-defects-v1.md`](../protocol/known-defects-v1.md) — now six
  open defects. Two added today, including the big one: **the rule is still
  running and we know it is wrong.**
- [`validation/candidates-v2.md`](../validation/candidates-v2.md) — the five
  protein identities, with how each was traced rather than guessed.

**What the papers bought us, separately from the bad news:** the set now has
**6 differential pairs**, up from 2. The project's own rule said fewer than 6
cannot settle the question of whether the tool discriminates. **We just crossed
that line, and the first thing it settled was a failure.** That is the line
working as intended.

## 8. The one thing that survived, and it is not flattering

When I built the rule I added a side-condition out of nervousness: *treat "no
clasps recorded" as meaning "none" only if someone has actually solved the
protein's structure; otherwise admit we don't know.*

**Four proteins fell into "we don't know". All four were helped.** Without that
side-condition the rule would have issued **four** confident wrong refusals
instead of one.

So the part I reasoned out confidently is the part that broke, and the part I
added because I was uneasy is the part that saved it. **I would not have
predicted that ratio, and it is worth remembering next time I tell you something
is obvious.**

## 9. Decisions made, and why

| Decision | What we gave up | Why |
|---|---|---|
| **Did not fix the rule today** | A clean-looking repository | I committed in writing, before any of this, that a contradicted rule does not change — the result does. Editing now turns this into tuning until the score looks good |
| Remove the refusal entirely at the next re-freeze, not soften it | The tool's only ability to say no | The reason for the refusal is false. A weakened version of a false premise is still false |
| Stated upfront that this returns our score to 0 | Yesterday's headline | Yesterday's "1 of 2" rests entirely on the branch now known to be invalid. You should hear that from me today, not discover it next month |
| Logged a flaw in my own marking code | Looking competent | The scorer gives credit for "telling two proteins apart" when it merely abstained on one of them. Found it while doing this; it would have inflated the next score |
| Corrected my own earlier check | Being right twice | I had held a protein out because my count said 14 and the paper said 16. The paper names the gene outright — my arithmetic was the unreliable part, not the identity |

## 10. Jargon decoder

| Term | Plain meaning |
|---|---|
| **PDI** | the enzyme at the centre of today's failure. Does two jobs; I only knew about one |
| **chemical clasps** (disulfide bonds) | links holding parts of a protein together. Some proteins have many, some none |
| **rhodanese** | the protein in the 1995 paper. Has no clasps, and PDI helped it anyway. One sentence in one abstract would have saved yesterday's rule |
| **wrong rejection** | the tool confidently saying "don't do that" about something that works. Our scoring calls it worse than silence |
| **abstention** | the tool saying it doesn't know. Not a prediction, and not scored as one |
| **frozen / sealed** | the rule was hashed into the project history before this test, so it couldn't be edited to fit |
| **differential pair** | two proteins, one treatment, opposite results. The only test of whether the tool can tell proteins apart. **Now 6, was 2** |
| **re-freeze** | the next deliberate point at which the tool may be changed and re-scored. Fixes queue up for it |

## 11. What is next, and what could go wrong

**Next:** add the new rows properly, strip the broken refusal, re-seal and
re-score. **Expect the headline number to go back to 0 of 2.** That is not a
setback being spun — it is the correct number once an invalid rule is removed.

**Then the real question, which is now unavoidable:** what *does* decide whether
a chaperone helps a given protein? Today ruled out the cheap answer. The
remaining candidate from yesterday's work is the **shape** of the folded
protein, which needs predicted 3D structures we have never used.

**What could go wrong, honestly:**

- **We now have no working trigger at all.** Six interventions, none able to say
  no on defensible grounds. The tool is back to where the November scoring found
  it, but with better bookkeeping about why.
- **I cannot rule out more claims like this one.** The broken premise sat in a
  file for a day looking like a strength. **Other reasoning in this project was
  asserted the same way and has not been audited.** That audit does not exist.
- **The register has no slot for mechanisms**, which is the hole I fell through.
  Fixing that means extending the discipline to cover claims, not just numbers —
  real work, not a note.
- **The circularity trap is still unguarded** after four weeks of being named.
  1,137 free training examples whose labels may encode our own assumptions.
- **Two of the five new rows are not from brewer's yeast**, so they carry an
  assumption that findings transfer between species.

---


# 2026-12-05 — The tool says no for the first time, and half the test passes

## 1. Where we are

The tool can now tell one protein it does not need something — and that single
ability moved the number we have been stuck on for a month.

## 2. What this project is for

Bring us your protein, we tell you what a cell must be given to make it. The
whole value is in the answers being *different* for different proteins. One
month ago the tool gave 18 proteins the same answer.

## 3. Why this step

The exam set a pass mark **before** the work: tell at least one of two protein
pairs apart, **and don't get worse at anything else.** That mark was written down
so I could not move it afterwards.

## 4. What we actually did

**The result, both halves:**

| | before | now | pass mark |
|---|---|---|---|
| Tells two proteins apart | **0 of 2** | **1 of 2** | **passed** |
| Doesn't recommend useless things | 8 of 14 right | **6 of 11 right** | **failed** |

**The second row is a fail and I am not going to dress it up.** The pass mark
said this must not get worse. It went from 57 right in every 100 to 55. The
counts moved from 6 wrong recommendations to 5, and the denominator changed from
14 to 11, so the two percentages are not strictly comparable — **which is a
reason to trust the comparison less in both directions, not a defence.**

**So: half the test passed, half failed.**

**What the fail now tells us that it couldn't before.** All 5 remaining bad
recommendations are the *same one*: add BiP. The other four interventions made
none. Before today everything was lumped into one recommendation called "improve
secretion", and when it was wrong there was no way to know which part was at
fault. **The fault is now addressed to a specific suggestion by name.**

## 5. How it works

**The analogy: the shoe-fitter who finally learned to say "you don't need that".**

Last checkpoint the fitter recommended every fitting to every customer. We split
the single recommendation "improve the shoe" into five specific ones, and asked
each separately. Then we gave one of them a reason it could refuse.

The refusal is the interesting part, and it is not clever — it is plumbing:

> **A tool that makes shoelaces cannot help a customer whose shoes have no
> laces.**

In our case: one of the five interventions adds an enzyme whose entire job is to
fasten particular chemical clasps *(disulfide bonds)* inside a protein. **If a
protein has no clasps to fasten, that enzyme cannot possibly help it.** No
statistics, no model, no data — it follows from what the enzyme does.

And that is precisely the protein we got wrong before. Interleukin-1 beta looks
like it has clasps: it carries 5 of the right chemical pieces. Our old tool
counted them and assumed 2 clasps. **It has none** — the pieces sit loose. We
know this because 64 separate laboratories have solved its physical structure and
none of them found a clasp.

### The trap we nearly walked into, and the correction that avoided it

The obvious rule is: *no recorded clasps → refuse*. **That rule would have been
confidently wrong twice.**

Two proteins in our records have no recorded clasps **because nobody has ever
looked** — one has never had its structure solved, the other has a database entry
that was never checked by a human curator. Both were, in fact, helped by the
enzyme.

So the rule needed a second question: **is the silence a finding, or is it
ignorance?**

- No clasps recorded, **and** the structure is solved and human-checked → the
  absence is a **fact**. Refuse.
- No clasps recorded, **and** nobody has looked → **we don't know.** Say so.

The tool now abstains on those two proteins. **Abstaining cost us two rows of
credit and bought two correct silences instead of two confident errors.** I would
defend that trade in any room.

## 6. The diagram

```mermaid
flowchart TD
    A[Your protein] --> B[Does it form<br/>the chemical clasps?]
    B -->|yes, recorded| C[Enzyme not ruled out]
    B -->|none recorded| D{Has anyone<br/>actually looked?}
    D -->|structure solved,<br/>human-checked| E[DO NOT ADD IT.<br/>No clasps to fasten]
    D -->|never solved, or<br/>never curated| F[CANNOT SAY.<br/>We don't know]
    E --> G[Exam: 1 of 2 pairs<br/>told apart]
    C --> G
    F --> H[2 proteins abstained.<br/>Guessing would have<br/>been wrong on both]
    style E fill:#2563eb,stroke:#1e40af,color:#ffffff
    style F fill:#5F5E5A,stroke:#444441,color:#ffffff
    style D fill:#7c3aed,stroke:#5b21b6,color:#ffffff
```

**The blue box is new today** — the tool could not produce it at all before. The
purple box is the correction that stopped the blue box being wrong twice.

## 7. What you have now

**Working today:**

- [`scripts/interventions.py`](../scripts/interventions.py) — asks the five
  interventions separately. Run it on a protein and you see four groups:
  *do not recommend*, *not ruled out*, *cannot say*, and a line saying **needs
  nothing** when no intervention survives. That last line did not exist
  yesterday.
- [`scripts/annotations.py`](../scripts/annotations.py) — reads the curated
  facts. Prints a table of all 17 exam proteins: 13 form clasps, 2 known to form
  none, 2 unknown.
- [`chassis/interventions-v1.json`](../chassis/interventions-v1.json) — the five
  interventions and what each trigger can and cannot answer. **Two of the five
  answer "cannot say" for every protein, by design**, because we have no basis
  for judging them and a word is not a prediction.
- [`reports/07-retrospective-score-v2.md`](../reports/07-retrospective-score-v2.md)
  — the full result with every denominator.

**Written down, not built:**

- [`protocol/contamination-note-v1.md`](../protocol/contamination-note-v1.md) —
  see section 8. This is the most important file in today's work.

## 8. The thing you should hold against this result

**I had already read the answers before I wrote the rule.**

Earlier in the same session I ran the script from the last checkpoint, which
prints every published outcome. **So when I wrote "refuse if there are no
clasps", I already knew interleukin-1 beta was the protein that failed.**

The rule is still defensible: *an enzyme that fastens clasps cannot help a
protein with no clasps* is a fact about the enzyme, needing no data, with only
one possible direction. And the rule **abstains on a protein where guessing would
have scored us a free point**, which a rule shaped to the answers would not do.

**But defensible is not the same as tested.** I cannot prove I would have added
the "has anyone looked?" refinement without having seen that those two proteins
were helped. That refinement is exactly what hindsight produces.

**So the honest claim is: the tool's answers are now *consistent* with the
published results. Not that it *predicted* them.** The difference matters and I
have written it into the repository so it travels with the number.

The real test needs pairs we have not read yet. **That is the next step and it is
the slow one.**

## 9. Decisions made, and why

| Decision | What we gave up | Why |
|---|---|---|
| Split one recommendation into five, asked separately | A simpler tool | A protein in our own records needed one and not another. One lumped answer cannot represent that |
| Let two of the five permanently answer "cannot say" | Looking more capable | Both would need a number we have not got. Emitting a word there would be emitting a word, not a prediction |
| Replace our cysteine-counting shortcut with curated facts, for this one trigger | Self-sufficiency | The shortcut disagrees with human curators for **7 of 17** proteins, and disagreed on the one that carried the decision |
| Abstain rather than guess when nobody has looked | Two rows of credit | Guessing would have been wrong on both. A tool that is confidently wrong is worse than one that says it doesn't know |
| Record the contamination instead of just publishing the number | A clean-sounding headline | You cannot audit me. If I hide this, the number is worth nothing and so is everything else I tell you |
| Report the precision fail as a fail | A win | The pass mark was written before the work precisely so I couldn't move it |

## 10. Jargon decoder

| Term | Plain meaning |
|---|---|
| **disulfide bond** | the "clasp" — a chemical link holding two parts of a protein together. Some proteins have many, some none |
| **PDI** | the enzyme whose job is fastening those clasps. Cannot help a protein with none |
| **BiP** | a different helper, which grips sticky patches on a half-folded protein. All 5 of our remaining bad recommendations are this one |
| **curated** | checked and recorded by a human expert, not computed by us |
| **reviewed entry** | a database record a human has actually gone through. An unreviewed one may have empty fields simply because nobody filled them |
| **abstain** | the tool declining to answer because the information doesn't exist. Counted and reported, never hidden |
| **precision** | when the tool recommends something, how often it was genuinely needed. 6 of 11 |
| **discrimination** | can the tool tell two proteins apart. **1 of 2, up from 0** |
| **frozen / fingerprinted** | the predictions were sealed and hashed before any answer was looked at, and the scorer refuses to run if the code changed afterwards |
| **contamination** | the person who wrote the rule had already seen the answers. Section 8 |

## 11. What is next, and what could go wrong

**Next, and it is the slow one:** find more pairs. We have 2 differential pairs
and the project's own rule says **fewer than 6 cannot settle this question.**
Pairs we have not read are also the only clean test of today's rule. This is
weeks of reading papers, not an afternoon of code.

**What could go wrong, honestly:**

- **Today's gain rests on one row.** Interleukin-1 beta. One protein. If that
  row were reclassified the discrimination number returns to 0.
- **The precision fail has no fix in sight with current methods.** All 5 bad
  recommendations are the BiP one, and BiP responds to the *shape* of a folded
  protein. **Nothing this project computes measures shape.** Fixing it probably
  means bringing in predicted 3D structures, which is a new capability, not a
  tweak.
- **The old cysteine-counting shortcut is still in the tool**, in the part that
  prints a protein's features. Only the new trigger uses curated facts. So the
  tool still *displays* a number that is wrong for 7 of 17 proteins. **Not
  fixed.**
- **The last version of the exam can no longer be re-run.** Its seal names a file
  we changed today, so the scorer refuses — correctly. The old numbers survive
  only in the written report.
- **The circularity trap is still not guarded.** The 1,137 free worked examples
  inside the published cell model remain unchecked for whether their human
  curators used our reasoning. Still the most likely way this project produces
  something that looks good and is worth nothing.

---


# 2026-12-05 — One protein, two answers: the measurement we cannot take

## 1. Where we are

We tried to measure a protein and predict what it needs, and found a protein in
our own records that needed two different things on two different days.

## 2. What this project is for

Bring us your protein, and we tell you what a cell must be given to make it. The
value is in telling two proteins apart — and now, it turns out, in telling two
*requests about the same protein* apart.

## 3. Why this step

Last checkpoint I proposed building the shoe-fitter: measure your protein, name
the fitting. The obvious first move was to check whether the measurements a 2021
study published actually separate the four proteins our tool got wrong.

**Had we skipped it, we would have built the fitter around the wrong idea and
not found out for months.** The test cost one afternoon.

## 4. What we actually did

Two things came back, and the second is the one that matters.

**First, the measurements did not separate our four proteins.** Of seven
measurements, three pointed the same way in both pairs. With only two pairs, a
measurement has a one-in-two chance of pointing the right way by pure luck, so
**the expected number of lucky agreements is 3.5 and we got 3.** That is exactly
what no signal looks like.

Worse for the idea: the single measurement the 2021 study was most confident
about — how much of the protein is loose, unstructured chain — differs between
our successes and our failures by **0.000**. Not a small amount. Zero to three
decimal places.

**Second, and this is the real finding: we have one protein in our records
twice, with opposite outcomes.** An enzyme called acid phosphatase. One
laboratory added a helper called PDI and production improved four-fold. Another
laboratory added a helper called BiP and nothing happened.

**Same protein. Same sequence. Every measurement identical, to every decimal
place.** Opposite results.

## 5. How it works

**The shoe-fitter analogy breaks here, and it breaks usefully.**

A shoe-fitter measures your foot and names a fitting. That works because your
foot has a fitting — one right answer sitting inside the measurements, waiting
to be read out.

But our records say: this foot needs the arch support, **and** this foot does not
need the wide fitting. **Both true at once.** No measurement of the foot can
produce both answers, because a measurement of the foot gives one number and we
need two different verdicts.

The fitter was never asking a question about the foot alone. **It was always
asking a question about a foot and a fitting together.** "Does this foot need the
arch support?" and "does this foot need the wide fitting?" are two separate
questions, and we had been building a machine that answers only one of them and
then applies that single answer to everything.

So the thing we predict changes shape:

| What we were building | What we must build |
|---|---|
| protein in, list of needs out | protein **plus one specific modification** in, yes or no out |
| one verdict per protein | one verdict per protein-and-modification pair |
| trained on proteins | trained on **attempts** |

**This is not a setback dressed up as a lesson.** It is a constraint we now know
is real, established by a counterexample sitting in data we already had, and it
needs only that one row to be certain. It would have been found eventually — by
a reviewer, or by the tool quietly failing.

## 6. The diagram

```mermaid
flowchart TD
    P[Acid phosphatase<br/>one protein, one sequence] --> M[Every measurement<br/>we can take from it]
    M --> W{Old design:<br/>what does this<br/>protein need?}
    W --> X[One answer.<br/>Cannot be both]
    P --> N1[Protein + add PDI]
    P --> N2[Protein + add BiP]
    N1 --> R1[Published: helped 4-fold]
    N2 --> R2[Published: did nothing]
    N1 --> Y{New design:<br/>does THIS change<br/>help THIS protein?}
    N2 --> Y
    Y --> Z[Two questions,<br/>two answers, both right]
    style W fill:#b91c1c,stroke:#7f1d1d,color:#ffffff
    style Y fill:#2563eb,stroke:#1e40af,color:#ffffff
    style X fill:#78716c,stroke:#57534e,color:#ffffff
```

**The red box is what we had. The blue box is what we are moving to.** The two
published results on the left are both real, from two different papers, and the
red box cannot produce both of them.

## 7. What you have now

**Working today:**

- [`scripts/secrify_features.py`](../scripts/secrify_features.py) — runs in about
  a second and prints the whole test, including the counterexample and its own
  warnings. Open it and you would see seven columns of numbers for seventeen
  proteins, and a section explaining why the numbers do not mean what they look
  like they mean.
- [`reports/06-secrify-feature-test.md`](../reports/06-secrify-feature-test.md) —
  the result in tables, every number with its denominator. This is the file to
  read if you want the evidence rather than the story.

**Changed:**

- [`params/parameters-v1.json`](../params/parameters-v1.json) — the four
  measurement scales are now registered, each traceable to the 1973–1988 paper it
  came from, each labelled **grade C** (a published number from non-yeast
  proteins, transferred to yeast unchecked). **None of them is used by the
  chassis.** They are used by the test and nothing else.

**Not changed, deliberately:** the tool itself. The score is still **right fix
named 8 times out of 8, named for 18 of 18 proteins, 0 of 2 pairs told apart.**

## 8. A mistake in my own test, found while running it

The script asked the records for every case where a laboratory tried something
and reported what happened. The records write failures as `not_helped`. My
script looked for `not helped`, with a space. **It silently found none, and
printed a comparison of 11 successes against 1 failure** — a lopsided table that
looked like a real result.

I caught it because 11-against-1 was not the ratio I knew the records to have.
The script now **prints any row it cannot classify**, loudly, so the same class of
error announces itself instead of producing a plausible table. The bad table is
not in the report.

**You should weight this appropriately.** It was caught by my knowing the data,
not by any check. A different wrong string in a different file would not have
been caught the same way.

## 9. Decisions made, and why

| Decision | What we gave up | Why |
|---|---|---|
| Predict per protein-**and**-modification, not per protein | A simpler tool and a simpler dataset | A counterexample in our own data makes the simpler one impossible. One row is enough |
| Test the 2021 measurements before building on them | Three weeks of faster-feeling progress | They showed no signal on our data. Finding that after building would have cost the three weeks and the credibility |
| Register the four scales as grade C anyway | Calling them better than they are | They are from 1973–1988 surveys of non-yeast proteins. The grade says so, and the tool does not use them |
| Report no statistical significance at all | A number that would look like proof | 11 against 6, one protein in both groups, and failures are under-published. A p-value here would mislead you, and you cannot check it |
| Keep the 2021 study as an input, not discard it | A clean story either way | Its measurements failing on 17 proteins is not the same as them being wrong. 17 is too few to reject anything |

## 10. Jargon decoder

| Term | Plain meaning |
|---|---|
| **BiP, PDI** | two different helper proteins a cell can be given extra of. They do different jobs; a protein may need one, both or neither |
| **acid phosphatase** | the enzyme that appears twice in our records with opposite outcomes. It is from a fungus and is otherwise unremarkable, which is the point |
| **counterexample** | a single case that makes a claim impossible. Needs no statistics — one is enough |
| **coil propensity** | how much of a protein is loose, unstructured chain rather than a fixed shape. The 2021 study's most confident measurement. Separates our two groups by zero |
| **grade C** | our label for: a published number, measured in something other than yeast, used in yeast without checking |
| **denominator** | the "out of what". 3 agreements out of 7 measurements, when 3.5 was expected by luck |
| **discrimination** | can the tool tell two cases apart. Still 0 out of 2 |

## 11. What is next, and what could go wrong

**Next:** rebuild the tool's answer so that each possible modification is asked
about separately and can be answered no. That was already the plan; what changed
is that the question each module asks now takes the module's own identity as an
input instead of reading one verdict off the protein.

**What could go wrong, honestly:**

- **We have 17 attempt-records. We need hundreds.** Predicting per
  protein-and-modification pair multiplies how much data the problem needs, and
  we just multiplied the requirement without adding any data. **This makes the
  hardest phase harder, not easier.**
- **11 of our 17 records are successes.** Not because modifications usually work
  — because papers reporting failures are rarer. Any tool trained on this learns
  to say yes.
- **The circularity trap is still not guarded.** The 1,137 free worked examples
  inside the published cell model were written by human curators. If they used our
  reasoning, we teach the tool its own prejudice. **Still not designed.** Still
  the most likely way this project produces something that looks good and is worth
  nothing.
- **My own test had a silent-drop bug for its first run.** Fixed, and the fix
  makes that class loud. Other scripts in this project have not been checked for
  the same pattern.

---


# 2026-12-05 — What I am proposing, in plain language

A checkpoint written to be read on its own, with no code and no jargon that
isn't explained where it appears.

## 1. Where we are

We have stopped trying to build one super-cell that makes every protein, and
started building the thing that tells you what *your* protein needs from a cell.

## 2. What this project is for

You want to be able to tell someone: *bring me your protein, and I will tell you
how to make it.* Winning looks like four things, which you chose: a tool that
demonstrably works, a paper, a specification a laboratory could build from, and
instructions a robot could execute.

**None of those need one cell that makes everything.** All four need a tool that
can tell two different proteins apart. That distinction is the whole of this
checkpoint.

## 3. Why this step

You asked whether a universal protein chassis is actually achievable before
committing more months to it. **That was the right question at the right time,
and it has changed the project.**

Had we skipped it, we would have spent the next six months making a tool deeper
and more impressive while it continued to give every protein the same answer —
and we would have been building toward a claim that the published literature
already contradicts. The failure mode is not wasted effort. It is **confident
wasted effort**, which is worse, because it looks like progress.

## 4. What we actually did

I read what the field has established, and three things came back.

**First, a mistake of mine.** Our plan recorded that nobody had built a tool to
predict whether a protein can be secreted from yeast. **That was wrong.** A
Belgian group published one in 2021. They tested **over a hundred thousand
protein pieces** in two different yeasts and built a predictor that is right
about **78 times out of 100** (they call the method *SECRiFY*; the 78-out-of-100
figure is an *AUROC*, a score where 50 is coin-flipping and 100 is perfect).

My earlier search was too shallow. I have struck the claim in the plan rather
than quietly editing it.

**Second, the field agrees with you that this is a real problem — and says
nobody has solved it.** A 2025 review in *Trends in Biotechnology*, written by
people who build the robots and the models, says in its own words that getting
proteins made is still *"experience-guided trial and error"*, that *"there is
currently no predictive model"* of what will work, and that existing tools look
at **one factor in one host**. They also ask the community to build a
**scoreboard** — a shared, fair test that competing tools can be measured on.
No such scoreboard exists.

**Third, the field also says a universal cell is not coming.** A 2024 review
devoted to yeast protein production states plainly that a universal yeast
chassis *"is still a challenge due to the varying properties of different
proteins."* There is even a name for the obstacle: the **chassis effect** — the
same genetic design behaves differently in different cells.

## 5. How it works

**The analogy: stop building one shoe, start building the shoe-fitter.**

Imagine you set out to design a single shoe that fits everybody. You would fail,
and not because you weren't clever enough. **Feet genuinely differ.** A shoe
that fits a wide foot pinches a narrow one. Make it wider and it falls off the
narrow foot. **The two requirements are in direct conflict**, so no amount of
craftsmanship resolves them.

That is exactly our situation, and we have the measurements to prove it:

| What happened in a real published experiment | What it means for the one-shoe plan |
|---|---|
| Adding a helper protein called BiP improved production of one enzyme | the "wide shoe" helps some feet |
| The **same** helper made a different enzyme worse — it piled up inside the cell and never came out | the same shoe **injures** another foot |
| A helper called PDI improved a third protein four-fold, while BiP did nothing for it | different feet need **different** adjustments |
| Two antibody fragments with near-identical architecture responded in opposite ways | you cannot tell the foot by glancing at it |

**So the valuable thing is not the shoe. It is the person in the shop who
measures your foot and says: you need the wide fitting, you do not need the arch
support, and I'm confident about the first and guessing about the second.**

That person is what we are building. In our case:

- **Your foot** = your protein's sequence
- **The measurements they take** = features computed from that sequence — how
  tightly it folds, how floppy it is, how many of its chemical cross-links it
  needs made, how big it is
- **The fittings they recommend** = specific cell modifications — add PDI, add
  BiP, change the export tag, add gene copies, or **nothing at all**
- **Saying "you don't need the arch support"** = the part no existing tool does,
  and the part that is actually worth money, because it stops you spending three
  weeks adding something useless

The technical name for this is a **conditional host-requirement predictor**.
*Conditional* just means **the answer is allowed to be no.** Right now ours
always says yes, which is why it is useless — a shoe-fitter who recommends every
fitting to every customer has told you nothing.

### Where the training examples come from, which is the clever part

To teach the shoe-fitter, you need examples of feet with the right fitting
already written down. We have three sources, and the second is unusual:

1. **The 2021 yeast study** gives us the *measurements* that are known to
   matter. We take their published list rather than rediscovering it.
2. **A published computer model of yeast, already on our disk, contains 1,137
   yeast proteins each with a hand-recorded list of exactly which cellular
   machinery it passes through.** A third of them need BiP. An eighth need PDI.
   **Those lists are precisely the answers we want the tool to produce** — 1,137
   worked examples, free.
3. **Our 18 published experiments** stay locked away as the exam. Never used for
   teaching.

**The honest catch, and it is the biggest risk in the project.** Those 1,137
lists were written by human curators, not measured in a laboratory. If those
curators decided "this protein needs BiP" using the same reasoning our tool
already uses, then we would be teaching the tool its own prejudice and it would
score well for no reason at all. **We have to design a check for that before any
teaching happens, and that check does not exist yet.**

## 6. The diagram

```mermaid
flowchart TD
    A[Your protein's sequence] -->|measurements taken from it| B[The fitter]
    T1[1,137 proteins with their<br/>machinery already recorded] -->|worked examples| B
    T2[2021 yeast study:<br/>100,000 pieces tested] -->|which measurements matter| B
    B --> C{Does this protein<br/>need help?}
    C -->|no| D[Needs nothing.<br/>Save three weeks]
    C -->|yes| E[Needs PDI, not BiP.<br/>With a confidence level]
    D --> F[Exam: 18 locked-away<br/>published experiments]
    E --> F
    F -->|does it tell two<br/>proteins apart?| G[The scoreboard<br/>nobody has built]
    style B fill:#2563eb,stroke:#1e40af,color:#ffffff
    style C fill:#7c3aed,stroke:#5b21b6,color:#ffffff
```

**"The fitter" is where we are now** — it exists, it runs, and it currently
answers "yes, needs help" to every protein, which is why the arrow to "needs
nothing" is a plan and not a working thing.

## 7. What you have now

**Working today:**

- [`scripts/chassis_resolve.py`](../scripts/chassis_resolve.py) — the fitter.
  Reads a protein and names what it needs. **Its answers do not yet vary enough
  to be useful.**
- [`scripts/score_validation.py`](../scripts/score_validation.py) — the exam
  marker. It **refuses to mark** if the answers were changed after the fact.
- Two published cell models on disk, both of which load and solve in under a
  second on a laptop.

**Written down, not yet built:**

- [`protocol/achievability-and-goal-v2.md`](../protocol/achievability-and-goal-v2.md)
  — the full evidence for everything above, with every source named. Open it to
  see the quotations from the reviews.
- [`protocol/masterplan-v1.md`](../protocol/masterplan-v1.md) — the eight-phase
  plan, now with my wrong paragraph struck through and corrected in place.

**The score, unchanged by any of this work:** the tool names the right fix
**8 times out of 8** when it can express the fix at all — which sounds excellent
and is not, because it names that fix for **18 out of 18** proteins. Asked to
tell two proteins apart on **2** occasions where the real answer differed, it
got **0 of 2**.

## 8. Decisions made, and why

| Decision | What we gave up | Why |
|---|---|---|
| Stop claiming one cell can make any protein | The original headline | Contradicted in print, and contradicted by six of our own campaign results. Keeping it would make every later claim suspect |
| Build the fitter, not the shoe | A grander-sounding goal | The fitter is the open question; the cell is just where its answers get applied |
| Use the 2021 study's published measurements | The satisfaction of finding our own | They tested 100,000 pieces in two yeasts. Pride is not a method |
| That study becomes a *second* bar to clear | An easier test | Beating "recommend everything to everyone" is no longer enough to publish |
| Mix cell-biology reasoning with pattern-learning | Pure first-principles biology | A 2025 study showed pattern-learning wins on familiar proteins and loses on unfamiliar ones, while biology-based reasoning does the opposite. We need both, for different reasons |
| The scoreboard paper goes first | Leading with the tool | The field asked for a scoreboard in print and nobody built one. That is publishable even if our tool fails |

**The fifth row is a correction to something I have been telling you for weeks.**
I treated "go deeper into the physics" as the route to a better tool. **Depth is
the route to a tool that works on proteins it has never seen** — which is the
real use case — **but it will lose on familiar proteins to a method that knows
no biology at all.** That is not what I expected and you should know it.

## 9. Jargon decoder

| Term | Plain meaning |
|---|---|
| **chassis** | the cell you put your genetic design into |
| **host** | the same thing, from the protein's point of view |
| **heterologous** | foreign — a protein being made in a cell it didn't come from |
| **secretion** | the cell pushing the finished protein out through its wall, so you can collect it without breaking the cell open |
| **BiP, PDI** | helper proteins inside the cell that assist folding. Different proteins need different ones, or neither |
| **conditional** | the answer is allowed to be "no" |
| **discrimination** | can the tool tell two different proteins apart? Our current score: 0 out of 2 |
| **recall** | when there was a right answer, did the tool say it? Ours: 8 of 8 — and meaningless, because it says it every time |
| **AUROC** | a score from 50 (coin flip) to 100 (perfect). The 2021 study reached 78 |
| **the chassis effect** | the published name for the fact that the same design behaves differently in different cells |
| **grade A to D** | our own labels for how trustworthy a number is. A = measured in yeast with a paper and an error bar. D = we made it up because the code needed something |
| **frozen / pre-registered** | the predictions were sealed and fingerprinted before the answers were looked up, so they cannot be quietly adjusted afterwards |

## 10. What is next, and what could go wrong

**Next, in order:** make the fitter capable of saying "no" to some proteins and
"yes" to others; feed it the 2021 study's measurements; add an answer that means
"this protein needs nothing"; then re-sit the exam. **The pass mark was set in
advance: tell at least one of the two proteins apart, without getting worse at
anything else.**

**What could go wrong, honestly:**

- **The circularity trap.** If those 1,137 curated lists were written using the
  same reasoning our tool uses, we teach it its own prejudice and the score
  improves for nothing. **The guard against this is not designed.** This is the
  most likely way this project produces something that looks good and is worth
  nothing.
- **The 2021 study tested short pieces, 50 to 100 building blocks long, not
  whole proteins.** Whether its measurements work on a real full-length product
  is **untested — by them and by us.**
- **Their predictor is weak at saying no.** When it predicts "cannot be
  secreted" it is right only 40 to 73 times out of 100. Since saying no is
  exactly the thing we want to do well, we may be inheriting a weakness.
- **We cannot do laboratory work.** Every claim this project makes will rest on
  predicting experiments other people publish. **That is a real ceiling**, and it
  belongs in our paper rather than in a reviewer's complaint.
- **Two of the five reviews I cited, I read only in part.** The two most
  load-bearing I read substantially. The others could contain a qualification I
  have not seen.

---


# 2026-12-05 — Asked whether this is achievable at all. Answer: not as stated, yes as redefined

Deliverable: [`protocol/achievability-and-goal-v2.md`](../protocol/achievability-and-goal-v2.md).
[`protocol/masterplan-v1.md`](../protocol/masterplan-v1.md) corrected in place.

## The correction that came first

The master plan said a literature search for yeast secretability predictors
"returned essentially nothing applicable." **That was wrong, and the search was
mine.** SECRiFY (*Nat Commun* 2021) screened over 100,000 protein fragments in
*S. cerevisiae* **and** *P. pastoris*, trained classifiers to **AUROC 0.78**,
and named the features: secretable fragments are **less helical, more
disordered, smaller-residued and more negatively charged**. Every finding
reproduced in the second species.

So the ground was not empty. The plan's single largest risk estimate — eight to
sixteen weeks to find a discriminating axis from scratch — was priced against a
gap that is partly already filled.

**This does not sink the project. It relocates it, onto better ground.**

## Is a universal protein chassis achievable?

**The strong version — one cell, any protein — is not, and the field says so in
print.** A 2024 *Microbial Cell Factories* review devoted to yeast protein
production states that a universal yeast chassis "is still a challenge **due to
the varying properties of different proteins**." The obstacle has a name in the
literature: the **chassis effect**, or context dependency. An October 2025 *ACS
Synthetic Biology* review says predicting expression in vivo "remains a major
challenge due to host–construct interactions."

**Our own data said it first, and it is worth more to us than the citations.**
BiP made glucose oxidase *worse*. PDI helped acid phosphatase four-fold while
BiP did nothing — same protein, two papers. PDI helped β-glucosidase and BiP
hurt it. **A cell optimised for one protein is measurably worse for another.**
The optima conflict. That is a property of the system, not a gap in our
knowledge.

**The strong claim is abandoned, on the record.**

**The version that is achievable is the one the field is openly asking for.**
*Can protein expression be 'solved'?* (*Trends in Biotechnology* 2025 — authors
include the people building the autonomous platforms and the ML) says, in its
own words, that expression "remains an experience-guided trial and error
situation", that "**there is currently no predictive model**" of which factors
will succeed, and that "most existing models focus on a single variable of
expression in a **single host**." They call for CASP-style benchmarking.

Three things follow:

1. **The problem is real and named by the field's own leaders**, not invented here.
2. **The gap is specifically the host side.** SECRiFY predicts whether a protein
   gets out. **Nothing published says what the host must provide.**
3. **No benchmark exists.** They ask for one in print. We have already built the
   machinery — hashed, pre-registered, frozen mapping, a scorer that refuses to
   run if the code changed — and it caught us out at 0 of 2.

## The finding that validates our method and corrects our philosophy

*Nucleic Acids Research* 2025, 53(3):gkaf020: mechanism-agnostic one-hot models
give the **best local accuracy and beat mechanistic features** — codon usage,
mRNA folding, hydrophobicity. **But they generalise badly.** Mechanistic
features **improve generalisation** into unseen sequence space, and the best
result came from **stacking** the two.

**Both halves matter.** It vindicates three weeks spent on a registry, grades and
a validated tAI layer — that is exactly the mechanistic half a hybrid needs, and
it is interpretable. And it kills the assumption underneath the whole project
that **depth equals performance.** A pure mechanistic model will be beaten on
accuracy by a model that knows nothing about biology.

**Decision: the tool becomes explicitly hybrid.** Mechanistic for generalisation
and for saying *why*; learned where data exists. A learned component is a
grade-D parameter until its training data, performance and validity range are
registered.

## The third narrowing, which is again a strengthening

| | From | To |
|---|---|---|
| 2026-10-23 | any biotech product | any protein |
| 2026-11-06 | any protein | different **types** of protein |
| **2026-12-05** | **a universal cell** | **a universal *requirement predictor*** |

**Given up:** "this chassis will produce your desired protein."
**Gained, and defensible:** *"this tool tells you what your protein needs, what
it does not need, how confident that is — and here is the frozen benchmark
proving it discriminates."*

## The goal, on the three criteria asked for

> Build and publicly validate the **first conditional host-requirement
> predictor**: given a protein sequence, name the host interventions it
> requires, the ones it does not, and the confidence — with the open benchmark
> that proves the discrimination is real.

**Novel** on three counts. Every predictor found answers *will this protein
express*; none answers *what must the host provide*. Discrimination on
differential pairs is reported by nobody and is the number a user needs. And the
benchmark the field asked for does not exist.

**Not novel, said plainly:** treating the chassis as a design variable is now
mainstream (*ACS Synth Biol*, Oct 2025). We are with the field on the idea. The
novelty must be in the mechanism and the proof, not the slogan.

**Creative core — a bridge nobody has built:** use a mechanistic model's curated
annotations as the training labels for a sequence predictor. pcSecYeast carries
1,137 proteins each with a machinery-resolved route — BiP 33.2%, PDI 13.3%, all
strict subsets. **Those routes are the output variable, already labelled, 1,137
times over.** And SECRiFY becomes an *input*, not a rival: its published features
go in as registered candidates. Adopting a competitor's validated result instead
of re-deriving it is faster and more honest.

**Scalable** because the feature basis already transferred between two yeasts in
SECRiFY's own hands, three independent label sources exist today, the models
solve in under a second on a laptop, and a benchmark scales by other people
submitting to it. **Not scalable:** wet-lab validation. We cannot run campaigns.
Every claim will rest on predicting work other people publish. That ceiling
belongs in the paper, not in a reviewer's report.

## Decisions recorded

| Decision | Against | Why |
|---|---|---|
| Abandon "one cell, any protein" permanently | Keeping it as an aspiration | Contradicted in print and by our own six campaign results; keeping it would make every later claim suspect |
| Goal becomes a conditional host-requirement predictor + benchmark | A better chassis object | The predictor is the open question; the chassis object is a container for its answers |
| Adopt SECRiFY's features rather than re-derive them | Finding our own axis from scratch | Published, validated in two species, computable today. Pride is not a method |
| SECRiFY becomes a second baseline to beat | Only beating always-on | Beating a constant predictor is no longer enough to publish |
| Architecture is hybrid: mechanistic + learned | Mechanism-only | NAR 2025: mechanism-only loses on accuracy, wins on generalisation. Both are needed and for different reasons |
| Benchmark/methods paper leads; chassis paper follows | Chassis paper first | The field asked for a benchmark in print and none exists |
| P2 re-estimated to 5–10 weeks, medium confidence | Leaving 8–16 weeks, low | Part of the work is done by someone else. Revising an estimate down is as honest as revising it up |

## What is not done, and not verified

- **No code changed. No prediction changed. The score stands: recall 100%,
  precision 57%, discrimination 0 of 2.**
- **SECRiFY's dataset has not been downloaded**, its features not computed for
  our 18 targets, its AUROC not reproduced. Those are the next three actions and
  none is done.
- **SECRiFY screened 50–100-residue fragments, not whole proteins**, and reports
  a negative predictive value of only 40–73%. Whether its features transfer to
  full-length products is untested by them and by us.
- Two of the five reviews cited rest on **abstracts and partial text**, not
  complete readings.
- **The circularity risk is now the project's most likely route to a worthless
  result that looks good.** If pcSecYeast's curators assigned routes by the same
  reasoning our resolver uses, a model trained on them learns our own prejudice.
  The check must come before any fitting and **is not designed.**

---


# 2026-11-11 — P0 of the plan: six inputs bound, two absent, and two of our own layers caught out

Deliverable: [`protocol/data-inventory-v1.md`](../protocol/data-inventory-v1.md).
Scripts: [`scripts/pcsec_cost.py`](../scripts/pcsec_cost.py),
[`scripts/proteome_absolute.py`](../scripts/proteome_absolute.py),
[`scripts/p0_inventory.py`](../scripts/p0_inventory.py).
Registry: [`params/parameters-v1.json`](../params/parameters-v1.json), schema 1.1.

## What P0 was for

The approved plan put "verify the plan's own inputs" first, and said why in one
sentence: this project once recorded MATLAB as its central obstacle across three
documents, and MATLAB was never required. P0 is insurance against planning
around an input nobody opened.

It also recorded its expectation in advance, so the result could not be dressed
up later:

> *"two or three planned inputs will turn out not to exist in usable form. That
> is the point of doing this first."*

**That held. One of seven is absent, one is present but silent on the question
asked of it, and one turned out more useful than planned.**

## The scoreboard

| # | Input | Status | The number |
|---|---|---|---|
| P0.1 | pcSecYeast per-protein secretory routes | **BOUND** | 1,137 proteins; BiP 33.2%, PDI 13.3% |
| P0.1b | pcSecYeast per-protein cost **in mass** | **ABSENT** | no protein-pool reaction exists in that file |
| P0.2 | Yeast absolute proteome | **BOUND** | 5,704 proteins, 94.0% with a measured spread |
| P0.3 | `kcat` coverage for yeast | **BOUND, provenance absent** | 84.3% coverage; 1.0% of reactions carry an EC code |
| P0.4 | GECKO/ecYeast without MATLAB | **BOUND** | both models solve in 0.4 s |
| P0.5 | TF binding **energies** | **ABSENT** | ~3 of ~200 transcription factors |
| P0.6 | tRNA modification table | **BOUND** | 77 tRNAs; 30% carry a modified wobble base |

Bound sources across the project move from **6 to 11**.

## The three findings that change work rather than just filling a table

### 1. pcSecYeast does not solve the heterologous-protein problem. It poses it better.

P0.1's honest caveat was that the model's 1,137 routes are all *native*
proteins, and that assigning a route to a foreign protein is the real problem.
That caveat got chased.

The model does carry a generic protein — `dummyER`, 47 reactions. **Its route
requires all 35 machinery complexes: BiP, PDI, OST, Och1p, everything.**

> The published model's answer for a protein it knows nothing about is the same
> answer our chassis gives: it needs everything.

So the conditionality measured in P0.1 lives only where a curator put it.
pcSecYeast hands us **1,137 labelled examples**, not a rule. That is a training
set for P2 and not a shortcut past it — the plan's judgement that P2 carries the
research risk survives the check.

**It does improve P2's footing.** The plan budgeted 8–16 weeks of literature
mining to reach 200 intervention-outcome rows. There are 1,137 curator-assigned
routes already on disk, with the frozen 18-row literature set held back to test
whatever rule they suggest. **With one condition attached:** if the curators
assigned routes by the same reasoning our resolver uses, training on them would
teach the tool its own prejudice. That check is named and not designed.

### 2. `kcat` coverage was never the risk. Provenance was.

The plan's kill criterion was coverage below 50%. Coverage is **84.3%** and the
median turnover, 33.7 per second, sits exactly where the measured enzyme median
sits. Layer 4 is not killed.

**But the shipped model records where none of its 4,261 numbers came from** —
only 85 of 8,143 reactions (1.0%) carry an EC code at all. And the reference
table GECKO matches against holds 3,019 EC codes of which **182 (6.0%)** have
any *S. cerevisiae* entry. A yeast enzyme model is largely built from non-yeast
enzymology, by design.

Five values were altered by hand to make the model fit growth data, and the
model honourably ships the log. Source organisms: cow, *E. coli* twice,
*Salmonella*, *S. aureus*. **None from yeast.** One was raised from 1.23 to
450,000 — **a 366,000-fold change.**

So layer 4 proceeds and **carries grade C permanently**, and by grade
inheritance so does anything built on it. The question the plan asked was the
wrong one; P0 is where that gets found rather than month six.

### 3. The one layer we validated has a defect, and the fix is now specific

Our codon layer is the project's single externally validated piece —
ρ = −0.62 against measured decoding speed. It applies inosine wobble penalties
wherever the tRNA **gene** encodes A at position 34. That is the standard tAI
assumption, and it is what the method's authors did.

MODOMICS records the base **actually present**: of 77 yeast tRNAs, **23 (30%)
carry a modified wobble base, only 3 carry plain inosine, and 7 are recorded as
unmodified A.**

**This is a candidate explanation for the layer's known failure.** It orders
codons well and gets magnitudes wrong by four orders of magnitude — predicted
spread 27,000× against a measured 2.7×. Crediting every A34 tRNA with inosine's
broader reading inflates how many codons each tRNA serves, which would distort
magnitudes while leaving ordering roughly intact.

**Nothing has been changed and the retest has not been run.** The defect is
identified, not fixed. It is now the most specific open improvement in the
stack.

## The find that was not on the list

`ecYeastGEM_batch.mat` contains a reaction `prot_pool_exchange` bounded at
**0.10372 g enzyme per gram dry weight** — a proteome budget that is
implemented and solves, which is the thing the chassis has been asserting with
one literature number.

**And it is a different quantity from the one we hold:**

| | `PRM-phimax-scer` | `prot_pool_exchange` |
|---|---|---|
| value | 0.40 | 0.10372 |
| of what | total cell **protein** | **dry weight** |
| bounds | heterologous protein before growth stops | all metabolic enzyme |

Both are ceilings on protein and they measure different things. **Registering
both with their units spelled out is the guard against a future turn treating
one as the other** — which is the same class of error as reading 40% as a
spendable budget when it is the point of zero yield.

It also matters because P0.1b found the pcSecYeast cost route absent. This is a
second, independent route to testing the proteome constraint.

## And the registry has its first grade-A parameter

Ho et al. 2018 unified 21 published yeast proteome studies into absolute
molecules per cell — **and published a coefficient of variation per protein.**
Every other yeast abundance source found gives a point value. That third clause
is what grade A requires.

| | |
|---|---:|
| proteins with an abundance | 5,704 |
| total protein molecules per cell | 6.61 × 10⁷ |
| **median spread across studies** | **64%** |
| proteins whose spread exceeds 100% | 969 of 5,360 (18.1%) |

**Read the second number as a warning, not a credential.** The yeast proteome —
the best-measured eukaryotic proteome there is — is known to about ±64% per
protein. That is the real precision available to any layer built on it, and it
is the first honest uncertainty the project can propagate in P5 instead of
inventing one.

Registry: **20 parameters, grades A 1 / B 10 / C 3 / D 6**, from A 0 / B 7 /
C 2 / D 6.

**Every new parameter has an empty `used_by`.** They are registered and nothing
reads them. That is deliberately visible.

## And a second permanent hole, at the level the owner asked for depth at

Layer 1a, transcription thermodynamics, needed measured binding energies. The
plan expected it to fail and the project's own rule says a blocking conclusion
gets checked rather than assumed. It was checked.

Everything available for yeast transcription factors is a position weight
matrix — YeTFaSCo, ScerTF, YEASTRACT — which is a **frequency** model, not a
free energy. Absolute affinities have been measured for **three** of roughly
two hundred yeast TFs, by microfluidics.

A PWM can be turned into a pseudo-energy by taking logarithms, and the
literature does this often. **It is not a measurement**, and under our five
gates such a layer fails gate 2 and gate 3.

**Decision: layer 1a is not built.** It joins layer 1b as a declared gap.
**Both are at the genomic level**, which is one of the three the owner named.
Saying so is better than shipping a transcription layer whose energies were
invented by taking a logarithm.

## Decisions recorded

| Decision | Against | Why |
|---|---|---|
| Ho et al. 2018 as the proteome source | PaxDb, which has slightly better coverage | PaxDb reports no spread; grade A requires one |
| Register `prot_pool` as a separate parameter from `phi_max` | Treating the model's budget as the chassis's budget | Different units, different quantity; conflating them is the 40%-as-budget error again |
| Layer 1a not built, declared a permanent gap | Converting PWMs to pseudo-energies | A logarithm of a frequency is not a measured energy, and the layer would fail two of our own gates |
| Layer 4 proceeds at grade C | Killing it, or claiming a measured basis | Coverage passes the agreed threshold; provenance does not exist, so the grade must say so |
| New parameters registered with empty `used_by` | Wiring them into layers in the same turn | Registering is verification; wiring is work. Mixing them would hide which is which |
| P2 may use the 1,137 model routes as training labels | Waiting for 200 literature rows | Far more examples, available now — on condition the circularity check is designed first |
| `BOUND, DOES NOT ANSWER` added as a third status | Calling `kcat` provenance BOUND | The file is here and it is silent on the question; neither existing label is true |

## What is not done, and not verified

- **No parameter in the chassis changed.** This phase downloaded, loaded,
  counted and registered. The resolver, the chassis object and the validation
  score are exactly as they were — **recall 100%, precision 57%,
  discrimination 0 of 2.**
- **`prot_pool` has not been connected to anything.** It solves. No layer reads it.
- **The absolute proteome is not converted to sectors**, which is what layer 2
  needs. The table is bound; the use of it is not built.
- **The tAI wobble assumption has not been retested.** Whether fixing it helps
  is unknown.
- **PaxDb is bound and unused**, kept as a cross-check that has not been run.
- **P0.5 rests on abstracts and database documentation**, not full text. A
  poorly indexed yeast binding-energy compendium would have been missed.
- **The 1,137 routes are annotations, not measurements**, and the circularity
  check that would make them safe to train on is named and not designed.
- **Still nothing tests titre**, and the chassis still cannot say "this protein
  needs nothing."

---


# 2026-11-06 — The goal restated by the owner, and one distinction preserved

Not a build. A direction-setting entry, recorded because in six weeks the
reasoning behind the project's shape needs to be findable.

## What was stated

> *"My vision is to make a universal protein chassis that has the ability to
> produce, if not any type, but different types of protein. It has all those
> capabilities on the genomic level, on the metabolomic level, on the cellular
> level, on whatever level that is required. We will integrate this and make
> this happen, that we will claim that this chassis is the one that will produce
> your desired protein. That is the ultimate goal. We will not be looking
> anywhere here and there."*

And: no error, large or small, is to slow the project or turn it backward.

## The refinement inside it, which is a strengthening

**"If not any type, but different types of protein."**

That is the **second** useful narrowing the owner has made, and like the first
it makes the project more defensible rather than less:

| | From | To |
|---|---|---|
| 2026-10-23 | any biotech product | any protein |
| **2026-11-06** | **any protein** | **different types of protein** |

"Any protein" is a claim no chassis can support, and the project already holds
the counter-evidence: two architecturally similar antibody fragments diverged
under identical engineering. **"Different types of protein" is a claim that can
be specified, tested and met** — by product class, by what the molecule needs
rather than by its identity. The capability set is already organised that way.

**Recorded as the live target. It should not be softened back to "any protein"
in later documents.**

## The levels named, against what exists

The owner named the depth required: genomic, metabolomic, cellular, "whatever
level is required". Those map onto the theory stack, so the honest count is
available:

| Level named | Layer in the stack | State |
|---|---|---|
| Genomic | 1c elongation, from the tRNA gene complement | **built, validated externally** |
| Genomic | 1a transcription thermodynamics | specified, no parameters |
| Genomic | 1b yeast translation initiation | **no model of standing exists** |
| Cellular | 2 growth coupling | built, first pass, fails gate 4 |
| Cellular | 3 resource competition | specified, no parameters |
| Metabolomic | 4 enzyme-constrained metabolism | model loads and solves, unconstrained |
| Metabolomic | 5 secretory costs | model loads, no cost extracted |
| Cellular | 6 noise | not started |

**One of eight established on external evidence. One more partly built. Six
with no parameters at all.** That is the distance between the vision and today,
stated as a number rather than a mood.

## The one distinction being preserved

"We will never look backward" is taken as **do not be deterred**. It is not
taken as **do not revisit conclusions**, and the difference is load-bearing,
because every significant advance this project has made came from a backward
look:

- 40% of the proteome read as a spendable budget → **it is the point of zero
  yield**; the optimum is 20%
- MATLAB believed to be the central obstacle → **never required to use the
  models**; 1.6 MB download, solves in six seconds
- scope narrowed to proteins → **two of four architectural rules evaporated**
- `MOD-secretion` believed to be a prediction → **scored 0 of 2 on
  discrimination**; it is a label applied to everything

Each was a reversal. Each moved the project toward the goal. **So: never dwell,
always re-examine.** If the stronger reading is ever meant — leave a wrong
conclusion standing because revisiting feels like retreat — it has to be said
out loud, because that is the one thing that would quietly destroy the tool's
credibility while appearing to protect it.

## What the claim will cost

The owner wants to be able to say: *this chassis will produce your desired
protein.*

**Today that claim is not supportable, and the project knows exactly why.**
Yesterday's score: recall 100%, precision 57%, **discrimination 0 of 2**. The
chassis names secretion engineering for every secreted protein, so it cannot
tell the protein a chaperone rescues from the one it does not.

**The gap between the vision and the current state is not vagueness. It is four
named, specific fixes**, recorded in `reports/05-retrospective-score.md`:

1. `MOD-secretion` must become conditional — and this set rules out disulfide
   count as the condition
2. `MOD-secretion` must split, because PDI, BiP, signal peptide and gene dosage
   have opposite effects on the same protein
3. `MOD-burden` must leave the per-protein answer
4. There must be an output meaning *this protein needs nothing*

**That is the work the vision implies next.** Not more surface, more
discrimination.

## Decisions recorded

| Decision | Against | Why |
|---|---|---|
| "Different types of protein" is the live target | "Any protein" | The narrower claim is testable and the project's own evidence contradicts the wider one |
| "Never look backward" read as "never be deterred" | Read as "never revisit" | Every advance so far came from revisiting; the other reading would destroy the tool's credibility |
| State the one-of-eight layer count beside the vision | Restating the vision alone | The owner cannot check the work, so the distance has to be a number |
| Next work is discrimination, not breadth | Adding more capabilities or layers | A tool that says the same thing about every protein does not get better by saying it about more proteins |

## What is not done

- **Nothing was built this turn.** This is a direction record.
- The four fixes above are **diagnosed and unimplemented**.
- Six of eight theory layers still have **no parameters**.
- The validation set is **18 rows with 2 differential pairs**, against the 30 to
  50 and several times the pairs that would make the scores robust.
- **Layer 1b has no model to build on at all**, so "full depth at the genomic
  level" has a hole in it that no amount of effort closes until the field
  produces one.

---


# 2026-11-06 — The chassis's judgement is scored, and it fails the test it was given

Records: [`reports/05-retrospective-score.md`](../reports/05-retrospective-score.md),
[`reports/05-retrospective-score.tsv`](../reports/05-retrospective-score.tsv),
[`validation/answers-v1.tsv`](../validation/answers-v1.tsv),
[`scripts/score_validation.py`](../scripts/score_validation.py).

## The number the project has been working toward for three weeks

`goal-definition-v1.md` set the falsifiable claim:

> *Given a protein sequence alone, the chassis predicts the host modifications
> that published campaigns actually found necessary, in N of M cases.*

**N of M is now known.**

| | | |
|---|---:|---|
| **Recall** | **8 of 8 = 100%** | of the campaign actions the chassis can express |
| **Precision** | **8 of 14 = 57%** | on rows where authors tested a fix and reported it failing |
| **Discrimination** | **0 of 2** | differential pairs called differently |

## Read in the right order, this is a failure

**100% recall is not an achievement.** `MOD-secretion` was predicted for **18
of 18** targets, and every chaperone campaign in the literature maps to it. The
recall number is what *always saying yes* looks like.

**Discrimination is the result.** In both differential pairs the authors applied
one modification to two proteins and it worked for exactly one:

| pair | helped | not helped | chassis said |
|---|---|---|---|
| bip-1 | Bovine prochymosin | Thaumatin I | **MOD-secretion for both** |
| pdi-2 | Human serum albumin | Interleukin-1β | **MOD-secretion for both** |

**Identical call for all four proteins.** The chassis does not get these wrong
so much as fail to have an opinion — the trigger is "is this protein secreted",
and all four are.

And the disulfide numbers rule out the obvious fix. Prochymosin **3** pairs
(helped) versus thaumatin **8** (not helped) — wrong direction. Albumin **17**
(helped) versus IL-1β **2** (not helped) — right direction. **Disulfide load
does not separate these pairs**, and the chassis does not use it to decide
anything regardless.

## Six false positives that are real, not merely unverifiable

Precision is usually unmeasurable here, because a silent paper might mean nobody
tried. These six escape that: the authors applied the modification and reported
it not working.

Interleukin-1β, thaumatin, G-CSF, bovine pancreatic trypsin inhibitor,
*S. pombe* acid phosphatase — and **_A. niger_ glucose oxidase, where BiP
overexpression made secretion worse** and the protein piled up in the ER.

**The chassis recommended the module that would have caused the damage.**

### The row that shows the module is too coarse

*S. pombe* acid phosphatase is in the set **twice, from two papers**. PDI helped
it four-fold. BiP did nothing for it. Both map to `MOD-secretion`.

**The chassis has one answer where the literature has two**, and no way to
represent the difference between PDI and BiP at all.

## The pre-registration held exactly

`validation/protocol-v1.md`, committed **with the frozen predictions and before
any answer existed**, said:

> *"Expect high recall and near-zero discrimination. The chassis will name the
> right module most of the time because it names that module every time."*

> *"If that is what the scoring shows, the right conclusion is not that the
> chassis passed. It is that MOD-secretion as currently defined is not a
> prediction."*

Recall 100%, discrimination 0 of 2. **The prediction was exact.**

That matters beyond being right: the finding could not be dressed up afterwards,
because the expectation and the scoring rule were both in git before the answers
were extracted.

### And the freeze was checked rather than assumed

`score_validation.py` refuses to score unless the predictions still hash to
`a50fe5c8ebf3679ae…` and none of `chassis_resolve.py`, `elongation.py`,
`chassis-v1.json` or `mapping-v1.tsv` has changed since freeze commit `7c1029c`.
All five checks passed, printed, before any score was computed.

## Three rows the chassis could not win, declared in advance

Two heat-shock campaigns, and **human IGF-1, where the fix was to mutate the
product itself** — Lys27→Glu27, to stop it dimerising.

**The chassis takes the sequence as fixed input**, so an entire class of real
solution is outside what it can propose. That is a scope limit nobody had
noticed, and it took a real campaign to surface it.

## What this diagnoses, precisely

**The defect is not that the chassis is wrong. Two of its five modules are not
predictions.**

- **E3 / `MOD-secretion`** fires on `secreted == True` and nothing else.
- **G2 / `MOD-burden`** carries `always_required: true`.

Both are in every answer by construction, and a field that never varies carries
no information. For a secreted protein, most of what this tool says is one of
those two.

`MOD-glycan` and `MOD-sugarnt` fire **4 of 18** and are doing real work — but
**no glycoengineering campaign reached the 14 papers**, so the two modules that
discriminate were never tested. **That is a gap in the set, not a credit to the
chassis.**

## What the chassis would need in order to pass

1. **`MOD-secretion` must become conditional** — a reason to fire for one
   secreted protein and not another. This set rules out disulfide count as that
   reason.
2. **`MOD-secretion` must split.** PDI, BiP, signal peptide and gene dosage have
   different and sometimes opposite effects on the same protein. One module
   cannot say "PDI yes, BiP no", which is the actual answer for both
   β-glucosidase and acid phosphatase.
3. **`MOD-burden` must stop being always-required**, or leave the per-protein
   answer and be stated once as a property of the chassis.
4. **There must be an output meaning "this protein needs nothing."** There is
   none today, and for wild-type cutinase — 25 mg/g with no reported
   modification — that was the correct answer.

**None of this is implemented.** The report is the evidence it is needed.

## Decisions recorded

| Decision | Against | Why |
|---|---|---|
| Report recall, precision and discrimination separately | One accuracy figure | They mean different things under publication bias, and one number would have read as a pass |
| Lead with discrimination | Leading with 100% recall | Recall is trivially satisfied by a tool that always says yes, which is what this one does |
| Exclude unwinnable rows from recall, count them visibly | Folding them into the denominator | Hiding them would flatter the score; declaring them in advance was the point |
| Compute precision only on explicitly-tested failures | Treating silence as a false positive | Silence is uninterpretable; tested failure is not |
| Make the scorer refuse on a broken freeze | Trusting that nothing changed | A promise is not auditable; a hash and a git diff are |
| Publish the diagnosis without fixing it | Fixing the resolver in the same turn | A fix in the same commit as the score would void the freeze and the test |

## What is not established

- **Answers come from abstracts only.** No full text retrieved. A modification
  reported only in a paper's body is missing, which can only make recall look
  better than it is.
- **The denominators are small**: recall on 8 rows, precision on 14,
  discrimination on 2 pairs. One reclassified row moves recall 12 points.
- **Two differential pairs is thin.** It is the honest yield of 14 papers and it
  should be several times larger.
- **Precision is not the chassis's false-positive rate** — only the rate on rows
  where someone published a failure.
- **Five of 18 rows are not *S. cerevisiae***, so they carry a host-transfer
  assumption.
- **Three decades separate oldest and newest paper**, across incomparable
  strains, vectors and assays, and the set does not record those differences.
- **Product class was assigned by hand**, not computed, and it decides whether
  `MOD-glycan` fires on four rows.
- **Nothing tests titre.** The chassis says which modules a product needs, never
  how much product you get.
- **The project's strongest counter-evidence is still outside the set** — the
  architecturally similar scFv pair that diverged under identical engineering.

---


# 2026-11-06 — The validation set is frozen, and the freeze found the problem

Records: [`validation/protocol-v1.md`](../validation/protocol-v1.md),
[`validation/targets-v1.tsv`](../validation/targets-v1.tsv),
[`validation/mapping-v1.tsv`](../validation/mapping-v1.tsv),
[`validation/predictions-v1.tsv`](../validation/predictions-v1.tsv),
[`validation/freeze-v1.json`](../validation/freeze-v1.json),
[`scripts/freeze_predictions.py`](../scripts/freeze_predictions.py).

## The thing that had been outstanding longest

Three checkpoints in a row ended by naming the same unstarted work: the
retrospective test of the chassis's **judgement**, as opposed to its
perception. `reports/02-feature-validation.md` had checked whether the tool
*reads* a protein correctly — 16 of 16 inside its domain. Nothing had ever
checked whether its *advice* was any good.

**It is started, and the first result arrived before any answer was read.**

## The set

18 protein-paper rows from **14 papers**, assembled from PubMed. Every
accession resolved against the UniProt REST API; every PMID and DOI taken from
the PubMed record rather than from memory.

**11 of the 18 rows belong to a differential or negative result** — the same
modification helped one protein and not another, or helped nothing at all.
That weighting was the feasibility report's instruction: successes test recall,
only differentials test discrimination.

The backbone cases:

- **Bovine prochymosin vs plant thaumatin** — BiP overexpression plus PMR1
  disruption stimulated the first and not the second.
- **Human serum albumin vs interleukin-1β** — PDI and polyubiquitin dosage
  strongly helped the disulfide-rich albumin and not IL-1β.
- ***P. furiosus* β-glucosidase** — PDI improves secretion of a protein with
  **no disulfide bonds at all**, and BiP makes it worse.
- **G-CSF, BPTI and acid phosphatase together** — BiP overexpression helped
  none of them. A published negative, which is rare and valuable.
- ***A. niger* glucose oxidase** — BiP overexpression actively hurt.

Three campaigns were **excluded for lack of a usable sequence**, and the
exclusions are recorded in the file. The costliest is the hydrophobic cutinase
mutant CY028: wild type secretes at 25 mg/g and the hydrophobic point-mutant at
2 mg/g, which would have been the sharpest possible test of our hydropathy
heuristics. The mutations are not in the abstract and the variant has no
accession.

## The freeze, made auditable rather than trust-based

The feasibility report's condition was blunt: *"If the tool is adjusted after
seeing the answers, the test is worthless."*

**"Don't look" cannot be audited.** What can:

1. `freeze_predictions.py` **imports the real resolver** instead of
   reimplementing it.
2. The predictions file carries a **SHA-256**:
   `a50fe5c8ebf3679aeb6a6b344fbf855cd20005585a81015e0d6b4b28219c3c9f`.
3. The manifest records the **git commit** it ran at — `7c1029c` — and that the
   tree was **clean**.
4. **The scoring mapping is frozen in its own earlier commit.** This is the
   part that actually matters: a mapping written after the answers lets every
   near-miss be argued into a hit.
5. The manifest declares the test **void** if the resolver, the elongation
   layer, the chassis object or the mapping changes before scoring. Re-freeze,
   do not proceed.

**And I wrote down what is not blind.** The predictions are blind. The choice
of proteins is not, because assembling a set of campaigns means reading which
campaigns exist. Pretending otherwise would have been the dishonest move.

### Seven ways to lose, declared in advance

The mapping file lists seven categories of campaign action the chassis
**cannot express at all**: PMR1 disruption, other protease deletions,
cultivation conditions, vesicle trafficking, mutating the product itself,
promoter choice, host change. Each will score a **miss by construction**.

Declaring them before the answers is what separates a test from a sales pitch,
and it will make the recall number worse than it would otherwise look.

## The result, with no answers read

**MOD-secretion is predicted for 18 of 18 targets. MOD-burden for 18 of 18.**

| Module | Targets |
|---|---:|
| **MOD-secretion** | **18 of 18** |
| **MOD-burden** | **18 of 18** |
| MOD-glycan | 4 of 18 |
| MOD-sugarnt | 4 of 18 |

Under the frozen mapping, **every chaperone campaign in the literature lands on
MOD-secretion** — PDI, BiP, Kar2, Ssa1, Ydj1, Sec63, HAC1, signal-peptide
choice, gene dosage. All of it maps to one module the chassis names for every
secreted protein without exception.

**So the chassis will score near-perfect recall and exactly zero
discrimination.** That is not a claim about the papers. It is arithmetic about
the tool, readable off the frozen predictions.

The feasibility report called this shot word for word: *"A tool that recommends
PDI for everything scores well on a set of successes and fails completely
here."* **It recommends PDI for everything.**

### Why

Two triggers fire unconditionally. **E3, secretion capacity, fires on
`secreted == True` and nothing else** — the chassis has no way to say *this
protein will secrete adequately unaided*. **G2, burden control, carries
`always_required: true`**, so it is in every answer by construction.

### The pair that points the wrong way

| | cysteine pairs | sequons | modules predicted |
|---|---:|---:|---|
| Prochymosin — **helped** | 3 | 2 | burden, glycan, secretion, sugarnt |
| Thaumatin — **not helped** | **8** | 0 | burden, secretion |

**Thaumatin carries nearly three times the disulfide load of the protein the
chaperones rescued.** The tool's one quantitative handle on folding difficulty
points at the wrong member of the pair — and it does not use that handle to
decide anything, so it fails to have an opinion rather than getting it wrong.

### The hit that proves nothing

*P. furiosus* β-glucosidase has **zero cysteines** and PDI helped it anyway.
The chassis predicts MOD-secretion and **will be scored a hit — for the wrong
reason.** It did not reason about PDI as a general chaperone. It said secretion
engineering because the protein is secreted, as it does for everything. A
scoring table counting that as success measures nothing.

## Decisions recorded

| Decision | Against | Why |
|---|---|---|
| Freeze the mapping in its own commit before predictions | Writing it at scoring time | A mapping written after the answers converts every near-miss into a hit |
| Bind predictions to a SHA-256 and a git commit | Asserting the test was blind | Intentions are not auditable; a hash is |
| Declare unmapped action categories as misses up front | Judging them case by case later | Case-by-case judgement after the answers is how a test becomes a sales pitch |
| State what is *not* blind | Claiming a fully blind test | The protein choice required reading abstracts, and saying so costs nothing |
| Import the real resolver | Reimplementing it in the harness | A copy can drift from the tool being tested |
| Publish the 18-of-18 finding before scoring | Waiting for the full score | Stating it now means it cannot later be claimed as a prediction |
| Exclude campaigns without a usable sequence | Reconstructing sequences by inference | An inferred sequence is a fabricated target |

## What is not done

- **No answer has been read or scored.** The commit contains predictions only.
- **18 rows, not the 30 to 50** the feasibility report called for. Growing the
  set will not change the 18-of-18 problem; it will only measure it more
  precisely.
- **Five of the 18 rows are not *S. cerevisiae*** — *P. pastoris*, *K. lactis*,
  *H. polymorpha*. The chassis is defined on *S. cerevisiae* only, so each is a
  transfer assumption.
- **Three decades separate the oldest and newest paper**, across incomparable
  strains, vectors and assays, and nothing in the set records that yet.
- **Product class is assigned from the protein's origin** in the freeze script,
  not read off the sequence. It decides whether MOD-glycan fires, so it is a
  real assumption rather than a detail.
- **Precision stays mostly unmeasurable.** A paper silent on chaperones may
  mean the chassis over-prescribed or may mean nobody tried.
- **Stated before scoring so it cannot be claimed afterwards:** expect high
  recall, near-zero discrimination. **If that is the result, the conclusion is
  not that the chassis passed.** It is that `MOD-secretion` as defined is not a
  prediction, and the chassis needs a way to decide *which* proteins need
  secretion help rather than asserting all of them do. That is a design change,
  and this test will have earned it.

---


# 2026-11-05 — The chassis consumes the layer, and a known error is finally out

Records: `chassis/chassis-v1.json` schema 1.1,
[`scripts/chassis_resolve.py`](../scripts/chassis_resolve.py),
[`sim/chassis-sim.html`](../sim/chassis-sim.html),
[`scripts/proteome_budget.py`](../scripts/proteome_budget.py).

## Two checkpoints in a row ended with the same admission

> *"Capability A1 in `chassis-v1.json` still reads 'native, confidence high'.
> The layer now has measured external evidence behind it and the chassis still
> does not consume it."*

And one had been outstanding longer than that: **the chassis object still said
heterologous protein "must stay under 40% of cell protein"**, which the growth
laws had already shown is the point of *zero yield*. The correction was written
in three documents and implemented in one script, and the central object still
carried the wrong reading.

**Both are now closed.**

## A1 is no longer an assertion

**Before**, the whole of A1:

> `"status": "native", "confidence": "high"`,
> note: *"Yeast codon tables well characterised"*

**That note describes the literature, not the protein on the bench.** It would
read identically for a protein yeast handles beautifully and one it chokes on.

**Now** A1 carries a `quantitative_layer` block: which model computes it, which
registered parameters it consumes, the grade anything built on it inherits,
both external validations with their numbers, and its stated limits.

And `confidence` was split, because the validation forced it:

> `"high for ranking codons, low for any magnitude"`

with the basis recorded — it was "high" on the strength of a sentence about the
field, and is now backed by a measurement that showed the ordering is
trustworthy and the spread is not.

### The consequence the object now states about itself

> *"Cysteine is the worst-served residue in S. cerevisiae: 4 tRNA genes
> genome-wide. Disulfide-bonded secreted therapeutics are the product class
> this chassis targets, so the target class is built from the residue the host
> supplies worst. Status 'native' is accurate and misleading on its own: the
> capability exists and is weak for exactly the intended products."*

## The resolver computes it per protein

`chassis_resolve.py` now prints an A1 block for the actual sequence:

| | preproinsulin | erythropoietin |
|---|---:|---:|
| best reachable adaptiveness | 0.676 | 0.704 |
| worst reachable | 0.093 | 0.077 |
| **design headroom** | **7.25×** | **9.17×** |
| worst-served residues present | **C×6**, W×2, H×2 | **C×4**, W×3, H×2 |

**Cysteine comes out top of the worst-served list for both**, without anyone
asking it to. That is the chassis noticing its own weak spot on each target.

The block also prints the layer's validation rho, the grade inherited (**C**,
from the wobble constants), and a refusal: **no rate**, with the 27,000× versus
2.7× reason given inline.

It degrades to the old categorical line if the layer is unavailable, so the
rest of the resolver does not depend on it.

## The 40% error, removed from the object

`CON-proteome` before: *statement* "must stay under 40%", *value* `0.4`.

Now: **measured ceiling 0.40 and derived optimum 0.20 held as separate
fields**, `value` set to 0.20, and a `correction` field recording what version 1
got wrong and why. The caveat is kept: the source says *"exceeding 40%"*, so
0.40 is a lower bound used as a ceiling, which makes 20% a lower bound too.

`proteome_budget.py` is **marked SUPERSEDED in its own docstring** rather than
deleted, with the contrast stated plainly: *this script says anything under 40%
fits; the physics says 40% yields nothing, aim for 20%.* It is kept because the
project keeps its corrections visible, and because the question it asked was
answered correctly even though the threshold was read wrongly.

## The published simulator now teaches the correction instead of contradicting it

[Chassis Bench](https://claude.ai/artifact/Up5A8aXK4sjxSF2xPAq9jn), version 3.

**The budget bar used to say "Inside the measured 40% ceiling."** It now shows
two marks — **20% optimum** and **40% zero yield** — and computes the growth
curve:

| total heterologous | growth | productivity |
|---:|---:|---:|
| 10% | 75% | 75% of best |
| **20%** | **50%** | **100% of best** |
| 30% | 25% | 75% of best |
| 40% | **0%** | **0%** |

**And the codon layer is in the page**, computed in JavaScript from the same
275 tRNA genes. **Cross-verified against the Python value for value: all 60
codon weights agree to 12 decimal places, and the protein range matches
exactly.** Same discipline as the original resolver port.

The footer's claim that the secretory models were *"referenced but not run,
both MATLAB"* is gone, because it has been false for a week.

## Decisions recorded

| Decision | Against | Why |
|---|---|---|
| Split A1 confidence into ranking and magnitude | One confidence value | The validation showed they differ by orders of magnitude |
| Keep measured ceiling and derived optimum as separate fields | Overwriting 0.40 with 0.20 | The measurement and the inference are different kinds of claim |
| Mark `proteome_budget.py` superseded, keep the file | Deleting it | Corrections stay visible; the question it asked was sound |
| Recompute the codon layer in JS and verify against Python | Embedding precomputed weights | A table can drift from the model; a verified reimplementation cannot drift silently |
| Print the refusal to give a rate inside the resolver output | Putting it only in documentation | Limits beside the number get read every time |

## What is not done

- **21 of 22 capabilities still have no quantitative layer.** A1 is the only
  one. The rest are categorical judgements.
- **Six grade-D thresholds are still live in the resolver** — the two
  hydropathy cut-offs, two window lengths, the N-terminal scan limit, and the
  1000-residue trigger for an engineered module. Labelled, still deciding.
- **A1's layer is validated on native yeast genes only.** Its relevance to a
  foreign protein is an assumption. The chassis exists for foreign proteins.
- **No module cost extracted from pcSecYeast**, so `CON-proteome` still cannot
  be checked against a resolved configuration — the 20% figure is correct and
  untestable here.
- **Design headroom is not a titre.** 7.25× is what codon choice can move in a
  dimensionless index, not a sevenfold yield difference.
- **The 20% optimum rests on a linear growth reduction** that is well supported
  in *E. coli* and much less tested in yeast.
- **Layer 2 still fails gate 4**, and six of eight layers have no parameters.
- The retrospective validation set — 30 to 50 proteins, differential cases
  first, predictions frozen before reading the answers — **still does not
  exist.** It remains the test of the chassis's *judgement* rather than its
  perception, and it is the largest piece of unstarted work in the project.

---


# 2026-11-04 — The elongation layer is tested against real cells, and it half fails

Records: [`reports/04-elongation-validation.md`](../reports/04-elongation-validation.md),
[`scripts/validate_elongation.py`](../scripts/validate_elongation.py).

## What was asked

Yesterday's checkpoint ended by naming the next move: **ribosome profiling** —
a direct measurement of where yeast ribosomes actually slow down — as the
honest version of gate 4 for the elongation layer, runnable with no laboratory.

**Done. Two published datasets, neither chosen nor generated by this project.**

## The layer under test

`scripts/elongation.py` predicts which codons the yeast tRNA pool serves badly
from **275 tRNA gene counts in a genome annotation**. No expression data, no
codon frequencies, nothing measured in a live cell.

## Test 1 — per-codon decoding speed. The one that counts.

Gardin et al. 2014, eLife 3:e03735, Table 2A: **ribosome residence time** at
the A site for each sense codon. Longer residence means the ribosome lingers,
so the codon is slower. Pulled from the PubMed Central full-text XML and parsed
programmatically into [`data/gardin/rrt_table2.tsv`](../data/gardin).

**Why this test is the real one.** Residence time is a *positional* measurement
of speed, not an expression level. The circularity that weakens test 2 does not
apply.

> **rho = −0.623, p = 1.8e-07, across 58 codons**, in the predicted direction.

The extremes line up. **The two slowest codons measured in a living cell, CTC
and CCC, are two the model marks nearly unserved** — weights 0.062 and 0.089 —
and it reached that from a table of gene counts.

### The control that justifies the layer existing

**Codon usage frequency is free.** It needs no tRNA data and sits in the same
published table.

| Predictor | rho vs measured decoding speed |
|---|---:|
| **Our tRNA-derived weights** | **−0.623** |
| Codon usage frequency | −0.536 |

**The tRNA pool beats counting codons.** Without that, the whole layer would
have been an expensive way to reproduce a frequency table.

## Test 2 — per-gene translation efficiency

Weinberg et al. 2016, Cell Rep, GEO **GSE75897**: ribosome-footprint density and
mRNA abundance per gene. Coding sequences from SGD. **5,077 genes scored** of
6,039.

**rho = +0.44**, stable across swept expression cutoffs (+0.429 to +0.448).

**And this test is weaker than it looks, which was written down before the
result.** The tAI constants were originally fitted to correlate with codon usage
bias, and codon bias is strongest in highly expressed genes. A positive
correlation here is partly built in. So two controls:

- **Composition only** — replace each codon's weight with its amino acid's
  average, keeping what the protein is made of and discarding which synonymous
  codon was chosen. **+0.44 with codon choice, +0.26 without.** The gap holds at
  every cutoff.
- **Permutation null** — shuffle the 60 weights among the 60 codons, 200 times.
  Observed **+0.439**; permuted median 0.127, **maximum 0.400**. None of 200
  reached it. The margin over the best shuffle is real and it is not large.

**The confound, measured instead of hidden:** our weights correlate with mRNA
abundance (+0.639) almost exactly as strongly as with ribosome footprints
(+0.647) — and the layer makes no claim about mRNA abundance at all. Codon
adaptiveness is largely a marker of how highly expressed a gene is. Dividing
footprints by mRNA strips most of that out, and **+0.44 is what survives. That
is the honest number, not +0.65.**

## The failure, which is worth more than the pass

| | best-to-worst span |
|---|---:|
| Our predicted weights | **about 27,000×** |
| Measured residence times | **2.7×** |

**The layer ranks codons well and overstates their differences by four orders of
magnitude.**

**CGA is the clearest case.** Yeast has no tRNA gene whose anticodon reads it
Watson-Crick, so the model calls it effectively unreadable, weight near zero.
The measurement puts it slow but unremarkable — 1.45 against a maximum of 1.89.
**Wobble decoding still works. It works poorly. Gene copy number cannot tell the
difference between "poorly" and "not at all."**

This is the quantitative vindication of Gate 3, which made the layer refuse to
print a rate. **Had it been allowed to, it would have emitted confident numbers
wrong by a factor of thousands** — and they would have looked like physics.

**The general lesson for every layer still to come: assume the ordering is
trustworthy and the magnitude is not, until measured.**

## A defect in someone else's data, not silently patched

The published Gardin table **lists `TCC` twice** with different values and lists
no `TCT`. Serine is one codon short.

The usage figures make the likely explanation obvious. **Both rows were excluded
anyway** — 58 codons used rather than 60 — and the loader raises the duplicate
rather than quietly keeping the last row. Correcting another group's published
data on our own inference is not something this project does.

## Decisions recorded

| Decision | Against | Why |
|---|---|---|
| Test per-codon speed as the primary result | Per-gene efficiency alone | Residence time is positional, so it escapes the circularity |
| State the circularity before the result | Reporting +0.44 and moving on | A correlation that is partly built in must be labelled as one |
| Compare against codon usage frequency | Reporting our rho alone | Usage is the free predictor; beating it is the only thing that justifies the layer |
| Sweep expression cutoffs | Picking one | A single cutoff is a grade-D number |
| Exclude both duplicated rows | Inferring which was mislabelled | Editing published data on our own guess |
| Keep refusing to emit a rate | Calibrating against this data | The 27,000× vs 2.7× result says calibration would be fiction |

## What is not done

- **Nothing is tested about heterologous protein.** Every gene here is a native
  yeast gene with millions of years of adaptation to this exact tRNA pool. **A
  foreign gene has none of that, and the chassis exists for foreign genes.**
  This is the largest gap in the validation.
- **One condition.** Both datasets are unstressed cells in rich medium. The
  chassis targets a cell forced to overproduce, where the tRNA pool itself may
  be depleted.
- **Footprint density is not elongation speed.** High occupancy can mean fast
  initiation or slow elongation; this cannot separate them.
- **The chassis object still has not been rewired.** Capability A1 in
  `chassis/chassis-v1.json` reads *"native, confidence high"*, note *"yeast
  codon tables well characterised"*. The layer now has measured external
  evidence behind it and the chassis still does not consume it. **Two
  checkpoints in a row have ended with this sentence.**
- **No tRNA modification data.** The CGA result points straight at it: wobble
  decoding is summarised by one constant per pairing type, and that is the
  specific thing limiting accuracy.
- **Layer 2 still fails gate 4.** Growth coupling corrected an error inside this
  project; it has recovered no external measurement. **Of eight layers, one is
  now established on outside evidence.**
- **Six grade-D thresholds remain in the running resolver.** Labelled, not
  fixed.
- Both downloads are excluded by the project `.gitignore` rule on `*.gz`, so the
  script prints its own retrieval commands rather than shipping the data.

---


# 2026-11-03 — The layers get a method, and the method indicts our own code

Records: [`protocol/layer-architecture-v1.md`](../protocol/layer-architecture-v1.md),
[`protocol/data-sources-v1.md`](../protocol/data-sources-v1.md),
[`params/parameters-v1.json`](../params/parameters-v1.json),
[`scripts/params.py`](../scripts/params.py),
[`scripts/elongation.py`](../scripts/elongation.py).

## The instruction

> *"we don't build this superficially we build this authentically backed by
> every principle that is required not only based on sequence"*

`theory-stack-v1.md` had already said **which** layers. It had not said how a
layer stops being a document and becomes a layer. Without that, the stack grows
by writing more prose, and the project's own warning comes true: *"a stack of
models produces confident numbers with no more content than the rules they
replaced — and that is worse than the rule matcher, because it looks
authoritative."*

## The answer: gates, not more equations

**The equations are not the scarce thing.** Thermodynamic promoter models,
growth laws, TASEP, flux balance analysis — all published, all copyable. The
scarce things are the numbers that go into them and the honesty about what comes
out.

A layer counts as established when it passes five checks:

| Gate | Requirement |
|---|---|
| **1. Equation** | The functional form is published and cited, not assembled here |
| **2. Parameter** | Every constant registered with its organism, source and grade |
| **3. Unit** | The output has a unit, or declares itself dimensionless and refuses conversion |
| **4. Validation** | It recovers something known that it was not shown |
| **5. Boundary** | The limits print in its own output, not in a separate document |

And a composition rule: **a composed prediction carries the lowest grade of any
input it used.** Stated as weaker than it sounds — this is weakest-link
tracking, not error propagation, because most registered parameters have no
uncertainty attached and this project will not invent a spread to make the
arithmetic prettier.

## Gate 2 made machine-checkable

`params/parameters-v1.json` holds every number the tool uses, with the organism
it was measured in, its source, and a grade:

- **A** — measured in yeast, paper identified, uncertainty stated
- **B** — measured in yeast or from a named database, source identified
- **C** — measured in another organism and transferred, or a model constant
  whose applicability to yeast is unchecked
- **D** — no external source; chosen inside this project because the code needed
  a number

`scripts/params.py` raises rather than returning a default when a layer asks for
an unregistered parameter.

## What the audit found, which is the real result of the day

**Of the 8 registered parameters inside `chassis_resolve.py` — the code that
decides which engineered modules a protein needs — 6 are grade D.**

| Parameter | Value | Grade |
|---|---|---|
| Kyte-Doolittle hydropathy scale | 20 values | B |
| N-glycosylation sequon | N-X-S/T, X≠P | B |
| Signal-peptide hydropathy threshold | 1.6 | **D** |
| Signal-peptide window | 9 residues | **D** |
| Transmembrane window | 19 residues | **D** |
| Transmembrane hydropathy threshold | 1.6 | **D** |
| N-terminal scan limit | 22 residues | **D** |
| **Large-CDS module threshold** | **1000 residues** | **D** |

**And 0 of 15 registered parameters are grade A.** Not one number in this
project is a yeast measurement with an identified paper *and* a stated
uncertainty.

The last row is the clearest case. A protein over 1000 residues triggers
`MOD-largecds`, a module someone would build in a laboratory. **The trigger is a
round number with nothing behind it**, reported in exactly the same voice as the
sequon scan, which was measured at 96% recall against UniProt.

**Four load-bearing constants have a recorded quote and no identified paper** —
the yeast and *E. coli* proteome ceilings, the single-protein ceiling, and the
regulator count. A reader cannot verify them.

That is what "superficial" looks like in practice, and it was invisible until
the parameters were forced into one place.

## Layer 1c built, and it passes all five gates

`scripts/elongation.py` replaces capability A1 — currently the boolean *"codon
usage compatible with host tRNA pool: native, confidence high"*, with the note
*"yeast codon tables well characterised"*, which describes the literature rather
than the protein in front of you.

**Inputs, both registered:**

- tRNA gene copy numbers per anticodon, **GtRNAdb sacCer3, 275 genes** (grade B).
  Transcribed by hand, so the loader asserts the total reconciles with the 275
  GtRNAdb reports independently in its own summary box. It does.
- Wobble penalties from dos Reis et al. 2004, **read from the authors' own R
  implementation** rather than retyped from the paper's prose (grade C).

### Gate 4, satisfied by a result the model was not shown

Given tRNA gene counts and wobble penalties and **no codon usage data
whatsoever**, the model ranks arginine codons:

> `AGA 0.677 > CGT 0.369 > AGG 0.278 > CGC 0.266 > CGG 0.062 > CGA 0.000`

Yeast codon-usage tables independently report **AGA as the dominant arginine
codon and CGA as the rarest**. The ordering fell out of the tRNA genes. That
establishes the layer is wired up correctly. **It does not establish that the
layer predicts yield**, and the module says so in its own output.

### Gate 3 stopped something

tAI is dimensionless. Converting it to codons per second needs a scaling
constant this project does not have, **so the module prints no rate.** A rate
would have looked more like physics and contained less.

### The finding that connects two layers

**The worst-served residue in yeast is cysteine** — best reachable weight 0.246
across its two codons, only 4 tRNA genes in the whole genome.

Cysteine is what disulfide bonds are made of, and **disulfide-bonded secreted
therapeutics are the class this chassis is aimed at.** The protein family the
design targets is built from the residue the host supplies worst, and codon
optimisation cannot change it.

Stated carefully: that is a property of the tRNA gene complement — a predicted
pressure, not a measured penalty — and it has not been tested against real
yields.

### A new output the chassis could not produce before

Design headroom. A protein's residues are fixed; its codons are a choice. For
human preproinsulin the reachable range is **0.676 best to 0.093 worst, a factor
of 7.25**. That is what encoding choice can move. It is not a predicted
difference in titre.

## Where the parameters come from, by data type

`data-sources-v1.md` maps every layer to its sources across genomic, proteomic,
transcriptional, translational, metabolic and circuits data, with one column
that matters:

**Three sources are BOUND — data actually in the repository. Roughly seventeen
are NAMED and have not been accessed.** That ratio is the honest state of the
project's data depth, and a long list of databases is not evidence of depth.

Each bound source has already changed a conclusion: **GtRNAdb** produced the
elongation layer, **UniProt** found the only two defects ever found in this
tool, **pcSecYeastSpecies** killed the MATLAB blocker.

Two needs have **no database at all**: yeast translation-initiation models
(layer 1b, no model of standing exists) and context-dependent circuit
performance (layer 3). Those are modelling gaps no retrieval closes. **There is
no yeast parts database that reports performance as a function of cellular
context** — treating a parts list as characterised physics is a specific way
this project could look data-rich and be superficial.

## Decisions recorded

| Decision | Against | Why |
|---|---|---|
| Gate layers on provenance, not on having an equation | Implementing more layers | An unsourced layer looks identical to a sourced one in the output |
| Registry refuses unregistered parameters | Documenting them in prose | Prose does not stop the next script from typing a number |
| Grade inheritance for composed predictions | Full uncertainty propagation | Most parameters have no uncertainty; inventing one would be worse |
| No threshold on the residue-cost table | A "poorly served" cutoff | A cutoff would itself be grade D, inside the layer built to prevent that |
| Print no elongation rate | Scaling tAI to codons per second | The scaling constant is not registered |
| Read the wobble constants from the authors' code | Retyping from the paper text | The code is what the method actually runs |
| Mark unaccessed databases NAMED | One undifferentiated source list | Naming a database is not having the data |

## What is not done

- **Nothing consumes the new layer.** Capability A1 in `chassis-v1.json` still
  reads *"native, confidence high"*. The quantity is computed; the chassis object
  has not been rewired.
- **Six of eight layers still have no parameters**, so they cannot be scored.
- **Layer 2 fails Gate 4.** Growth coupling corrected an error inside this
  project, which is not the same as recovering an external measured result.
- **The six grade-D thresholds are still in the running code.** They are now
  labelled, not fixed. SignalP and DeepTMHMM remain the replacements.
- **No module cost extracted from pcSecYeast**, though it is on disk and solves.
- **The elongation layer has no ribosome traffic.** A real TASEP would model
  queueing behind slow codons; this is a per-codon weight with no interaction
  between ribosomes, so it cannot predict a jam.
- **tRNA modification is ignored**, summarised by one constant per pairing type.
- **Gene copy number is a proxy for tRNA abundance**, not a measurement of it,
  and abundance shifts with growth rate.
- **The gates were written after the code and applied retrospectively.** The
  honest test is whether the next layer is built to pass them from the start.
- **Ribosome profiling is the Gate 4 validation this layer still needs** — an
  external measurement of where elongation actually slows, rather than agreement
  with codon-usage tables. It is named and not retrieved.

---


# 2026-11-03 — Everything so far, in plain language

Not new work. An account of the whole project for rereading cold, replacing the
one written on 2026-10-24, which is now out of date in three important ways.

## 1. Where we are

**We have a working model of a yeast that does not exist, software that queries
it, and — as of this week — a goal we can actually fail at.**

## 2. What this project is for

You want **one organism that can manufacture any protein**, instead of a
different custom-built organism for every product, which is how the field works
today.

**You are not building that organism. You are building the thing that specifies
it.** As of this week that is decided and written down: the deliverable is the
**virtual chassis** — a model others can query, argue with and build from.

## 3. Why this step

Three weeks of work had produced a tool that looked authoritative and had never
been checked against anything. **The risk was not that it was wrong. The risk
was that it was wrong and we would never find out**, because a model of an
organism nobody builds can be polished forever without being contradicted.

Everything since has been about making this project capable of being proven
wrong.

## 4. What we actually did

**Think of a kitchen fitted out to cook any dish.** The chassis is the kitchen,
the capabilities are the equipment, the protein is the recipe.

In order:

1. Turned "makes anything" into a **checklist of 37 abilities**.
2. Found which abilities **cannot coexist** — some chemistry needs oxygen,
   other chemistry is destroyed by it.
3. Asked whether one cell could **afford** them all. Not at once.
4. Picked an organism: **baker's yeast**. The rules rejected every bacterium.
5. You narrowed it to **proteins**: 37 became 22, of which yeast has 17.
6. You said the tool **is** the chassis, so we wrote the organism down as a data
   file and built code that reads a protein and queries it.
7. Built a **simulator** you can click through.
8. **Tested it** against curated biology.
9. Added **physics**.
10. Discovered the blocker we had been worrying about **did not exist**.
11. **Set the goal**, and checked the test that would disprove it is possible.

## 5. The three things we believed that turned out to be wrong

**This is the real story of the last two weeks.** Each was stated confidently,
each was load-bearing, and each was found by checking rather than by thinking
harder.

### Wrong 1 — "the cell has a 40% budget you can spend up to"

We had a measured number: yeast tolerates about 40% of its protein being
foreign. We treated it as a budget — stay under it and you are fine.

**In the kitchen: we thought 40% of the floor was free, so fill it.**

The growth laws say otherwise. The more equipment you cram in, the slower the
cook moves. **Fill it to the limit and nothing comes out at all**, because what
you harvest is how much each cell makes *times* how fast cells multiply.

**The best point is half the limit — 20%, not 40%.** At 40% the yield is zero.
A conclusion this project held for weeks, overturned on first contact with the
theory.

### Wrong 2 — "we need MATLAB, and that blocks us"

The published yeast secretion model says it needs MATLAB, an expensive
commercial licence. We recorded this across three documents as **the central
obstacle to the project**.

**Nobody had opened the repository to look.**

MATLAB is needed to **build** those models. It is not needed to **use** them.
The finished models are published as plain data files under a permissive
licence. **It is a 1.6 MB download, it opens in free software, and it solved in
six seconds.**

**In the kitchen: we thought we needed an expensive licence to read the
blueprint. The blueprint was already printed and sitting in the public folder.
The licence is only needed to redraw it.**

That model contains **805 glycosylation reactions, 6,646 folding reactions, 63
disulfide reactions** — exactly the machinery we need to put real numbers on the
five things our chassis has to add.

### Wrong 3 — "narrowing to proteins is just a scope cut"

When you narrowed from "any product" to "any protein", two of the four
architectural rules the project had derived **evaporated**, because they existed
only to cope with the wider problem. The hardest conflict we had solved stopped
being relevant.

**A good clarification destroyed some of our best work, and that was correct.**

## 6. What you have now

**Runs today:**

- `chassis/chassis-v1.json` — the kitchen, written down: 22 abilities, which
  yeast has, the 5 to install, and a list of what it cannot tell you.
- `scripts/chassis_resolve.py` — a protein in, its requirements out.
- `scripts/validate_features.py` — the test, scored against curated biology.
- `scripts/growth_coupling.py` — the physics that corrected the budget.
- `scripts/pcsec.py` — loads and solves the real secretion model, no MATLAB.
- `sim/chassis-sim.html` — the clickable simulator, published online.

**Written, not built:** 11 documents in `protocol/` — the reasoning, each
ending in what it does not know. Five of the six physics layers are specified
and unimplemented.

## 7. The goal, now decided

Three goals had been floating: a spec a human lab builds, a system that drives a
robot lab, or the virtual chassis itself.

**They are not alternatives — they are a ladder.** The other two need the
chassis to exist first, because the instructions either one receives are what
the chassis emits.

**Decided: the virtual chassis is what you are accountable for.** It is the only
one you can fail at alone, at no cost, within months. The others hand the
verdict to a lab or a robot you do not have.

**And the test that would prove it wrong is possible.** Hundreds of papers state
what engineering a protein actually needed. Run the tool blind against them.
If it does not name what those campaigns found necessary, the project is wrong
and you will know in months.

**The cases that matter are the ones where the same fix helped one protein and
not another.** We found four in a sample of forty. Those test whether the tool
*discriminates* or merely pattern-matches — and one of them lands directly on a
rule already in our code.

## 8. Decisions made, and why

| Chose | Chose against | Why |
|---|---|---|
| The virtual chassis as the deliverable | A wet-lab spec; a robot-lab system | The only one you can falsify alone |
| Proteins only | Any biotech product | Your call; cut the problem nearly in half |
| Physics before more features | More rules | The first layer found a live error |
| Consume the published models | Buying MATLAB; porting to Octave | They were already usable |
| Check the test was possible first | Building the set and finding out | Would have cost weeks |
| Keep every correction visible | Tidying the errors away | The corrections are the most useful part |

## 9. Jargon decoder

- **Chassis** — the host cell everything is built into. The kitchen.
- **Capability** — one ability the cell needs. One appliance.
- **Proteome budget** — the cell's total protein capacity. Floor space.
- **Growth law** — the measured rule that the more foreign protein a cell makes,
  the slower it grows.
- **Glycosylation** — sugar chains on a protein. Many human drugs fail without
  them, and yeast attaches the wrong kind.
- **Disulfide bond** — a chemical staple holding a protein's shape.
- **pcSecYeast** — the published yeast secretion model. Not ours. Now running on
  your machine.
- **Falsifiable** — able to be shown wrong. A goal that cannot be is not a goal.

## 10. What is next, and what could go wrong

**Next:** build the validation set — 30 to 50 proteins, weighted toward the
cases where the same fix worked for one and failed for another. **Freeze the
predictions before reading the answers**, or the test proves nothing.

**The honest risks:**

- **We can describe, not predict.** No titre, no yield, no probability of
  success. The physics layers that would change this are five-sixths unbuilt.
- **The chassis has never been built**, so every claim is about a hypothetical
  organism.
- **The important half is still untested.** We checked whether the tool *reads*
  a protein correctly — 16 out of 16 inside its domain. We have never checked
  whether its *advice* is any good.
- **The test has a built-in blind spot.** Papers report what worked, not what
  failed, so we can measure what the tool misses but not what it over-prescribes.
- **Parameters, not equations, are the real work.** The physics is published;
  the yeast-specific numbers are not assembled anywhere.
- **Most of the theory is bacterial and our chassis is yeast.** Every transfer
  is an assumption.
- **And a published result says the premise has a ceiling:** two near-identical
  antibody fragments behaved completely differently under identical engineering.
  More physics does not fix a problem that is not a physics problem.

---


# 2026-10-28 — The goal is set, and the test that would falsify it is feasible

Records: [`protocol/goal-definition-v1.md`](../protocol/goal-definition-v1.md),
[`reports/03-validation-set-feasibility.md`](../reports/03-validation-set-feasibility.md).

## The goal, decided

Three candidates had been named: a specification a human lab reproduces, a tool
driving an autonomous lab, and the virtual chassis as the deliverable itself.

**They are not alternatives. They are a ladder** — goals 1 and 2 are
applications of goal 3, because the specification a lab or a robot receives is
what the virtual chassis emits.

**Decided: the virtual chassis is the project.** Goal 2 is a design constraint,
by emitting machine-executable output from the start. Goal 1 is eventual
validation, not a dependency.

The deciding argument is accountability: **it is the only one the project owner
can falsify alone**, against the literature, at no cost, within months. The
other two outsource the verdict to a facility nobody here has.

**And the project's own evidence argues against goal 1 specifically.**
Architecturally similar scFvs diverged under identical engineering, and a single
specification handed over once is exactly the form that result threatens.

## The danger, named

A model of an organism nobody builds can be refined indefinitely without being
shown wrong. **That failure is comfortable and it is fatal.** The guard is a
retrospective test: run the tool blind against published yeast expression
campaigns and ask whether it names the modifications those campaigns needed.

## The feasibility check, run before committing

Sample of **40 abstracts**, keyword-selected, scored by reading.

| | Roughly |
|---|---|
| Names a specific protein | almost all |
| Names a specific modification, at gene resolution | almost all |
| Quantitative outcome in the abstract | about 1 in 4 |

**(protein, modification) pairs are extractable at scale.** Outcomes usually
need full text, which raises cost but does not block the test.

## The find that changes how the set should be built

**The literature contains cases where the same modification helped one protein
and not another.** At least four in forty:

- *"Overexpression of binding protein and disruption of the PMR1 gene
  synergistically stimulate secretion of **bovine prochymosin but not plant
  thaumatin**"*
- *"**Protein disulfide isomerase, but not binding protein**, overexpression
  enhances secretion of a **non-disulfide-bonded protein**"*
- *"**Contrasting** secretory processing"* — BPTI versus scFv D1.3, same cell
- the Pichia scFv divergence result already on file

**These are the cases that would actually falsify the chassis**, because they
test discrimination rather than recall. A tool that recommends PDI for
everything scores well on successes and fails completely here. **The set should
be built around them deliberately.**

The second one is a direct hit on a rule currently in the code: **PDI improves
secretion of a protein with no disulfide bonds.** The chassis fires its
disulfide capability on cysteine count, and
[`reports/02-feature-validation.md`](../reports/02-feature-validation.md)
already caught that rule misfiring on seven proteins. The literature says the
relationship is not the one the tool assumes.

## The limitation that shapes what the test can claim

**Papers report what worked. They rarely report what was tried and failed.**

- **Recall is measurable** — the tool says humanised glycans, the paper says
  they humanised the glycans.
- **Precision is mostly not** — the tool says chaperone, the paper is silent,
  and we cannot tell a false positive from something nobody tried.

**The test can show the tool misses things. It cannot cleanly show the tool
over-prescribes.** Any score must say which it is.

## Decisions recorded

| Decision | Against | Why |
|---|---|---|
| The virtual chassis is the deliverable | A wet-lab spec, or an autonomous-lab system | The only one falsifiable by the owner alone, at no cost, within months |
| Emit machine-executable output from the start | Designing the output format later | Cheap now, expensive to retrofit, keeps the autonomous-lab goal reachable |
| Check feasibility before building the set | Building it and finding out | A test that cannot be made to work would have cost weeks |
| Build the set around differential cases | Collecting successes by keyword | Successes test recall; only differential cases test discrimination |
| Report recall and precision separately | A single accuracy number | Publication bias makes precision uninterpretable |

## Not done

- **No validation set exists.** Feasibility only.
- **The 40-abstract sample is not random** — both searches selected for papers
  reporting engineering, so the coverage figures are an **upper bound**.
- **Scoring was by reading, not by script**, so it is not reproducible the way
  the UniProt validation is.
- **No full texts retrieved.** Extractability of outcomes from full text is
  assumed.
- **Older papers dominate the secretion sample**, several from the 1990s, across
  three decades of differing strains and assays.
- **The blind condition needs enforcing.** Predictions must be frozen before the
  papers are read, or the test is worthless.
- No protocol output format has been designed, so the goal-2 design constraint
  is a statement of intent and nothing more.

---


# 2026-10-24 — MATLAB was never the obstacle

Record: [`scripts/pcsec.py`](../scripts/pcsec.py), and the correction appended to
[`protocol/theory-stack-v1.md`](../protocol/theory-stack-v1.md).
Run it with `python -I scripts/pcsec.py`.

**Hours earlier this project recorded MATLAB access as its central obstacle.
That was wrong, and testing the assumption took one afternoon.**

## The assumption

Both pcSecYeast repositories state in their READMEs that they require MATLAB
R2020b, the COBRA Toolbox, the RAVEN Toolbox and the SoPlex solver. This project
read that, repeated it across three documents, and concluded that two of the
three highest-value theory layers were unreachable.

**Nobody had opened the repository to check what was actually in it.**

## The fact

**MATLAB is required to BUILD those models. It is not required to USE them.**

`pcSecYeastSpecies` commits the **built models** as `.mat` files under an **MIT
licence** — `pcSecYeast.mat`, `pcSecPichia.mat`, `pcSecKmarx.mat`, plus
variants. A `.mat` file is a container, not a program. `scipy.io` reads it, and
the linear program inside is solved by **HiGHS, which ships with scipy**.

| | |
|---|---|
| Model | **25,776 metabolites x 37,688 reactions**, 1,156 genes |
| Loaded with | `scipy.io.loadmat` — every standard COBRA field present |
| Solved with | **HiGHS, bundled with scipy. No MATLAB, no SoPlex** |
| Result | **Optimal in 6 seconds**, biomass reaction `r_2111` at 0.1418 |
| Download | **1.6 MB** |

## And the machinery is all there

The reactions our five engineered modules need costs for:

| Probe | Reactions in the model |
|---|---:|
| folding | **6,646** |
| degradation | 3,460 |
| protein | 1,295 |
| Golgi | 908 |
| **glycosylation** | **805** |
| translocation | 361 |
| mannosylation | 133 |
| **disulfide** | **63** |

`chassis-v1.json` records `cost_status: not measured` for every engineered
module, and that gap is why the proteome budget constraint cannot be checked
against a real configuration. **The source of those costs is now open.**

## Two conclusions overturned in one day

| Conclusion | Lifetime | What killed it |
|---|---|---|
| The 40% ceiling is a budget you may spend up to | weeks | growth-law coupling: the optimum is 20%, and 40% is zero yield |
| MATLAB access is the central obstacle | hours | the models ship built, and scipy solves them |

Both were load-bearing. Both were stated confidently. **Neither survived being
checked.**

## Decisions recorded

| Decision | Against | Why |
|---|---|---|
| Consume the built models | Getting a MATLAB licence; porting to Octave; reimplementing in Python | The models are already built, MIT-licensed, and 1.6 MB. None of the alternatives were needed |
| Download rather than commit the models | Vendoring them into this repository | They are third-party; the script fetches them, so there is no redistribution question and no stale copy |
| Record the error prominently | Quietly editing the blocker away | Three documents repeated an unchecked README claim; the correction is more useful than the tidy version |

## Not done

- **This solves the model as shipped.** The authors' published results set media,
  heterologous protein and enzyme constraints through their MATLAB scripts, and
  **that logic has not been reimplemented.** Solving the model is not the same
  as using it the way the paper does.
- **No module cost extracted yet.** The source is open; nothing has been taken
  from it.
- **The objective value is unvalidated.** 0.1418 has not been checked against any
  published number. It is a solve, not a validation.
- **Octave was investigated and is not a route** — the COBRA Toolbox has an open
  issue where Octave's native GLPK interface "is detected as unavailable". It
  did not matter in the end.
- The chassis object and the simulator still show the uncorrected 40% ceiling.

---


# 2026-10-24 — Physics added, and it overturned one of our own conclusions

Records: [`protocol/theory-stack-v1.md`](../protocol/theory-stack-v1.md),
[`scripts/growth_coupling.py`](../scripts/growth_coupling.py).
Run it with `python -I scripts/growth_coupling.py`.

**The instruction: stop building a tool that matches rules and ground it in the
quantitative theory the field has established.** That is the right criticism.

## What the tool was

`chassis_resolve.py` is a **rule matcher**. Does this protein have cysteines,
does it have sequons, yes or no. **It contains no rates, no energies, no
concentrations and no dynamics.** Nothing in it could tell you how much protein
you would get.

## The six layers that would fix that

| Layer | What it replaces | Status |
|---|---|---|
| 1a. Transcription as statistical mechanics | *"promoter works in host"*, a boolean | Partly reachable |
| 1b. Translation initiation as free energy | *"translation initiation"*, a boolean | **No yeast model of standing exists** |
| 1c. Elongation as particle traffic (TASEP) | *"codon usage compatible"* | Reachable |
| **2. Growth coupling / proteome allocation** | **`proteome_budget.py` entirely** | **Built** |
| 3. Resource competition between parts | the borrowed twelve-switch ceiling | Partly |
| 4. Enzyme-constrained metabolism | precursor and cofactor booleans | **MATLAB** |
| 5. Secretory pathway with costs | **the missing module costs** | **MATLAB** |
| 6. Noise | nothing — the tool has no notion of variation | Structurally reachable |

## Layer 2 was implemented, and it corrected us

The growth laws say the proteome splits into sectors whose mass fractions vary
linearly with growth rate, and that heterologous expression slows the cell. So
yield is **per-cell protein times how fast cells accumulate**, and that product
peaks at **half the ceiling**.

| | Measured ceiling | **Actual optimum** |
|---|---:|---:|
| *E. coli* | 33% | **16.5%** |
| *S. cerevisiae* | 40% | **20%** |

**`proteome_budget.py` and the published simulator both treat 40% as a budget
you may spend up to. Under the growth laws 40% is the point of ZERO yield** —
the cell has stopped growing, so nothing accumulates.

**A conclusion this project already held was wrong, and the first contact with
the theory layer found it.** That is the strongest argument for doing the rest.

## What this changes about the project's difficulty

**Two of the three highest-value layers are behind MATLAB** — enzyme-constrained
metabolism and the secretory pathway. Layer 5 in particular is **the only source
of the module costs that `chassis-v1.json` currently records as
`not measured`**, which is the gap that stops the budget constraint being
checkable at all.

MATLAB access has gone from an inconvenience to **the central obstacle**.

## Decisions recorded

| Decision | Against | Why |
|---|---|---|
| Build the theory stack as an architecture first | Bolting one model on opportunistically | Layers feed each other; order matters, and errors compound |
| Implement Layer 2 first | Starting with transcription biophysics | Only layer with no blocking dependency, and it replaces the project's biggest fudge |
| Keep the old budget script | Deleting it | It is the record of what we believed; the correction is only legible beside it |
| State r = 0.501 as the state of the art | Quoting it as a success | It is the best published ab initio proteome prediction and it is not close to precise |

## Not done

- **Five of six layers unimplemented**, and no parameters collected for any.
- **The chassis object and the simulator still show the uncorrected 40%.**
  The correction exists in a script and has not propagated.
- **Parameters are the real work, not the equations.** The equations are
  published; yeast-specific values are not assembled anywhere.
- **Errors will compound across layers** and nothing tracks that yet.
- **Most of this theory is *E. coli*.** The growth laws, the thermodynamic
  promoter models and the competition results are overwhelmingly bacterial, and
  the chassis is yeast. Every transfer is an assumption.
- **The linear growth reduction is first-order**, well supported in bacteria and
  much less tested in yeast.
- **No layer removes the Pichia scFv ceiling.** Two near-identical antibody
  fragments diverged under identical engineering. More physics does not fix a
  problem that is not a physics problem.

---


# 2026-10-24 — The whole project in plain language

Not new work. A plain-English account of everything so far, for rereading cold.

## 1. Where we are

**We have working software that reads a protein and tells you what a yeast cell
would need in order to make it — and this week it was tested against real data
for the first time.**

## 2. What this project is for

You want **one organism that can manufacture any protein** — insulin, a vaccine
antigen, an industrial enzyme — instead of a different custom-built organism for
every product, which is how the field works today.

You are not building that organism. **You are building the tool that specifies
it**, so that a laboratory in the future can read the specification and build it.
Winning looks like: someone types in a protein, and gets back a buildable design
with honest uncertainty attached.

## 3. Why this step

Until this week the software had never been checked against anything. It
produced confident-looking output that nobody had tested. **If we had carried on
adding features, we would have been stacking work on top of something that might
simply be wrong.** Testing it now was the difference between a tool and a
demonstration.

## 4. What we actually did

Over several weeks, in order:

1. **Turned "makes anything" into a checklist.** A slogan cannot be tested, so we
   wrote down **37 abilities** a cell would need in order to make any product —
   from folding proteins correctly to surviving the process.
2. **Looked for abilities that cannot coexist.** Several genuinely conflict. Some
   chemistry needs oxygen; other chemistry is destroyed by it.
3. **Checked whether one cell could afford them all.** A cell has a fixed protein
   budget. Doing all 37 at once does not fit. Doing them **one product at a time**
   does.
4. **Checked whether we could switch them on and off.** Only just — using
   CRISPR-based switches rather than conventional ones.
5. **Picked an organism.** Baker's yeast (*Saccharomyces cerevisiae*). Notably,
   the rules **threw out** every bacterium and every stripped-down "minimal cell",
   which is what most of the field uses.
6. **You narrowed it to proteins.** 37 abilities became **22**. Yeast already has
   **17** of them, leaving **5** to engineer.
7. **You clarified the deliverable: a tool, and the tool *is* the chassis.** So we
   wrote the organism down as a data file that software can read.
8. **Built the code** that reads a protein and resolves it against that file.
9. **Built a simulator** you can click through.
10. **Tested it** against curated biological databases.

## 5. How it works

**Think of a kitchen fitted out to cook any dish.**

- **The chassis** is the kitchen — one kitchen, meant to handle any recipe.
- **The 22 capabilities** are the equipment: oven, fridge, blender, scales.
- **The protein** is the recipe you hand it.
- **The resolver** is the step where you read the recipe and list the equipment it
  needs. *This is the part that now works and has been tested.*
- **Native vs engineered**: yeast already owns 17 pieces of equipment. **5 would
  have to be installed.**
- **The proteome budget** is the kitchen's limited counter space and power supply.
  You cannot run everything at once.
- **The conflicts** are the pieces that cannot share a cupboard — a freezer and a
  furnace.

And the limit, in the same terms: **we can read a recipe and tell you it needs an
oven. We cannot yet tell you whether the dish will taste good.** Predicting
whether a protein would actually be produced well needs a simulation we cannot
run yet.

```mermaid
flowchart TD
    A[A protein you want to make] -->|its sequence| B[Read what this protein needs]
    B -->|needs sugars, staples, a way out| C[Compare against the chassis]
    D[(The chassis written down<br/>22 abilities, 17 yeast has, 5 to add)] --> C
    C -->|"17 already there, 5 to install"| E[List of what must be engineered]
    E -.->|blocked: needs MATLAB| F[Would it actually work?]
    F -.->|not built| G[Instructions a lab could follow]
    G -.->|results correct the design| C
    style C fill:#2563eb,stroke:#1e40af,color:#ffffff
    style E fill:#2563eb,stroke:#1e40af,color:#ffffff
```

*Solid arrows work today. Dotted arrows are not built. The blue boxes are where
we are now: we can say what a protein needs and what the yeast lacks. We cannot
yet say whether it would work.*

## 6. What you have now

**Working, tested:**

- [`chassis/chassis-v1.json`](../chassis/chassis-v1.json) — the kitchen, written
  down. Open it and you see 22 abilities, which yeast has and which it lacks, the
  5 things to install, and an explicit list of what it cannot tell you.
- [`scripts/chassis_resolve.py`](../scripts/chassis_resolve.py) — hand it a
  protein, it prints what that protein needs.
- [`scripts/validate_features.py`](../scripts/validate_features.py) — the test.
- [`reports/02-feature-validation.md`](../reports/02-feature-validation.md) — the
  test results, including the two bugs found in the test itself.
- `sim/chassis-sim.html` — the clickable simulator, published online.

**Written but not built:** everything in `protocol/` is reasoning, not code. The
step that predicts whether a protein would actually be made is **not built**.

## 7. The test result, honestly

Checked against **24 proteins** with curated annotations.

| | Score |
|---|---|
| Glycosylation decision, **secreted proteins** | **16 of 16** |
| Disulfide decision, secreted proteins | 15 of 16 |
| Two rougher estimates (signal peptide, membrane) | 88% each |

**It got the main decision right every time inside the job it was built for.**

**Two real faults found.** One count is described as a maximum but isn't — three
proteins exceed it, because a protein can bond to a *neighbouring* molecule in a
way our counting cannot see. And the tool switches on "needs disulfide bonds" for
proteins that merely contain the right atoms without using them.

**I also found two faults in my own test before finding any in the tool.** The
first version confused one chemical process for another and scored the tool at
54%. After fixing my test, the real score was 96%. **Both corrections made the
tool look better, which is exactly why they are written down.**

## 8. Decisions made, and why

| Chose | Chose against | Why |
|---|---|---|
| Proteins only | Any biotech product | Your call. Cut 37 abilities to 22 and made the problem tractable |
| A tool, not an organism | Designing an organism to build | Your call. Removes the need for a laboratory entirely |
| The chassis as a data file | Code that returns answers | Others can read, argue with and fork the design itself |
| Baker's yeast | Bacteria, minimal cells | Most spare capacity measured anywhere; the rules reject the alternatives |
| Test perception before judgement | Building more features | The code had never met real data |
| Report the defects, don't patch them | Quietly fixing them | Fixing changes what the chassis claims; that deserves its own pass |

## 9. Jargon decoder

- **Chassis** — the host cell everything else is built into. The kitchen.
- **Capability** — one ability the cell needs. One appliance.
- **Resolver** — the code that reads a protein and lists what it needs.
- **Proteome budget** — the cell's total protein capacity. Counter space.
- **Glycosylation** — sugar chains attached to a protein. Many human drugs do not
  work without them, and yeast attaches the wrong kind.
- **Disulfide bond** — a chemical staple holding a protein's shape.
- **Secreted** — pushed out of the cell, so you collect it from the liquid
  instead of breaking cells open.
- **UniProt** — the standard public database of protein facts. Our test's answer key.
- **Heuristic** — a rough rule of thumb, not a trained predictor. Ours are 88%.
- **pcSecYeast** — someone else's published yeast simulation. Needs MATLAB, which
  we do not have. This is the blocker on predicting success.

## 10. What is next, and what could go wrong

**Next:** fix the two faults, then rerun the test to prove they are gone. The
test now exists to check that, which it did not a day ago.

**The honest risks:**

- **We can describe, not predict.** Without the MATLAB simulation we cannot say
  whether any design would work. That is the biggest gap.
- **The chassis has never been built.** Every claim is about a hypothetical
  organism.
- **24 well-studied proteins is the easy case.** Obscure proteins are annotated
  worse and would likely score lower.
- **The important half is untested.** We tested whether the tool *reads* a protein
  correctly. We have not tested whether its *advice* is correct — that needs data
  on real yeast experiments, which this project does not have.
- **A published paper argues the whole premise has a ceiling:** two near-identical
  antibody fragments behaved completely differently under identical engineering.
  Sequence alone may not be enough, no matter how good the software gets.

---


# 2026-10-24 — The chassis becomes an object, and the first code runs

Records: [`protocol/computational-chassis-v1.md`](../protocol/computational-chassis-v1.md),
[`chassis/chassis-v1.json`](../chassis/chassis-v1.json),
[`scripts/chassis_resolve.py`](../scripts/chassis_resolve.py).
Run it with `python -I scripts/chassis_resolve.py`.

**The idea was restated as "a tool that will be **the computational universal
chassis**", and that is a different architecture from the day before.**

Yesterday: a pipeline that *recommends* a chassis. Today: the chassis **is** the
object — a machine-readable organism definition that can be queried for any
protein. **The tool does not produce a specification. The tool is the chassis,
and a specification is what falls out when you query it.**

## Why that is not word games

A recommender is a function; a chassis object is a model of an organism that is
versioned, inspectable, citable and arguable with. Evidence attaches to each
capability instead of being scattered through code. Others can fork and dispute
the design itself rather than its outputs one at a time.

**Genome-scale models already work this way, which is why this is the right
framing.** pcSecYeast is exactly this shape: a curated object plus solvers.

## The novelty, in one sentence

**pcSecYeast models the yeast that exists. This project models the yeast that
should exist.**

pcSecYeast and `pcSecYeastSpecies` are proteome-constrained models of **extant**
organisms. **UCP-1**, in `chassis/chassis-v1.json`, defines a universal protein
chassis **no laboratory has built** — base organism plus five engineered modules,
each with its published precedent, its missing cost and its confidence.

That is the source of the value and of the main risk, and they are the same
fact: **every prediction it supports is a prediction about something that does
not exist yet.**

## What now runs

`chassis/chassis-v1.json` holds the base organism with its measured 40% proteome
headroom, **22 capabilities** marked native / engineered / partly native, **5
engineered modules** each with `cost_status: not measured`, **4 global
constraints**, a `provenance` block pointing at every protocol file, and a
`what_this_object_cannot_do` field so the limitations travel with the data.

`scripts/chassis_resolve.py` takes a protein sequence and reports which
capabilities go active, which are native, which need a module, and what cannot be
concluded. **This is modules 1 and 2 of the tool spec, working, in Python, with
no MATLAB.** It is the first part of this project that executes rather than
describes.

| | Human preproinsulin | Human erythropoietin |
|---|---|---|
| Capabilities active | 16 of 22 | 19 of 22 |
| Native to yeast | 14 | 15 |
| **Need engineering** | **2** | **4** |

**The chassis configures differently for different proteins** — EPO is a
glycosylated therapeutic, so it pulls in `MOD-glycan`, which pulls in
`MOD-sugarnt` to feed it; insulin, with no sequons, does not. That branching is
the behaviour the whole idea rests on, and it now happens in code.

**A correctness check it passed:** EPO's N-glycosylation sequons came out at
residues **24, 38 and 83**, the positions the literature reports. The scan is
sequence-exact rather than predictive, so this confirms the code is right rather
than discovering anything.

## A failure worth recording

The signal-peptide heuristic **first returned `False` for human preproinsulin**,
which has a textbook signal peptide. Cause: averaging hydropathy over a fixed
N-terminal slice dilutes the short hydrophobic h-region with the charged and
polar regions flanking it.

**The fix was principled, not fitted** — scan short windows, take the strongest,
which is what the biology says. Preproinsulin now reads `True`, mature EPO still
reads `False`, both correct. **The threshold was not tuned until the example
passed**, because a constant fitted to one test case means nothing on the next
protein. Both calls stay labelled `[HEURISTIC]` in every run; the real answers
need SignalP and DeepTMHMM.

## Decisions recorded

| Decision | Against | Why |
|---|---|---|
| The chassis is a data object, queried | A recommender pipeline returning answers | Stated by the project owner; makes the organism design reviewable and forkable, and matches how genome-scale models work |
| Limitations live inside the object | Limitations in separate documents only | They travel with the data, so a future reader cannot use it without seeing them |
| Build modules 1 and 2 first, in Python | Waiting on MATLAB for module 3 | They have no blocking dependency and produce working code today |
| Fix the heuristic by window-scanning | Lowering the threshold until insulin passed | A constant fitted to one example does not generalise |
| State the hypothetical nature in the object | Presenting it as a model of a real organism | Nothing in it has been built; a reader must not mistake it for validated |

## Not done

- **No titre, yield or success probability.** Module 3 is unimplemented and gated
  on MATLAB.
- **No engineered module has a measured proteome cost**, so the 40% budget
  constraint is recorded but **cannot be checked against a resolved
  configuration**. The arithmetic that justified the architecture cannot yet be
  run on a real answer.
- **O-glycosylation and other PTMs return unknown**, not zero.
- **Confidences are judgement, not calibration.**
- **Tolerance (F3, F4) remains the least assessed area** in the project, and the
  literature calls it the usual binding constraint.
- **No external validation.** Two proteins chosen by the author is not a test
  set; there is no held-out comparison against measured expression outcomes.
- **Neither pcSecYeast nor pcSecYeastSpecies has been downloaded or run.**
- **The object describes an organism nobody has built.** Internal consistency
  checked; correspondence to reality not checked, and not checkable until
  someone builds it.
- **The repository is still named HostMatch**, from a rejected framing.

---


# 2026-10-23 — It is a tool, and the data layer it needs already exists

Record: [`protocol/tool-spec-v1.md`](../protocol/tool-spec-v1.md).

**The deliverable is settled: software.** The idea was restated as *"we will
build a **tool** of universal chassis… all the things that are necessary when
someone in the future has built this in lab."*

**The chassis is the tool's output, not our build.** A future lab builds it. That
removes the single largest practical obstacle this project had — **there is no
wet-lab step on our side.**

## The find that matters

pcSecYeast ships a spreadsheet called the **Protein Specific Information Matrix
(PSIM)**, holding for every yeast protein:

> *"whether the protein is processed by secretory pathway, the existence of the
> signal peptide, **number of disulfide bond sites, N-glycosylation sites,
> O-glycosylation sites, transmembrane domains, GPI sites**, protein
> localization, protein amino acid sequence and signal peptide sequence"*

**That is this project's capability set, applied one protein at a time, already
specified and already populated, under GPL-3.0.** Module 1 of the tool does not
need inventing. It needs reading.

## And the models have moved since 2022

`pcSecYeastSpecies` (updated **December 2025**) extends pcSecYeast to
*Komagataella phaffii* and *Kluyveromyces marxianus*, with
*"**proteome allocation constraints**, temperature-dependent enzyme kinetics, and
**humanized glycosylation modules**"*.

Two of those phrases land directly on this project: **proteome allocation** is
the constraint `proteome-budget-v1.md` was built on, and **humanised
glycosylation** is capability **B4**, one of our five engineering targets.
*K. phaffii* was our named best secretor. **Cross-species chassis comparison is
already modelled** — we would not build it from nothing.

## The tool, in six modules

| Module | Status |
|---|---|
| 1. Requirement extraction — what this protein needs | **Schema exists and is populated** |
| 2. Capability matching — which switches | Exists as our documents, not code |
| 3. Bottleneck prediction — where it fails | **Model exists, needs MATLAB** |
| 4. Circuit design — how switches are wired | Not started |
| 5. Build specification — what a lab receives | Not started |
| 6. Iteration from results | Not started — **this is the published gap** |

**Modules 1 and 2 can be built now with no new dependencies.**

## The blocker

**Both models require MATLAB** — *"MATLAB (R2020b or later), COBRA Toolbox,
RAVEN Toolbox, solver SoPlex."* MATLAB is commercial. Three routes: a university
site licence; consuming the published simulation outputs as a lookup instead of
re-running; or re-implementing in Python with COBRApy, which is a research
project in itself and should not be attempted first.

**Second warning sign:** pcSecYeast was **last updated 2021-07-20** and has **37
commits, 7 stars, 1 fork**. That is a paper's companion code, not maintained
software, and it may not run without repair. `pcSecYeastSpecies` is four years
newer and is the better entry point.

## What is genuinely new here

The modelling science exists. **The tool does not.** What exists is MATLAB
research code that regenerates two papers' figures, run by its authors. No
software takes an arbitrary target protein and returns a chassis build
specification.

**That is a weaker scientific claim than "we found a new architecture" and a much
stronger practical one** — and it needs no laboratory, which is the whole point.

## Decisions recorded

| Decision | Against | Why |
|---|---|---|
| Deliverable is software, chassis is its output | Building or specifying an organism to make ourselves | Stated by the project owner; removes the wet-lab dependency entirely |
| Reuse the PSIM schema for module 1 | Defining our own feature set | Already specified, already populated, GPL-3.0, and equivalent to our capability set |
| Enter via `pcSecYeastSpecies`, not pcSecYeast | Starting from the 2022 original | Four years newer, covers three species, includes humanised glycosylation |
| Build modules 1 and 2 first | Starting at module 3 | They are the only modules with no blocking dependency |
| Tool must emit uncertainty and tests | Emitting a single confident answer | The Pichia scFv result shows lookalike proteins diverge under identical engineering |

## Not done

- **No code written for any module.** This is a specification. Nothing in the
  repository executes any part of the tool.
- **Neither model downloaded or run.** All of it is from README files and
  abstracts. Whether they run is unverified.
- **MATLAB availability unresolved**, and it gates module 3.
- **The PSIM spreadsheet has not been opened** — its contents are described from
  the README only.
- **No accuracy claim is possible.** Module 3 inherits pcSecYeast's error, which
  we have not measured.
- **The repository is still called HostMatch**, a name from a rejected framing.
- Quotes are from README files and abstracts, not full papers.

---


# 2026-10-23 — The idea sharpened: proteins, and a design layer that reads data

Record: [`protocol/scope-proteins-v1.md`](../protocol/scope-proteins-v1.md).
Reproduce the filter with `python -I scripts/protein_scope.py`.

**The idea was restated more precisely, and the restatement did two different
things.** Narrower in the product: **any protein**, not any product in
biotechnology. Wider in the deliverable: a **system that decides what to build
from available data** — genomic, metabolomic, or genetic-circuit data — not just
an organism.

## What the narrowing removes

Filtering the capability set to proteins: **22 of 37 required, 15 dropped.** Gone
are the whole cofactor category, three of five precursor pathways, membrane
capacity, toxic-intermediate compartmentalisation, toxicity tolerance and efflux.

**This costs us the best evidence I gave on 2026-10-21.** Conflict 1 — the oxygen
conflict — was a fight between **P450s needing oxygen** and **nitrogenase being
destroyed by it**. Both are small-molecule capabilities. Both just dropped. The
precedent I called decisive, *"a functional oxygen-labile nitrogenase component
in the mitochondrial matrix of aerobically grown yeast"*, **no longer supports
the design.** The candidate assessment's headline argument is weaker than I
stated it.

**Conflict 2 survives and is the protein one** — disulfide bonds need an
oxidising compartment, and cytoplasm is reduced. So requirement 1
(compartmentalised) holds, but for an ordinary reason: the compartment needed is
the **ER and secretory pathway**, which every eukaryote already has. Less
difficulty, and less novelty.

## And it makes the arithmetic easy, which costs us two more requirements

Of the 22, *S. cerevisiae* appears to have **17 natively**, leaving **5 to
engineer**: large-CDS capacity, humanised N-glycans, sugar-nucleotide supply,
extra secretion capacity, burden control. *This split is my judgement from
abstracts, not a measurement.*

| | break-even cost per capability |
|---|---:|
| 37 capabilities, constitutive | 1.08% of proteome |
| 5 capabilities, constitutive | **8.0% of proteome** |

**Requirement 3 (switchable) drops from necessary to merely useful** — the
budget no longer forbids constitutive expression. **Requirement 4
(nucleic-acid-addressed control) drops too** — five addresses are trivially
reachable with ordinary protein regulators, so CRISPRa is no longer required.

**Two of the four architectural requirements existed only because of the
37-capability target.** Narrowing to proteins removed the pressure that created
them. That is the honest consequence of a good clarification.

## What the widening adds, and what data actually exists

| Leg | Status |
|---|---|
| Sequence → solubility, statistical | Mature, **plateaued**, and almost entirely *E. coli* |
| Mechanistic model → configuration | **Exists for yeast** (pcSecYeast) and is the right shape |
| Closed-loop active learning | Demonstrated — but never on this problem |
| Metabolomic input | **No data source identified** |

On leg 1, the field says so itself: *"predictors … have **plateaued** (AUC 0.760
→ ~0.80 over **eight years** of protein-language-model variants). The plateau
hides a latent confound: **the centrifugation regime**"*. Eight years of bigger
models bought four points, and a 2026 preprint blames how hard the tube was spun.
**A bigger model will not fix this.**

On leg 2: *"the **first proteome-constrained genome-scale protein secretory
model** of a eukaryal cell … **pcSecYeast** … **identified overexpression
targets**"* (*Nat Commun*, 2022). It takes a protein and says which genes to
overexpress, in the lead organism, under a proteome constraint — the same
constraint this project's budget work was built on.

## The gap, and therefore the project

**Nobody has connected leg 2 to leg 3.** A model that can propose a configuration
exists. Methods that can test proposals cheaply exist. No published system closes
the loop between them for arbitrary target proteins.

> A chassis with five engineered switches, plus a decision layer that reads a
> target sequence, asks a proteome-constrained secretory model where the
> bottleneck will be, picks which switches to turn on, and corrects itself as
> results come back.

**This is software plus a defined wet-lab loop, not a new organism.** It is a
far smaller and more achievable thing than what the project was pointed at
yesterday, and it is closer to what was asked for.

## The counter-evidence, stated plainly

> ***"Structural Homology Fails to Predict Secretion Efficiency in Pichia
> pastoris: Divergent Responses of Architecturally Similar scFvs to
> Multi-Parametric Genetic Engineering"*** (2025)

Two proteins that look alike behaved differently under identical engineering.
**That is a direct negative result against a sequence-driven design layer.** It
argues the loop must be iterative rather than predictive — which supports leg 3
and undercuts leg 1. It is the most important paper to read in full before
committing.

## Decisions recorded

| Decision | Against | Why |
|---|---|---|
| Product scope = proteins | Any product in biotechnology | Stated by the project owner; cuts 15 of 37 capabilities |
| Keep requirement 1 (compartments) | Dropping it | Conflict 2 (disulfide redox) is a protein conflict and survives |
| Demote requirements 3 and 4 | Keeping them as requirements | Both were consequences of 37 capabilities, not of 5 |
| Build on pcSecYeast | Training a new sequence predictor | Leg 1 is plateaued at ~0.80 AUC on label noise; leg 2 outputs the right variable |
| Loop must be iterative | Open-loop prediction | The Pichia scFv result says lookalike proteins diverge |

## Not done

- Earlier documents **not revised** — the conflict map, budget, regulatory and
  candidate files still argue from 37 capabilities and now overstate
  requirements 3 and 4. Left as the record of the reasoning.
- **pcSecYeast not obtained or run.** Everything about it is from its abstract.
- **The Pichia negative result not read in full**, despite being the most
  consequential finding.
- The 17-native / 5-engineered split is **judgement, not measurement**.
- **No metabolomic data source** for the leg the idea explicitly names.
- No capability scored individually against the 22. All quotes from abstracts.

---


# 2026-10-21 — A candidate named: the rules choose yeast

Record: [`protocol/candidate-assessment-v1.md`](../protocol/candidate-assessment-v1.md).

**First output that is a proposal rather than a constraint.** Until now the work
said what the chassis must *be*. This names an organism.

**The rules eliminate before they select.** Requirements 1 and 2 -
compartmentalised, and not stripped down - rule out every prokaryote
(*E. coli*, *Bacillus*, *Vibrio*) and every minimal cell, **including
JCVI-syn3.0**. That is the test of whether the rules do real work: not that they
pick yeast, but that they reject the organisms the field favours.

**Lead candidate: *Saccharomyces cerevisiae*.** Highest measured protein headroom
of any host found - *"exceeding **40% of total protein**"* while still growing,
against 33% for *E. coli*. Deepest compartment-engineering literature, including
*"ML-enhanced peroxisome capacity"* compartmentalising **up to eight enzymes**
and an orthogonal peroxisomal import system. A **facultative** oxygen
metabolism, so the oxygen conflict can also be solved in time rather than only
in space. And the decisive precedent: *"a functional **oxygen-labile
nitrogenase** component in the **mitochondrial matrix of aerobically grown
yeast**"* - conflict 1, already solved experimentally, in this organism.

**Alternative kept: *Yarrowia lipolytica*** - the only candidate with
simultaneous editing, repression *and* activation demonstrated together, and the
only one reported as **more** robust after engineering rather than less.

**The honest counterargument, recorded:** yeast is the obvious answer. Everyone
uses it. The analysis should be suspected of walking to the nearest familiar
choice.

**The finding that matters more than the winner.** The four rules were derived
abstractly - from oxygen chemistry, redox chemistry, published failures of genome
minimisation, proteome arithmetic and regulator counts. **They said nothing about
yeast.** Yet several independent groups are already engineering yeast peroxisomes
into exactly the insulated compartments the rules demand. **The field is
converging on this architecture without having written it down.** That is
convergent evidence, not confirmation - but it is the strongest support the
project has.

**Not done:** no scoring against the individual 37 capabilities; tolerance
unassessed for every candidate despite the literature calling it the usual
binding constraint; *A. oryzae* and *K. phaffii* thinly covered, so their
weakness may be my search coverage rather than their biology. **And the gap list
does not exist** - the point of naming a candidate is to say what it still lacks.

---


# 2026-10-20 — Control solved, and a number keeps appearing

Record: [`protocol/regulatory-capacity-v1.md`](../protocol/regulatory-capacity-v1.md).

**The question.** The budget analysis said the chassis must carry 37 capabilities
and switch on only what each product needs. That needs 37 independent switches.
Do they exist?

**Protein switches do not get there.** The field's own account of routine
practice: *"most artificial networks still employ the same core set of TFs (for
example **LacI, TetR and cI**)."* Three. The best engineered toolkits reach about
twelve. And every protein regulator spends proteome the capabilities need.

**CRISPR repression has a measured ceiling:** *"In E. coli, **CRISPRi cannot
support more than about a dozen simultaneous gRNAs** before the fold repression
of any individual gRNA drops below 10×."* The cause is not specificity —
*"despite highly specific sgRNA-promoter binding, multiple sgRNAs still interfere
with one another by **competing for dCas9**."*

**CRISPR activation is the one that scales — and activation is what we need.**
*"CRISPR-based activators, **unlike** CRISPR-based repressors, **scale well** with
increasing gRNA competition."* Switching a capability *on* is activation. The
modality the architecture requires is the modality that works.

**The requirement was stated wrongly, and correcting it dissolves the problem.**
Not 37 switches at once — **37 distinct addresses, 5–12 active**. Addresses are
RNA sequences, so there are effectively unlimited; and a dozen simultaneously
active matches the measured ceiling. Both halves are supplied, with no margin.

**Fourth architectural requirement: control must be nucleic-acid-addressed, not
protein-addressed.**

**The thing worth staring at.** Two unrelated analyses converged on the same
number. The proteome budget says a product needs **5–12** capabilities at once.
The regulatory ceiling is **about a dozen** guides. Both are shared-resource
competition problems, so a common cause is plausible. If it is real, **twelve may
be the natural width of an engineered cell**, and the chassis should be designed
around that number rather than against it.

**Weakest link, stated plainly:** the claim that CRISPRa scales better comes from
**modelling**, not from an experiment that pushed activation to its limit. The
largest real multiplex found was ten genes silenced at once in *Legionella*.
Nobody has demonstrated 37 addressable capabilities in one organism. Cumulative
leak across 37 silent capabilities is unquantified and could be the real ceiling.

---


# 2026-10-20 — The budget question, answered: switchable or nothing

Record: [`protocol/proteome-budget-v1.md`](../protocol/proteome-budget-v1.md),
arithmetic reproducible via `python -I scripts/proteome_budget.py`.

**The question that could have killed the project.** A cell has a finite protein
budget. If 37 capabilities do not fit, universality is impossible and the project
ends with a proof of impossibility.

**The measured ceiling:** *"the maximum capacities of the cell for heterologous
expression [are] … **33% of the total protein**"* in *E. coli*; yeast tolerates
*"exceeding 40%"*. Roughly a third of the cell is available.

**If all 37 were switched on at once**, every single one would have to cost under
**1.08%** of the proteome. Fine for a capability that is one enzyme. Not fine for
human-like glycosylation (a pathway plus sugar-nucleotide supply), P450 systems
(enzyme plus redox partner plus membrane), or compartmentalisation (building
organelles). **One or two expensive capabilities exhaust the budget alone.**

**If the genes are carried silently and only the 5–12 a given product needs are
switched on**, it fits — while a capability costs under about **2.8%**. That is
demanding but not absurd.

**Verdict: the budget does not kill the idea. It dictates the architecture.**
The chassis carries everything and expresses only what the current product needs.
This is the third architectural requirement, after *compartmentalised* and *not
built from a minimal cell*.

**New problem created by the answer.** Thirty-seven switchable capabilities need
thirty-seven independent switches that do not interfere. The field already names
that limit: *"the scale and complexity of genetic circuits are limited by a
**shortage of composable, programmable, and orthogonal regulatory parts**."*
**Control, not metabolism, may be the real ceiling.** Logged as conflict 6 and
not yet quantified.

**Honesty:** the per-capability cost is **swept, not measured** — nobody has
published it. The conclusion holds across the whole plausible range, but it is an
argument, not a measurement. The 5–12 figure is reasoned from the capability set,
not from data. Costs are treated as additive, which they may not be.

---


# 2026-10-20 — Conflicts found: the minimal-cell route is wrong

The record is [`protocol/conflict-map-v1.md`](../protocol/conflict-map-v1.md).
This entry is the summary and the decision.

**The question asked:** are any two of the 37 capabilities mutually exclusive? If
yes, universality is impossible on physical grounds and the project's answer is a
proof of impossibility rather than a design.

**Answer: two hard conflicts, both physical, both irreversible.**

1. **Oxygen.** Cytochrome P450 enzymes — which do most plant drug chemistry —
   require molecular oxygen. Nitrogenase, [FeFe]-hydrogenases and radical SAM
   enzymes are *"**irreversibly inactivated** within a few minutes after exposure
   to oxygen."* One host cannot do both in one place at one time.
2. **Redox state.** Disulfide bonds need an oxidising environment. *"Both
   eukaryotic and prokaryotic organisms **keep their cytoplasm reduced** and,
   consequently, disulfide bond formation is impaired."*

**Both resolve the same way, and only that way: separate internal compartments.**
Proven in nature (cyanobacteria sequester nitrogenase in micro-oxic cells) and in
engineering (*"a functional oxygen-labile nitrogenase component in the
mitochondrial matrix of aerobically grown yeast"*).

**So compartmentalisation is not one capability among 37. It is the enabling
condition for universality.** A single-compartment cell cannot be universal.

**The finding that overturns the obvious route.** The intuitive path is to start
from a minimal cell — a clean slate — and add capabilities. JCVI-syn3.0, the
field's flagship *"versatile platform"*, is exactly that. The evidence says
minimisation destroys what universality needs: *"substantial loss of cell
fitness"*, *"decreased growth rate and metabolic imbalances"*, *"oxidative stress
sensitivity"*, and *"in many cases no performance improvements with the
streamlined chassis were obtained."* The capabilities lost are precisely stress
response, growth rate, genetic stability and culture-condition range.

**Decision recorded: do not pursue the minimal-cell route.** Minimisation and
universality pull in opposite directions. The argument points instead toward
compartmentalised, robust organisms — in practice eukaryotes, or bacteria
engineered to acquire compartments. This closes off the most obvious starting
point in the field, deliberately, on evidence.

**Coverage, stated honestly: 5 of 666 capability pairs examined — 0.8%.** The
five were chosen because they looked most likely to conflict. Absence of other
conflicts means nobody looked, not that none exist. Quotes are from abstracts and
have not been checked against full papers.

---


# 2026-10-20 — The checklist exists: 37 capabilities

Short entry. The record itself is the file, not this summary.

**What was built:** [`protocol/capability-set-v1.md`](../protocol/capability-set-v1.md)
and [`protocol/capabilities-v1.tsv`](../protocol/capabilities-v1.tsv).

**37 capabilities in 7 categories** — 15 binary (you have it or you don't),
22 graded (a matter of how much): genetic expression (6), protein maturation (7),
catalysis and cofactors (5), precursor supply (5), compartments and membranes (4),
tolerance and robustness (4), process and deployment (6).

**The rule used to decide what goes on the list:** a capability is included only
if the literature names it as something that *blocks production when absent*. Not
"would be nice." Every entry carries the quote that put it there.

**The surprise:** tolerance — surviving your own product — turns out to be a
first-class blocker, not an afterthought. Recent work repeatedly finds it is the
binding constraint rather than the pathway: *"Genome-scale overexpression
screening identifies product tolerance and efflux transport as key determinants
of high-level production."* It had not been on my mental list before the search.

**Not done, and listed in the file itself:** no host has been scored against any
of the 37. There is no weighting. **There is no conflict map** — nobody has
checked whether any two capabilities are mutually exclusive, and if they are,
universality is impossible on physical grounds. That is the most important
unanswered question in the project. The evidence quotes are from abstracts, not
full papers.

**Decision recorded:** inclusion requires documented blocking evidence, not
plausibility. This keeps the list defensible and stops it growing without limit.

---


# 2026-10-20 — The target is a universal chassis

## 1. Where we are

The owner has reset the goal. We are no longer building a tool that *chooses
between* existing hosts. We are working toward **one host that can make
anything** — and the first job is to define what that sentence actually means.

## 2. What changed, and why I was wrong

HostMatch — predicting which of five existing hosts suits a given protein — was
a narrowing of the owner's original idea, and I made it without flagging that I
had narrowed it. The original idea was to **build or design a host that produces
any product in biotechnology.** Choosing between hosts and building a better host
are different projects. The owner was right to stop it.

## 3. What the field calls this

It has a name: **universal chassis**, also "plug-and-play chassis" or
"super-chassis". It is a live, funded ambition. Nobody has one.

| Built already | What it is |
|---|---|
| **JCVI-syn3.0** | A bacterium stripped to 473 genes — the smallest self-replicating cell ever made. Its creators call it *"a versatile platform."* Built by **John Glass, who teaches HTGAA Week 12.** |
| **Streptomyces super-chassis** (2024) | *"a versatile plug-and-play super-chassis and a universal pipeline"* — for secondary metabolites |
| **Pichia plug-and-play factory** (2025) | Universal — for terpenoids |
| **PLUG-IN photosynthetic chassis** (2026) | Universal — for photosynthetic products |

**The pattern nobody states outright:** every "universal" chassis actually built
is universal *within one product class*. Universal-for-everything has not been
attempted publicly. That is either a real biological limit or an unclaimed
ambition, and establishing which is itself a result.

## 4. Why no universal host exists — and the barrier that is falling

**Post-translational modifications.** Bacteria cannot attach sugar chains to
proteins and handle disulfide bonds poorly. This is the main reason complex
proteins need insect or mammalian cells.

**But this is being engineered away, host by host:**

- *"Construction of an Escherichia coli chassis for efficient biosynthesis of
  human-like N-linked glycoproteins"* (2024) — a bacterium making human-style
  sugar chains
- *"Humanization of Yeasts for Glycan-Type End-Products"* (2022)
- Human biantennary glycans engineered into *Komagataella phaffii* (2026)

**The growth-versus-production conflict.** *"The inherent conflict between
cellular growth and product synthesis, arising from limited resource allocation
and metabolic burden, fundamentally constrains the performance of microbial
chassis"* (2026). A cell making your product is a cell not making more of itself.
No clean solution exists.

**Parts do not port between hosts**, and **the genetic code is fixed** — though
engineered tRNA synthetases are expanding it.

## 5. The reframe that makes this workable

"Produce everything" cannot be worked on. "Cover every capability" can.

A universal chassis does not need to make every molecule. It needs every
**ability** that molecules require. Those are enumerable:

| Product class | Capabilities it demands |
|---|---|
| Proteins | folding, disulfide bonds, glycosylation, secretion, protease balance |
| Small molecules | precursor supply, cofactor regeneration, membrane enzymes, tolerance to toxic products |
| Nucleic acids | polymerases, capping, modified nucleotides |
| Materials | polymerisation, assembly, export |

**Universality = covering the capability set.** That makes the goal countable,
scoreable, and testable — which "everything" never could be.

## 6. The diagram

```mermaid
flowchart TD
    A["Everything biotechnology makes<br/>proteins, drugs, materials, RNA"] --> B["The capabilities those demand<br/>folding, glycosylation, precursors"]
    B --> C["What each host already has<br/>scored from its genome"]
    C --> D{"Can one host<br/>cover them all?"}
    D -->|"yes"| E["Design specification<br/>what to add, to which host"]
    D -->|"no"| F["Proof it cannot be done<br/>also a real result"]
    style E fill:#0f766e,stroke:#115e59,color:#ffffff
    style F fill:#854f0b,stroke:#633806,color:#ffffff
```

*Both endings are publishable. That is deliberate — the project has a good
failure mode.*

## 7. The honest scale problem

JCVI took roughly twenty years and tens of millions of dollars to build one
minimal cell — and that cell makes nothing useful yet. It is a research platform.

**Building a universal chassis is a multi-decade, multi-laboratory, wet-lab
programme.** The owner has a laptop and no reagents. This is not a reason to drop
the goal. It is a reason to be exact about what the first contribution is.

## 8. The first contribution

**A capability atlas.** For every host and every capability: what it has, what it
lacks, who has engineered the missing piece in, and how well that worked.

Nobody has assembled this. The field knows the barriers in words — "bacteria
can't glycosylate", "yeast glycans are wrong" — but there is no computable map.

It is dry-lab, it is buildable, and it is **the design document for the chassis
itself**: you cannot build a universal host without first knowing the complete
list of what you would have to add.

## 9. Decisions made, and why

| We chose | We chose against | Why |
|---|---|---|
| Universal chassis as the goal | HostMatch (choosing between existing hosts) | HostMatch was a narrowing of the owner's idea, made without flagging it. The owner reset it. |
| "Everything" rather than "everything within a product class" | The achievable version | Owner's explicit choice. Higher risk of failure, and nobody has attempted it publicly. |
| Define universality as a **capability set** | A product list | A product list is infinite and untestable. A capability set is countable and scoreable. |
| Capability atlas as the first build | Going straight at the chassis | The wet-lab work needs a laboratory. The atlas does not, and the chassis cannot be designed without it. |

## 10. What could go wrong

- **"Everything" may be physically impossible.** Products need conflicting
  conditions — some anaerobic, some aerobic; some toxic to the host that must
  make them. If the capability map shows irreconcilable conflicts, universality
  is disproved. That is a genuine result, and the project is designed so that
  outcome still counts as success.
- **The atlas is a large curation job** and we have just learned from TargetTrack
  how often the data you need is simply not recorded.
- **It is not an HTGAA project.** This has moved decisively toward the owner's own
  research. A separate, smaller project will be needed for the course in January
  if the course is still wanted.

---


# 2026-10-20 — How we got here, and what HostMatch is

## 1. Where we are

We have a clear question, a repository, and no data yet. The next move is a small
test designed to kill the idea cheaply if it deserves killing.

## 2. What this project is, in one page

A scientist has a protein they want to manufacture — insulin, an antibody, an
industrial enzyme, a vaccine component. They cannot simply make it. They have to
persuade something alive to make it for them.

They get roughly five choices:

| Choice | What it is like |
|---|---|
| **Bacteria** (*E. coli*) | Cheap and fast. Fails often on complicated proteins. |
| **Yeast** | Slower, handles more complexity. |
| **Insect cells** | More capable, more expensive. |
| **Mammalian cells** | Handles almost anything. Slow and costly. |
| **Cell-free** | A tube of extracted cell machinery. Nothing alive. |

Pick wrong and you lose months and money. In practice almost nobody chooses —
they try bacteria first, because that is what everyone does, and deal with
failure afterwards.

There are software tools meant to help. **Every single published one answers only
one question: "will bacteria work?"** We checked seven of them. The literature
says so about itself: *"they are all optimized for the expression host
Escherichia coli."*

**Nobody has built the tool that answers the actual question: which one should I
use?**

## 3. Why nobody has built it

Because of what you would need to learn from.

To learn which host suits which protein, you need records of **the same protein
tried in several hosts**. Almost nobody publishes that. A lab tries one host; it
works or it does not; they publish the one that worked. The failures and the
alternatives go unrecorded.

So the project is really this: **find the rare cases where someone did try the
same protein in several hosts, gather them into one place for the first time,
and see whether a pattern comes out.**

That gathering is the hard part and the real contribution. The model is what you
build on top to show the gathering was worth doing.

## 4. How we arrived at this idea

This did not start here. It started with wanting a project for HTGAA, an MIT
synthetic biology course. Four ideas were considered seriously and dropped. The
reasons matter, because each one taught us the test the next idea had to pass.

| Idea | What it was | Why it was dropped |
|---|---|---|
| **Klebsiella phage enzymes** | Design the enzymes needed to manufacture a vaccine against bacterial types common in Pakistan | It was shaped by what was already on the CV rather than by a gap in the field. A 2026 paper in *PLoS Medicine* had also partly occupied the ground. |
| **Algal cell-free systems** | Make proteins in a tube using machinery extracted from algae | The platform does not exist. Nobody has built one. Building it is one to three years of laboratory work. |
| **Cold-chain-free biologics** | Medicines that survive without refrigeration | A 2026 paper in *ACS Synthetic Biology* had already done the central piece — using tardigrade proteins to store cell-free systems. |
| **Auditing vaccine-design papers** | Checking whether thousands of computational vaccine papers hold up | A real and open gap, but it is auditing rather than building, and that was not the work wanted. |

Then the idea came from the owner, not from me: *an AI model of host organisms
that could produce anything.* Tested against the literature, it turned out to
name a gap the field states about itself. That became HostMatch.

**The lesson that survived all four rejections:** a gap you *measure* is durable;
a gap you *infer from not finding a paper* is fragile. Three of the four above
died because the gap was inferred and turned out to be filled.

## 5. Where the data will come from

Two sources, both small, neither extracted yet.

- **Seven published comparison studies** — roughly 1,400 paired observations.
  These are the careful ones: a single lab deliberately running the same set of
  proteins through several hosts and reporting all the results, failures
  included.
- **TargetTrack** — roughly 989 verified records, dug out of a 350,000-protein
  government archive. Checked on 17 October; the archive turned out to be 99.2%
  bacteria, so only this small corner is usable, and every label still needs a
  human to confirm it.

Total: about **2,400 paired observations**. That is enough to attempt, not enough
to be confident. Stated plainly because it is the central risk.

## 6. The diagram

```mermaid
flowchart TD
    A["You have a protein<br/>to manufacture"] --> B{"Which host<br/>should make it?"}
    B --> C["Bacteria"]
    B --> D["Yeast"]
    B --> E["Insect cells"]
    B --> F["Mammalian cells"]
    B --> G["Cell-free"]
    C --> H["Every published tool<br/>answers only this one"]
    D --> I["HostMatch<br/>ranks all five"]
    E --> I
    F --> I
    G --> I
    C --> I
    style H fill:#7f1d1d,stroke:#991b1b,color:#ffffff
    style I fill:#0f766e,stroke:#115e59,color:#ffffff
```

*Dark red is the limit of what exists today. Teal is what we are building, and it
does not exist yet.*

## 7. What is next

A **pilot built to fail fast**. Extract only the two freely available papers —
about 160 to 280 paired observations — and ask one question: once you account for
which protein it is, does the host still explain anything?

If protein difficulty explains everything and the host adds nothing, the tool has
nothing to say and we stop. Finding that out in two weeks instead of two months
is the entire purpose of running a pilot first.

## 8. Decisions made, and why

| We chose | We chose against | Why |
|---|---|---|
| A pilot on two free papers | Writing the full protocol first, then curating everything | The pilot tests the three riskiest assumptions at once. A protocol written in the abstract would be rewritten once real papers forced different decisions. |
| Test "does host matter at all" first | Testing extraction or sample size first | If the host effect is small relative to how hard the protein is, nothing downstream matters. |

## 9. Open question for the owner

**Is this still an HTGAA course project, or your own research?** It has drifted
toward the second. Keeping the course frame means the demonstration construct
becomes real work and the course's requirements shape the scope. Dropping it
means the dataset and model are the whole point, and a separate, simpler project
is needed for the course in January.

---


# 2026-10-17 — The big database does not have what we needed

## 1. Where we are

We checked whether a large free database could supply our data. It cannot, for a
specific and now-proven reason — but a small usable piece fell out of it.

## 2. What this project is for

When a scientist wants to manufacture a protein, they must first choose what to
make it in: bacteria, yeast, insect cells, mammalian cells, or a cell-free
chemical mixture. Pick wrong and you lose months and money.

Every prediction tool in the published literature answers only one question:
*"will E. coli work?"* We checked seven of them — SoluProt, EPSOL, ESPRESSO,
RPOLP, RP3Net, TagSolver and others — and every one is E. coli only. The
literature says so about itself: *"they are all optimized for the expression host
Escherichia coli."*

**HostMatch answers the other question: which host should I use?** Winning looks
like two things — a dataset nobody has assembled before, and a tool that reads a
protein sequence and ranks the hosts likely to produce it.

## 3. Why this step

Our dataset was thin: roughly 1,400 usable observations, hand-copied out of seven
published studies. That is small for training anything.

TargetTrack looked like it might fix that. It is the archive of a 15-year US
government programme — 35 laboratories, 350,000 proteins, every experiment
logged, released free under an open licence. If it recorded which host each
protein was made in, our dataset grows by a hundredfold and the project changes
shape completely.

If we had skipped this check and started hand-curating, we would have spent weeks
building something a free archive might already contain — or, worse, discovered
the gap later and had to redo the design.

## 4. What we actually did

Three things.

**We put the project under version control (*git*) and published it to GitHub.**
Every file, every change, timestamped and recoverable. This matters for a reason
beyond tidiness, covered in Decisions below.

**We ran an automated worker (*agent*) to interrogate TargetTrack.** It
downloaded the 833 MB archive, confirmed it arrived intact (*MD5 verified*), read
the archive's own rulebook describing what fields exist (*schema*), then streamed
the whole 350,000-record file counting everything.

**We got a clear negative, plus one exception worth keeping.**

## 5. How it works

Think of TargetTrack as **seventeen years of lab notebooks from thirty-five
different bakeries.**

| In the analogy | In reality |
|---|---|
| The recipe | The protein's genetic sequence |
| **The oven** | **The host organism it was grown in** |
| How the bake turned out | Did it express? Dissolve? Purify? Fail? |
| The notebooks | The TargetTrack archive |

We hoped the notebooks recorded which oven each bake used. They record the recipe
in detail, the ingredients in detail, and the outcome in detail — but **almost
never the oven**, because nearly every bakery used the same one.

That is not a metaphor stretched for effect. The archive's rulebook declares 110
different fields, and **not one of them is the host.** Host appears only where
someone happened to mention it in free-form notes.

And where they did write it down in a structured way — a `host:` label some labs
typed into their notes — here is the decisive number:

> **That label appears 86,090 times and takes exactly one value every time:
> *Escherichia coli*.**

Of the 335,771 proteins in the file, 129,831 (38.7%) yield any host at all once
we dig through the prose. **128,849 of those 129,831 — 99.2% — are E. coli.**
Everything that is not E. coli totals about 2,900 proteins: **0.86% of the
archive.** There is effectively no yeast data and no plant or algal data at all.

**The exception.** A few laboratories working on difficult membrane proteins
genuinely did run the same protein through several ovens. Those records are
exactly what we need. After verification there are **989 of them**, covering
roughly 1,100–1,200 distinct proteins.

And the signal in them is real — the same proteins behave differently by host:

| Host | work stopped | soluble | purified |
|---|---:|---:|---:|
| E. coli | 2,117 | 722 | 198 |
| insect | 1,037 | 571 | 308 |
| cell-free | 4 | 69 | 16 |

Insect cells reach "soluble" and "purified" far more often than E. coli on this
set. Cell-free almost never records an outright failure.

## 6. The diagram

```mermaid
flowchart TD
    A["TargetTrack archive<br/>17 years, 35 labs"] -->|"335,771 proteins"| B{"Does it record<br/>which host was used?"}
    B -->|"No host field among<br/>its 110 fields"| C["129,831 labels dug<br/>out of free-text notes"]
    C -->|"99.2% say E. coli"| D["Dead end for<br/>our question"]
    C -->|"1,784 look multi-host"| E{"Genuine, or an<br/>artefact of the text?"}
    E -->|"42.7% false"| F["748 artefacts<br/>744 from one document"]
    E -->|"56.5% genuine"| G["989 verified records<br/>~1,100 proteins"]
    H["Seven published<br/>comparison studies"] -->|"~1,400 paired<br/>observations"| I["HostMatch dataset"]
    G -->|"second batch,<br/>needs hand-checking"| I
    style G fill:#2563eb,stroke:#1e40af,color:#ffffff
    style I fill:#0f766e,stroke:#115e59,color:#ffffff
    style D fill:#7f1d1d,stroke:#991b1b,color:#ffffff
```

*Blue is what we just produced. Teal is the goal. Dark red is the path that
closed.*

## 7. What you have now

**Working, in the repository:**

- `reports/01-targettrack-inventory.md` — 570 lines. Open it and you see the full
  interrogation of TargetTrack: every field it contains, every count, and the
  reasoning behind the 989 figure. This is the evidence for the decision below.
- `scripts/targettrack.py` — 769 lines. The program that fetched and counted.
  Re-runnable; the commands are listed at the end of the report.
- `README.md` — one page saying what the project is and the rule that no data is
  touched before the protocol is written.
- `.gitignore` — the list of things never to store in the repository, so the
  833 MB archive can never be committed by accident.

**Not done yet, and worth being clear about:**

- **The 989 records are not in the repository.** The worker produced them in a
  temporary workspace that no longer exists. We have the program that makes them;
  we do not have the output. It needs re-running.
- **Nothing has been curated from the seven papers.** That work has not started.
- **No dataset exists. No model exists.** The project is at the planning stage.
- `protocol/`, `data/`, `notebooks/` are empty folders waiting to be filled.

## 8. Decisions made, and why

| We chose | We chose against | Why |
|---|---|---|
| Keep the hand-curated literature corpus as the primary data | Rebuilding the project on TargetTrack | TargetTrack has no host field. 99.2% of what can be dug out is E. coli. |
| Treat the 989 records as a **separate** batch | Mixing them into the main dataset | They are membrane-protein-heavy and come from a handful of labs. Pooling them naively would bias the result. |
| Named the project **HostMatch** | Polyglot, HostSeek, ChassisPick, Terroir | "Polyglot" and "host-seeking" already mean other things in software and biology. HostMatch matches the existing PhageMatch-PK naming. |
| Release the dataset **before** building the model | Model first | The dataset stands alone as a contribution and is citable even if the model disappoints. |
| Multi-host expression prediction | Klebsiella phage enzymes; algal cell-free systems; auditing the vaccine-design literature | The first was shaped by the CV rather than the field's gaps. The second turned out to be already published this year. The third was auditing rather than building. |
| Version control from day one | Working in a plain folder | Taken from the Anthropic preprint: they commit every plan, result and script, which is what lets you show later that decisions were not tuned to the answer. |

## 9. Jargon decoder

| Term | Plain meaning |
|---|---|
| **host / chassis** | The living thing (or chemical mixture) you grow your protein in |
| **cell-free** | Making protein in a tube of extracted cell machinery, with no living cells |
| **expression** | Getting a cell to actually manufacture your protein |
| **soluble** | The protein dissolved properly instead of clumping into a useless lump |
| **schema** | The rulebook saying what fields a database is allowed to contain |
| **git / repository** | A system recording every version of every file, so nothing is lost and every change is dated |
| **agent** | An automated worker given a written brief that runs on its own |
| **MD5** | A fingerprint used to confirm a downloaded file arrived intact |
| **regex** | Pattern-matching over text — here, hunting for host names inside prose |
| **paired observation** | The same protein tried in two or more hosts, so the hosts can be compared fairly |
| **stratum** | A subgroup kept separate because it differs systematically from the rest |

## 10. What is next, and what could go wrong

**Next:** write the protocol — the decisions frozen in writing *before* any data
is touched, so nobody can later say the rules were adjusted to suit the answer.
Then re-run the extraction of the 989 records. Then begin curating the seven
papers by hand.

**Honest risks:**

- **The dataset may still be too small.** ~1,400 plus ~1,000 is roughly 2,400
  paired observations. Enough to try, not enough to be confident.
- **The 989 host labels were found by pattern-matching prose, not read from a
  proper field.** When the worker checked its own first answer, **42.7% of the
  1,784 it initially found were wrong** — and 744 of those traced to a single
  document whose introduction *mentions* E. coli while describing a different
  method. Every one of the 989 still needs a human to confirm it.
- **The two batches may not combine.** The published studies and the TargetTrack
  records describe outcomes in different vocabularies. If those cannot be mapped
  onto one scale honestly, they stay separate and the usable total shrinks.
- **A process error, reported as such:** the automated worker was launched
  expecting it to run on cloud credits. It did not — it ran locally and consumed
  the regular session allowance, while the $100 of cloud credit went untouched.
  The work itself is sound; it was paid for from the wrong budget because the
  setting was assumed to have taken effect rather than verified.
